"""D.B. Cooper bölümü karakterleri (1971-2016): gövdeye takılan 3D giysi parçaları. Kullanım (motor kökünde): python make_costumes_1971.py"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "make_costumes_1518.py")).read()
exec(src[:src.index("\ndef tunic(")])                                       # boyama, şapka ve ten rengi araçları

C = dict(black="#17181e", gold="#f0b429", navy="#1f2f5c", white="#fbfbf7", red="#c8322f", brown="#6b4428", tan="#b98d58", grey="#9a9ca3", cream="#efe6d0",
         dkbr="#2f2017", char="#2b2e38", char2="#3b3f4c", glass="#0b0c12", shine="#7fa6c9", olive="#59643c", olive2="#3f4a2b", money="#7fb77e", money2="#4d8a5a",
         orange="#f07a1c", silver="#c9ced6", hair="#241a16", ghair="#c9c7c2", pink="#d9486b", steel="#5a6478", skin="#EDBF99", yellow="#ffd23f", beige="#cdb48a", stub="#8a6a52", blue="#3c7bd0")
PAL = list(C.values())
I = {k: i for i, k in enumerate(C)}


class P3(Acc):
    """Acc + eğik kutu ve çokgen plaka; renkler ada göre."""
    def b(self, c, s, col, rz=0.0, rx=0.0, ry=0.0):
        o = len(self.V)
        self.box((0, 0, 0), s, I[col])
        R = np.eye(3)
        for ax, d in ((2, rz), (0, rx), (1, ry)):
            a = math.radians(d); ca, sa = math.cos(a), math.sin(a); i, j = (ax + 1) % 3, (ax + 2) % 3
            M = np.eye(3); M[i, i] = M[j, j] = ca; M[i, j] = -sa; M[j, i] = sa; R = M @ R
        for k in range(o, len(self.V)):
            self.V[k] = [float(v) for v in R @ np.array(self.V[k]) + np.array(c)]; self.N[k] = [float(v) for v in R @ np.array(self.N[k])]
        return self

    def slab(self, pts, z0, z1, col):
        """xy çokgeni (saat yönü farketmez), z0 (ön) ile z1 arasında."""
        if sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(pts, pts[1:] + pts[:1])) < 0:
            pts = pts[::-1]
        self._face([(x, y, z0) for x, y in pts[::-1]], (0, 0, -1), I[col]); self._face([(x, y, z1) for x, y in pts], (0, 0, 1), I[col])
        for a, b in zip(pts, pts[1:] + pts[:1]):
            n = (b[1] - a[1], a[0] - b[0], 0); L = math.hypot(n[0], n[1]) or 1
            self._face([(a[0], a[1], z0), (b[0], b[1], z0), (b[0], b[1], z1), (a[0], a[1], z1)], (n[0] / L, n[1] / L, 0), I[col])
        return self

    def c(self, y, r0, r1, h, col, **k):
        return self.cyl(y, r0, r1, h, I[col], **k)


def build(name, srcn, painter, parts, keep=()):
    make(name, srcn, painter, None, keep)
    jp = os.path.join(A, name, "avatar.json")
    d = json.load(open(jp))
    for i, (part, acc) in enumerate(parts.items()):
        acc = [acc] if not isinstance(acc, list) else acc
        for j, a in enumerate(acc):
            d["accessories"].append(dict(id=910000 + sum(map(ord, name)) * 20 + i * 4 + j, name="%s %s %d" % (name, part, j), part=part, texture="acc_%s.png" % name, tint=[1.0, 1.0, 1.0], **a.dump()))
    json.dump(d, open(jp, "w"))


# ------------------------------------------------------------ ortak parçalar
def jacket(col, lap, shirt="white", tie="black", clip=None, btn="black", pocket=None, badge=None, loose=False, vent=True, open_=False):
    a = P3()
    for s in (-1, 1):
        a.slab([(s * 0.10, -0.22), (s * 0.36, 0.98), (s * 0.62, 0.98), (s * 0.66, 0.62), (s * 0.50, 0.55), (s * 0.54, 0.44)], -0.60, -0.50, lap)       # yaka
        a.slab([(s * 0.03, 0.80), (s * 0.30, 1.02), (s * 0.36, 0.86), (s * 0.20, 0.66)], -0.635, -0.53, shirt)                                         # gömlek yakası
        a.b((s * 0.60, -0.46, -0.52), (0.50, 0.17, 0.10), lap)                                                                                      # cep kapağı
        a.b((s * 0.95, 0.96, 0), (0.24, 0.10, 0.98), col)                                                                                          # omuz
        a.b((s * 1.0, 0, 0), (0.05, 1.7, 0.10), lap)
    a.b((0, -0.99, 0), (2.08, 0.16, 1.08), col); a.b((0, 0.97, 0.36), (1.1, 0.16, 0.36), lap)
    if vent:
        a.b((0, -0.62, 0.52), (0.05, 0.75, 0.06), lap)
    for y in (-0.36, -0.68):
        a.cyl(y, 0.06, 0.06, 0.06, I[btn], cx=0.10, cz=-0.51, axis="z", sides=14)
    if tie:
        y0 = 0.72 if loose else 0.84
        a.slab([(-0.10, y0 + 0.09), (0.10, y0 + 0.09), (0.065, y0 - 0.10), (-0.065, y0 - 0.10)], -0.665, -0.52, tie)
        x = 0.05 if loose else 0.0
        a.slab([(-0.06, y0 - 0.1), (0.06, y0 - 0.1), (0.13 + x, -0.12), (x, -0.26), (-0.13 + x, -0.12)], -0.60, -0.51, tie)
        if clip:
            a.b((0, 0.28, -0.615), (0.24, 0.05, 0.05), clip)
    if pocket:
        a.slab([(-0.76, 0.34), (-0.44, 0.34), (-0.44, 0.42), (-0.52, 0.52), (-0.60, 0.44), (-0.68, 0.53), (-0.76, 0.42)], -0.60, -0.5, pocket)
    if badge:
        a.b((-0.80, 0.18, -0.56), (0.30, 0.36, 0.08), "black"); a.slab([(-0.80 + 0.12 * math.cos(math.radians(90 + k * 36)) * (1 if k % 2 == 0 else 0.5), 0.18 + 0.14 * math.sin(math.radians(90 + k * 36)) * (1 if k % 2 == 0 else 0.5)) for k in range(10)], -0.64, -0.59, "gold")
    return a


def sleeve(col, cuff="white", btn="gold", shoulder=None, watch=None):
    a = P3().b((0, -0.50, 0), (1.08, 0.10, 1.08), col).b((0, -0.60, 0), (1.05, 0.12, 1.05), cuff)
    for k in range(3):
        a.b((0, -0.50 + 0.0 * k, -0.555 + 0.0), (0.06, 0.05, 0.03), btn) if k == 0 else None
    if shoulder:
        a.b((0, 0.99, 0), (0.62, 0.09, 0.92), shoulder[0])
        for k in range(shoulder[2]):
            a.b((0, 1.045, -0.28 + 0.16 * k), (0.62, 0.03, 0.08), shoulder[1])
    if watch:
        a.b((0, -0.74, 0), (1.06, 0.09, 1.06), "dkbr").b((0, -0.74, -0.55), (0.24, 0.20, 0.06), watch).b((0, -0.74, -0.585), (0.17, 0.13, 0.03), "white")
    return a


def shoes(col="black", sole="dkbr", lace="char2", cuff=None):
    a = P3().b((0, -0.965, -0.06), (1.06, 0.07, 1.18), sole).b((0, -0.80, -0.10), (1.05, 0.28, 1.14), col).b((0, -0.72, -0.60), (0.94, 0.16, 0.20), col)
    for k in range(3):
        a.b((0, -0.66 + 0.0 * k, -0.40 + k * 0.12), (0.5, 0.04, 0.05), lace)
    if cuff:
        a.b((0, -0.56, 0), (1.07, 0.13, 1.07), cuff)
    return a


def shades(a, frame="black", y=0.13, gl="glass"):
    for s in (-1, 1):
        a.slab([(s * 0.05, y + 0.13), (s * 0.50, y + 0.16), (s * 0.54, y + 0.05), (s * 0.44, y - 0.17), (s * 0.14, y - 0.17), (s * 0.06, y - 0.02)], -0.70, -0.60, gl)
        a.b((s * 0.28, y + 0.155, -0.685), (0.50, 0.05, 0.10), frame)
        a.slab([(s * 0.14, y + 0.09), (s * 0.24, y + 0.10), (s * 0.18, y - 0.10), (s * 0.13, y - 0.10)], -0.715, -0.69, "shine")
        a.b((s * 0.615, y + 0.10, -0.24), (0.05, 0.07, 0.78), frame)
    return a.b((0, y + 0.10, -0.68), (0.16, 0.05, 0.08), frame)


def slick(col, a=None, line=True):
    """Geriye taranmış saç, yandan ayrık."""
    a = a or P3()
    a.c(0.42, 0.655, 0.64, 0.22, col).c(0.64, 0.64, 0.46, 0.13, col)
    a.b((0, 0.10, 0.44), (1.10, 0.86, 0.40), col).b((0, -0.34, 0.50), (0.94, 0.16, 0.26), col)
    for s in (-1, 1):
        a.b((s * 0.60, 0.26, 0.08), (0.16, 0.52, 0.76), col); a.b((s * 0.62, 0.02, -0.20), (0.09, 0.30, 0.16), col)                                   # favori
    for k in range(5):
        a.b((-0.36 + 0.20 * k, 0.60 + 0.05 * (k % 2), -0.44), (0.20, 0.24, 0.42), col, rx=-24)
    a.b((0.40, 0.70, -0.10), (0.035, 0.14, 0.80), "dkbr" if line else col)
    return a


def beard(a, col, n=1, must=True):
    """n 0: kirli sakal, 1: kısa, 2: gür, 3: uzun."""
    if must:
        for s in (-1, 1):
            a.b((s * 0.14, -0.155, -0.64), (0.29, 0.10 + 0.02 * n, 0.12), col, rz=-s * 12)
    if n >= 1:
        d = (0, 0.18, 0.34, 0.80)[n]
        a.c(-0.60 - d * 0.25, 0.44, 0.645, 0.22 + d * 0.25, col, cz=-0.02, sides=22)
        for s in (-1, 1):
            a.b((s * 0.57, -0.18, -0.10), (0.16, 0.60, 0.56), col)
        for k in range(5):
            x = -0.36 + 0.18 * k; h = d * (1.0 - 0.9 * abs(x)) + 0.12
            a.b((x, -0.47 - h / 2 + 0.06, -0.50 + 0.18 * abs(x)), (0.20, h, 0.24), col)
    return a


def brows(a, col, w=0.30, t=0.09, y=0.36):
    for s in (-1, 1):
        a.b((s * 0.25, y, -0.63), (w, t, 0.10), col, rz=s * 8)
    return a


def chute():
    """Sırtta paraşüt çantası, göğüste kemerler, belde para torbası."""
    a = P3().b((0, 0.05, 0.86), (1.56, 1.62, 0.66), "olive").b((0, 0.30, 1.23), (1.20, 0.80, 0.14), "olive2").b((0, -0.42, 1.22), (0.9, 0.34, 0.14), "olive2")
    for s in (-1, 1):
        a.b((s * 0.62, 0.08, -0.60), (0.19, 1.94, 0.10), "beige").b((s * 0.62, 1.04, 0), (0.19, 0.10, 1.26), "beige").b((s * 0.62, 0.36, -0.67), (0.26, 0.20, 0.07), "silver")
        a.b((s * 0.70, 0.05, 1.21), (0.12, 1.5, 0.10), "beige")
    a.b((0, 0.22, -0.655), (1.24, 0.17, 0.09), "beige").b((0, 0.22, -0.72), (0.28, 0.26, 0.07), "silver").b((-0.62, -0.12, -0.70), (0.16, 0.26, 0.10), "red")
    return a


def moneybag(big=True):
    a = P3().c(-1.75, 0.60, 0.72, 0.62, "cream", cz=-0.95, sides=16).c(-1.13, 0.72, 0.26, 0.34, "cream", cz=-0.95, sides=16).c(-0.79, 0.26, 0.42, 0.18, "cream", cz=-0.95, sides=16).c(-0.86, 0.33, 0.33, 0.10, "red", cz=-0.95, sides=16)
    for k, (x, z, r) in enumerate(((-0.12, -0.95, 20), (0.14, -1.0, -16), (0.0, -0.84, 4))):
        a.b((x, -0.50, z), (0.36, 0.24, 0.14), ("money", "money2", "money")[k], rz=r)
    a.b((0, -1.42, -1.665), (0.10, 0.52, 0.05), "money2")
    for y, x in ((-1.27, 0.03), (-1.42, 0), (-1.57, -0.03)):
        a.b((x, y, -1.67), (0.36, 0.08, 0.05), "money2")
    a.b((0, -0.72, 0), (2.10, 0.12, 1.10), "beige").b((0, -0.72, -0.70), (0.16, 0.12, 0.4), "beige")
    return a


SK = skin_of("dad")
coop_paint = suit(C["char"], C["char"], "#fbfbf7", "#17181e", SK, pin="#343845")
both = lambda f: {"Right Arm": f(), "Left Arm": f()}  # noqa: E731
legs = lambda f: {"Right Leg": f(), "Left Leg": f()}  # noqa: E731
JK = lambda: jacket("char", "char2", clip="silver", pocket="white")  # noqa: E731
coat = dict(**both(lambda: sleeve("char", watch=None)), **legs(lambda: shoes()))
build("cooper", "dad", coop_paint, dict(Torso=JK(), Head=brows(shades(slick("hair")), "hair", y=0.355), **coat))
build("cooper_jump", "dad", coop_paint, dict(Torso=[JK(), chute(), moneybag()], Head=brows(shades(slick("hair")), "hair", y=0.355), **coat))


def hawaii(part, x, y, z, n):
    if "Leg" in part:
        c = cloth("#d8c49a", x, y, z); put(c, y < 0.05, SK); put(c, y < -0.8, "#8a5a34"); return c
    c = cloth("#1f8f93", x, y, z)
    for k, (cx, cy) in enumerate(((-.7, .6), (-.2, -.1), (.5, .3), (.75, -.6), (-.55, -.75), (.1, .8), (.15, -.85), (-.95, .05), (.95, .75))):
        r, th = np.hypot(x - cx, y - cy), np.arctan2(y - cy, x - cx)
        put(c, r < 0.20 * (0.65 + 0.35 * np.cos(5 * th + k)), ("#ffd23f", "#ff7a59", "#ffffff")[k % 3]); put(c, r < 0.05, "#c8322f")
    if part == "Torso" and n[2] < -0.5:
        put(c, np.abs(x) < 0.26 * np.clip((y - 0.3) / 0.7, 0, 1), SK); put(c, (np.abs(x) < 0.012) & (y < 0.3), "#0d5f63")
    if "Arm" in part:
        put(c, y < 0.1, SK)
    return c


def lei():
    a = P3()
    for k in range(18):
        t = 2 * math.pi * k / 18
        a.b((0.62 * math.sin(t), 0.62 - 0.42 * math.cos(t) * (1 if math.cos(t) > 0 else 0.55), -0.58 if math.cos(t) > -0.3 else -0.50), (0.18, 0.18, 0.14), ("pink", "yellow", "white")[k % 3], rz=k * 25)
    return a


straw = P3().c(0.44, 1.05, 1.02, 0.07, "tan").c(0.50, 0.72, 0.60, 0.36, "tan").c(0.51, 0.735, 0.72, 0.12, "red")
build("cooper_beach", "dad", hawaii, dict(Torso=lei(), Head=brows(shades(straw), "hair", y=0.355), **legs(lambda: P3().b((0, -0.97, -0.06), (1.04, 0.07, 1.14), "brown").b((0, -0.80, -0.35), (1.05, 0.07, 0.2), "brown").b((0, -0.02, 0), (1.09, 0.12, 1.09), "beige")), **both(lambda: P3().b((0, 0.10, 0), (1.10, 0.10, 1.10), "yellow"))))
old = beard(brows(shades(slick("ghair", line=False)), "ghair", y=0.355), "ghair", 0)
robe = suit("#6b2430", "#2b2e38", "#fbfbf7", "#17181e", SK)
build("cooper_old", "dad", robe, dict(Torso=jacket("red", "dkbr", tie="black", clip="silver", btn="gold"), Head=old, **both(lambda: sleeve("dkbr", cuff="dkbr")), **legs(lambda: shoes("brown"))))


# ------------------------------------------------------------ uçuş ekibi
def stew_paint(skin):
    def fn(part, x, y, z, n):
        c = cloth("#c8322f", x, y, z)
        if part == "Torso":
            if n[2] < -0.5:
                put(c, np.abs(x) < 0.30 * np.clip((y - 0.45) / 0.55, 0, 1), "#fbfbf7"); put(c, (np.abs(x) < 0.013) & (y < 0.45), "#7a1a14")
            put(c, np.abs(y + 0.42) < 0.08, "#fbfbf7")
        elif "Arm" in part:
            put(c, y < -0.55, "#fbfbf7"); put(c, y < -0.66, skin)
        else:
            put(c, y < 0.55, skin); put(c, y < -0.70, "#1f2f5c")
        return c
    return fn


for nm, sn, hair_keep in (("stew", "mom", ("Two-Tone Clipped Messy Hair Bun",)),):
    sk = skin_of(sn)
    t = P3().slab([(-0.34, 1.02), (0, 0.72), (0.34, 1.02), (0.30, 0.86), (0, 0.56), (-0.30, 0.86)], -0.63, -0.5, "yellow").b((0.10, 0.58, -0.64), (0.24, 0.32, 0.10), "yellow", rz=24).b((-0.10, 0.56, -0.62), (0.22, 0.34, 0.08), "yellow", rz=-20).b((0, 0.70, -0.67), (0.17, 0.15, 0.10), "yellow")
    t.b((0, -0.42, 0), (2.07, 0.17, 1.08), "white").b((0, -0.42, -0.57), (0.24, 0.22, 0.06), "gold").b((-0.62, 0.40, -0.54), (0.36, 0.14, 0.07), "gold").b((-0.62, 0.40, -0.585), (0.26, 0.06, 0.03), "white")
    t.b((-0.62, 0.62, -0.54), (0.42, 0.06, 0.06), "gold").b((-0.62, 0.62, -0.57), (0.12, 0.14, 0.05), "gold")
    for y in (0.22, -0.02, -0.26):
        t.cyl(y, 0.06, 0.06, 0.06, I["gold"], cx=0.0, cz=-0.50, axis="z", sides=14)
    for k, (w, dz, y) in enumerate(((2.10, 1.10, -0.95), (2.22, 1.24, -1.15), (2.34, 1.38, -1.35))):                                                    # evaze etek
        t.b((0, y, 0), (w, 0.22, dz), "red")
    t.b((0, -1.47, 0), (2.37, 0.06, 1.41), "white")
    h = P3().c(0.72, 0.60, 0.56, 0.30, "red", cz=0.04).c(0.74, 0.615, 0.61, 0.08, "white", cz=0.04).b((0.0, 0.90, -0.56), (0.32, 0.08, 0.08), "gold").b((0, 0.90, -0.60), (0.1, 0.16, 0.06), "gold")
    for s in (-1, 1):
        h.b((s * 0.70, -0.20, -0.06), (0.08, 0.14, 0.10), "gold"); h.b((s * 0.40, 0.19, -0.62), (0.13, 0.04, 0.07), "dkbr", rz=s * 24)
    build(nm, sn, stew_paint(sk), dict(Torso=t, Head=h, **both(lambda: P3().b((0, -0.58, 0), (1.08, 0.12, 1.08), "white").b((0, -0.50, 0), (1.09, 0.05, 1.09), "gold")), **legs(lambda: P3().b((0, -0.95, -0.04), (1.05, 0.10, 1.12), "navy").b((0, -0.80, -0.42), (1.05, 0.28, 0.36), "navy").b((0, -0.80, 0.42), (1.05, 0.28, 0.22), "navy"))), keep=hair_keep)


sk = skin_of("mayor")
t = jacket("navy", "navy", tie="black", clip="gold", btn="gold")
for x in (-0.22, 0.30):
    for y in (-0.30, -0.56, -0.82):
        t.cyl(y, 0.07, 0.07, 0.07, I["gold"], cx=x, cz=-0.51, axis="z", sides=14)
t.b((-0.60, 0.42, -0.58), (0.56, 0.07, 0.06), "gold").b((-0.60, 0.42, -0.61), (0.16, 0.16, 0.05), "gold")
h = P3().c(0.44, 0.76, 0.76, 0.20, "black").c(0.62, 0.78, 1.00, 0.20, "white").c(0.82, 1.00, 0.88, 0.10, "white").b((0, 0.46, -0.84), (1.0, 0.07, 0.44), "black", rx=10).b((0, 0.60, -0.79), (0.40, 0.10, 0.07), "gold").b((0, 0.68, -0.86), (0.18, 0.24, 0.08), "gold")
for s in (-1, 1):
    h.cyl(0.02, 0.24, 0.24, 0.0, I["black"], cx=s * 0.66, cz=0, axis="z") if False else h.b((s * 0.68, 0.02, 0.02), (0.18, 0.42, 0.40), "black")
    h.b((s * 0.74, 0.02, 0.02), (0.10, 0.28, 0.26), "silver")
h.b((0.52, -0.22, -0.44), (0.06, 0.06, 0.62), "black", ry=-36).b((0.28, -0.24, -0.70), (0.16, 0.10, 0.10), "black")
beard(h, "ghair", 0); brows(h, "ghair")
build("captain", "mayor", suit("#1f2f5c", "#1f2f5c", "#fbfbf7", "#17181e", sk), dict(Torso=t, Head=h, **both(lambda: sleeve("gold", shoulder=("navy", "gold", 4))), **legs(lambda: shoes())))

# ------------------------------------------------------------ gişe memuru
sk = skin_of("nora")
t = jacket("orange", "brown", tie=None, btn="gold", vent=False).b((0.60, 0.40, -0.57), (0.40, 0.17, 0.07), "white").b((0, 0.80, -0.62), (0.5, 0.18, 0.1), "yellow")
build("clerk", "nora", suit("#e8892f", "#6b4428", "#fbfbf7", "#ffd23f", sk), dict(Torso=t, **both(lambda: sleeve("brown"))), keep=KEEP("nora"))

# ------------------------------------------------------------ ajan Kubo: 1971, bir yıl, dokuz yıl, 2016
KS = "#EDBF99"


def fbi(shirt="#fbfbf7", trouser="#2f3a55"):
    """Gömlek + askılık + rozet: ceketsiz ajan; turuncu kravat Kubo'nun rengi."""
    def fn(part, x, y, z, n):
        if part == "Torso":
            c = cloth(shirt, x, y, z); put(c, y < -0.86, trouser)
            if n[2] < -0.5:
                put(c, np.abs(x) < 0.012, "#c9c5b8"); put(c, (np.abs(np.abs(x) - 0.55) < 0.19) & (np.abs(y - 0.40) < 0.012), "#c9c5b8")
            return c
        if "Arm" in part:
            c = cloth(shirt, x, y, z); put(c, y < -0.18, KS); return c
        c = cloth(trouser, x, y, z); put(c, y < -0.70, "#17181e")
        if abs(n[2]) > 0.5:
            c[np.abs(x) < 0.02] *= 1.4
        return c
    return fn


