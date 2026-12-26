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


def ears(pts):
    """Saat yönünün tersindeki çokgeni üst üste binmeyen üçgenlere böler (kulak kesme)."""
    cr = lambda a, b, c: (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])  # noqa: E731
    P, out = list(pts), []
    while len(P) > 3:
        for i in range(len(P)):
            a, b, c = P[i - 1], P[i], P[(i + 1) % len(P)]
            if cr(a, b, c) > 1e-9 and not any(min(cr(a, b, q), cr(b, c, q), cr(c, a, q)) >= -1e-9 for q in P if q not in (a, b, c)):
                out.append((a, b, c)); P.pop(i); break
        else:
            break
    return out + [tuple(P)]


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
        for t in ears(pts):                                                    # içbükey çokgen yelpaze bölünürse kendi üstüne katlanır ve titrer
            self._face([(x, y, z0) for x, y in t[::-1]], (0, 0, -1), I[col]); self._face([(x, y, z1) for x, y in t], (0, 0, 1), I[col])
        for a, b in zip(pts, pts[1:] + pts[:1]):
            n = (b[1] - a[1], a[0] - b[0], 0); L = math.hypot(n[0], n[1]) or 1
            self._face([(a[0], a[1], z0), (b[0], b[1], z0), (b[0], b[1], z1), (a[0], a[1], z1)], (n[0] / L, n[1] / L, 0), I[col])
        return self

    def c(self, y, r0, r1, h, col, **k):
        return self.cyl(y, r0, r1, h, I[col], **k)


LIMIT = {"Right Arm": (-0.497, 9), "Left Arm": (-9, 0.497), "Right Leg": (-0.497, 9), "Left Leg": (-9, 0.497)}


def fit(part, acc):
    """İç içe geçmeyi önler: kol/bacak parçası gövdeye ve öbür bacağa, gövde parçası kolun içine giremez."""
    for v in acc.V:
        if part in LIMIT:
            v[0] = min(max(v[0], LIMIT[part][0]), LIMIT[part][1])
        elif part == "Torso" and v[1] > -1.0:
            v[0] = min(max(v[0], -0.994), 0.994)
    return acc


def faces(name, top=None, tint=None):
    """Karaktere özel yüz seti. top: bu orana kadar (üstten) çizim silinir (gözlük/kaş parçasıyla çakışmasın). tint: (y0, y1, renk) kaş rengi."""
    d = os.path.join(A, name); os.makedirs(os.path.join(d, "faces"), exist_ok=True)
    own = os.path.join(d, "faces"); com = os.path.join(A, "..", "generated", "faces")
    files = {f: os.path.join(own if os.path.exists(os.path.join(own, f)) else com, f) for f in set(os.listdir(com)) | set(os.listdir(own)) if f.endswith(".png")}
    files["../face.png"] = os.path.join(d, "face.png")
    for f, src_ in files.items():
        im = np.array(Image.open(src_).convert("RGBA")); H = im.shape[0]
        if top:
            im[:int(H * top), :, 3] = 0
        if tint:
            y0, y1, c = tint; a = im[int(H * y0):int(H * y1)]; m = a[..., :3].max(-1) < 90; a[m, :3] = c
        Image.fromarray(im).save(os.path.join(own, f))


def build(name, srcn, painter, parts, keep=()):
    make(name, srcn, painter, None, keep)
    jp = os.path.join(A, name, "avatar.json")
    d = json.load(open(jp))
    for i, (part, acc) in enumerate(parts.items()):
        acc = [acc] if not isinstance(acc, list) else acc
        for j, a in enumerate(acc):
            fit(part, a)
            d["accessories"].append(dict(id=910000 + sum(map(ord, name)) * 20 + i * 4 + j, name="%s %s %d" % (name, part, j), part=part, texture="acc_%s.png" % name, tint=[1.0, 1.0, 1.0], **a.dump()))
    json.dump(d, open(jp, "w"))


# ------------------------------------------------------------ ortak parçalar
_suit = suit


def suit(main, *a, pin=None, **k):
    """Ceket dokusu: çizili düğme, mendil ve yaka kenarı silinir; bunların hepsi artık gerçek parça (çift görünmesin)."""
    f = _suit(main, *a, pin=pin, **k)

    def fn(part, x, y, z, n):
        c = f(part, x, y, z, n)
        if part == "Torso" and n[2] < -0.5:
            b = cloth(main, x, y, z)
            if pin:
                put(b, (np.abs((x * 7) % 1 - 0.5) < 0.045), pin)
            m = np.abs(x) >= 0.46 * np.clip((y + 0.25) / 1.25, 0, 1); c[m] = b[m]
        return c
    return fn


