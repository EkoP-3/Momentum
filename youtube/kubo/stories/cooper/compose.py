"""1971: Uçaktan 200.000 dolarla atlayan adam (D.B. Cooper). Motor kareleri + kelime kelime altyazı + bölünmüş ekran takvim, etiketler, TV kapanışı.

python compose.py CLIP_DIR WORK_DIR OUT.mp4
python compose.py CLIP_DIR WORK_DIR preview 0.6,3.2,13.1
"""
import json
import os
import subprocess
import sys

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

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


TYPE = os.path.join(HERE, "fonts", "SpecialElite-Regular.ttf")
PAPER, INK = (252, 244, 224), (206, 34, 30)
CPS = 17                                                                    # daktilo hızı (harf/sn)


def _tf(size):
    return ImageFont.truetype(TYPE, size)


def typed(lines, x=56, y=1010, size=54, col=PAPER, cps=CPS):
    """Kutusuz daktilo notu: soldan harf harf yazılır, yumuşak gölgeyle sahnenin içinde durur. lines: [(yazı, boy çarpanı)]"""
    fonts = [_tf(int(size * k)) for _, k in lines]
    total = sum(len(l) for l, _ in lines)

    def draw(ov, lt, t):
        n = int(lt * cps) + 1
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        yy, k = y, n
        for (l, m), f in zip(lines, fonts):
            part = l[:max(0, k)]
            if part or k == 0:
                d.text((x, yy), part, font=f, fill=col + (255,), anchor="ls", stroke_width=1, stroke_fill=col + (255,))
            if 0 <= k <= len(l) and (n <= total or int(t * 3) % 2 == 0):    # imleç
                cx = x + d.textlength(part, font=f) + 5
                d.rectangle((cx, yy + 3, cx + size * 0.42, yy + 7), fill=col + (230,))
            k -= len(l)
            yy += int(size * m * 0.35 + size * 1.0)
        a = lay.getchannel("A")
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        for r, g in ((9, 1.5), (2, 0.9)):
            m2 = a.filter(ImageFilter.GaussianBlur(r)).point(lambda v, g=g: min(215, int(v * g)))
            sh.alpha_composite(Image.merge("RGBA", (*[Image.new("L", (W, H), c) for c in (12, 10, 14)], m2)))
        sh.alpha_composite(lay, (0, 0))
        ov.alpha_composite(sh)
    return draw


