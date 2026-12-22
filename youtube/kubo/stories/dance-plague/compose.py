"""Dans Vebası (Strazburg 1518): motor kareleri + kelime kelime altyazı + 2D katmanlar (gravür açılış, gün etiketleri,
türbe haritası, çözülmemiş dava sayfası) + bölümün kendi müziği (score.py).

python compose.py CLIP_DIR WORK_DIR OUT.mp4
python compose.py CLIP_DIR WORK_DIR preview 12.5,19.5,24
"""
import json
import math
import os
import random
import sys

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
import edit_lib as E  # noqa: E402

W, H = E.W, E.H
PR = os.path.join(HERE, "..", "pet-rock", "audio")
SFX = os.environ.get("TSE_SFX", "/home/user/cocajolaoffical/town-story-engine/assets/sfx")
POP, BOOM = os.path.join(PR, "pop.mp3"), os.path.join(PR, "boom.mp3")
WH = [os.path.join(SFX, "whoosh_%d.wav" % i) for i in range(3)]
snd = lambda n: os.path.join(SFX, n + ".wav")  # noqa: E731
GOLD, RED, NAVY, CREAM = (250, 190, 40), (235, 60, 50), (18, 38, 84), (250, 243, 226)
WORDS = json.load(open(os.path.join(HERE, "words.json")))


def at(word, n=1):
    """n. kez geçen kelimenin başlangıç saniyesi."""
    key = lambda s: "".join(c for c in s.lower() if c.isalnum())  # noqa: E731
    return [w[1] for w in WORDS if key(w[0]) == word][n - 1]


def _ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def _back(x):
    """0->1, sonda hafif taşma."""
    x = max(0.0, min(1.0, x))
    return 1 + 2.2 * (x - 1) ** 3 + 1.2 * (x - 1) ** 2


def _text(d, xy, s, size, fill, anchor="mm", stroke=0, sf=(0, 0, 0)):
    d.text(xy, s, font=E._font(size), fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=sf)



AU = lambda n: os.path.join(HERE, "audio", n + ".wav")  # noqa: E731
PAPER, INK, SEPIA = (240, 228, 200), (46, 36, 28), (112, 84, 52)