def jacket(col, lap, shirt="white", tie="black", clip=None, btn="black", pocket=None, flaps=True, btns=((0.0, -0.40), (0.0, -0.68))):
    """Katman derinlikleri (z): yaka -0.55, kravat -0.575, gömlek yakası -0.60, düğüm -0.625. Hiçbiri aynı düzlemde değil."""
    a = P3()
    for s in (-1, 1):
        a.slab([(s * 0.06, -0.24), (s * 0.34, 0.93), (s * 0.60, 0.93), (s * 0.66, 0.60), (s * 0.50, 0.52), (s * 0.56, 0.42)], -0.55, -0.49, lap)
        a.slab([(s * 0.07, 0.76), (s * 0.30, 0.92), (s * 0.36, 0.78), (s * 0.20, 0.58)], -0.60, -0.49, shirt)
        if flaps:
            a.b((s * 0.62, -0.50, -0.52), (0.46, 0.13, 0.07), lap)
    a.b((0, -0.94, 0), (1.98, 0.10, 1.05), col).b((0, -0.58, 0.505), (0.04, 0.62, 0.03), lap)
    for x, y in btns:
        a.cyl(y, 0.055, 0.055, 0.05, I[btn], cx=x, cz=-0.50, axis="z", sides=14)
    if tie:
        a.slab([(-0.055, 0.68), (0.055, 0.68), (0.12, -0.04), (0, -0.17), (-0.12, -0.04)], -0.575, -0.49, tie)
        a.slab([(-0.10, 0.84), (0.10, 0.84), (0.065, 0.64), (-0.065, 0.64)], -0.625, -0.49, tie)
        if clip:
            a.b((0, 0.24, -0.585), (0.22, 0.045, 0.03), clip)
    if pocket:
        a.slab([(-0.86, 0.12), (-0.60, 0.12), (-0.60, 0.17), (-0.66, 0.26), (-0.73, 0.18), (-0.80, 0.26), (-0.86, 0.18)], -0.54, -0.49, pocket)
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


def shades(a, frame="black", y=0.12, gl="glass"):
    """Tek çizgide güneş gözlüğü: iki cam, tek üst çerçeve, yanlarda ince sap."""
    for s in (-1, 1):
        a.slab([(s * 0.05, y + 0.14), (s * 0.51, y + 0.14), (s * 0.49, y - 0.10), (s * 0.40, y - 0.19), (s * 0.16, y - 0.19), (s * 0.07, y - 0.09)], -0.68, -0.50, gl)
        a.slab([(s * 0.28 + 0.05, y + 0.08), (s * 0.28 + 0.11, y + 0.08), (s * 0.28 - 0.03, y - 0.12), (s * 0.28 - 0.09, y - 0.12)], -0.69, -0.67, "shine")
        a.b((s * 0.62, y + 0.12, -0.28), (0.04, 0.07, 0.72), frame)
    return a.b((0, y + 0.145, -0.60), (1.28, 0.07, 0.20), frame)


def slick(col, a=None, line=True):
    """Geriye taranmış düzgün saç: kapak, ense ve tek parça ön tutam."""
    a = a or P3()
    a.c(0.44, 0.665, 0.655, 0.18, col).c(0.62, 0.655, 0.44, 0.15, col)
    a.b((0, 0.06, 0.46), (1.02, 0.80, 0.38), col)
    for s in (-1, 1):
        a.b((s * 0.61, 0.16, 0.14), (0.12, 0.58, 0.50), col)
    a.slab([(-0.52, 0.45), (0.52, 0.45), (0.50, 0.66), (0.30, 0.78), (-0.36, 0.80), (-0.52, 0.64)], -0.69, -0.20, col)
    return a