def stamp(txt, x, y, size, tilt):
    """Kanıt kâğıdına basılan kırmızı mürekkepli mühür; kenarları hafif aşınmış."""
    import random
    f = _tf(size)
    w = int(f.getlength(txt)) + 44
    h = int(size * 1.62)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((7, 7, w - 8, h - 8), 5, outline=INK + (255,), width=4)
    d.text((w // 2, h // 2 + 3), txt, font=f, fill=INK + (255,), anchor="mm", stroke_width=1, stroke_fill=INK + (255,))
    rnd, m = random.Random(7), Image.new("L", (w, h), 255)
    md = ImageDraw.Draw(m)
    for _ in range(w * h // 170):
        q, r = (rnd.randrange(w), rnd.randrange(h)), rnd.choice((1, 1, 2))
        md.ellipse((q[0] - r, q[1] - r, q[0] + r, q[1] + r), fill=60)
    im.putalpha(ImageChops.multiply(im.getchannel("A"), m.filter(ImageFilter.GaussianBlur(0.6))))
    slip = Image.new("RGBA", (w + 24, h + 24), (0, 0, 0, 0))                # küçük kâğıt fiş + gölgesi
    ImageDraw.Draw(slip).rectangle((14, 17, w + 13, h + 16), fill=(40, 20, 8, 120))
    slip = slip.filter(ImageFilter.GaussianBlur(5))
    ImageDraw.Draw(slip).rectangle((12, 12, w + 11, h + 11), fill=PAPER + (255,))
    slip.alpha_composite(im, (12, 12))
    im = slip

    def draw(ov, lt, t):
        E.paste_center(ov, im, x, y, 1.0 + 0.7 * (1 - _ease(lt / 0.12)), tilt)
    return draw


def calendar(parts):
    """Bölünmüş ekran: üstte yaprakları uçan takvim, altta yaşlanan Kubo. parts: [(başlangıç, bitiş, üst yazı, [değerler])]"""
    split = 596

    def page(top, val):
        im = Image.new("RGBA", (380, 300), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((4, 4, 375, 295), 22, fill=CREAM + (255,))
        d.rounded_rectangle((4, 4, 375, 88), 22, fill=RED + (255,))
        d.rectangle((4, 60, 375, 88), fill=RED + (255,))
        _text(d, (190, 47), top, 58, (255, 255, 255))
        _text(d, (190, 192), val, 150 if len(val) < 4 else 132, (30, 34, 46))
        for x in (95, 285):
            d.ellipse((x - 10, -6, x + 10, 22), fill=(40, 44, 58, 255))
        return im

    def draw(ov, lt, t):
        d = ImageDraw.Draw(ov)
        u = _ease(lt / 0.16)
        y = int(split * u)
        d.rectangle((0, 0, W, y), fill=(22, 30, 62, 255))
        d.rectangle((0, y, W, y + 10), fill=GOLD + (255,))
        if u < 0.98:
            return
        a, b, top, vals = [p for p in parts if t >= p[0]][-1]
        f = max(0.0, min(0.9999, (t - a) / (b - a))) * len(vals)
        i, fr = int(f), f % 1
        E.paste_center(ov, page(top, vals[i]), 360, 432, 1.0, 0)
        if i > 0 and fr < 0.75 and t < b:                                   # uçan eski yaprak
            v = fr / 0.75
            E.paste_center(ov, page(top, vals[i - 1]), 360 + (260 + 240 * v) * v * (1 if i % 2 else -1), 432 - 200 * v + 420 * v * v, 1.0 - 0.25 * v, (-38 if i % 2 else 38) * v)
    return draw


def tv_off(t0, dur=0.34):
    """Kumandaya basar: görüntü eski tüplü televizyon gibi çizgiye çöker."""
    def draw(ov, lt, t):
        u = max(0.0, min(1.0, (t - t0) / (dur * 0.6)))
        half = int(H / 2 * (1 - _ease(u))) + 3
        d = ImageDraw.Draw(ov)
        d.rectangle((0, 0, W, H // 2 - half), fill=(4, 5, 10, 255))
        d.rectangle((0, H // 2 + half, W, H), fill=(4, 5, 10, 255))
        if u > 0.5:
            v = max(0.0, min(1.0, (t - t0 - dur * 0.6) / (dur * 0.4)))
            w = int(W / 2 * (1 - v)) + 4
            d.rectangle((0, H // 2 - half, W, H // 2 + half), fill=(4, 5, 10, 255))
            d.rectangle((W // 2 - w, H // 2 - 5, W // 2 + w, H // 2 + 5), fill=(240, 248, 255, 255))
    return draw


def _beat_starts():
    p = json.load(open(os.path.join(sys.argv[1], "plan.json")))
    out, k = [], 0
    for b in p["beats"]:
        out.append(WORDS[k][1])
        k += len(b["text"].split())
    return out


def music_env(work, points):
    """Kullanıcının müziği, bölümün duygusuna göre kısılıp açılır. Çıktı çalışma klasörüne yazılır, depoya girmez."""
    os.makedirs(work, exist_ok=True)
    out = os.path.join(work, "music_env.wav")
    ex = "%.3f" % points[-1][1]
    for (t0, g0), (t1, g1) in reversed(list(zip(points, points[1:]))):
        ex = "if(lt(t,%.3f),%.3f+(%.3f)*(t-%.3f)/%.3f,%s)" % (t1, g0, g1 - g0, t0, max(0.01, t1 - t0), ex)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-t", "62", "-i", os.path.join(PR, "music_numbers.m4a"),
                    "-af", "volume='%s':eval=frame" % ex, out], check=True)
    return out


def _cuts():
    """Sahnelerin gerçek kesme anları (kare sayısından); yazılar bir sonraki sahneye taşmasın."""
    n = [144, 32, 49, 40, 14, 36, 32, 25, 27, 27, 24, 38, 43, 48, 37, 56, 26, 47, 21, 24, 35, 39, 63, 22, 36, 32, 35, 73, 92, 83]
    return [sum(n[:i]) / 24 - 0.01 for i in range(len(n))]


def config(clip, work):
    st = _beat_starts()
    cut = _cuts()
    s = lambda i: st[i]  # noqa: E731
    END = 54.10
    BUB = [
        (at("dan") + 0.75, "totally real name \U0001f928", -3, 1090),
        (at("bomb") + 0.05, "bro WHAT \U0001f480", 3, 1130),
        (at("parachutes") + 0.3, "parachutes..??", -3, 1130),
        (at("both") + 0.1, "W negotiation \U0001f62d", 3, 1130),
        (at("week") + 0.05, "easy case fr \U0001f60e", -3, 1110),
        (at("years") + 0.15, "help \U0001f62d", 3, 1130),
        (at("body") + 0.05, "not here \U0001f480", -3, 1110),
    ]
    cuts = [t for t in st if t > 0.5]
    quiet = {st[i] for i in (15, 16, 19, 20, 27, 28, 29)}
    t_off = END - 0.36
    c0, c1, c2 = s(18), s(19), s(20)
    cal = [(c0, c1 - 0.1, "DAY", [str(i) for i in range(1, 8)]), (c1, c2 - 0.1, "WEEK", [str(i) for i in range(1, 53, 5)] + ["52"]),
           (c2, at("years") + 0.25, "YEAR", [str(y) for y in range(1972, 1981)])]
    pages = [a + (b - a) * k / len(v) for a, b, _, v in cal for k in range(1, len(v))]
    t_wide = at("with", 2) + 0.62
    mus = music_env(work, [(0, 1.7), (s(1) - 0.3, 1.5), (s(4), 1.0), (at("gone") - 0.15, 1.0), (at("gone") + 0.1, 0.0), (s(16) - 0.05, 0.0), (s(16) + 0.05, 1.0), (s(27), 1.0), (s(27) + 0.4, 0.6),
                           (s(28), 0.6), (at("or"), 0.6), (at("or") + 0.3, 1.0), (s(29), 1.0), (s(29) + 0.3, 0.5), (t_off - 0.02, 0.8), (t_off + 0.05, 0.0)])
    bolts = [1.0, at("nobody"), s(13) + 0.06, at("raging"), at("storm"), s(15) + 0.62]
    return {
        "fps": 24, "duration": END, "speed": 1.0,
        "frames": os.path.join(clip, "frames"), "frame_fmt": os.path.join(clip, "frames", "%04d.png"), "shots": [],
        "words": os.path.join(HERE, "words.json"),
        "narration": os.path.join(clip, "audio", "final_audio.wav"),
        "music": mus, "music_start": 0.0, "music_vol": 0.40, "music_fade": 0.02, "duck_ratio": 1.7,
        "caption_y": 205, "caption_size": 62, "caption_mode": "word", "caption_case": "lower",
        "titles": [], "cutaways": [],
        "overlays": [
            {"start": at("two"), "end": at("and"), "draw": typed([("$200,000", 1.25)], y=1040)},
            {"start": s(1), "end": cut[2], "draw": typed([("Nov. 24, 1971", 1), ("a true story", 0.72)], y=1010, cps=32)},
            {"start": s(18), "end": s(21), "draw": calendar(cal)},
            {"start": at("five"), "end": cut[23], "draw": typed([("$5,800", 1.25)], y=1040)},
            {"start": at("his") + 0.3, "end": cut[24], "draw": stamp("SERIALS MATCH", 520, 800, 38, -4)},
            {"start": at("fortyfive"), "end": at("fbi") + 0.1, "draw": typed([("1971 - 2016", 1)], y=1120)},
            {"start": t_wide, "end": cut[29], "draw": typed([("got away?", 1)], x=226, y=318, cps=45)},
            {"start": t_wide + 0.12, "end": cut[29], "draw": typed([("died?", 1)], x=56, y=1190, cps=45)},
            {"start": t_off, "end": END + 1, "draw": tv_off(t_off)},
        ],
        "bubbles": [{"text": x, "start": a, "end": min([a + 1.1] + [c for c in cuts if c - a > 0.3]), "x": 360, "y": y, "tilt": tl} for a, x, tl, y in BUB],
        "hide_captions": [], "grades": [],
        "punch": [at("two"), at("bomb"), at("nobody"), at("his"), at("nine"), s(16), at("five")],
        "flash": [(t, 0.05) for t in bolts] + [(at("bomb"), 0.05)],
        "shake": [(0.25, 0.5, 6), (at("bomb"), 0.4, 7), (s(9) + 0.42, 0.45, 8), (at("raging"), 0.6, 6), (s(15) + 0.7, 1.3, 5), (at("nine"), 0.4, 6)],
        "sfx": [(POP, a, 0.42) for a, _, _, _ in BUB]
        + [(AU("key"), t0 + k / v, 0.3 if k % 3 else 0.38) for t0, m, v in ((at("two"), 8, CPS), (s(1), 25, 32), (at("five"), 6, CPS), (at("fortyfive"), 11, CPS), (t_wide, 9, 22)) for k in range(m)]
        + [(snd("wood_knock_2"), at("his") + 0.3, 0.6)]
        + [(WH[i % 3], t - 0.12, 0.24) for i, t in enumerate(cuts) if t not in quiet]
        + [(AU("wind"), 0.0, 0.12), (AU("jet"), 0.0, 0.14), (WH[2], 0.28, 0.4), (BOOM, 0.3, 0.3), (AU("glint"), at("two"), 0.3), (AU("fall"), 3.9, 0.4)]
        + [(AU("thunder"), t + 0.03, 0.42 if t > 6 else 0.2) for t in bolts]
        + [(AU("jet"), s(1) - 0.3, 0.16), (snd("ui_confirm_1"), at("ticket"), 0.35), (snd("ui_question_1"), at("name"), 0.3)]
        + [(AU("jet"), s(4) - 0.5, 0.34), (snd("cloth_1"), at("hands"), 0.5), (AU("bomb"), at("has"), 0.12), (BOOM, at("bomb"), 0.6)]
        + [(snd("bodyfall_%d" % k), s(7) + a, 0.55) for k, a in enumerate((0.32, 0.5, 0.62))] + [(snd("bodyfall_%d" % (k + 1)), s(8) + a, 0.5) for k, a in enumerate((0.3, 0.42, 0.6, 0.75))]
        + [(AU("jet"), s(9) - 0.5, 0.4), (snd("ui_scratch_2"), s(9) + 0.45, 0.35), (BOOM, s(9) + 0.45, 0.4), (AU("rain"), s(11), 0.05), (AU("jet"), s(12) - 0.1, 0.55)]
        + [(AU("rain"), s(13), 0.12), (AU("wind"), s(13), 0.3), (snd("door_open_1"), s(14) + 0.3, 0.7), (snd("metal_heavy_2"), s(14) + 0.35, 0.5)]
        + [(AU("heart"), at("gone") - 0.35, 0.8), (AU("heart"), at("gone") + 0.25, 0.9), (AU("fall"), s(16) - 2.85, 0.6)]
        + [(snd("ui_confirm_2"), s(16), 0.4), (AU("page"), s(17) + 0.4, 0.4)]
        + [(AU("page"), t, 0.34) for t in pages] + [(BOOM, at("nine"), 0.5), (snd("wood_knock_1"), at("years") + 0.1, 0.6)]
        + [(snd("step_grass_%d" % k), s(21) + 0.3 + 0.5 * k, 0.8) for k in range(3)] + [(snd("bird_1"), s(21), 0.25), (AU("glint"), at("five"), 0.45), (snd("ui_confirm_1"), at("five"), 0.4)]
        + [(snd("wood_knock_2"), s(23) + 0.3, 0.7), (BOOM, at("his"), 0.55), (snd("ui_question_0"), at("right"), 0.35), (snd("ui_error_2"), at("body"), 0.35), (AU("wind"), s(26), 0.12)]
        + [(snd("ui_error_4"), at("up"), 0.3), (AU("rain"), s(28), 0.10), (AU("thunder"), s(28) + 0.1, 0.35), (WH[1], at("or"), 0.5), (AU("glint"), at("got"), 0.35), (WH[2], t_wide - 0.45, 0.4)]
        + [(AU("heart"), s(29) + 0.1, 0.6), (AU("heart"), s(29) + 0.75, 0.6), (snd("ui_toggle_1"), t_off - 0.08, 0.6), (AU("tvoff"), t_off, 0.6)],
    }


if __name__ == "__main__":
    clip, work, out = sys.argv[1:4]
    cfg = config(clip, work)
    if out == "preview":
        secs = [float(x) for x in sys.argv[4].split(",")]
        E.render(cfg, None, work, only=[int(s * cfg["fps"] / cfg["speed"]) for s in secs])
    else:
        E.render(cfg, out, work)
