"""Kubo kurgu motoru: Blender karelerinin üstüne altyazı, meme balonu, zoom/flaş
efekti bindirir ve ses miksini yapar. Hikâyeye özel ayarlar her bölümün
compose.py dosyasında durur; bu dosya genel motordur.

Kullanım (bir compose.py içinden):
    import edit_lib as E
    E.render(cfg)   # cfg: aşağıdaki STORY_CONFIG biçiminde sözlük
"""
import json
import math
import os
import subprocess
import sys
from functools import lru_cache
from multiprocessing import Pool

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 720, 1280
FONT = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
EMOJI_FONT = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
YELLOW = (255, 221, 0)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)


# ---------------------------------------------------------------- metin
def _is_emoji(ch):
    o = ord(ch)
    return (o >= 0x1F000 or 0x2600 <= o <= 0x27BF or o in (0xFE0F, 0x200D))


def _runs(text):
    runs, cur, cur_e = [], "", None
    for ch in text:
        e = _is_emoji(ch)
        if cur and e != cur_e:
            runs.append((cur, cur_e))
            cur = ""
        cur += ch
        cur_e = e
    if cur:
        runs.append((cur, cur_e))
    return runs


@lru_cache(maxsize=64)
def _font(size):
    return ImageFont.truetype(FONT, size)


@lru_cache(maxsize=1)
def _efont():
    return ImageFont.truetype(EMOJI_FONT, 109)


