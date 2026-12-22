"""1925 Paris kostümleri (Eyfel bölümü): kıyafet, karakterin 3D konumuna göre gövde dokusuna boyanır; şapka ve bıyıklar mesh.
Kullanım (motor kökünde): python make_costumes.py"""
import json
import math
import os
import shutil

import numpy as np
from PIL import Image

A = os.path.join("assets", "avatars_classic")
PAL = ["#14161d", "#f5b921", "#1b2f66", "#ffffff", "#c22b2b", "#5a3a22", "#d9b87a", "#6b7280", "#e9e4d6", "#3a2517", "#9a7b4f", "#23262f"]
BLACK, GOLD, NAVY, WHITE, RED, BROWN, STRAW, GREY, CREAM, DKBR, TAN, CHAR = range(12)


def rgb(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], float)


class Acc:
    """Aksesuar mesh'i: baş merkezine göre, y yukarı, yüz -z tarafında."""
    def __init__(self):
        self.V, self.N, self.U, self.F = [], [], [], []

    def _face(self, pts, n, c):
        o = len(self.V)
        for p in pts:
            self.V.append([float(x) for x in p]); self.N.append([float(x) for x in n]); self.U.append([(c + 0.5) / len(PAL), 0.5])
        self.F += [[o, o + k, o + k + 1] for k in range(1, len(pts) - 1)]

    def box(self, c, s, col):
        for ax in range(3):
            for sg in (-1, 1):
                n = [0, 0, 0]; n[ax] = sg
                b, d = (ax + 1) % 3, (ax + 2) % 3
                pts = []
                for u, w in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                    p = [0, 0, 0]; p[ax] = sg; p[b] = u * sg; p[d] = w
                    pts.append([c[i] + p[i] * s[i] / 2 for i in range(3)])
                self._face(pts, n, col)
        return self

    def cyl(self, y, r0, r1, h, col, cx=0.0, cz=0.0, sides=28, sx=1.0, axis="y"):
        """y'den başlayan kesik koni; axis='z' ise monokl gibi öne bakan disk."""
        def pt(a, r, t):
            if axis == "z":
                return (cx + r * math.cos(a), y + r * math.sin(a), cz - t)
            return (cx + r * sx * math.cos(a), y + t, cz + r * math.sin(a))
        for k in range(sides):
            a, b = 2 * math.pi * k / sides, 2 * math.pi * (k + 1) / sides
            m = (a + b) / 2
            n = (math.cos(m), 0, math.sin(m)) if axis == "y" else (math.cos(m), math.sin(m), 0)
            self._face([pt(a, r0, 0), pt(a, r1, h), pt(b, r1, h), pt(b, r0, 0)], n, col)
        top = [pt(-2 * math.pi * k / sides, r1, h) for k in range(sides)]
        bot = [pt(2 * math.pi * k / sides, r0, 0) for k in range(sides)]
        self._face(top, (0, 1, 0) if axis == "y" else (0, 0, -1), col)
        self._face(bot, (0, -1, 0) if axis == "y" else (0, 0, 1), col)
        return self

    def dump(self):
        return dict(verts=self.V, normals=self.N, uvs=self.U, faces=self.F)


def paint(name, fn):
    """fn(part, x, y, z, n) -> renk (N,3) ve maske: her üçgeni doku üzerinde 3D konumuna göre boyar."""
    d = json.load(open(os.path.join(A, name, "avatar.json")))
    p = os.path.join(A, name, "body.png")
    im = np.asarray(Image.open(p).convert("RGBA")).astype(float).copy()
    H, W = im.shape[:2]
    for part, v in d["parts"].items():
        if v["texture"] != "body.png":
            continue
        V, U, N = np.array(v["verts"]), np.array(v["uvs"]), np.array(v["normals"])
        for f in v["faces"]:
            P = U[f] * [W, H]
            P[:, 1] = P[:, 1] if d.get("uv_up") else P[:, 1]
            x0, y0 = np.floor(P.min(0) - 3).astype(int); x1, y1 = np.ceil(P.max(0) + 3).astype(int)
            yy, xx = np.mgrid[max(0, y0):min(H, y1 + 1), max(0, x0):min(W, x1 + 1)]
            a, b, c = P
            den = (b[1] - c[1]) * (a[0] - c[0]) + (c[0] - b[0]) * (a[1] - c[1])
            if abs(den) < 1e-9 or xx.size == 0:
                continue
            w0 = ((b[1] - c[1]) * (xx - c[0]) + (c[0] - b[0]) * (yy - c[1])) / den
            w1 = ((c[1] - a[1]) * (xx - c[0]) + (a[0] - c[0]) * (yy - c[1])) / den
            w2 = 1 - w0 - w1
            eps = 0.012
            ins = (w0 >= -eps) & (w1 >= -eps) & (w2 >= -eps)
            if not ins.any():
                continue
            Q = w0[ins][:, None] * V[f[0]] + w1[ins][:, None] * V[f[1]] + w2[ins][:, None] * V[f[2]]
            col = fn(part, Q[:, 0], Q[:, 1], Q[:, 2], N[f].mean(0))
            im[yy[ins], xx[ins], :3] = np.clip(col, 0, 255)
            im[yy[ins], xx[ins], 3] = 255
    Image.fromarray(im.astype("uint8"), "RGBA").save(p)