def beard(a, col, n=1, must=True):
    """n 0: yalnız bıyık, 1: kısa, 3: uzun. Uzun sakal yakanın ve kravatın ÖNÜNDE tek parça durur, içine girmez."""
    if must:
        a.slab([(-0.34, -0.20), (-0.24, -0.11), (-0.05, -0.05), (0.05, -0.05), (0.24, -0.11), (0.34, -0.20), (0.22, -0.20), (0.0, -0.15), (-0.22, -0.20)][::1], -0.69, -0.45, col) if False else [a.slab([(s * 0.0, -0.05), (s * 0.24, -0.10), (s * 0.35, -0.21), (s * 0.20, -0.19), (s * 0.0, -0.16)], -0.69, -0.45, col) for s in (-1, 1)]
    if n >= 1:
        a.c(-0.56, 0.60, 0.645, 0.24, col, sides=28)
        y = {1: -0.66, 2: -0.82, 3: -1.02}[n]
        a.slab([(-0.44, -0.34), (0.44, -0.34), (0.44, -0.50), (0.30, y + 0.14), (0.12, y), (-0.12, y), (-0.30, y + 0.14), (-0.44, -0.50)], -0.80, -0.645 if n > 1 else -0.40, col)
    return a


def brows(a, col, w=0.30, t=0.07, y=0.385):
    for s in (-1, 1):
        a.b((s * 0.26, y, -0.60), (w, t, 0.10), col, rz=s * 6)
    return a


def chute():
    """Sırtta paraşüt çantası; kemerler omzun dış yanından iner, yakaya ve başa değmez."""
    a = P3().b((0, 0.05, 0.84), (1.50, 1.56, 0.62), "olive").b((0, 0.32, 1.20), (1.16, 0.74, 0.12), "olive2").b((0, -0.40, 1.20), (0.9, 0.34, 0.12), "olive2")
    for s in (-1, 1):
        a.b((s * 0.80, 0.04, -0.555), (0.17, 1.96, 0.09), "beige").b((s * 0.80, 1.035, 0), (0.17, 0.07, 1.20), "beige").b((s * 0.80, 0.04, 0.545), (0.17, 1.96, 0.07), "beige")
        a.b((s * 0.80, 0.46, -0.61), (0.23, 0.17, 0.05), "silver")
    a.b((0, 0.06, -0.63), (1.44, 0.14, 0.06), "beige").b((0, 0.06, -0.675), (0.26, 0.22, 0.05), "silver").b((-0.80, -0.22, -0.625), (0.13, 0.24, 0.06), "red")
    return a


def moneybag(big=True):
    """Para torbası gövdenin tamamen önünde asılı durur."""
    z = -1.24
    a = P3().c(-1.24, 0.46, 0.58, 0.50, "cream", cz=z, sides=20).c(-0.74, 0.58, 0.24, 0.28, "cream", cz=z, sides=20).c(-0.46, 0.28, 0.28, 0.09, "red", cz=z, sides=20).c(-0.37, 0.24, 0.36, 0.14, "cream", cz=z, sides=20)
    for x, dz, q, k in ((-0.13, 0.06, 14, "money"), (0.13, 0.0, -12, "money2"), (0.0, -0.10, 2, "money")):
        a.b((x, -0.20, z + dz), (0.24, 0.26, 0.07), k, rz=q)
    f = z - 0.585                                                              # $ (karakterin +x yönü izleyicinin solu)
    for y in (-0.70, -0.86, -1.02):
        a.b((0, y, f), (0.32, 0.065, 0.10), "money2")
    a.b((0.13, -0.78, f), (0.065, 0.20, 0.098), "money2").b((-0.13, -0.94, f), (0.065, 0.20, 0.098), "money2").b((0, -0.86, f - 0.003), (0.055, 0.50, 0.094), "money2")
    return a.b((0, -0.72, 0), (1.98, 0.12, 1.07), "beige").b((0, -0.72, -0.62), (0.18, 0.10, 0.20), "beige")


SK = skin_of("dad")
coop_paint = suit(C["char"], C["char"], "#fbfbf7", "#17181e", SK, pin="#343845")
both = lambda f: {"Right Arm": f(), "Left Arm": f()}  # noqa: E731
legs = lambda f: {"Right Leg": f(), "Left Leg": f()}  # noqa: E731
JK = lambda: jacket("char", "char2", clip="silver", pocket="white")  # noqa: E731
coat = dict(**both(lambda: sleeve("char", watch=None)), **legs(lambda: shoes()))
build("cooper", "dad", coop_paint, dict(Torso=JK(), Head=brows(shades(slick("hair")), "hair"), **coat))
build("cooper_jump", "dad", coop_paint, dict(Torso=[jacket("char", "char2", flaps=False, btns=((0.0, -0.40),)), chute(), moneybag()], Head=brows(shades(slick("hair")), "hair"), **coat))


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
    for k in range(15):
        t = math.radians(-90 + 180 * k / 14)
        a.b((0.60 * math.sin(t), 0.90 - 0.74 * math.cos(t), -0.545), (0.125, 0.125, 0.09), ("pink", "yellow", "white")[k % 3], rz=math.degrees(t) * 0.8)
    return a