@lru_cache(maxsize=256)
def _emoji_img(e, h):
    f = _efont()
    im = Image.new("RGBA", (300, 160), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((10, 10), e, font=f, embedded_color=True)
    bb = im.getbbox() or (0, 0, 1, 1)
    im = im.crop(bb)
    s = h / im.height
    return im.resize((max(1, int(im.width * s)), h), Image.LANCZOS)


def text_img(parts, size, stroke=None, pad=None):
    """parts: [(metin, renk)] listesi. Emoji karakterleri otomatik renkli çizilir.
    Kalın siyah kontürlü, şeffaf arka planlı RGBA görsel döner."""
    stroke = stroke if stroke is not None else max(3, size // 9)
    pad = pad if pad is not None else stroke + 4
    f = _font(size)
    asc, desc = f.getmetrics()
    lh = asc + desc
    pieces, x = [], 0
    for txt, col in parts:
        for run, emo in _runs(txt):
            if emo:
                run = run.replace("️", "")
                for e in run:
                    if e == "‍":
                        continue
                    im = _emoji_img(e, int(size * 1.05))
                    pieces.append(("img", im, x))
                    x += im.width + size // 10
            else:
                w = f.getlength(run)
                pieces.append(("txt", run, x, col))
                x += w
    width = int(x) + pad * 2
    out = Image.new("RGBA", (max(1, width), lh + pad * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(out)
    for p in pieces:
        if p[0] == "txt":
            d.text((pad + p[2], pad), p[1], font=f, fill=p[3],
                   stroke_width=stroke, stroke_fill=BLACK)
    for p in pieces:
        if p[0] == "img":
            im = p[1]
            out.alpha_composite(im, (int(pad + p[2]), max(0, int(pad + asc - 0.36 * size - im.height / 2))))
    return out


def wrap_parts(parts, size, max_w):
    """Kelime renklerini koruyarak satırlara böl."""
    f = _font(size)
    words = []
    for txt, col in parts:
        for w in txt.split(" "):
            if w:
                words.append((w, col))
    sp = f.getlength(" ")
    ws = [f.getlength(w) for w, _ in words]
    total = sum(ws) + sp * (len(words) - 1)
    if total <= max_w or len(words) < 2:
        lines = [words]
    else:  # en dengeli iki satır: uzun satırı en kısa yapan kesme noktası
        best = min(range(1, len(words)),
                   key=lambda k: max(sum(ws[:k]) + sp * (k - 1),
                                     sum(ws[k:]) + sp * (len(words) - k - 1)))
        lines = [words[:best], words[best:]]
    return [[(w + (" " if i < len(l) - 1 else ""), c) for i, (w, c) in enumerate(l)]
            for l in lines]


def depth_img(im, depth=6, shade=(28, 22, 40), shadow=0.45):
    """Yazıya Roblox bloğu gibi aşağı doğru kalınlık ve zemine düşen yumuşak gölge ekler."""
    a = im.getchannel("A")
    m = 14
    out = Image.new("RGBA", (im.width + m * 2, im.height + depth + m * 2), (0, 0, 0, 0))
    sh = Image.new("RGBA", out.size, (0, 0, 0, 0))
    blk = Image.new("RGBA", im.size, (0, 0, 0, 255))
    blk.putalpha(a.point(lambda v: int(v * shadow)))
    sh.alpha_composite(blk, (m + 5, m + depth + 7))
    out.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
    side = Image.new("RGBA", im.size, shade + (255,))
    side.putalpha(a)
    for k in range(depth, 0, -1):
        out.alpha_composite(side, (m, m + k))
    out.alpha_composite(im, (m, m))
    return out


def block_img(parts, size, max_w=None, line_gap=-6):
    max_w = max_w or W - 80
    lines = [text_img(l, size) for l in wrap_parts(parts, size, max_w)]
    w = max(l.width for l in lines)
    h = sum(l.height for l in lines) + line_gap * (len(lines) - 1)
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    y = 0
    for l in lines:
        out.alpha_composite(l, ((w - l.width) // 2, y))
        y += l.height + line_gap
    return depth_img(out, depth=max(4, size // 12))


def bubble_img(text, size=44, tilt=-4):
    """Beyaz konuşma balonu, siyah kenar, kuyruklu."""
    f = _font(size)
    inner = text_img([(text, BLACK)], size, stroke=0, pad=0)
    if inner.width > W - 150 and " " in text:
        # çok uzun balon: iki dengeli satıra böl, ekrandan taşmasın
        ws = text.split()
        best = min(range(1, len(ws)), key=lambda k: abs(len(" ".join(ws[:k])) - len(" ".join(ws[k:]))))
        rows = [text_img([(" ".join(ws[:best]), BLACK)], size, stroke=0, pad=0),
                text_img([(" ".join(ws[best:]), BLACK)], size, stroke=0, pad=0)]
        inner = Image.new("RGBA", (max(r.width for r in rows), sum(r.height for r in rows) - 8), (0, 0, 0, 0))
        y = 0
        for r in rows:
            inner.alpha_composite(r, ((inner.width - r.width) // 2, y)); y += r.height - 8
    pw, ph = inner.width + 56, inner.height + 34
    tail = 28
    im = Image.new("RGBA", (pw + 16, ph + tail + 16), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    box = (8, 8, 8 + pw, 8 + ph)
    d.rounded_rectangle(box, radius=26, fill=WHITE, outline=BLACK, width=6)
    tx = 8 + pw * 0.28
    d.polygon([(tx, 8 + ph - 6), (tx + 34, 8 + ph - 6), (tx - 6, 8 + ph + tail)],
              fill=WHITE, outline=BLACK)
    d.line([(tx, 8 + ph - 3), (tx - 6, 8 + ph + tail), (tx + 34, 8 + ph - 3)], fill=BLACK, width=6)
    d.rectangle((tx + 4, 8 + ph - 8, tx + 30, 8 + ph - 1), fill=WHITE)
    im.alpha_composite(inner, (8 + 28, 8 + 17))
    return depth_img(im.rotate(tilt, resample=Image.BICUBIC, expand=True), depth=0, shadow=0.35)


# ---------------------------------------------------------------- altyazı
WEAK = {"a", "an", "the", "my", "your", "his", "her", "to", "at", "in", "on", "of",
        "and", "it", "i", "i've", "but", "that", "what"}


def caption_chunks(words, max_words=3, phrases=None):
    """words: [[kelime, başla, bitir]]. Noktalamada böler; bir parça "the", "my"
    gibi bağlaç/edatla bitmez, cümle bir sonraki parçada yarım kalmaz."""
    def punct(x):
        return x[0].rstrip("\"'").endswith((".", ",", "?", "!", "..."))

    if phrases:  # elle verilmiş anlam grupları (her biri bir ekran)
        chunks, k = [], 0
        for ph in phrases:
            n = len(ph.split())
            chunks.append(words[k:k + n])
            k += n
        assert k == len(words), f"caption_phrases {k} kelime, anlatım {len(words)}"
        return _chunk_times(chunks)
    chunks, cur = [], []
    for k, w in enumerate(words):
        cur.append(w)
        nxt = words[k + 1] if k + 1 < len(words) else None
        weak = w[0].lower().strip(".,?!\"'") in WEAK
        # cümlenin son kelimesi tek başına kalmasın: "wolves." önceki parçaya katılır
        tail = nxt is not None and punct(nxt) and len(cur) <= max_words
        if punct(w) or (len(cur) >= max_words and not weak and not tail) or len(cur) >= max_words + 2:
            chunks.append(cur)
            cur = []
    if cur:
        chunks.append(cur)
    return _chunk_times(chunks)


def _chunk_times(chunks):
    out = []
    for i, c in enumerate(chunks):
        start = c[0][1]
        nxt = chunks[i + 1][0][1] if i + 1 < len(chunks) else c[-1][2] + 0.6
        end = min(nxt, c[-1][2] + 0.5)
        out.append({"words": c, "start": start, "end": end})
    return out


def clean_word(w):
    w = w.replace("...", "")
    if _CFG is not None and _CFG.get("caption_mode") == "word":
        w = w.strip(".,;:\"")  # tek kelimede virgül/nokta görünmesin; ? ve ! kalır
    if _CFG is not None and _CFG.get("caption_case") == "lower":
        return w.lower()
    return w.upper()


# ---------------------------------------------------------------- kare işleme
def ease_pop(t, dur=0.18, over=1.18, start=0.6):
    """start→over→1 ölçek animasyonu."""
    if t >= dur:
        return 1.0
    x = t / dur
    if x < 0.6:
        return start + (over - start) * math.sin(x / 0.6 * math.pi / 2)
    return over - (over - 1) * (x - 0.6) / 0.4


def paste_center(frame, im, cx, cy, scale=1.0, rot=0.0):
    if rot:
        im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    if scale != 1.0:
        im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.LANCZOS)
    frame.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))


_CFG = None
_CHUNKS = None


def _init(cfg):
    global _CFG, _CHUNKS
    _CFG = cfg
    words = json.load(open(cfg["words"]))
    if cfg.get("caption_mode") == "word":  # kelime kelime: her ekranda tek kelime
        _CHUNKS = _chunk_times([[w] for w in words])
    else:
        _CHUNKS = caption_chunks(words, phrases=cfg.get("caption_phrases"))


def _frame_path(i):
    """Global kare no → render karesi (eksikse en yakın önceki)."""
    t = i * _CFG.get("speed", 1.0) / _CFG["fps"]
    if _CFG.get("frame_fmt"):  # town-story-engine: tek klasörde 0001.png, 0002.png ...
        for k in range(int(t * _CFG["fps"]) + 1, 0, -1):
            p = _CFG["frame_fmt"] % k
            if os.path.exists(p):
                return p
        return None
    for sid, s, e, n in _CFG["shots"]:
        if s <= t < e or sid == _CFG["shots"][-1][0]:
            k = min(n, int((t - s) * _CFG["fps"]) + 1)
            for kk in range(k, 0, -1):
                p = os.path.join(_CFG["frames"], f"{sid}_{kk:04d}.png")
                if os.path.exists(p):
                    return p
            return None
    return None


def _zoom(frame, t):
    z = 1.0
    for at in _CFG.get("punch", []):
        dt = t - at
        if 0 <= dt < 0.35:
            z = max(z, 1.0 + 0.09 * (1 - dt / 0.35) ** 2)
    if z > 1.0:
        w, h = frame.size
        nw, nh = int(w * z), int(h * z)
        frame = frame.resize((nw, nh), Image.BICUBIC).crop(((nw - w) // 2, (nh - h) // 2, (nw - w) // 2 + w, (nh - h) // 2 + h))
    return frame


def _shake(t):
    for at, dur, amp in _CFG.get("shake", []):
        if at <= t < at + dur:
            k = 1 - (t - at) / dur
            return int(amp * k * math.sin(t * 90)), int(amp * k * math.cos(t * 77))
    return 0, 0


def _light_match(ov, base, amt):
    """Yazı katmanını sahnenin ışığına uydurur: karanlık sahnede kararır, gün batımında ısınır."""
    small = np.asarray(base.convert("RGB").resize((24, 42), Image.BILINEAR), dtype=np.float32) / 255
    mean = small.reshape(-1, 3).mean(0)
    lum = float(mean @ np.array([0.299, 0.587, 0.114]))
    gain = 0.78 + 0.22 * min(1.0, lum / 0.5)
    tint = mean / max(1e-3, mean.max())
    arr = np.asarray(ov, dtype=np.float32)
    rgb = arr[..., :3] / 255
    rgb = rgb * gain * ((1 - amt) + amt * tint)
    arr[..., :3] = np.clip(rgb * 255, 0, 255)
    return Image.fromarray(arr.astype(np.uint8), "RGBA")


_VIG = None


def _grade(base, kind, t, i):
    """Sahneye özel görünüm: 'sepia' (geri dönüş) veya 'rain' (yağmur, karanlık ton)."""
    global _VIG
    if _VIG is None:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
        _VIG = np.clip(1.08 - 0.42 * r ** 2, 0.45, 1.0)[..., None]
    arr = np.asarray(base.convert("RGB"), dtype=np.float32) / 255
    if kind == "sepia":
        lum = arr @ np.array([0.299, 0.587, 0.114], dtype=np.float32)
        arr = np.clip(lum[..., None] * np.array([1.10, 0.93, 0.70], dtype=np.float32) + 0.04, 0, 1)
        arr = arr * _VIG
        rng = np.random.default_rng(i)
        arr = np.clip(arr + rng.normal(0, 0.025, arr.shape[:2])[..., None], 0, 1)
        out = Image.fromarray((arr * 255).astype(np.uint8)).convert("RGBA")
    elif kind == "mirror":  # aynanın gözünden: görüntü ters çevrilir, ahşap çerçeve + cam parıltısı
        out = Image.fromarray((arr * 255).astype(np.uint8)).transpose(Image.FLIP_LEFT_RIGHT).convert("RGBA")
        sheen = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(sheen)
        for x0, wd, a in ((-260, 150, 26), (10, 50, 18)):  # çapraz cam parıltısı (sol üstten sağ alta)
            d.polygon([(x0 + 0.9 * H * 0.5, 0), (x0 + 0.9 * H * 0.5 + wd, 0), (x0 + wd, H), (x0, H)],
                      fill=(255, 255, 255, a))
        out.alpha_composite(sheen)
        fr = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(fr)
        d.rectangle([0, 0, W - 1, H - 1], outline=(86, 54, 32, 255), width=30)
        d.rectangle([22, 22, W - 23, H - 23], outline=(150, 104, 64, 255), width=5)
        d.rectangle([30, 30, W - 31, H - 31], outline=(36, 22, 12, 210), width=3)
        out.alpha_composite(fr)
    else:  # rain
        lum = (arr @ np.array([0.299, 0.587, 0.114], dtype=np.float32))[..., None]
        arr = (0.45 * arr + 0.55 * lum) * np.array([0.60, 0.66, 0.78], dtype=np.float32) * (0.8 + 0.2 * _VIG)
        out = Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8)).convert("RGBA")
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        rng = np.random.default_rng(7)
        n = 260
        xs, ys = rng.uniform(-200, W, n), rng.uniform(0, H, n)
        sp, ln = rng.uniform(1600, 2400, n), rng.uniform(26, 60, n)
        for x, y, v, l in zip(xs, ys, sp, ln):
            yy = (y + v * t) % (H + 80) - 40
            xx = (x + 0.22 * v * t) % (W + 200) - 100
            d.line([(xx, yy), (xx + 0.22 * l, yy + l)], fill=(205, 215, 235, 120), width=2)
        out.alpha_composite(lay)
    return out


def compose_frame(i):
    cfg = _CFG
    t = i * cfg.get("speed", 1.0) / cfg["fps"]  # kaynak zaman çizelgesi
    p = _frame_path(i)
    if p:
        base = Image.open(p).convert("RGBA")
        if base.size != (W, H):
            base = base.resize((W, H), Image.LANCZOS)
    else:
        base = Image.new("RGBA", (W, H), (40, 40, 48, 255))
        ImageDraw.Draw(base).text((40, H // 2), "RENDER BEKLENİYOR", font=_font(48), fill=WHITE)
    for a, b, kind in cfg.get("grades", []):
        if a <= t < b:
            base = _grade(base, kind, t, i)
    for o in cfg.get("cutaways", []):  # 2D tam ekran ara görüntü (grafik, afiş): render karesinin yerine/üstüne
        if o["start"] <= t < o["end"]:
            base = o["draw"](base, t - o["start"], t) or base
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for o in cfg.get("overlays", []):  # 2D katman (sayaç, rozet): yazıların altında
        if o["start"] <= t < o["end"]:
            o["draw"](ov, t - o["start"], t)

    # üst başlık (kanca / soru)
    for o in cfg.get("titles", []):
        if o["start"] <= t < o["end"]:
            im = block_img([(o["text"], o.get("color", WHITE))], o.get("size", 62))
            paste_center(ov, im, W / 2, o.get("y", 190), ease_pop(t - o["start"], 0.22))

    # altyazı
    if not any(o["start"] <= t < o["end"] for o in cfg.get("hide_captions", [])):
        for k, c in enumerate(_CHUNKS):
            if c["start"] <= t < c["end"]:
                parts = []
                for w in c["words"]:
                    active = w[1] <= t
                    col = YELLOW if (active and (t < w[2] + 0.05 or w is c["words"][-1])) else WHITE
                    if cfg.get("caption_mode") == "word":
                        col = cfg.get("caption_color", WHITE)
                    parts.append((clean_word(w[0]) + " ", col))
                parts[-1] = (parts[-1][0].rstrip(), parts[-1][1])
                im = block_img(parts, cfg.get("caption_size", 74))
                cy = next((y for a, b, y in cfg.get("caption_y_at", []) if a <= t < b), cfg.get("caption_y", 900))
                paste_center(ov, im, W / 2, cy, ease_pop(t - c["start"], 0.14, 1.1, 0.85))
                break

    # meme balonları
    for b in cfg.get("bubbles", []):
        if b["start"] <= t < b["end"]:
            im = bubble_img(b["text"], b.get("size", 44), b.get("tilt", -4))
            sc = ease_pop(t - b["start"], 0.2, 1.2)
            left = b["end"] - t
            if left < 0.15:  # kapanırken küçülerek kaybolur
                sc *= max(0.05, left / 0.15)
            bob = 2 * math.sin((t - b["start"]) * 4)
            paste_center(ov, im, b.get("x", W / 2), b.get("y", 520) + bob, sc)

    ov = _light_match(ov, base, cfg.get("text_tint", 0.18))
    base.alpha_composite(ov)

    # kamera hareketi yazılarla birlikte: zoom ve sarsıntı ikisine birden
    base = _zoom(base, t)
    dx, dy = _shake(t)
    if dx or dy:
        m = int(max(abs(dx), abs(dy))) + 1          # kenarda siyah çizgi kalmasın: hafif büyütüp kaydır
        big = base.resize((W + 2 * m, H + 2 * m), Image.BILINEAR)
        x, y = m - int(dx), m - int(dy)
        base = big.crop((x, y, x + W, y + H))

    # flaş
    for at, dur in cfg.get("flash", []):
        if at <= t < at + dur:
            a = int(230 * (1 - (t - at) / dur))
            base.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, a)))

    return base.convert("RGB")


def _work(args):
    i, out = args
    compose_frame(i).save(os.path.join(out, f"c_{i:05d}.jpg"), quality=92)
    return i


# ---------------------------------------------------------------- ses
def mix_audio(cfg, out_wav):
    """Anlatım + efektler hızlandırılır (atempo); müzik hızlandırılmadan, çıktı
    süresine göre altına serilir ve anlatım sırasında hafifçe kısılır."""
    sp = cfg.get("speed", 1.0)
    dur = cfg["duration"]
    out_dur = dur / sp
    ms0 = cfg.get("music_start", 0.0)
    ins = ["-i", cfg["narration"], "-ss", str(ms0), "-i", cfg["music"]]
    filt, sfx_labels = [], []
    for k, (path, at, vol) in enumerate(cfg.get("sfx", [])):
        ins += ["-i", path]
        ms = int(at * 1000)
        filt.append(f"[{k + 2}:a]volume={vol},adelay={ms}|{ms},apad[s{k}]")
        sfx_labels.append(f"[s{k}]")
    tempo = f",atempo={sp}" if sp != 1.0 else ""
    n = 1 + len(sfx_labels)
    filt.append(f"[0:a]apad[n0]")
    filt.append(f"[n0]{''.join(sfx_labels)}amix=inputs={n}:normalize=0:duration=first,"
                f"atrim=0:{dur}{tempo},atrim=0:{out_dur:.3f},asplit=2[voice][key]")
    mv = cfg.get("music_vol", 0.22)
    filt.append(f"[1:a]aresample=48000,volume={mv},atrim=0:{out_dur:.3f},"
                f"afade=t=in:d={cfg.get('music_fade', 0.4)},afade=t=out:st={out_dur - cfg.get('music_out', 1.8):.3f}:d={cfg.get('music_out', 1.8)}[mus]")
    filt.append(f"[mus][key]sidechaincompress=threshold=0.04:ratio={cfg.get('duck_ratio', 6)}"
                f":attack=30:release=350[duck]")
    filt.append(f"[voice][duck]amix=inputs=2:normalize=0:duration=first,"
                f"loudnorm=I=-14:TP=-1.5:LRA=11[out]")
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error"] + ins + [
        "-filter_complex", ";".join(filt), "-map", "[out]", "-ar", "48000", out_wav]
    subprocess.run(cmd, check=True)


# ---------------------------------------------------------------- ana akış
def render(cfg, out_mp4, workdir, only=None, procs=4):
    os.makedirs(workdir, exist_ok=True)
    total = int(round(cfg["duration"] / cfg.get("speed", 1.0) * cfg["fps"]))
    idx = only if only is not None else range(total)
    with Pool(procs, initializer=_init, initargs=(cfg,)) as pool:
        for _ in pool.imap_unordered(_work, [(i, workdir) for i in idx], chunksize=8):
            pass
    if only is not None:
        return
    wav = os.path.join(workdir, "mix.wav")
    mix_audio(cfg, wav)
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
                    "-framerate", str(cfg["fps"]), "-i", os.path.join(workdir, "c_%05d.jpg"),
                    "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "19",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest",
                    "-movflags", "+faststart", out_mp4], check=True)