def cloth(base, x, y, z, amt=0.06):
    """Hafif kumaş gölgesi: alta doğru koyulaşır, ince doku."""
    k = 1 + amt * y + 0.025 * np.sin(x * 60) * np.sin(y * 60)
    return rgb(base) * k[:, None]


def put(col, mask, c):
    col[mask] = rgb(c)


def suit(main, trouser, shirt, tie, skin, pin=None, vest=None, shoe="#15151a", pocket="#ffffff", bow=False):
    def fn(part, x, y, z, n):
        front, back = n[2] < -0.5, n[2] > 0.5
        if part == "Torso":
            c = cloth(main, x, y, z)
            if pin:
                put(c, (np.abs((x * 7) % 1 - 0.5) < 0.045), pin)
            if front:
                v = np.abs(x) < 0.46 * np.clip((y + 0.25) / 1.25, 0, 1)                    # V yaka: gömlek
                lap = (np.abs(x) < 0.46 * np.clip((y + 0.25) / 1.25, 0, 1) + 0.17) & ~v & (y > -0.25)
                c[lap] = c[lap] * 0.62
                edge = np.abs(np.abs(x) - (0.46 * np.clip((y + 0.25) / 1.25, 0, 1) + 0.18)) < 0.012
                c[edge & (y > -0.25)] *= 1.7
                put(c, v, vest or shirt)
                if vest:
                    put(c, v & (y > 0.35), shirt)
                if bow:
                    put(c, (np.abs(x) < 0.30) & (np.abs(y - 0.80) < 0.05 + 0.10 * np.abs(x) / 0.3), tie)
                else:
                    put(c, v & (np.abs(x) < 0.09 + 0.05 * np.clip(0.9 - y, 0, 1)), tie)
                    put(c, v & (np.abs(x) < 0.13) & (y > 0.8), tie)
                put(c, (np.abs(x) < 0.012) & (y < -0.25), "#000000")
                for by in (-0.38, -0.66):
                    put(c, (x - 0.09) ** 2 + (y - by) ** 2 < 0.055 ** 2, "#f0c24a")
                put(c, (np.abs(x + 0.62) < 0.16) & (y > 0.30) & (y < 0.44 + 0.07 * np.sin(x * 40)), pocket)
                put(c, (np.abs(np.abs(x) - 0.62) < 0.2) & (np.abs(y + 0.5) < 0.02), "#000000")
            if n[1] < -0.5:
                c = cloth(trouser, x, y, z)
            return c
        if "Arm" in part:
            c = cloth(main, x, y, z)
            if pin:
                put(c, (np.abs((x * 7) % 1 - 0.5) < 0.045) & (np.abs(n[2]) > 0.5), pin)
            put(c, y < -0.58, shirt)
            put(c, y < -0.68, skin)
            return c
        c = cloth(trouser, x, y, z)
        if abs(n[2]) > 0.5:
            c[np.abs(x) < 0.02] *= 1.5                                                      # ütü çizgisi
        put(c, y < -0.70, shoe)
        put(c, (y < -0.93), "#3b3b44")
        return c
    return fn