def _paper(w, h, col=PAPER, seed=1, edge=6):
    """Eski kâğıt: lekeli, kenarları koyu."""
    r = np.random.default_rng(seed)
    n = Image.fromarray((r.random((h // 24 + 2, w // 24 + 2)) * 255).astype("uint8")).resize((w, h), Image.BICUBIC)
    a = np.asarray(n).astype(float) / 255 - 0.5
    yy, xx = np.mgrid[0:h, 0:w]
    e = np.minimum(np.minimum(xx, w - xx), np.minimum(yy, h - yy))
    k = 1 + a * 0.09 - 0.22 * np.exp(-e / 26.0)
    rgb = np.clip(np.array(col)[None, None] * k[..., None], 0, 255).astype("uint8")
    im = Image.fromarray(rgb).convert("RGBA")
    ImageDraw.Draw(im).rectangle((0, 0, w - 1, h - 1), outline=tuple(int(c * 0.62) for c in col), width=edge)
    return im


def _shadow(out, im, cx, cy, sc=1.0, rot=0.0, off=16):
    s = Image.new("RGBA", im.size, (0, 0, 0, 0))
    s.paste((0, 0, 0, 120), (0, 0), im.getchannel("A"))
    E.paste_center(out, s, cx + off, cy + off, sc, rot)
    E.paste_center(out, im, cx, cy, sc, rot)


def _blurbg(base, col, amt=0.5):
    b = base.convert("RGB").resize((90, 160)).filter(ImageFilter.GaussianBlur(4)).resize((W, H), Image.BICUBIC).convert("RGBA")
    return Image.blend(b, Image.new("RGBA", (W, H), col + (255,)), amt)


# ---------------------------------------------------------------- gravür: parşömen üstünde mürekkep çizim -> gerçek görüntü
def _frame():
    """Süslü el yazması çerçevesi."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    p = _paper(W, H, seed=11, edge=2)
    m = Image.new("L", (W, H), 255)
    ImageDraw.Draw(m).rounded_rectangle((62, 62, W - 62, H - 62), 26, fill=0)
    im.paste(p, (0, 0), m)
    d = ImageDraw.Draw(im)
    for q, c, w_ in ((16, (150, 40, 34), 7), (54, (196, 146, 40), 8)):
        d.rounded_rectangle((q, q, W - q, H - q), 24, outline=c, width=w_)
    cols = ((168, 48, 40), (40, 92, 128), (196, 146, 40), (66, 116, 66))
    for k in range(27):                                                       # kenar yaprakları
        y = 70 + k * 44
        for x, s in ((35, 1), (W - 35, -1)):
            d.ellipse((x - 9, y - 9 + 6 * s, x + 9, y + 9 + 6 * s), fill=cols[(k + (s > 0)) % 4])
    for k in range(15):
        x = 62 + k * 43
        for y in (35, H - 35):
            d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=cols[(k + (y > 99)) % 4])
    for x, y in ((40, 40), (W - 40, 40), (40, H - 40), (W - 40, H - 40)):
        d.regular_polygon((x, y, 34), 4, rotation=45, fill=(196, 146, 40), outline=INK)
        d.regular_polygon((x, y, 17), 4, rotation=45, fill=(168, 48, 40))
    return im


def woodcut(dur, fade, label):
    fr, pap = _frame(), np.asarray(_paper(W, H, seed=12).convert("RGB")).astype(float)
    yy, xx = np.mgrid[0:H, 0:W]
    hatch1, hatch2 = ((xx + yy) % 9) < 3, ((xx - yy) % 9) < 3

    def draw(base, lt, t):
        g = np.asarray(base.convert("L").filter(ImageFilter.GaussianBlur(1.2))).astype(float)
        e = np.abs(np.roll(g, 2, 0) - np.roll(g, -2, 0)) + np.abs(np.roll(g, 2, 1) - np.roll(g, -2, 1))
        ink = (e > 26) | ((g < 96) & hatch1) | ((g < 56) & hatch2) | (g < 26)
        tint = np.asarray(base.convert("RGB").resize((90, 160)).resize((W, H), Image.BICUBIC)).astype(float) / 255
        a = pap * (0.72 + 0.28 * np.clip(tint * 1.5, 0, 1.1))
        a[ink] = np.array(INK)
        s = Image.fromarray(np.clip(a, 0, 255).astype("uint8")).convert("RGBA")
        k = _ease((lt - (dur - fade)) / fade)
        out = Image.blend(s, base.convert("RGBA"), k)
        z = 1 + 0.5 * k ** 2
        if z < 1.45:
            E.paste_center(out, fr, W / 2, H / 2, z)
        u = _back(lt / 0.2)
        rib = Image.new("RGBA", (660, 330), (0, 0, 0, 0))
        d = ImageDraw.Draw(rib)
        _text(d, (330, 96), label[0], 80, (168, 40, 34), stroke=9, sf=(250, 240, 214))
        if lt > at("1518") - at("strasbourg"):
            _text(d, (330, 224), label[1], 156, INK, stroke=10, sf=(250, 240, 214))
        E.paste_center(out, rib, W / 2, 1010, 0.6 + 0.4 * u)
        return out
    return draw


# ---------------------------------------------------------------- gün etiketleri (el arabası)
def days(ts):
    tag = []
    for k in range(3):
        im = _paper(230, 150, (244, 230, 194), seed=60 + k)
        d = ImageDraw.Draw(im)
        _text(d, (115, 78), "DAY %d" % (k + 1), 74, (168, 40, 34) if k == 2 else INK)
        tag.append(im)

    def draw(ov, lt, t):
        for k, tt in enumerate(ts):
            if t >= tt:
                _shadow(ov, tag[k], 136 + k * 224, 1010 + 260 * (1 - _back((t - tt) / 0.2)), 0.92, (-5, 3, 6)[k], off=9)
    return draw


# ---------------------------------------------------------------- türbe haritası (çizim)
def shrine_map(dur):
    im0 = _paper(640, 880, (238, 220, 178), seed=31)
    d = ImageDraw.Draw(im0)
    r = random.Random(4)
    for k in range(16):                                                       # dağlar (sol üst)
        x, y, s = 70 + (k % 5) * 92 + r.uniform(-14, 14), 210 + (k // 5) * 96 + r.uniform(-10, 10), r.uniform(34, 52)
        d.polygon([(x - s, y + s), (x, y - s), (x + s, y + s)], fill=(206, 182, 136), outline=INK)
        d.polygon([(x - s * 0.34, y - s * 0.32), (x, y - s), (x + s * 0.34, y - s * 0.32)], fill=(252, 248, 236), outline=INK)
        d.line((x + s * 0.2, y - s * 0.3, x + s * 0.6, y + s * 0.8), fill=INK, width=3)
    for k in range(26):                                                       # orman
        x, y = r.uniform(60, 330), r.uniform(560, 800)
        d.polygon([(x - 13, y + 16), (x, y - 20), (x + 13, y + 16)], fill=(112, 140, 92), outline=INK)
    d.line([(590 - 26 * math.sin(k / 3.0), 120 + k * 26) for k in range(29)], fill=(96, 138, 158), width=20, joint="curve")   # Ren
    for k, (x, h) in enumerate(((420, 44), (450, 60), (482, 98), (512, 52), (540, 42))):
        d.rectangle((x - 13, 740 - h, x + 13, 740), fill=(216, 150, 120), outline=INK, width=3)
        d.polygon([(x - 17, 740 - h), (x, 740 - h - 30 - 22 * (k == 2)), (x + 17, 740 - h)], fill=(168, 60, 44), outline=INK)
    _text(d, (436, 782), "STRASBOURG", 36, INK)
    _text(d, (320, 62), "ONE LAST HOPE", 60, (150, 36, 30))
    P = [(468, 700), (420, 620), (330, 575), (300, 480), (210, 430), (190, 330), (236, 262)]
    pts = [tuple(P[i][q] + (P[i + 1][q] - P[i][q]) * k / 12 for q in (0, 1)) for i in range(6) for k in range(12)] + [P[-1]]

    def draw(base, lt, t):
        out = _blurbg(base, (30, 22, 14), 0.5)
        im = im0.copy()
        q = ImageDraw.Draw(im)
        u = min(1.0, max(0.0, (lt - 0.08) / (dur - 0.32)))
        n = int(u * (len(pts) - 1))
        for k in range(0, n, 2):
            q.line((pts[k], pts[k + 1]), fill=(190, 36, 30), width=11)
        if u >= 1:
            z = 1.6 - 0.6 * _ease((lt - dur + 0.24) / 0.1)
            x, y = P[-1]
            for s in (-1, 1):
                q.line((x - 28 * z * s, y - 28 * z, x + 28 * z * s, y + 28 * z), fill=(190, 30, 26), width=int(16 * z))
        _shadow(out, im, W / 2, 690, 0.94 + 0.10 * lt / dur, -3 + 2 * lt)
        return out
    return draw


# ---------------------------------------------------------------- çözülmemiş dava sayfası
def unsolved(t_q, t_st):
    pg = _paper(620, 840, (244, 234, 206), seed=9)
    d = ImageDraw.Draw(pg)
    _text(d, (310, 64), "THE DANCING PLAGUE", 53, (150, 36, 30))
    d.line((40, 108, 580, 108), fill=INK, width=5)
    for k, (a, b) in enumerate((("PLACE", "Strasbourg"), ("YEAR", "1518"), ("LASTED", "about 2 months"), ("DANCERS", "up to 400?"))):
        y = 168 + k * 78
        _text(d, (44, y), a, 38, (120, 96, 64), anchor="lm")
        _text(d, (576, y), b, 44, INK, anchor="rm")
        d.line((44, y + 38, 576, y + 38), fill=(196, 176, 134), width=3)
    _text(d, (44, 500), "CAUSE", 38, (120, 96, 64), anchor="lm")

    def draw(base, lt, t):
        out = _blurbg(base, (24, 18, 14), 0.5)
        im = pg.copy()
        for k in range(3):
            if t >= t_q + 0.11 * k:
                q = Image.new("RGBA", (190, 220), (0, 0, 0, 0))
                _text(ImageDraw.Draw(q), (95, 110), "?", 200, (190, 36, 30))
                E.paste_center(im, q, 250 + k * 120, 560, 0.4 + 0.6 * _back((t - t_q - 0.11 * k) / 0.16), (-12, 5, 13)[k])
        if t >= t_st:
            u = _ease((t - t_st) / 0.09)
            st = Image.new("RGBA", (460, 150), (0, 0, 0, 0))
            z = ImageDraw.Draw(st)
            z.rounded_rectangle((8, 8, 451, 141), 16, fill=(255, 255, 255, 225), outline=RED, width=12)
            _text(z, (230, 75), "TRUE STORY", 58, RED)
            E.paste_center(im, st, 320, 746, 2.0 - 1.0 * u, -7)
        _shadow(out, im, W / 2 + (1 - _ease(lt / 0.18)) * 700, 700, 1.0, -2)
        return out
    return draw


def _beat_starts():
    p = json.load(open(os.path.join(sys.argv[1], "plan.json")))
    out, k = [], 0
    for b in p["beats"]:
        out.append(WORDS[k][1])
        k += len(b["text"].split())
    return out


BEAT = 60 / 124.0


def feet(t0, t1, kind, g):
    """Müzik susunca duyulan dans adımları."""
    out, k = [], 0
    while t0 + k * BEAT / 2 < t1:
        out.append((snd("step_%s_%d" % (kind, k % 5)), t0 + k * BEAT / 2, g * (1.0 if k % 2 == 0 else 0.6)))
        k += 1
    return out


def config(clip):
    st = _beat_starts()
    s = lambda i: st[i]  # noqa: E731
    END = 79.17
    t_fast, t_thr, t_stop, t_snap, t_mov = at("faster"), at("threw") + 0.75, at("stopped"), at("snapped"), at("moving")
    t_more, t_map, t_q = at("more", 2), at("left"), at("what")
    BUB = [
        (at("hilarious") + 0.1, "she ATE that \U0001f62d", -3, 1010),
        (at("cure") + 0.15, "source: trust me", 3, 1010),
        (at("joking") - 0.35, "bro WHAT \U0001f480", -3, 1010),
        (at("band") - 0.15, "free concert \U0001f525", 3, 1040),
        (at("louder"), "lemme cook", -3, 1080),
        (at("spreading") + 0.12, "oh no. OH NO.", 3, 1040),
        (at("yawned") + 0.15, "caught you \U0001f971", -3, 1040),
    ]
    cuts = [t for t in st if t > 0.5]
    quiet = {st[i] for i in (4, 13, 17, 22, 28, 36, 46)}
    return {
        "fps": 24, "duration": END, "speed": 1.0,
        "frames": os.path.join(clip, "frames"), "frame_fmt": os.path.join(clip, "frames", "%04d.png"), "shots": [],
        "words": os.path.join(HERE, "words.json"),
        "narration": os.path.join(clip, "audio", "final_audio.wav"),
        "music": AU("score").replace(".wav", ".m4a"), "music_start": 0.0, "music_vol": 0.42, "duck_ratio": 3,
        "caption_y": 340, "caption_y_at": [(t_more - 0.02, s(17), 860), (at("one", 3), s(12), 340)], "caption_size": 62, "caption_mode": "word", "caption_case": "lower",
        "titles": [],
        "cutaways": [
            {"start": s(2), "end": s(3), "draw": woodcut(s(3) - s(2), 0.42, ("STRASBOURG", "1518"))},
            {"start": t_map, "end": s(30), "draw": shrine_map(s(30) - t_map)},
            {"start": t_q, "end": s(38), "draw": unsolved(t_q + 0.25, at("happened") + 0.12)},
        ],
        "overlays": [{"start": s(32) + 0.2, "end": s(34), "draw": days([s(32) + 0.25, s(33) + 0.02, at("days") - 0.05])}],
        "bubbles": [{"text": x, "start": a, "end": min([a + 1.1] + [c for c in cuts if c - a > 0.6]), "x": 360, "y": y, "tilt": tl} for a, x, tl, y in BUB],
        "hide_captions": [{"start": s(2), "end": s(3)}, {"start": t_map, "end": s(30)}, {"start": t_q, "end": s(38)}],
        "grades": [],
        "punch": [at("drum"), at("danced"), at("still"), t_more, t_fast, at("hundreds"), t_snap, t_mov],
        "flash": [(t_fast, 0.06), (t_snap, 0.08)],
        "shake": [(t_more + 0.18, 0.3, 7), (t_fast, 0.5, 5), (t_fast + 1.95, 0.5, 6), (at("spreading"), 0.35, 6), (t_thr + 0.7, 0.3, 7), (t_snap, 0.4, 7)] + [(s(18) + 0.34 + 0.09 * k, 0.07, 4) for k in range(9)],
        "sfx": [(POP, a, 0.42) for a, _, _, _ in BUB]
        + [(WH[i % 3], t - 0.12, 0.24) for i, t in enumerate(cuts) if t not in quiet]
        + [(AU("scratch"), s(4) - 0.08, 0.55), (AU("crickets"), s(4) + 0.3, 0.16), (AU("crickets"), s(8) + 0.1, 0.10)]
        + feet(at("danced"), s(6), "concrete", 0.5) + feet(s(7), s(9), "concrete", 0.4)
        + [(snd("cloth_1"), s(9), 0.5), (snd("hit_soft_2"), s(9) + 0.3, 0.6), (BOOM, at("still"), 0.25)]
        + [(snd("cloth_3"), at("grabbed"), 0.6), (snd("ui_question_1"), at("doctors"), 0.25)]
        + [(snd("cloth_4"), t_more - 0.02, 0.7), (snd("wood_knock_2"), t_more + 0.18, 0.8), (BOOM, t_more + 0.16, 0.4), (AU("crickets"), at("wish"), 0.2)]
        + [(snd("metal_heavy_%d" % (k % 5)) if False else snd("wood_knock_%d" % (k % 5)), s(18) + 0.34 + 0.09 * k, 0.8) for k in range(9)]
        + [(snd("bodyfall_%d" % (k % 5)), s(18) + 0.34 + 0.18 * k, 0.5) for k in range(5)]
        + [(BOOM, t_fast, 0.4), (WH[2], t_fast + 0.5, 0.4), (snd("ui_error_4"), at("up") if at("up") > 40 else s(22) + 0.6, 0.25)]
        + feet(at("dancing", 4), s(24), "concrete", 0.45) + [(BOOM, at("hundreds"), 0.5), (BOOM, at("spreading"), 0.45)]
        + [(WH[0], t_thr - 0.05, 0.7), (AU("drum_crash"), t_thr + 0.72, 0.9)] + feet(t_thr + 1.0, s(29), "wood", 0.62)
        + [(AU("wind"), s(28) - 1.2, 0.22), (AU("wind"), s(30), 0.35), (snd("cloth_0"), t_map, 0.6), (AU("stamp"), s(30) - 0.22, 0.6)]
        + [(snd("wood_knock_%d" % (k % 5)), s(32) + 0.1 + 0.28 * k, 0.3) for k in range(7)] + [(snd("ui_drop_%d" % k), t, 0.4) for k, t in enumerate((s(32) + 0.25, s(33) + 0.02, at("days") - 0.05))]
        + feet(s(35), t_stop - 0.1, "concrete", 0.4) + [(snd("step_concrete_2"), t_stop + 0.02, 0.8)]
        + [(snd("cloth_2"), t_q, 0.6)] + [(snd("ui_pop_%d" % k), t_q + 0.25 + 0.11 * k, 0.4) for k in range(3)] + [(AU("stamp"), at("happened") + 0.12, 0.9)]
        + [(BOOM, at("fear"), 0.5), (BOOM, t_snap, 0.5), (snd("ui_scratch_1"), t_snap, 0.3)]
        + [(snd("ui_pop_%d" % (k % 6)), s(41) + 0.12 + 0.2 * k, 0.4) for k in range(7)]
        + [(snd("punch_light_1"), at("was", 5) if False else s(45) + 0.5, 0.4), (AU("scratch"), s(46) - 0.05, 0.5)]
        + [(snd("step_concrete_%d" % (k % 5)), s(46) + 0.12 + BEAT * k, 0.95) for k in range(3)] + [(BOOM, t_mov, 0.4)],
    }


if __name__ == "__main__":
    clip, work, out = sys.argv[1:4]
    cfg = config(clip)
    if out == "preview":
        secs = [float(x) for x in sys.argv[4].split(",")]
        E.render(cfg, None, work, only=[int(s * cfg["fps"] / cfg["speed"]) for s in secs])
    else:
        E.render(cfg, out, work)