straw = P3().c(0.44, 1.05, 1.02, 0.07, "tan").c(0.50, 0.72, 0.60, 0.36, "tan").c(0.51, 0.735, 0.72, 0.12, "red")
build("cooper_beach", "dad", hawaii, dict(Torso=lei(), Head=shades(straw.c(0.34, 0.625, 0.625, 0.12, "hair")), **legs(lambda: P3().b((0, -0.97, -0.06), (1.04, 0.07, 1.14), "brown").b((0, -0.80, -0.35), (1.05, 0.07, 0.2), "brown").b((0, -0.02, 0), (1.09, 0.12, 1.09), "beige")), **both(lambda: P3().b((0, 0.10, 0), (1.10, 0.10, 1.10), "yellow"))))
old = beard(brows(shades(slick("ghair", line=False)), "ghair"), "ghair", 0)
robe = suit("#6b2430", "#2b2e38", "#fbfbf7", "#17181e", SK)
build("cooper_old", "dad", robe, dict(Torso=jacket("red", "dkbr", tie="black", clip="silver", btn="gold", pocket="white"), Head=old, **both(lambda: sleeve("dkbr", cuff="dkbr")), **legs(lambda: shoes("brown"))))


for _n in ("cooper", "cooper_jump", "cooper_beach", "cooper_old"):
    faces(_n, top=0.64)                                                         # gözler gözlüğün arkasında: çizimi kaldır, taşmasın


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
    t = P3().slab([(-0.10, 0.80), (0.10, 0.80), (0.08, 0.64), (-0.08, 0.64)], -0.64, -0.49, "yellow")                                                 # fular: düğüm, iki yaka, iki uç
    for q in (-1, 1):
        t.slab([(q * 0.09, 0.80), (q * 0.40, 0.93), (q * 0.36, 0.76), (q * 0.09, 0.66)], -0.59, -0.49, "yellow")
        t.slab([(q * 0.01, 0.66), (q * 0.09, 0.66), (q * 0.22, 0.36), (q * 0.06, 0.32)], -0.56 - 0.015 * (q > 0), -0.49, "yellow")
    t.b((0, -0.42, 0), (1.98, 0.15, 1.07), "white").b((0, -0.42, -0.555), (0.24, 0.21, 0.05), "gold").b((-0.64, 0.28, -0.52), (0.36, 0.13, 0.05), "gold").b((-0.64, 0.28, -0.55), (0.28, 0.07, 0.02), "white")
    t.b((-0.64, 0.54, -0.52), (0.40, 0.05, 0.04), "gold").b((-0.64, 0.54, -0.535), (0.11, 0.13, 0.04), "gold")
    for y in (0.18, -0.04, -0.24):
        t.cyl(y, 0.06, 0.06, 0.06, I["gold"], cx=0.0, cz=-0.50, axis="z", sides=14)
    for k, (w, dz, y) in enumerate(((2.06, 1.08, -1.11), (2.18, 1.20, -1.30), (2.30, 1.32, -1.49))):                                                    # evaze etek
        t.b((0, y, 0), (w, 0.19, dz), "red")
    t.b((0, -1.61, 0), (2.33, 0.05, 1.35), "white")
    h = P3().c(0.72, 0.60, 0.56, 0.30, "red", cz=0.04).c(0.74, 0.615, 0.61, 0.08, "white", cz=0.04).b((0.0, 0.90, -0.56), (0.32, 0.08, 0.08), "gold").b((0, 0.90, -0.60), (0.1, 0.16, 0.06), "gold")
    build(nm, sn, stew_paint(sk), dict(Torso=t, Head=h, **both(lambda: P3().b((0, -0.58, 0), (1.08, 0.12, 1.08), "white").b((0, -0.50, 0), (1.09, 0.05, 1.09), "gold")), **legs(lambda: P3().b((0, -0.95, -0.04), (1.05, 0.10, 1.12), "navy").b((0, -0.80, -0.42), (1.05, 0.28, 0.36), "navy").b((0, -0.80, 0.42), (1.05, 0.28, 0.22), "navy"))), keep=hair_keep)