def fbi_torso(loose=False, vest=None):
    a = P3()
    for s in (-1, 1):
        a.slab([(s * 0.03, 0.80), (s * 0.30, 1.03), (s * 0.40, 0.84), (s * 0.20, 0.62)], -0.62, -0.5, "white")
        a.b((s * 0.60, 0.12, -0.54), (0.15, 1.80, 0.08), "brown").b((s * 0.60, 1.03, 0), (0.15, 0.08, 1.16), "brown").b((s * 0.60, 0.12, 0.54), (0.15, 1.80, 0.08), "brown")
        a.b((s * 0.60, -0.62, -0.60), (0.20, 0.13, 0.05), "gold")
    y0 = 0.70 if loose else 0.84
    a.slab([(-0.11, y0 + 0.09), (0.11, y0 + 0.09), (0.07, y0 - 0.10), (-0.07, y0 - 0.10)], -0.68, -0.52, "orange")
    x = 0.10 if loose else 0.0
    a.slab([(-0.065, y0 - 0.1), (0.065, y0 - 0.1), (0.15 + x, -0.32), (x, -0.48), (-0.15 + x, -0.32)], -0.61, -0.51, "orange")
    if not loose:
        a.b((0, 0.16, -0.63), (0.28, 0.05, 0.05), "gold")
    a.b((0, -0.90, 0), (2.07, 0.17, 1.07), "dkbr").b((0, -0.90, -0.56), (0.30, 0.21, 0.07), "gold")
    a.b((-0.62, -0.72, -0.60), (0.34, 0.42, 0.09), "black").slab([(-0.62 + 0.15 * math.cos(math.radians(90 + k * 36)) * (1 if k % 2 == 0 else 0.5), -0.70 + 0.16 * math.sin(math.radians(90 + k * 36)) * (1 if k % 2 == 0 else 0.5)) for k in range(10)], -0.69, -0.63, "gold")
    a.b((0.93, 0.02, 0.04), (0.34, 0.62, 0.50), "brown").b((0.62, 0.62, 0.0), (0.02, 0.02, 0.02), "brown")
    a.b((0.60, 0.30, -0.56), (0.30, 0.34, 0.06), "white").b((0.60, 0.42, -0.60), (0.05, 0.36, 0.05), "blue").b((0.70, 0.42, -0.60), (0.05, 0.32, 0.05), "red")
    if vest:
        for s in (-1, 1):
            a.slab([(s * 0.12, -0.80), (s * 0.40, 0.95), (s * 0.86, 0.98), (s * 1.0, 0.7), (s * 1.02, -0.98), (s * 0.12, -0.98)], -0.72, -0.5, vest)
        a.b((0, 0, 0.60), (2.04, 1.96, 0.22), vest)
        for s in (-1, 1):
            a.b((s * 1.02, 0, 0), (0.12, 1.96, 1.2), vest)
        for y in (-0.1, -0.42, -0.74):
            a.cyl(y, 0.06, 0.06, 0.05, I["gold"], cx=0.20, cz=-0.72, axis="z", sides=12)
    return a


