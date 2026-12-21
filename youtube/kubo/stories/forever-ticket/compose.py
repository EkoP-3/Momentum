"""Forever Ticket kurgusu: motor kareleri + kelime kelime altyazı + 2D/2.5D anlatım katmanları
(altın bilet, kartpostallar, dönen dünya + uçuş rotaları, 21 yıllık fatura, güvenlik kamerası) + müzik.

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


# ---------------------------------------------------------------- altın bilet
def ticket_cut(t1, t2, t3):
    rng = random.Random(4)
    parts = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(40, 170), rng.uniform(3, 8)) for _ in range(46)]

    def draw(base, lt, t):
        out = Image.new("RGBA", (W, H), NAVY + (255,))
        d = ImageDraw.Draw(out)
        for k in range(18):                                                  # dönen ışık huzmeleri
            a = lt * 0.5 + k * math.pi / 9
            if k % 2:
                continue
            d.polygon([(360, 640), (360 + 1100 * math.cos(a), 640 + 1100 * math.sin(a)),
                       (360 + 1100 * math.cos(a + 0.17), 640 + 1100 * math.sin(a + 0.17))], fill=(34, 62, 128, 255))
        for x, y, v, r in parts:
            yy = (y - v * lt) % H
            d.ellipse((x - r, yy - r, x + r, yy + r), fill=(255, 214, 110, 255))
        im = Image.new("RGBA", (640, 900), (0, 0, 0, 0))
        q = ImageDraw.Draw(im)
        q.rounded_rectangle((10, 10, 629, 889), 40, fill=(249, 186, 44, 255), outline=(150, 90, 10, 255), width=10)
        q.rounded_rectangle((38, 38, 601, 861), 24, outline=(255, 235, 170, 255), width=5)
        for x in (10, 629):
            q.ellipse((x - 42, 250 - 42, x + 42, 250 + 42), fill=(0, 0, 0, 0))
        for x in range(70, 580, 28):
            q.line((x, 250, x + 14, 250), fill=(150, 90, 10, 255), width=5)
        _text(q, (320, 110), "FOREVER", 92, (110, 48, 8))
        _text(q, (320, 190), "TICKET", 62, (110, 48, 8))
        for k, (ts, s, size) in enumerate(((t1, "PAY ONCE", 82), (t2, "FIRST CLASS", 76), (t3, "FOREVER", 104))):
            if t < ts:
                continue
            u = _ease((t - ts) / 0.16)
            sc = 1.7 - 0.7 * u
            lay = Image.new("RGBA", (640, 200), (0, 0, 0, 0))
            l = ImageDraw.Draw(lay)
            last = k == 2
            _text(l, (320, 100), s, size, RED if last else NAVY, stroke=6 if last else 0, sf=(255, 240, 200))
            E.paste_center(im, lay, 320, 370 + k * 170, sc, -5 if last else 0)
        sh = (lt * 900) % 1500 - 300                                         # parlama
        gl = Image.new("L", im.size, 0)
        ImageDraw.Draw(gl).polygon([(sh, 0), (sh + 90, 0), (sh - 160, 900), (sh - 250, 900)], fill=110)
        gl = ImageChops.multiply(gl.filter(ImageFilter.GaussianBlur(10)), im.getchannel("A"))
        im.paste(Image.new("RGBA", im.size, (255, 255, 255, 255)), (0, 0), gl)
        im.putalpha(ImageChops.lighter(im.getchannel("A"), Image.new("L", im.size, 0)))
        kick = 0.05 * max(0.0, 1 - (t - t3) / 0.15) if t >= t3 else 0
        E.paste_center(out, im, W / 2, 650, 0.25 + 0.75 * _back(lt / 0.3) + kick, 4 * math.sin(lt * 1.7) - 3)
        return out
    return draw


# ---------------------------------------------------------------- kartpostal
def postcard(city, day, tilt, col):
    def draw(base, lt, t):
        bg = base.resize((90, 160)).filter(ImageFilter.GaussianBlur(5)).resize((W, H), Image.BICUBIC).convert("RGBA")
        bg = Image.blend(bg, Image.new("RGBA", (W, H), col + (255,)), 0.45)
        cw, ch = 640, 960
        card = Image.new("RGBA", (cw, ch), CREAM + (255,))
        ph = base.convert("RGBA").resize((int(W * 0.97), int(H * 0.97)), Image.LANCZOS)
        x0 = (ph.width - (cw - 48)) // 2
        y0 = 210
        card.paste(ph.crop((x0, y0, x0 + cw - 48, y0 + ch - 190)), (24, 24))
        d = ImageDraw.Draw(card)
        _text(d, (36, ch - 86), city, 88, col, anchor="lm")
        d.rectangle((cw - 172, ch - 150, cw - 36, ch - 24), fill=col, outline=(255, 255, 255), width=6)
        _text(d, (cw - 104, ch - 87), day, 40, (255, 255, 255))
        if lt > 0.12:                                                        # posta damgası
            st = Image.new("RGBA", (260, 260), (0, 0, 0, 0))
            s = ImageDraw.Draw(st)
            s.ellipse((14, 14, 246, 246), outline=(30, 40, 90, 215), width=9)
            s.ellipse((40, 40, 220, 220), outline=(30, 40, 90, 215), width=4)
            _text(s, (130, 112), "FIRST", 40, (30, 40, 90, 215))
            _text(s, (130, 154), "CLASS", 40, (30, 40, 90, 215))
            E.paste_center(card, st, cw - 130, ch - 270, 1.5 - 0.5 * _ease((lt - 0.12) / 0.12), 16)
        E.paste_center(bg, card, W / 2 + (1 - _ease(lt / 0.2)) * 500 * (1 if tilt > 0 else -1), 700, 0.98, tilt)
        return bg
    return draw


# ---------------------------------------------------------------- dönen dünya
_G = {}
R_ = 330


def _globe_base():
    if "land" not in _G:
        im = Image.open(os.path.join(HERE, "land.png"))
        _G["land"] = np.asarray(im.resize((144, 72), Image.BOX)) > 105        # 2,5 derecelik bloklar
        yy, xx = np.mgrid[-R_:R_ + 1, -R_:R_ + 1] / float(R_)
        rr = xx ** 2 + yy ** 2
        _G["in"] = rr <= 1
        _G["z"] = np.sqrt(np.clip(1 - rr, 0, 1))
        _G["x"], _G["y"] = xx, -yy
    return _G


def _rot(lat0, lon0):
    a, b = math.radians(lat0), math.radians(lon0)
    # satırlar: ekran sağ, ekran yukarı, izleyici yönü (dünya koordinatında)
    f = np.array([math.cos(a) * math.cos(b), math.cos(a) * math.sin(b), math.sin(a)])
    r = np.array([-math.sin(b), math.cos(b), 0.0])
    return np.stack([r, np.cross(f, r), f])


def _vec(lat, lon):
    a, b = math.radians(lat), math.radians(lon)
    return np.array([math.cos(a) * math.cos(b), math.cos(a) * math.sin(b), math.sin(a)])


CITY = [(41.9, -87.6), (51.5, -0.1), (35.7, 139.7), (43.7, -79.4), (48.9, 2.3), (-33.9, 151.2), (-23.5, -46.6), (1.35, 103.8),
        (25.2, 55.3), (19.4, -99.1), (34.0, -118.2), (40.7, -74.0), (41.0, 29.0), (28.6, 77.2), (22.3, 114.2), (-33.9, 18.4),
        (64.1, -21.9), (21.3, -157.9), (-34.6, -58.4), (59.3, 18.1), (30.0, 31.2), (47.6, -122.3), (25.8, -80.2), (13.8, 100.5)]


def _arcs():
    if "arcs" not in _G:
        rng = random.Random(9)
        out = []
        for k in range(260):
            a = CITY[0] if k < 24 or rng.random() < 0.55 else rng.choice(CITY)
            b = CITY[1 + k % (len(CITY) - 1)] if k < 24 else rng.choice(CITY)
            if a == b:
                b = CITY[(CITY.index(b) + 3) % len(CITY)]
            j = 0 if k < 24 else 5
            va = _vec(a[0] + rng.uniform(-j, j), a[1] + rng.uniform(-j, j))
            vb = _vec(b[0] + rng.uniform(-j, j), b[1] + rng.uniform(-j, j))
            w = math.acos(max(-1, min(1, float(va @ vb))))
            u = np.linspace(0, 1, 26)[:, None]
            p = (np.sin((1 - u) * w) * va + np.sin(u * w) * vb) / max(1e-6, math.sin(w))
            out.append(p * (1 + (0.05 + 0.10 * w) * np.sin(np.pi * u)))
        _G["arcs"] = out
    return _G["arcs"]


def globe_cut(dur, t_ten):
    def draw(base, lt, t):
        g = _globe_base()
        M = _rot(28, -92 + 150 * _ease(lt / dur) ** 1.2)
        out = Image.new("RGBA", (W, H), (6, 10, 30, 255))
        d = ImageDraw.Draw(out)
        rng = random.Random(1)
        for _ in range(130):
            x, y, s = rng.uniform(0, W), rng.uniform(0, H), rng.choice((1, 1, 2, 3))
            d.rectangle((x, y, x + s, y + s), fill=(200, 215, 255, 255))
        P = g["x"][..., None] * M[0] + g["y"][..., None] * M[1] + g["z"][..., None] * M[2]
        lat = np.degrees(np.arcsin(np.clip(P[..., 2], -1, 1)))
        lon = np.degrees(np.arctan2(P[..., 1], P[..., 0]))
        i = np.clip(((90 - lat) / 2.5).astype(int), 0, 71)
        j = ((lon + 180) / 2.5).astype(int) % 144
        land = g["land"][i, j]
        shade = np.clip(0.35 + 0.75 * (g["z"] * 0.75 - g["x"] * 0.25 + g["y"] * 0.35), 0.25, 1.15)[..., None]
        chk = ((i + j) % 2 * 0.07 + 0.95)[..., None]
        hot = _ease((t - t_ten) / 0.7) if t > t_ten else 0.0
        lc = np.array([74, 190, 104]) * (1 - hot) + np.array([190, 70, 60]) * hot
        sc = np.array([28, 92, 190]) * (1 - hot) + np.array([80, 18, 44]) * hot
        rgb = np.where(land[..., None], lc, sc) * chk * shade
        a = (g["in"] * 255).astype("uint8")
        glb = Image.fromarray(np.dstack([np.clip(rgb, 0, 255).astype("uint8"), a]), "RGBA")
        z = 0.9 + 0.14 * _ease(lt / dur) + 0.05 * math.sin(min(1, max(0, (t - t_ten) / 0.2)) * math.pi)
        cx, cy, Rz = W / 2, 720, R_ * z
        halo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        hc = (255, 90, 60) if hot > 0.4 else (90, 160, 255)
        ImageDraw.Draw(halo).ellipse((cx - Rz - 22, cy - Rz - 22, cx + Rz + 22, cy + Rz + 22), fill=hc + (150,))
        out.alpha_composite(halo.filter(ImageFilter.GaussianBlur(22)))
        E.paste_center(out, glb, cx, cy, z)
        n = 14 + 60 * (lt / max(0.1, t_ten - (t - lt))) if t < t_ten else 74 + 186 * _ease((t - t_ten) / 0.8)
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        q = ImageDraw.Draw(L)
        arcs = _arcs()
        for k in range(min(len(arcs), int(n))):
            grow = _ease((n - k) / 9.0)
            p = arcs[k][:max(2, int(26 * grow))]
            v = p @ M.T
            vis = (v[:, 2] > 0) | (v[:, 0] ** 2 + v[:, 1] ** 2 > 1.0)
            pts = [(cx + x * Rz, cy - y * Rz) for x, y, _ in v]
            col = ((255, 214, 80), (255, 170, 50), (255, 110, 70))[k % 3]
            for m in range(len(pts) - 1):
                if vis[m] and vis[m + 1]:
                    q.line((pts[m], pts[m + 1]), fill=col + (235,), width=4 if k < 24 else 3)
            if vis[-1] and grow < 1:
                x, y = pts[-1]
                q.ellipse((x - 7, y - 7, x + 7, y + 7), fill=(255, 255, 255, 255))
        gl = L.filter(ImageFilter.GaussianBlur(6))
        out.alpha_composite(gl)
        out.alpha_composite(L)
        v = 100 + 900 * _ease(lt / 0.45) if t < t_ten else 1000 + 9000 * _ease((t - t_ten) / 0.55)
        pop = 1 + 0.12 * max(0.0, 1 - abs(t - t_ten - 0.5) / 0.15)
        E.paste_center(out, E.block_img([(format(int(v), ","), E.YELLOW if hot < 0.4 else (255, 120, 90))], 150), W / 2, 215, pop)
        E.paste_center(out, E.block_img([("FLIGHTS", E.WHITE)], 62), W / 2, 325)
        return out
    return draw


# ---------------------------------------------------------------- 21 yıllık fatura
def bill_cut(dur):
    def draw(base, lt, t):
        b = base.filter(ImageFilter.GaussianBlur(9))
        out = Image.blend(b, Image.new("RGBA", b.size, (20, 4, 8, 255)), 0.72)
        d = ImageDraw.Draw(out)
        n = 21 * min(1.0, max(0.0, (lt - 0.08) / (dur - 0.45)))
        x0, yb, step = 40, 1010, 640 / 21
        for k in range(21):
            h = 26 + (k + 1) * 27
            u = _back(min(1.0, max(0.0, n - k))) if n > k else 0
            if u <= 0:
                continue
            c = tuple(int(a + (b_ - a) * k / 20) for a, b_ in zip((250, 190, 40), (240, 40, 40)))
            x = x0 + k * step
            d.rectangle((x + 2, yb - h * u, x + step - 4, yb), fill=c)
            d.rectangle((x + 2, yb - h * u, x + 8, yb), fill=tuple(min(255, v + 45) for v in c))
        d.rectangle((x0 - 6, yb, x0 + 646, yb + 8), fill=(255, 255, 255))
        yr = 1987 + int(round(min(21, n)))
        _text(d, (x0, yb + 48), "1987", 40, (255, 220, 200), anchor="lm")
        _text(d, (680, yb + 48), str(yr), 56, (255, 255, 255), anchor="rm")
        m = max(1, int(round(n)))
        E.paste_center(out, E.block_img([("$%d MILLION" % m, E.YELLOW if m < 21 else (255, 110, 90))], 96), W / 2, 235,
                       1 + 0.03 * math.sin(lt * 40) * (m < 21) + (0.12 * max(0, 1 - (lt - dur + 0.35) / 0.15) if m == 21 else 0))
        return out
    return draw


# ---------------------------------------------------------------- güvenlik kamerası
def cctv(cam, boxes, names=False):
    """Kareyi güvenlik kamerası görüntüsüne çevirir. boxes: [(x, y, w, h)] hedef kutuları (piksel)."""
    def draw(base, lt, t):
        g = ImageEnhance.Contrast(base.convert("L")).enhance(1.25)
        a = np.asarray(g).astype(float)
        rng = np.random.default_rng(int(t * 24))
        a = a * 0.92 + rng.normal(0, 9, a.shape)
        a[::4] *= 0.72
        yb = int((t * 420) % (H + 200)) - 100
        a[max(0, yb):max(0, yb + 46)] += 26
        rgb = np.dstack([a * 0.62, a * 1.02, a * 0.74])
        yy, xx = np.mgrid[0:H, 0:W]
        rgb *= (1.08 - 0.55 * (((xx - W / 2) / (W / 2)) ** 2 * 0.5 + ((yy - H / 2) / (H / 2)) ** 2 * 0.5))[..., None]
        out = Image.fromarray(np.clip(rgb, 0, 255).astype("uint8")).convert("RGBA")
        d = ImageDraw.Draw(out)
        if int(t * 3) % 2 == 0:
            d.ellipse((44, 150, 70, 176), fill=RED)
        _text(d, (84, 163), "REC", 38, (255, 255, 255), anchor="lm")
        _text(d, (676, 163), cam, 38, (255, 255, 255), anchor="rm")
        for (x, y, w, h) in boxes:
            k = 1.35 - 0.35 * _ease(lt / 0.18)
            cx, cy, w, h = x + w / 2, y + h / 2, w * k, h * k
            L = 44
            for sx in (-1, 1):
                for sy in (-1, 1):
                    px, py = cx + sx * w / 2, cy + sy * h / 2
                    d.line((px, py, px - sx * L, py), fill=RED, width=8)
                    d.line((px, py, px, py - sy * L), fill=RED, width=8)
            if lt > 0.15:
                d.rectangle((cx - w / 2, cy + h / 2 + 12, cx - w / 2 + 214, cy + h / 2 + 62), fill=RED)
                _text(d, (cx - w / 2 + 107, cy + h / 2 + 37), "TARGET 01", 34, (255, 255, 255))
        if names:
            card = Image.new("RGBA", (560, 470), (0, 0, 0, 0))
            c = ImageDraw.Draw(card)
            c.rounded_rectangle((0, 0, 559, 469), 20, fill=(246, 246, 238, 245), outline=(40, 40, 40), width=5)
            _text(c, (280, 55), "PASSENGERS", 50, (30, 30, 30))
            for k, s in enumerate(("1. KUBO", "2. MILO", "3. GRANDMA", "4. ???")):
                y = 138 + k * 80
                _text(c, (50, y), s, 50, (30, 30, 30), anchor="lm")
                if lt > 0.1 + k * 0.13:
                    if k < 3:
                        c.line((440, y, 462, y + 22, 505, y - 26), fill=(30, 150, 70), width=9)
                    else:
                        c.ellipse((28, y - 42, 260, y + 42), outline=RED, width=9)
            E.paste_center(out, card, W / 2, 800, 0.6 + 0.4 * _back(lt / 0.2), -3)
        return out
    return draw


def true_story():
    def draw(ov, lt, t):
        im = Image.new("RGBA", (600, 190), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((8, 8, 591, 181), 16, fill=(255, 255, 255, 235), outline=RED, width=11)
        _text(d, (300, 70), "TRUE STORY", 74, RED)
        _text(d, (300, 140), "1987 - 2008", 46, (40, 40, 40))
        E.paste_center(ov, im, W / 2, 880, 1.8 - 0.8 * _ease(lt / 0.14), -6)
    return draw


def _beat_starts():
    p = json.load(open(os.path.join(sys.argv[1], "plan.json")))
    out, k = [], 0
    for b in p["beats"]:
        out.append(WORDS[k][1])
        k += len(b["text"].split())
    return out


def config(clip):
    starts = _beat_starts()
    cuts = [t for t in starts if t > 0.5]
    s = lambda i: starts[i]  # noqa: E731
    t_th, t_ten = at("thousand", 2), at("ten")
    t_yr, t_all = at("every", 1), at("all", 1)
    BUB = [
        (at("250") + 0.3, "bro is COOKED \U0001f480", -3),
        (at("lil") + 0.1, "enjoy nowhere lil bro \U0001f62d", 3),
        (at("sandwich") - 0.1, "worth it \U0001f96a", -3),
        (at("pilots") + 0.15, "KUBO MY GUY \U0001f64c", 3),
        (at("already"), "cry about it \U0001f60e", -3),
        (at("letter") + 0.05, "uh oh \U0001f633", 3),
    ]
    return {
        "fps": 24, "duration": 56.5, "speed": 1.0,
        "frames": os.path.join(clip, "frames"), "frame_fmt": os.path.join(clip, "frames", "%04d.png"), "shots": [],
        "words": os.path.join(HERE, "words.json"),
        "narration": os.path.join(clip, "audio", "final_audio.wav"),
        "music": os.path.join(PR, "music_numbers.m4a"),  # kullanıcının parçası (depoya eklenmez)
        "music_start": 0.0, "music_vol": 0.2, "duck_ratio": 3,
        "caption_y": 340, "caption_y_at": [(at("21", 1) - 0.02, s(2), 480), (s(19), t_yr, 480), (t_all, s(20), 480)], "caption_size": 76, "caption_mode": "word", "caption_case": "lower",
        "titles": [],
        "cutaways": [
            {"start": at("pay"), "end": s(5), "draw": ticket_cut(at("pay"), at("fly"), at("forever"))},
            {"start": s(10), "end": s(11), "draw": postcard("LONDON", "MON", -4, (190, 30, 40))},
            {"start": s(11), "end": s(12), "draw": postcard("TOKYO", "TUE", 4, (150, 40, 120))},
            {"start": at("canada") - 0.1, "end": s(13), "draw": postcard("CANADA", "WED", -3, (30, 100, 160))},
            {"start": t_th, "end": s(15), "draw": globe_cut(s(15) - t_th, t_ten)},
            {"start": t_yr, "end": t_all, "draw": bill_cut(t_all - t_yr)},
            {"start": at("watching"), "end": s(24), "draw": cctv("CAM 03", [(210, 430, 300, 420)])},
            {"start": s(24), "end": s(25), "draw": cctv("CAM 11", [(180, 630, 270, 280)])},
            {"start": s(25), "end": s(26), "draw": cctv("CAM 12", [(215, 430, 300, 350)])},
            {"start": s(26), "end": s(27), "draw": cctv("GATE 21", [], names=True)},
        ],
        "overlays": [{"start": at("actually"), "end": s(34), "draw": true_story()}],
        "bubbles": [{"text": x, "start": a, "end": a + 1.1, "x": 360, "y": 860, "tilt": tl} for a, x, tl in BUB],
        "hide_captions": [{"start": at("pay"), "end": s(5)}, {"start": s(10), "end": s(12)}, {"start": at("canada") - 0.1, "end": s(13)}, {"start": t_th, "end": s(15)}],
        "grades": [],
        "punch": [at("21", 1), at("crazy"), at("forever", 1), t_ten, at("letter"), at("three"), at("zero")],
        "flash": [(at("21", 1), 0.12), (t_ten, 0.1), (at("three"), 0.1)],
        "shake": [(at("21", 1), 0.35, 5), (at("forever", 1), 0.3, 6), (t_ten, 0.5, 5), (at("over"), 0.3, 4), (at("zero"), 0.3, 5)],
        "sfx": [(POP, a, 0.5) for a, _, _ in BUB]
        + [(WH[i % 3], t - 0.12, 0.32) for i, t in enumerate(cuts)]
        + [(BOOM, at("21", 1), 0.35), (snd("ui_error_2"), at("21", 1), 0.35)]
        + [(snd("punch_1"), at("pay"), 0.4), (snd("punch_1"), at("fly"), 0.4), (snd("punch_2"), at("forever", 1), 0.7)]
        + [(snd("ui_confirm_1"), at("250"), 0.45), (snd("ui_scratch_1"), at("nowhere"), 0.35)]
        + [(snd("wood_knock_%d" % k), s(10 + k) + 0.12, 0.6) for k in range(2)] + [(snd("wood_knock_2"), at("canada") + 0.05, 0.6)]
        + [(WH[1], t_th, 0.5), (snd("ui_maximize_3"), t_th, 0.35), (BOOM, t_ten, 0.35), (snd("ui_maximize_5"), t_ten, 0.4)]
        + [(snd("ui_toggle_%d" % (k % 4)), t_yr + 0.08 + k * 0.053, 0.25) for k in range(21)] + [(BOOM, t_all, 0.3)]
        + [(snd("ui_glitch_%d" % k), t, 0.35) for k, t in enumerate((at("watching"), s(24), s(25), s(26)))]
        + [(snd("cloth_2"), at("handed"), 0.5), (BOOM, at("over"), 0.25), (snd("ui_confirm_2"), at("three"), 0.5)]
        + [(snd("ui_error_4"), at("zero"), 0.5), (snd("punch_2"), at("actually") + 0.05, 0.6)],
    }


if __name__ == "__main__":
    clip, work, out = sys.argv[1:4]
    cfg = config(clip)
    if out == "preview":
        secs = [float(x) for x in sys.argv[4].split(",")]
        E.render(cfg, None, work, only=[int(s * cfg["fps"] / cfg["speed"]) for s in secs])
    else:
        E.render(cfg, out, work)
