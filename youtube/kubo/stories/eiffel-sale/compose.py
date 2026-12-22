"""Eyfel Kulesi'ni satan adam: motor kareleri + kelime kelime altyazı + 2D katmanlar (eski film, tamir faturası,
damgalı sahte belge, Paris-Viyana haritası, gazete, takvim + aranıyor afişleri, dava dosyası) + müzik.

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


# ---------------------------------------------------------------- 1925 filmi: sepya, çizik, titreme -> renge geçiş
def old_film(dur, fade=0.45, label=None):
    def draw(base, lt, t):
        i = int(t * 24)
        r = random.Random(i)
        k = min(1.0, max(0.0, (dur - lt) / fade)) if fade else 1.0
        g = ImageEnhance.Contrast(base.convert("L")).enhance(1.2)
        a = np.asarray(g).astype(float) / 255
        a = np.clip(a * r.uniform(0.92, 1.05) + np.random.default_rng(i).normal(0, 0.035, a.shape), 0, 1)
        yy, xx = np.mgrid[0:H, 0:W]
        a *= 1.05 - 0.6 * (((xx - W / 2) / (W / 2)) ** 2 * 0.45 + ((yy - H / 2) / (H / 2)) ** 2 * 0.55)
        a = np.clip(a, 0, 1)
        s = Image.fromarray(np.clip(np.dstack([a * 255, a * 226, a * 178]), 0, 255).astype("uint8")).convert("RGBA")
        d = ImageDraw.Draw(s)
        for _ in range(3):
            x = r.uniform(0, W)
            d.line((x, 0, x + r.uniform(-6, 6), H), fill=(250, 235, 200, 255), width=r.choice((1, 1, 2)))
        for _ in range(9):
            x, y, q = r.uniform(0, W), r.uniform(0, H), r.uniform(1, 6)
            d.ellipse((x, y, x + q, y + q * r.uniform(0.5, 1.6)), fill=(30, 22, 14, 255))
        s = ImageChops.offset(s, 0, r.choice((0, 0, 0, 3, -3)))
        out = Image.blend(base.convert("RGBA"), s, k)
        if label:
            u = _ease(lt / 0.2)
            q = Image.new("RGBA", (640, 300), (0, 0, 0, 0))
            e = ImageDraw.Draw(q)
            _text(e, (320, 90), label[0], 150, (255, 246, 222), stroke=8, sf=(58, 36, 18))
            _text(e, (320, 218), label[1], 92, (250, 196, 60), stroke=7, sf=(58, 36, 18))
            E.paste_center(out, q, W / 2, 250, 1.25 - 0.25 * u)
        return out
    return draw


# ---------------------------------------------------------------- tamir faturası
def repair_bill(items):
    base_im = _paper(470, 470, seed=4)

    def draw(ov, lt, t):
        im = base_im.copy()
        d = ImageDraw.Draw(im)
        _text(d, (235, 54), "REPAIR BILL", 58, INK)
        d.line((36, 94, 434, 94), fill=INK, width=4)
        for k, (dt, a, b) in enumerate(items):
            if lt < dt:
                continue
            y = 144 + k * 70
            last = k == len(items) - 1
            _text(d, (40, y), a, 46 if last else 42, RED if last else INK, anchor="lm")
            _text(d, (430, y), b, 54 if last else 42, RED if last else INK, anchor="rm")
        E_y = 960 + (1 - _back(lt / 0.25)) * 500
        _shadow(ov, im, 360, E_y, 0.92, 4 * math.sin(lt * 2.2) + 3)
    return draw


# ---------------------------------------------------------------- sahte belge + mühür
def forged(t_stamp):
    pap = _paper(620, 860, seed=7)
    d0 = ImageDraw.Draw(pap)
    for k, c in enumerate(((43, 79, 168), (252, 252, 252), (205, 48, 58))):
        d0.rectangle((250 + k * 40, 40, 290 + k * 40, 100), fill=c)
    _text(d0, (310, 150), "MINISTRY OF", 50, INK)
    _text(d0, (310, 214), "TOTALLY REAL STUFF", 52, INK)
    d0.line((50, 262, 570, 262), fill=INK, width=5)
    _text(d0, (50, 316), "FOR SALE: 1 (one) tower", 40, INK, anchor="lm")
    _text(d0, (50, 372), "SIZE: big", 40, INK, anchor="lm")
    _text(d0, (50, 428), "OWNER: me, obviously", 40, INK, anchor="lm")
    for k in range(5):
        d0.rectangle((50, 486 + k * 40, 570 - (k % 3) * 70, 496 + k * 40), fill=(150, 134, 108))
    d0.line((60, 790, 300, 790), fill=INK, width=4)
    d0.line([(70 + i * 9, 768 + 20 * math.sin(i * 1.1) * math.cos(i * 0.37)) for i in range(24)], fill=(30, 50, 130), width=5)

    def draw(base, lt, t):
        out = _blurbg(base, (30, 20, 14), 0.55)
        sc = 0.55 + 0.45 * _back(lt / 0.22)
        im = pap.copy()
        if t >= t_stamp:
            u = _ease((t - t_stamp) / 0.09)
            st = Image.new("RGBA", (420, 180), (0, 0, 0, 0))
            q = ImageDraw.Draw(st)
            q.rounded_rectangle((8, 8, 411, 171), 18, outline=(200, 30, 36, 235), width=13)
            _text(q, (210, 90), "100% REAL", 60, (200, 30, 36, 235))
            E.paste_center(im, st, 390, 690, 2.0 - 1.0 * u, 13)
        kick = 0.035 * max(0.0, 1 - abs(t - t_stamp - 0.06) / 0.1)
        _shadow(out, im, W / 2, 690, sc - kick, -3)
        return out
    return draw


# ---------------------------------------------------------------- Paris -> Viyana tren haritası
def rail_map(dur):
    lon0, lon1, lat0, lat1 = -6.0, 22.0, 39.0, 58.0
    L = Image.open(os.path.join(HERE, "land.png")).convert("L")
    sx, sy = L.width / 360.0, L.height / 180.0
    crop = L.crop((int((lon0 + 180) * sx), int((90 - lat1) * sy), int((lon1 + 180) * sx), int((90 - lat0) * sy)))
    n = 15                                                                    # bloklu harita: 15 piksellik kareler
    gw, gh = 60, 64
    land = np.asarray(crop.resize((gw, gh), Image.BOX)) > 110
    r = np.random.default_rng(5)
    sea, lnd = np.array([150, 186, 190]), np.array([232, 212, 164])
    j = r.random((gh, gw))[..., None] * 0.07 + 0.95
    big = np.where(land[..., None], lnd, sea) * j
    edge = land & ~(np.roll(land, 1, 0) & np.roll(land, -1, 0) & np.roll(land, 1, 1) & np.roll(land, -1, 1))
    big[edge] *= 0.8
    mp = Image.fromarray(np.clip(big, 0, 255).astype("uint8")).resize((gw * n, gh * n), Image.NEAREST).convert("RGBA")
    pos = lambda lat, lon: ((lon - lon0) / (lon1 - lon0) * mp.width, (lat1 - lat) / (lat1 - lat0) * mp.height)  # noqa: E731
    way = [pos(*p) for p in ((48.86, 2.35), (48.6, 7.7), (48.8, 9.2), (48.15, 11.6), (47.8, 13.0), (48.2, 16.37))]
    seg = [math.dist(a, b) for a, b in zip(way, way[1:])]

    def along(u):
        s = u * sum(seg)
        for a, b, q in zip(way, way[1:], seg):
            if s <= q:
                return (a[0] + (b[0] - a[0]) * s / q, a[1] + (b[1] - a[1]) * s / q)
            s -= q
        return way[-1]

    def draw(base, lt, t):
        u = min(1.0, max(0.0, (lt - 0.1) / (dur - 0.3)))
        u = u * u * (3 - 2 * u)
        im = mp.copy()
        d = ImageDraw.Draw(im)
        N = max(1, int(60 * u))
        P = [along(k / 60.0) for k in range(N + 1)]
        if len(P) > 1:
            d.line(P, fill=(60, 40, 28), width=15, joint="curve")
            for a, b in list(zip(P, P[1:]))[::2]:
                d.line((a, b), fill=(230, 70, 56), width=8)
        for (x, y), nm in ((way[0], "PARIS"), (way[-1], "VIENNA")):
            d.ellipse((x - 17, y - 17, x + 17, y + 17), fill=(200, 40, 40), outline=(255, 255, 255), width=5)
            _text(d, (x, y + 58), nm, 52, (255, 255, 255), stroke=7, sf=(60, 36, 20))
        x, y = along(u)
        e = E._emoji_img("\U0001f682", 92).transpose(Image.FLIP_LEFT_RIGHT)
        im.alpha_composite(e, (int(x - e.width / 2), int(y - e.height * 0.75 - 6 * abs(math.sin(lt * 22)))))
        cx, cy = way[0][0] * (1 - u) + way[-1][0] * u, way[0][1]
        z = 1.62 - 0.12 * u
        out = Image.new("RGBA", (W, H), (150, 186, 190, 255))
        E.paste_center(out, im, W / 2 + (im.width / 2 - cx) * z * 0.55, 640 + (im.height / 2 - cy) * z, z)
        v = _blurbg(out, (90, 62, 36), 1.0)
        yy, xx = np.mgrid[0:H, 0:W]
        m = np.clip((((xx - 360) / 440.0) ** 2 + ((yy - 640) / 780.0) ** 2) - 0.62, 0, 1) * 200
        out.paste(v, (0, 0), Image.fromarray(m.astype("uint8")))
        return out
    return draw


# ---------------------------------------------------------------- gazete
def gazette(heads):
    def page(k, head, sub, em):
        im = _paper(640, 900, (236, 230, 214), seed=20 + k)
        d = ImageDraw.Draw(im)
        _text(d, (320, 74), "THE DAILY BLOCK", 66, INK)
        d.line((36, 122, 604, 122), fill=INK, width=6)
        d.line((36, 134, 604, 134), fill=INK, width=2)
        y = 196
        for ln in head:
            _text(d, (320, y), ln, 84, INK)
            y += 86
        d.rectangle((60, y - 20, 580, y + 270), fill=(172, 164, 146), outline=INK, width=5)
        e = E._emoji_img(em, 210).convert("LA").convert("RGBA")
        im.alpha_composite(e, (320 - e.width // 2, y + 20))
        _text(d, (320, y + 312), sub, 38, INK)
        for c in range(2):
            for q in range(max(1, int((860 - y - 350) / 24))):
                d.rectangle((60 + c * 270, y + 350 + q * 24, 310 + c * 270 - (q % 4 == 3) * 90, y + 358 + q * 24), fill=(150, 142, 124))
        return im
    pages = [page(k, *h[1:]) for k, h in enumerate(heads)]

    def draw(base, lt, t):
        out = _blurbg(base, (52, 38, 26), 0.45)
        for k, h in enumerate(heads):
            if t >= h[0]:
                u = _ease((t - h[0]) / 0.2)
                _shadow(out, pages[k], W / 2, 690, 0.3 + 0.68 * u, (1 - u) * 260 + (-4, 5, -2)[k % 3])
        return out
    return draw


# ---------------------------------------------------------------- on yıl: takvim + aranıyor afişleri
def _wanted(k, name, w=300, h=400):
    im = _paper(w, h, (224, 200, 152), seed=40 + k)
    d = ImageDraw.Draw(im)
    _text(d, (w / 2, 46), "WANTED", 60, (96, 36, 20))
    d.rectangle((44, 84, w - 44, 290), fill=(196, 168, 118), outline=INK, width=4)
    cx = w / 2
    d.ellipse((cx - 78, 128, cx + 78, 148), fill=INK)                          # silindir şapkalı silüet
    d.rectangle((cx - 50, 92, cx + 50, 138), fill=INK)
    d.rounded_rectangle((cx - 46, 146, cx + 46, 226), 12, fill=(70, 54, 40))
    d.rectangle((cx - 84, 232, cx + 84, 288), fill=INK)
    d.polygon([(cx - 20, 232), (cx + 20, 232), (cx, 272)], fill=(236, 226, 204))
    _text(d, (w / 2, 322), name, 34, INK)
    _text(d, (w / 2, 364), "$ $ $ $ $", 40, (150, 40, 30))
    return im


def years_cut(dur, y0=1925, y1=1935):
    names = ["THE COUNT", "MR. MILLER", "MR. DUVAL", "MR. BLOCK", "THE BARON", "MR. GREEN", "MR. ???"]
    W_ = [_wanted(k, n) for k, n in enumerate(names)]
    spots = [(150, 300, -9), (570, 270, 8), (140, 1010, 7), (585, 1030, -8), (360, 1080, 3), (365, 230, -3), (150, 660, -4)]

    def draw(base, lt, t):
        out = Image.new("RGBA", (W, H), (98, 66, 42, 255))
        d = ImageDraw.Draw(out)
        for k in range(9):                                                     # ahşap pano
            c = (104, 70, 44) if k % 2 else (92, 61, 38)
            d.rectangle((0, k * 145, W, k * 145 + 141), fill=c)
        u = min(1.0, lt / (dur - 0.28))
        for k, (x, y, a) in enumerate(spots):
            ts = 0.04 + k * (dur - 0.45) / 7
            if lt >= ts:
                _shadow(out, W_[k], x, y, 1.55 - 0.55 * _ease((lt - ts) / 0.12), a, off=9)
        n = u * (y1 - y0)
        yr = y0 + int(n)
        fr = n - int(n) if u < 1 else 0
        cal = _paper(400, 380, (250, 246, 236), seed=3)
        q = ImageDraw.Draw(cal)
        q.rectangle((0, 0, 400, 86), fill=(196, 40, 40))
        for x in (90, 310):
            q.ellipse((x - 14, 26, x + 14, 54), fill=(60, 14, 14))
        _text(q, (200, 232), str(yr), 158, INK)
        _shadow(out, cal, W / 2, 655, 1.0 + (0.12 * max(0, 1 - (lt - dur + 0.28) / 0.14) if u >= 1 else 0.02 * math.sin(lt * 60)), 0)
        if u < 1:                                                              # uçan yaprak
            pg = _paper(380, 290, (250, 246, 236), seed=3)
            _text(ImageDraw.Draw(pg), (190, 145), str(yr), 158, INK)
            pg.putalpha(int(255 * (1 - fr)))
            E.paste_center(out, pg, W / 2 + 260 * fr, 700 - 420 * fr, 1 - 0.2 * fr, -50 * fr)
        return out
    return draw


# ---------------------------------------------------------------- dava dosyası
def case_file(steps):
    fold = Image.new("RGBA", (660, 860), (0, 0, 0, 0))
    f = ImageDraw.Draw(fold)
    f.rounded_rectangle((20, 0, 270, 90), 18, fill=(196, 152, 84))
    f.rounded_rectangle((0, 40, 659, 859), 18, fill=(214, 170, 98), outline=(140, 100, 48), width=6)
    pg = _paper(600, 760, (246, 240, 224), seed=9)
    d = ImageDraw.Draw(pg)
    _text(d, (300, 56), "CASE FILE", 62, INK)
    d.line((40, 100, 560, 100), fill=INK, width=5)
    ph = _wanted(3, "", 300, 400).crop((44, 84, 256, 290)).resize((230, 224))
    pg.paste(ph, (44, 126))
    _text(d, (300, 158), "VICTOR", 60, INK, anchor="lm")
    _text(d, (300, 222), "LUSTIG", 60, INK, anchor="lm")
    _text(d, (300, 296), "a.k.a. The Count", 29, (110, 90, 66), anchor="lm")
    L = ["SOLD THE EIFFEL TOWER", "TRIED TO SELL IT TWICE", "ESCAPED ON BEDSHEETS", "SENT TO ALCATRAZ"]
    for k, s in enumerate(L):
        d.rectangle((44, 386 + k * 72, 92, 434 + k * 72), outline=INK, width=5)
        _text(d, (112, 410 + k * 72), s, 33, INK, anchor="lm")
    clip_ = Image.new("RGBA", (60, 130), (0, 0, 0, 0))
    ImageDraw.Draw(clip_).rounded_rectangle((8, 8, 52, 122), 22, outline=(120, 128, 140), width=9)

    def draw(base, lt, t):
        out = _blurbg(base, (18, 22, 40), 0.55)
        p = pg.copy()
        q = ImageDraw.Draw(p)
        for k in range(4):
            if t >= steps[k]:
                y = 386 + k * 72
                q.line((50, y + 24, 66, y + 42, 100, y - 8), fill=(30, 140, 70), width=11, joint="curve")
        im = fold.copy()
        im.alpha_composite(p, (30, 76))
        im.alpha_composite(clip_, (560, 40))
        if t >= steps[4]:
            u = _ease((t - steps[4]) / 0.1)
            st = Image.new("RGBA", (440, 150), (0, 0, 0, 0))
            z = ImageDraw.Draw(st)
            z.rounded_rectangle((8, 8, 431, 141), 16, fill=(255, 255, 255, 225), outline=RED, width=12)
            _text(z, (220, 75), "TRUE STORY", 56, RED)
            E.paste_center(im, st, 410, 790, 2.0 - 1.0 * u, -8)
        _shadow(out, im, W / 2 + (1 - _ease(lt / 0.2)) * 700, 760, 0.98, -2)
        return out
    return draw


# ---------------------------------------------------------------- fırtına: şimşek + yağmur
def storm(flashes):
    def draw(base, lt, t):
        k = max([0.0] + [max(0.0, 1 - (t - f) / 0.22) for f in flashes if t >= f])
        out = base.convert("RGBA")
        if k > 0:
            out = Image.blend(out, ImageEnhance.Brightness(out).enhance(2.6), min(1.0, k))
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(L)
        r = random.Random(3)
        for _ in range(150):
            x, y, v, q = r.uniform(-100, W + 60), r.uniform(0, H), r.uniform(1700, 2600), r.uniform(26, 64)
            yy = (y + v * t) % (H + 100) - 60
            xx = x + yy * 0.16
            d.line((xx, yy, xx + q * 0.16, yy + q), fill=(190, 212, 255, 105), width=2)
        if k > 0.35 and flashes:
            f = random.Random(int(max(x for x in flashes if t >= x) * 100))
            x, y, pts = f.uniform(90, 620), 0, []
            while y < 430:
                pts.append((x, y)); x += f.uniform(-46, 46); y += f.uniform(26, 60)
            d.line(pts, fill=(255, 255, 255, 255), width=7)
        out.alpha_composite(L)
        return out
    return draw


def lift(gamma=0.62):
    """Karanlık çekimi aydınlatır (gölgeleri açar, parlak yerleri korur)."""
    lut = [int(255 * (i / 255) ** gamma) for i in range(256)] * 3

    def draw(base, lt, t):
        return base.convert("RGB").point(lut).convert("RGBA")
    return draw


def _beat_starts():
    p = json.load(open(os.path.join(sys.argv[1], "plan.json")))
    out, k = [], 0
    for b in p["beats"]:
        out.append(WORDS[k][1])
        k += len(b["text"].split())
    return out


def config(clip):
    st = _beat_starts()
    cuts = [t for t in st if t > 0.5]
    s = lambda i: st[i]  # noqa: E731
    END = 64.35
    t_run, t_win, t_alc = at("run"), at("window"), at("alcatraz")
    BUB = [
        (at("even") - 0.05, "bro WHAT \U0001f480", -3, 900),
        (at("suit") + 0.02, "fit check \U0001f3a9", 3, 960),
        (at("believed") + 0.1, "aura +10,000", -3, 960),
        (at("poisson") - 0.1, "\U0001f41f\U0001f41f\U0001f41f", 3, 960),
        (at("bribe") + 0.05, "tip included \U0001f62d", 3, 1120),
        (at("embarrassed") + 0.1, "lil bro got finessed \U0001f480", -3, 960),
        (at("guy") - 0.1, "not today unc", 3, 960),
        (t_win + 0.75, "just cleaning windows \U0001f9fd", -3, 1010),
        (at("later"), "\U0001f44b hi", 3, 960),
    ]
    tm = at("train") + 0.55
    n1, n2 = at("no", 2), at("nothing")
    c = s(35)
    return {
        "fps": 24, "duration": END, "speed": 1.0,
        "frames": os.path.join(clip, "frames"), "frame_fmt": os.path.join(clip, "frames", "%04d.png"), "shots": [],
        "words": os.path.join(HERE, "words.json"),
        "narration": os.path.join(clip, "audio", "final_audio.wav"),
        "music": os.path.join(PR, "music_numbers.m4a"),  # kullanıcının parçası (depoya eklenmez)
        "music_start": 0.0, "music_vol": 0.2, "duck_ratio": 3,
        "caption_y": 340, "caption_y_at": [(s(13), s(15), 780), (n2 - 0.02, s(21), 900), (s(21), s(22), 780), (s(34), s(35), 960)], "caption_size": 62, "caption_mode": "word", "caption_case": "lower",
        "titles": [],
        "cutaways": [
            {"start": s(2), "end": s(3), "draw": old_film(s(3) - s(2), 0.5, ("PARIS", "1925"))},
            {"start": at("papers"), "end": s(7), "draw": forged(at("papers") + 0.36)},
            {"start": tm, "end": at("morning") + 0.3, "draw": rail_map(at("morning") + 0.3 - tm)},
            {"start": n1, "end": n2, "draw": gazette([(n1, ["COW WINS", "PRIZE"], "Moo, says cow", "\U0001f404"), (n1 + 0.36, ["MAN FINDS", "NICE HAT"], "It fits", "\U0001f3a9")])},
            {"start": s(27) + 3.1, "end": s(27) + 4.0, "draw": lift()},
            {"start": at("for", 4), "end": s(29), "draw": years_cut(s(29) - at("for", 4))},
            {"start": s(34), "end": s(35), "draw": storm([t_alc, t_alc + 0.62])},
            {"start": c, "end": s(36), "draw": case_file([c + 0.32, c + 0.62, c + 0.92, c + 1.2, c + 1.5])},
        ],
        "overlays": [{"start": at("super"), "end": s(4), "draw": repair_bill([(0.12, "PAINT", "$$"), (0.32, "BOLTS", "$$$"), (0.55, "RUST", "$$$$"), (0.9, "TOTAL", "NOPE")])}],
        "bubbles": [{"text": x, "start": a, "end": a + 1.1, "x": 360, "y": y, "tilt": tl} for a, x, tl, y in BUB],
        "hide_captions": [{"start": s(2), "end": s(3)}, {"start": at("papers"), "end": s(7)}, {"start": n1, "end": n2}, {"start": tm, "end": at("morning") + 0.3}],
        "grades": [],
        "punch": [at("mine"), at("one"), at("bribe"), at("again"), t_run, t_alc],
        "flash": [(at("caught"), 0.08), (at("back"), 0.06)],
        "shake": [(at("old"), 0.3, 7), (at("bait"), 0.35, 6), (at("papers") + 0.36, 0.2, 6), (t_run, 0.4, 6), (at("up"), 0.3, 6), (t_alc, 0.6, 8)],
        "sfx": [(POP, a, 0.45) for a, _, _, _ in BUB]
        + [(WH[i % 3], t - 0.12, 0.28) for i, t in enumerate(cuts)]
        + [(AU("projector"), s(2) - 0.05, 0.3), (snd("metal_heavy_1"), at("old") - 0.02, 0.75), (snd("metal_2"), at("old") + 0.26, 0.45)]
        + [(snd("ui_toggle_%d" % k), at("super") + d, 0.4) for k, d in enumerate((0.12, 0.32, 0.55))] + [(snd("ui_error_2"), at("super") + 0.9, 0.35)]
        + [(snd("cloth_%d" % k), at("suit") - 0.3 + k * 0.1, 0.5) for k in range(3)] + [(AU("stamp"), at("papers") + 0.36, 0.9)]
        + [(BOOM, at("one"), 0.3), (snd("ui_confirm_1"), at("believed"), 0.35)]
        + [(snd("ui_drop_1"), at("fish"), 0.5), (WH[1], at("bait"), 0.6), (snd("ui_maximize_4"), at("bait"), 0.35)]
        + [(AU("cash"), at("paid") + 0.05, 0.4), (AU("cash"), at("bribe"), 0.5), (AU("train"), at("jumped"), 0.42)]
        + [(snd("cloth_%d" % (k + 2)), t, 0.6) for k, t in enumerate((n1, n1 + 0.36))]
        + [(snd("ui_error_4"), at("guy"), 0.3), (AU("whistle"), at("police", 2) + 0.12, 0.34), (AU("whistle"), t_run + 0.15, 0.3), (AU("whistle"), t_run + 2.5, 0.2), (AU("whistle"), t_run + 4.0, 0.14), (BOOM, t_run, 0.4)]
        + [(snd("ui_toggle_%d" % (k % 4)), at("for", 4) + 0.05 + k * 0.1, 0.3) for k in range(11)]
        + [(snd("wood_knock_%d" % (k % 5)), at("for", 4) + 0.04 + k * 0.13, 0.4) for k in range(7)]
        + [(snd("door_open_1"), at("caught") - 0.1, 0.6), (BOOM, at("caught"), 0.3), (AU("bars"), at("up") - 0.02, 0.6)]
        + [(snd("ui_error_1"), t_win + 0.62, 0.3), (snd("cloth_1"), t_win + 0.95, 0.5), (snd("cloth_3"), t_win + 1.15, 0.5)]
        + [(AU("whistle"), at("got", 2), 0.25), (AU("thunder"), t_alc, 0.85), (AU("thunder"), t_alc + 0.62, 0.55), (BOOM, t_alc, 0.4)]
        + [(snd("ui_toggle_1"), c + d, 0.4) for d in (0.32, 0.62, 0.92, 1.2)] + [(AU("stamp"), c + 1.5, 0.9)],
    }


if __name__ == "__main__":
    clip, work, out = sys.argv[1:4]
    cfg = config(clip)
    if out == "preview":
        secs = [float(x) for x in sys.argv[4].split(",")]
        E.render(cfg, None, work, only=[int(s * cfg["fps"] / cfg["speed"]) for s in secs])
    else:
        E.render(cfg, out, work)
