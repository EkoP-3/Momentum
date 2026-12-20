"""Cobra Effect kurgusu: motor kareleri + kelime kelime altyazı + 2D anlatım katmanları
(ödül afişi, kobra sayısı grafiği, ödeme sayacı, İPTAL damgası, tanım kartı) + meme balonları + müzik.

python compose.py CLIP_DIR WORK_DIR OUT.mp4
python compose.py CLIP_DIR WORK_DIR preview 12.5,19.5,24
"""
import json
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
import edit_lib as E  # noqa: E402

W, H = E.W, E.H
PR = os.path.join(HERE, "..", "pet-rock", "audio")
SFX = "/home/user/cocajolaoffical/town-story-engine/assets/sfx"
POP, BOOM = os.path.join(PR, "pop.mp3"), os.path.join(PR, "boom.mp3")
WH = [os.path.join(SFX, "whoosh_%d.wav" % i) for i in range(3)]
CASH = os.path.join(SFX, "ui_confirm_1.wav")
STAMP = os.path.join(SFX, "punch_2.wav")
ERR = os.path.join(SFX, "ui_error_2.wav")
PAPER, INK, RED, GREEN = (238, 220, 178), (60, 38, 20), (214, 40, 40), (34, 197, 94)

BUB = [  # (start, text, tilt)
    (8.6, "not the shoe \U0001f480", 3),
    (16.2, "bro is RICH now \U0001f911", -3),
    (31.0, "lil bro found a glitch \U0001f62d", 3),
    (41.7, "mayor said NOPE \U0001f6ab", -3),
    (48.7, "chat this is bad \U0001f480", 3),
]


def _ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def _dim(base, k=0.55, blur=6):
    b = base.filter(ImageFilter.GaussianBlur(blur)) if blur else base.copy()
    return Image.blend(b, Image.new("RGBA", b.size, (0, 0, 0, 255)), k)


def _text(d, xy, s, size, fill, anchor="mm", stroke=0, sf=(0, 0, 0)):
    d.text(xy, s, font=E._font(size), fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=sf)