def prison(skin):
    def fn(part, x, y, z, n):
        s = (np.floor((y + 1) / 0.2) % 2) == 0
        c = np.where(s[:, None], rgb("#f1efe6"), rgb("#23242b"))
        if part == "Torso" and n[2] < -0.5:
            put(c, (np.abs(x + 0.45) < 0.36) & (np.abs(y - 0.3) < 0.17), "#ffffff")
            put(c, (np.abs(x + 0.45) < 0.36) & (np.abs(np.abs(y - 0.3) - 0.16) < 0.014), "#111111")
            for k, seg in enumerate(("300", )):
                put(c, ((np.abs(np.abs(x + 0.45) - 0.20) < 0.05) | (np.abs(x + 0.45) < 0.045)) & (np.abs(y - 0.3) < 0.09), "#111111")
        if "Arm" in part:
            put(c, y < -0.66, skin)
        if "Leg" in part:
            put(c, y < -0.72, "#2a2a30")
        return c
    return fn


def police(skin):
    def fn(part, x, y, z, n):
        c = cloth("#1c3274", x, y, z)
        if part == "Torso":
            put(c, np.abs(y + 0.62) < 0.10, "#15151a")
            if n[2] < -0.5:
                for by in (0.72, 0.42, 0.12, -0.18):
                    for bx in (-0.3, 0.3):
                        put(c, (x - bx) ** 2 + (y - by) ** 2 < 0.075 ** 2, "#f5c542")
                put(c, (np.abs(x) < 0.12) & (np.abs(y + 0.62) < 0.13), "#f5c542")
                put(c, (np.abs(x) < 0.4) & (y > 0.92), "#c22b2b")
        elif "Arm" in part:
            put(c, np.abs(y + 0.5) < 0.05, "#c22b2b")
            put(c, y < -0.62, "#ffffff")
            put(c, (y > 0.88), "#f5c542")
        else:
            put(c, np.abs(np.abs(x) - 0.42) < 0.05, "#c22b2b")
            put(c, y < -0.62, "#15151a")
        return c
    return fn


def trench(skin):
    def fn(part, x, y, z, n):
        c = cloth("#c9a66b", x, y, z)
        if part == "Torso":
            put(c, np.abs(y + 0.45) < 0.09, "#8a6a3c")
            if n[2] < -0.5:
                v = np.abs(x) < 0.34 * np.clip((y - 0.2) / 0.8, 0, 1)
                put(c, v, "#ffffff"); put(c, v & (np.abs(x) < 0.1), "#23262f")
                c[(np.abs(np.abs(x) - (0.34 * np.clip((y - 0.2) / 0.8, 0, 1) + 0.12)) < 0.02) & (y > 0.0)] *= 0.6
                for by in (0.05, -0.22, -0.75):
                    for bx in (-0.32, 0.32):
                        put(c, (x - bx) ** 2 + (y - by) ** 2 < 0.06 ** 2, "#5a3a22")
                put(c, (np.abs(x) < 0.1) & (np.abs(y + 0.45) < 0.12), "#f0c24a")
        elif "Arm" in part:
            put(c, np.abs(y + 0.5) < 0.05, "#8a6a3c"); put(c, y < -0.66, skin)
        else:
            put(c, y < 0.15, "#2f3340"); put(c, y < -0.7, "#15151a")
        return c
    return fn


def hexof(c):
    return "#%02x%02x%02x" % tuple(int(round(v * 255)) if max(c) <= 1.01 else int(v) for v in c)


def make(name, src, painter, acc=None, keep=()):
    dst = os.path.join(A, name)
    if os.path.isdir(dst):
        shutil.rmtree(dst)
    shutil.copytree(os.path.join(A, src), dst)
    jp = os.path.join(dst, "avatar.json")
    d = json.load(open(jp))
    d["name"] = name
    img = Image.new("RGB", (len(PAL) * 16, 16))
    for i, c in enumerate(PAL):
        img.paste(c, (i * 16, 0, i * 16 + 16, 16))
    img.save(os.path.join(dst, "acc_%s.png" % name))
    d["accessories"] = [a for a in d["accessories"] if a["name"] in keep]
    if acc:
        d["accessories"].append(dict(id=900200 + sum(map(ord, name)), name=name + " hat", part="Head", texture="acc_%s.png" % name, tint=[1.0, 1.0, 1.0], **acc.dump()))
    json.dump(d, open(jp, "w"))
    paint(name, painter)