def fedora(col="char", band="orange"):
    """Kulaklık bandının üstüne oturur."""
    return P3().c(0.60, 1.06, 1.09, 0.07, col).c(0.67, 0.78, 0.64, 0.50, col).c(0.68, 0.795, 0.77, 0.15, band).b((0, 1.16, 0), (0.20, 0.06, 0.9), "black")


roll = lambda w=None: P3().b((0, -0.14, 0), (1.12, 0.22, 1.12), "white").b((0, -0.24, 0), (1.09, 0.06, 1.09), "cream") if not w else P3().b((0, -0.14, 0), (1.12, 0.22, 1.12), "white").b((0, -0.70, 0), (1.06, 0.10, 1.06), "dkbr").b((0, -0.70, -0.55), (0.26, 0.24, 0.07), "gold")  # noqa: E731
arms = lambda: {"Right Arm": roll(), "Left Arm": roll(True)}  # noqa: E731
HP = ("Kubo Headphones",)
build("kubo_fbi", "kubo", fbi(), dict(Torso=fbi_torso(), Head=fedora(), **arms(), **legs(lambda: shoes())), keep=HP)
build("kubo_fbi1", "kubo", fbi(), dict(Torso=fbi_torso(True), Head=beard(brows(fedora(), "brown"), "brown", 1), **arms(), **legs(lambda: shoes())), keep=HP)
build("kubo_fbi9", "kubo", fbi("#e6dcc0"), dict(Torso=fbi_torso(True), Head=beard(brows(P3(), "brown", t=0.12), "brown", 3), **arms(), **legs(lambda: shoes())), keep=HP)
gl = P3()
for s in (-1, 1):
    for dx, dy, w, hh in ((0, .16, .40, .05), (0, -.16, .40, .05), (.2, 0, .05, .36), (-.2, 0, .05, .36)):
        gl.b((s * 0.26 + dx, 0.10 + dy, -0.68), (w, hh, 0.06), "gold")
    gl.b((s * 0.62, 0.16, -0.26), (0.04, 0.05, 0.80), "gold")