def _poster(cancel_t=None):
    """Old paper bounty poster (RGBA, 520x640). cancel_t: seconds since the CANCELLED stamp hit."""
    im = Image.new("RGBA", (520, 640), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, 519, 639), 18, fill=PAPER + (255,), outline=(150, 110, 60), width=6)
    for k in range(9):  # paper fibres
        y = 40 + k * 68
        d.line((30, y, 490, y + (k % 3) - 1), fill=(225, 204, 160), width=2)
    _text(d, (260, 70), "WANTED", 74, INK)
    _text(d, (260, 140), "DEAD COBRAS", 50, RED)
    # a simple cobra drawing: a wavy body and a hooded head
    pts = [(130 + i * 26, 330 + 26 * math.sin(i * 0.9)) for i in range(11)]
    d.line(pts, fill=(95, 130, 40), width=26, joint="curve")
    hx, hy = pts[-1]
    d.ellipse((hx - 34, hy - 60, hx + 34, hy + 10), fill=(95, 130, 40))
    d.ellipse((hx - 18, hy - 46, hx + 18, hy), fill=(233, 212, 138))
    for sx in (-1, 1):
        d.line((hx + sx * 8 - 6, hy - 34, hx + sx * 8 + 6, hy - 22), fill=INK, width=4)
        d.line((hx + sx * 8 - 6, hy - 22, hx + sx * 8 + 6, hy - 34), fill=INK, width=4)
    _text(d, (260, 470), "$5 EACH", 92, (20, 110, 40))
    _text(d, (260, 570), "- THE MAYOR", 34, INK)
    if cancel_t is not None:
        st = Image.new("RGBA", (520, 640), (0, 0, 0, 0))
        sd = ImageDraw.Draw(st)
        sd.rounded_rectangle((25, 260, 495, 380), 14, outline=RED + (235,), width=12)
        _text(sd, (260, 320), "CANCELLED", 64, RED + (235,))
        st = st.rotate(-14, resample=Image.BICUBIC)
        sc = 1.0 + 1.2 * max(0.0, 1 - cancel_t / 0.12)
        if sc != 1.0:
            big = st.resize((int(520 * sc), int(640 * sc)), Image.LANCZOS)
            st = big.crop(((big.width - 520) // 2, (big.height - 640) // 2, (big.width + 520) // 2, (big.height + 640) // 2))
        im.alpha_composite(st)
    return im


def poster_cut(start_cancel=None, slam=0.0):
    def draw(base, lt, t):
        out = _dim(base, 0.45, 4)
        p = _poster(None if start_cancel is None else (max(0.0, t - start_cancel) if t >= start_cancel else None))
        sc = 0.6 + 0.4 * _ease(lt / 0.22) + 0.06 * max(0.0, 1 - abs(lt - 0.22) / 0.1)
        ang = -4 + 2 * math.sin(lt * 2)
        p = p.rotate(ang, resample=Image.BICUBIC, expand=True)
        E.paste_center(out, p, W / 2, 760, sc)
        return out
    return draw


def graph_cut(mode):
    """Full-screen 2D chart 'COBRAS IN TOWN'. mode 'down': the line falls; 'boom': falls, then shoots past the top."""
    pts = [(0.0, 0.62), (0.18, 0.55), (0.36, 0.34), (0.5, 0.22), (0.58, 0.2)]
    if mode == "boom":
        pts += [(0.66, 0.3), (0.76, 0.62), (0.86, 0.92), (0.95, 1.12)]
    dur = 1.4 if mode == "down" else 2.6

    def draw(base, lt, t):
        out = _dim(base, 0.25, 10)
        card = Image.new("RGBA", (640, 760), (0, 0, 0, 0))
        d = ImageDraw.Draw(card)
        d.rounded_rectangle((0, 0, 639, 759), 28, fill=(22, 30, 22, 245), outline=(120, 180, 70), width=6)
        u0 = _ease(lt / dur)
        late = mode == "boom" and pts[0][0] + (pts[-1][0] - pts[0][0]) * u0 > 0.85
        _text(d, (320, 70), "MORE THAN EVER" if late else "COBRAS IN TOWN", 52, RED if late else (230, 245, 210))
        x0, y0, x1, y1 = 70, 640, 590, 150
        d.line((x0, y1, x0, y0, x1, y0), fill=(150, 170, 140), width=4)
        if mode == "boom":
            d.line((x0, y0 - 0.62 * (y0 - y1), x1, y0 - 0.62 * (y0 - y1)), fill=(150, 170, 140), width=2)
            _text(d, (x1 - 6, y0 - 0.62 * (y0 - y1) - 20), "before", 26, (170, 190, 160), anchor="rm")
        u = _ease(lt / dur)
        span = pts[0][0] + (pts[-1][0] - pts[0][0]) * u
        line = []
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            if ax > span:
                break
            line.append((ax, ay))
            if bx > span:
                k = (span - ax) / (bx - ax)
                line.append((span, ay + (by - ay) * k))
                break
        else:
            line.append(pts[-1])
        xy = [(x0 + px * (x1 - x0), y0 - min(1.08, py) * (y0 - y1)) for px, py in line]
        up = mode == "boom" and span > 0.6
        col = RED if up else (120, 220, 90)
        if len(xy) > 1:
            d.line(xy, fill=col, width=12, joint="curve")
            hx, hy = xy[-1]
            d.ellipse((hx - 14, hy - 14, hx + 14, hy + 14), fill=col)
        lab = ["reward starts", "", ""] if not up else ["", "reward cancelled", ""]
        if lab[0]:
            _text(d, (x0 + 10, y0 + 50), "\u2190 reward starts", 28, (200, 220, 190), anchor="lm")
        if up:
            _text(d, (x1, y0 + 50), "reward cancelled \u2192", 28, (255, 170, 170), anchor="rm")
        sc = 0.7 + 0.3 * _ease(lt / 0.2)
        E.paste_center(out, card, W / 2, 760, sc)
        return out
    return draw


def paid_chip(keys):
    """Top chip 'MAYOR PAID: $x' that ticks between keys [(t, value)]."""
    def draw(ov, lt, t):
        v = keys[0][1]
        for (ta, va), (tb, vb) in zip(keys, keys[1:]):
            if t >= tb:
                v = vb
            elif t >= ta:
                v = va + (vb - va) * _ease((t - ta) / 0.5)
        if t >= keys[-1][0]:
            v = keys[-1][1]
        s = "MAYOR PAID: $%s" % format(int(v), ",")
        im = E.block_img([(s, E.YELLOW)], 44)
        sc = 0.7 + 0.3 * _ease(lt / 0.2)
        E.paste_center(ov, im, W / 2, 200, sc)
    return draw


def definition_cut():
    def draw(base, lt, t):
        out = _dim(base, 0.5, 8)
        card = Image.new("RGBA", (640, 420), (0, 0, 0, 0))
        d = ImageDraw.Draw(card)
        d.rounded_rectangle((0, 0, 639, 419), 28, fill=PAPER + (250,), outline=(150, 110, 60), width=6)
        _text(d, (320, 95), "THE COBRA EFFECT", 58, RED)
        _text(d, (320, 190), "when the fix", 44, INK)
        _text(d, (320, 250), "makes the problem", 44, INK)
        _text(d, (320, 310), "WORSE.", 60, INK)
        sc = 0.5 + 0.5 * _ease(lt / 0.25)
        E.paste_center(out, card, W / 2, 760, sc)
        return out
    return draw


def _beat_starts():
    p = json.load(open(os.path.join(sys.argv[1], "plan.json")))
    words = json.load(open(os.path.join(HERE, "words.json")))
    out, k = [], 0
    for b in p["beats"]:
        out.append(words[k][1])
        k += len(b["text"].split())
    return out


def config(clip):
    starts = _beat_starts()
    cuts = [(t, i) for i, t in enumerate(starts) if t > 0.5]
    return {
        "fps": 24,
        "duration": 58.8,
        "speed": 1.0,
        "frames": os.path.join(clip, "frames"),
        "frame_fmt": os.path.join(clip, "frames", "%04d.png"),
        "shots": [],
        "words": os.path.join(HERE, "words.json"),
        "narration": os.path.join(clip, "audio", "final_audio.wav"),
        "music": os.path.join(PR, "music_numbers.m4a"),  # kullanıcının parçası (depoya eklenmez)
        "music_start": 0.0,
        "music_vol": 0.2,
        "duck_ratio": 3,
        "caption_y": 340,
        "caption_y_at": [(14.0, 17.0, 510), (33.4, 36.3, 510), (42.4, 46.4, 510)],  # sayaç görünürken altına
        "caption_size": 72,
        "caption_mode": "word",
        "caption_case": "lower",
        "titles": [],
        "cutaways": [
            {"start": 12.2, "end": 14.0, "draw": poster_cut()},
            {"start": 18.6, "end": 20.2, "draw": graph_cut("down")},
            {"start": 40.2, "end": 42.3, "draw": poster_cut(start_cancel=40.6)},
            {"start": 49.5, "end": 52.9, "draw": graph_cut("boom")},
            {"start": 54.6, "end": 55.8, "draw": definition_cut()},
        ],
        "overlays": [
            {"start": 22.0, "end": 30.4, "draw": paid_chip([(22.0, 15), (23.6, 500), (25.1, 2500), (26.1, 5000)])},
        ],
        "bubbles": [{"text": s, "start": a, "end": a + 1.3, "x": 360, "y": 790, "tilt": tl} for a, s, tl in BUB],
        "hide_captions": [],
        "grades": [],
        "punch": [2.6, 8.5, 27.1, 30.6, 41.6, 47.8],
        "flash": [(2.6, 0.12), (41.6, 0.12)],
        "shake": [(2.6, 0.3, 4), (41.6, 0.35, 6), (47.8, 0.6, 4)],
        "sfx": [(POP, a, 0.55) for a, _, _ in BUB]
        + [(WH[i % 3], t - 0.12, 0.35) for t, i in cuts]
        + [(BOOM, 2.6, 0.35), (STAMP, 40.6, 0.7), (BOOM, 41.6, 0.3), (ERR, 44.6, 0.4)]
        + [(CASH, t, 0.45) for t in (15.1, 23.6, 25.1, 26.1, 33.9, 34.4, 35.0)]
        + [(WH[1], 12.2, 0.5), (WH[2], 18.6, 0.5), (WH[0], 49.5, 0.5), (WH[1], 54.6, 0.5)],
    }


if __name__ == "__main__":
    clip, work, out = sys.argv[1:4]
    cfg = config(clip)
    if out == "preview":
        secs = [float(x) for x in sys.argv[4].split(",")]
        E.render(cfg, None, work, only=[int(s * cfg["fps"] / cfg["speed"]) for s in secs])
    else:
        E.render(cfg, out, work)