sk = skin_of("mayor")
t = jacket("navy", "char2", tie="black", clip="gold", btn="gold", flaps=False, btns=[(x, y) for x in (-0.24, 0.24) for y in (-0.32, -0.54, -0.76)])
t.b((-0.68, 0.22, -0.52), (0.48, 0.06, 0.05), "gold").b((-0.68, 0.22, -0.54), (0.14, 0.14, 0.04), "gold")
h = P3().c(0.44, 0.76, 0.76, 0.20, "black").c(0.62, 0.78, 1.00, 0.20, "white").c(0.82, 1.00, 0.88, 0.10, "white").b((0, 0.46, -0.84), (1.0, 0.07, 0.44), "black", rx=10).b((0, 0.60, -0.79), (0.40, 0.10, 0.07), "gold").b((0, 0.68, -0.86), (0.18, 0.24, 0.08), "gold")
for s in (-1, 1):
    h.cyl(0.02, 0.24, 0.24, 0.0, I["black"], cx=s * 0.66, cz=0, axis="z") if False else h.b((s * 0.68, 0.02, 0.02), (0.18, 0.42, 0.40), "black")
    h.b((s * 0.74, 0.02, 0.02), (0.10, 0.28, 0.26), "silver")
beard(h, "ghair", 0); brows(h, "ghair", y=0.34)
build("captain", "mayor", suit("#1f2f5c", "#1f2f5c", "#fbfbf7", "#17181e", sk), dict(Torso=t, Head=h, **both(lambda: sleeve("gold", shoulder=("navy", "gold", 4))), **legs(lambda: shoes())))

# ------------------------------------------------------------ gişe memuru
sk = skin_of("nora")
t = jacket("orange", "brown", tie="yellow", btn="gold").b((0.68, 0.10, -0.52), (0.38, 0.15, 0.05), "white")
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
    y0 = 0.80 if loose else 0.84
    x = 0.07 if loose else 0.0
    a.slab([(-0.06, y0 - 0.16), (0.06, y0 - 0.16), (0.14 + x, -0.30), (x, -0.45), (-0.14 + x, -0.30)], -0.56, -0.49, "orange")
    a.slab([(-0.10, y0), (0.10, y0), (0.065, y0 - 0.20), (-0.065, y0 - 0.20)], -0.62, -0.49, "orange")
    for s in (-1, 1):
        a.slab([(s * 0.09, 0.76), (s * 0.32, 0.92), (s * 0.40, 0.78), (s * 0.22, 0.57)], -0.59, -0.49, "white")
    a.b((0, -0.90, 0), (1.98, 0.16, 1.06), "dkbr").b((0, -0.90, -0.55), (0.28, 0.20, 0.05), "gold")
    if vest:                                                                   # yelek: askı ve rozet altta kalır, hiç konmaz
        for s in (-1, 1):
            a.slab([(s * 0.10, -0.78), (s * 0.46, 0.95), (s * 0.98, 0.95), (s * 0.98, -0.97), (s * 0.20, -0.97)], -0.64, -0.49, vest)
        a.b((0, 0, 0.55), (1.98, 1.94, 0.12), vest)
        for y in (-0.36, -0.58, -0.78):
            a.cyl(y, 0.05, 0.05, 0.05, I["gold"], cx=-0.24, cz=-0.635, axis="z", sides=12)
        return a
    for s in (-1, 1):
        a.b((s * 0.80, 0.08, -0.52), (0.14, 1.80, 0.06), "brown").b((s * 0.80, 1.03, 0), (0.14, 0.06, 1.10), "brown").b((s * 0.80, 0.08, 0.52), (0.14, 1.80, 0.06), "brown")
        a.b((s * 0.80, -0.68, -0.56), (0.19, 0.13, 0.04), "gold")
    if not loose:
        a.b((0, 0.16, -0.57), (0.26, 0.05, 0.03), "gold")
    a.b((-0.46, -0.70, -0.525), (0.32, 0.36, 0.07), "black").slab([(-0.46 + 0.14 * math.cos(math.radians(90 + k * 36)) * (1 if k % 2 == 0 else 0.5), -0.70 + 0.15 * math.sin(math.radians(90 + k * 36)) * (1 if k % 2 == 0 else 0.5)) for k in range(10)], -0.585, -0.555, "gold")
    a.b((0.52, 0.24, -0.52), (0.28, 0.28, 0.05), "cream").b((0.47, 0.41, -0.515), (0.05, 0.14, 0.035), "blue").b((0.57, 0.40, -0.515), (0.05, 0.12, 0.035), "red")
    return a