gl.b((0, 0.13, -0.68), (0.12, 0.05, 0.05), "gold")
for s in (-1, 1):
    gl.b((s * 0.58, 0.10, 0.30), (0.20, 0.34, 0.52), "white")
beard(brows(gl, "white", t=0.13, y=0.39), "white", 3)
build("kubo_old", "kubo", fbi("#e6dcc0", "#5a5148"), dict(Torso=fbi_torso(True, vest="olive2"), Head=gl, **arms(), **legs(lambda: shoes("brown"))), keep=HP)

# ------------------------------------------------------------ kumdaki çocuk, yolcular
sk = skin_of("theo")


def overalls(part, x, y, z, n):
    c = cloth("#f2c037", x, y, z)
    if part == "Torso":
        for k in range(5):
            put(c, np.abs(y - 0.9 + 0.4 * k) < 0.09, "#fbfbf7")
        put(c, y < -0.25, "#3c6eb4")
    elif "Arm" in part:
        put(c, np.abs(y - 0.55) < 0.09, "#fbfbf7"); put(c, y < 0.2, sk)
    else:
        c = cloth("#3c6eb4", x, y, z); put(c, y < -0.35, "#c8322f")
    return c


t = P3().b((0, 0.10, -0.55), (1.10, 0.80, 0.12), "blue").b((0, 0.08, -0.63), (0.56, 0.36, 0.06), "blue").b((0, -0.28, 0), (2.08, 0.10, 1.08), "blue")
for s in (-1, 1):
    t.b((s * 0.48, 0.72, -0.56), (0.20, 0.62, 0.09), "blue").b((s * 0.48, 1.03, 0), (0.20, 0.08, 1.2), "blue").b((s * 0.48, 0.44, -0.63), (0.17, 0.17, 0.05), "gold").b((s * 0.48, 0.3, 0.55), (0.20, 1.44, 0.09), "blue")
h = P3().c(0.40, 0.95, 0.72, 0.20, "blue").c(0.58, 0.70, 0.60, 0.30, "blue").c(0.58, 0.715, 0.69, 0.10, "yellow")
build("kid71", "theo", overalls, dict(Torso=t, Head=h, **legs(lambda: P3().b((0, -0.36, 0), (1.10, 0.12, 1.10), "white").b((0, -0.95, -0.05), (1.07, 0.10, 1.14), "white").b((0, -0.72, -0.08), (1.05, 0.40, 1.10), "red"))))
for nm, sn, c1, c2, l1 in (("pax_a", "gary", "#7a8f4a", "#6b4428", "olive2"), ("pax_b", "ben", "#b5552f", "#3b3f4c", "brown"), ("pax_c", "grandma", "#7a5a9a", "#5a4a6a", "steel")):
    sk = skin_of(sn)
    build(nm, sn, suit(c1, c2, "#efe6d0", "#d9a441", sk), dict(Torso=jacket(l1, l1, shirt="cream", tie=None if nm == "pax_c" else "yellow"), **both(lambda: sleeve(l1, cuff="cream")), **legs(lambda: shoes("brown"))), keep=KEEP(sn))
print("1971 karakterleri hazır")