def mustache(a, col, w=0.34, y=-0.2, curl=True):
    for s in (-1, 1):
        a.box((s * w * 0.5, y, -0.66), (w, 0.12, 0.1), col)
        if curl:
            a.box((s * (w + 0.06), y + 0.07, -0.66), (0.12, 0.12, 0.09), col)
            a.box((s * (w + 0.13), y + 0.17, -0.66), (0.08, 0.12, 0.08), col)
    return a


K = "#EDBF99"
top = Acc().cyl(0.60, 1.02, 1.02, 0.09, BLACK).cyl(0.69, 0.66, 0.74, 0.86, BLACK).cyl(0.69, 0.685, 0.70, 0.17, RED)
make("kubo_suit", "kubo", suit("#262b3a", "#262b3a", "#ffffff", "#c22b2b", K, pin="#4a5270"), top, keep=("Kubo Headphones",))
capk = Acc().cyl(0.44, 0.88, 0.88, 0.16, BLACK).cyl(0.60, 0.88, 0.86, 0.13, WHITE).cyl(0.73, 0.86, 0.82, 0.13, BLACK)
make("kubo_prison", "kubo", prison(K), None, keep=("Kubo Headphones",))
kepi = Acc().cyl(0.46, 0.80, 0.77, 0.36, NAVY).cyl(0.46, 0.815, 0.805, 0.1, RED).cyl(0.82, 0.77, 0.72, 0.05, NAVY).box((0, 0.47, -0.86), (0.95, 0.06, 0.42), BLACK).box((0, 0.68, -0.79), (0.24, 0.2, 0.06), GOLD)
make("gendarme", "dad", police("#F2CBB0"), mustache(kepi, DKBR, 0.26, curl=True))
bowler = Acc().cyl(0.50, 1.0, 1.0, 0.08, DKBR).cyl(0.58, 0.74, 0.72, 0.30, DKBR).cyl(0.88, 0.72, 0.42, 0.2, DKBR).cyl(0.58, 0.755, 0.75, 0.12, TAN)
mustache(bowler, DKBR, 0.36)
bowler.cyl(0.14, 0.2, 0.2, 0.05, GOLD, cx=0.27, cz=-0.62, axis="z").cyl(0.14, 0.15, 0.15, 0.07, CREAM, cx=0.27, cz=-0.62, axis="z")
make("poisson", "gary", suit("#8a5a34", "#4b3524", "#f4ead2", "#2f7d4f", "#F2CBB0", pin="#a87447", vest="#3f7f5a"), bowler)
boater = Acc().cyl(0.52, 1.02, 1.02, 0.07, STRAW).cyl(0.59, 0.70, 0.70, 0.36, STRAW).cyl(0.63, 0.715, 0.715, 0.15, RED)
make("marcel", "mayor", suit("#5f6b7d", "#454e5e", "#ffffff", "#c22b2b", "#F2CBB0", pin="#77849a", bow=True), mustache(boater, BLACK, 0.2, curl=False))
flat = Acc().cyl(0.46, 0.82, 0.92, 0.18, GREY).cyl(0.64, 0.92, 0.6, 0.16, GREY).box((0, 0.47, -0.78), (1.0, 0.07, 0.5), GREY)
flat.box((0, -0.42, -0.5), (1.12, 0.42, 0.42), BROWN).box((0, -0.18, -0.64), (0.7, 0.12, 0.1), BROWN)
make("rene", "dad", suit("#3f5a4a", "#2f3a33", "#e9e4d6", "#d9a441", "#F2CBB0", vest="#a24b3b"), flat)
fed = Acc().cyl(0.48, 1.04, 1.06, 0.07, TAN).cyl(0.55, 0.74, 0.62, 0.44, TAN).cyl(0.55, 0.755, 0.74, 0.13, CHAR)
fed.box((-0.27, 0.12, -0.63), (0.46, 0.26, 0.09), BLACK).box((0.27, 0.12, -0.63), (0.46, 0.26, 0.09), BLACK).box((0, 0.18, -0.63), (0.2, 0.08, 0.07), BLACK)
make("fed", "principal", trench("#AE7550"), fed)
print("kostümler hazır")