def fedora(col="char", band="orange"):
    """Kulaklık bandının üstüne oturur."""
    return P3().c(0.60, 1.06, 1.09, 0.07, col).c(0.67, 0.78, 0.64, 0.50, col).c(0.68, 0.795, 0.77, 0.15, band)


roll = lambda w=None: P3().b((0, -0.14, 0), (1.12, 0.22, 1.12), "white").b((0, -0.24, 0), (1.09, 0.06, 1.09), "cream") if not w else P3().b((0, -0.14, 0), (1.12, 0.22, 1.12), "white").b((0, -0.70, 0), (1.06, 0.10, 1.06), "dkbr").b((0, -0.70, -0.55), (0.26, 0.24, 0.07), "gold")  # noqa: E731
arms = lambda: {"Right Arm": roll(), "Left Arm": roll(True)}  # noqa: E731
HP = ("Kubo Headphones",)
build("kubo_fbi", "kubo", fbi(), dict(Torso=fbi_torso(), Head=fedora(), **arms(), **legs(lambda: shoes())), keep=HP)
build("kubo_fbi1", "kubo", fbi(), dict(Torso=fbi_torso(True), Head=beard(fedora(), "brown", 1), **arms(), **legs(lambda: shoes())), keep=HP)
build("kubo_fbi9", "kubo", fbi("#e6dcc0"), dict(Torso=fbi_torso(True), Head=beard(P3(), "brown", 3), **arms(), **legs(lambda: shoes())), keep=HP)
gl = P3()
for s in (-1, 1):
    for dx, dy, w, hh in ((0, .15, .36, .04), (0, -.15, .36, .04), (.16, 0, .04, .28), (-.16, 0, .04, .28)):
        gl.b((s * 0.215 + dx, 0.07 + dy, -0.66), (w, hh, 0.05), "gold")
    gl.slab([(s * 0.38, 0.16), (s * 0.62, 0.16), (s * 0.62, 0.20), (s * 0.38, 0.20)], -0.66, -0.62, "gold")
    gl.b((s * 0.62, 0.18, -0.30), (0.04, 0.04, 0.66), "gold")
gl.b((0, 0.12, -0.66), (0.10, 0.04, 0.045), "gold")
beard(gl, "white", 3)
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


t = P3().b((0, 0.08, -0.53), (1.30, 0.72, 0.08), "blue").b((0, 0.04, -0.58), (0.56, 0.34, 0.05), "steel").b((0, -0.30, 0), (1.98, 0.10, 1.05), "blue")
for s in (-1, 1):
    t.b((s * 0.78, 0.68, -0.52), (0.17, 0.68, 0.06), "blue").b((s * 0.72, 0.36, -0.52), (0.29, 0.14, 0.055), "blue").b((s * 0.78, 1.03, 0), (0.17, 0.06, 1.10), "blue").b((s * 0.78, 0.36, -0.565), (0.13, 0.13, 0.04), "gold").b((s * 0.78, 0.36, 0.52), (0.17, 1.30, 0.06), "blue")
h = P3().c(0.40, 0.95, 0.72, 0.20, "blue").c(0.58, 0.70, 0.60, 0.30, "blue").c(0.58, 0.715, 0.69, 0.10, "yellow")
build("kid71", "theo", overalls, dict(Torso=t, Head=h, **legs(lambda: P3().b((0, -0.36, 0), (1.10, 0.12, 1.10), "white").b((0, -0.95, -0.05), (1.07, 0.10, 1.14), "white").b((0, -0.72, -0.08), (1.05, 0.40, 1.10), "red"))))
for nm, sn, c1, c2, l1 in (("pax_a", "gary", "#7a8f4a", "#6b4428", "olive2"), ("pax_b", "ben", "#b5552f", "#3b3f4c", "brown"), ("pax_c", "grandma", "#7a5a9a", "#5a4a6a", "steel")):
    sk = skin_of(sn)
    build(nm, sn, suit(c1, c2, "#efe6d0", "#d9a441", sk), dict(Torso=jacket(l1, l1, shirt="cream", tie=None if nm == "pax_c" else "yellow"), **both(lambda: sleeve(l1, cuff="cream")), **legs(lambda: shoes("brown"))), keep=KEEP(sn))
faces("captain", top=0.30)
print("1971 karakterleri hazır")
