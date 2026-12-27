"""Kubo'nun yeni görünüşleri: sakin ana renk + tek vurgu, gerçek 3D giysi parçaları, saç ve kulaklık.
Kullanım (motor kökünde): python make_kubo_looks.py"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
src71 = open(os.path.join(HERE, "make_costumes_1971.py")).read()
exec(src71[:src71.index('\nSK = skin_of("dad")')])                                # P3, fit, faces, build
C.update(oat="#e6dac2", oat2="#cfc0a3", oat3="#b7a688", coco="#6a5341", coco2="#54412f", terra="#bf5f3a", wine="#74283a", wine2="#5a1c2b", bone="#ece4d4", bone2="#d3c8b3",
         ash="#8f8d8a", ash2="#75736f", ink="#2c2e35", ink2="#3d4049", rust="#c0622f", rust2="#a04e22", sand="#b9a78a", sand2="#9d8b6f", denim="#58738f", denim2="#465d76", sher="#efe7d8",
         must="#c8963a", must2="#a97b2a", sole="#f4f1ea", gum="#b98a5a", steel2="#b9bec7", dkhair="#5a3a28")
PAL = list(C.values()); I = {k: i for i, k in enumerate(C)}
SK = skin_of("kubo")
hx = lambda k: C[k]  # noqa: E731


def cloth(base, x, y, z, amt=0.06):
    """Desensiz kumaş: yalnız alta doğru hafif gölge (kareli doku uzaktan titriyordu)."""
    return rgb(base) * (1 + amt * y)[:, None]


def folds(c, x, y, z, part):
    """Kumaş kıvrımı: dirsek, diz ve bel çevresinde yumuşak koyu çizgiler, alt kenara doğru gölge."""
    s = np.zeros(len(x))
    ctr = {"Torso": (-0.55, 0.35)}.get(part, (0.0, 0.45) if "Arm" in part else (0.05, 0.4))
    w = np.exp(-((y - ctr[0]) / ctr[1]) ** 2)
    for f, p, a in ((9, 0.0, 2.4), (13, 1.7, -3.1), (17, 0.6, 1.8)):
        s += np.clip(np.sin(y * f + (x + z) * a + p) - 0.72, 0, 1)
    return c * (1 - 0.16 * w * s)[:, None]


def paint_k(top, sleeve, leg, inner=None, neck=0.0, rib=None, stripe=None):
    """top/sleeve/leg: ana renkler. inner: açık yakadan görünen iç giysi, neck: V açıklığının derinliği."""
    def fn(part, x, y, z, n):
        front = n[2] < -0.5
        if part == "Torso":
            c = folds(cloth(top, x, y, z), x, y, z, part)
            if inner and front:
                m = np.abs(x) < 0.30 if neck >= 2 else np.abs(x) < 0.34 * np.clip((y - (1 - neck)) / neck, 0, 1)
                c[m] = folds(cloth(inner, x, y, z), x, y, z, part)[m]
        elif "Arm" in part:
            c = folds(cloth(sleeve, x, y, z), x, y, z, part)
            put(c, y < -0.70, SK)
        elif "Leg" in part:
            c = folds(cloth(leg, x, y, z), x, y, z, part)
            put(c, (np.abs(np.abs(z) - 0.46) < 0.012) & (np.abs(n[0]) > 0.5) & (y > -0.6), "#2a2622")
        else:
            c = cloth(SK, x, y, z, 0.02)
        return c
    return fn


# ------------------------------------------------------------ parçalar
def ribs(a, y, w, d, h, col, col2, n=13):
    """Lastikli kenar: kuşak + dikey fitiller."""
    a.b((0, y, 0), (w, h, d), col)
    for k in range(n):
        x = -w / 2 + w * (k + 0.5) / n
        for s in (-1, 1):
            a.b((x, y, s * (d / 2 + 0.004)), (w / n * 0.42, h * 0.86, 0.02), col2)
    return a


def hood(a, col, col2, lin, str_="sole", tip="steel2"):
    """Sırta düşen kapüşon, önde çapraz yaka, bağcıklar."""
    a.b((0, 0.70, 0.62), (1.24, 0.62, 0.26), col, rx=-10).b((0, 0.46, 0.66), (0.84, 0.36, 0.22), col, rx=-22).b((0, 0.99, 0.46), (1.30, 0.26, 0.34), col)
    for s in (-1, 1):
        a.b((s * 0.70, 1.02, 0.08), (0.20, 0.20, 0.86), col, rz=-s * 10)
        a.slab([(s * 0.02, 0.62), (s * 0.20, 0.56), (s * 0.80, 1.00), (s * 0.62, 1.10), (s * 0.40, 0.98)], -0.60, -0.36, col)
        a.slab([(s * 0.03, 0.70), (s * 0.40, 0.99), (s * 0.44, 0.94), (s * 0.05, 0.63)], -0.615, -0.50, col2)
        a.b((s * 0.17, 0.42, -0.585), (0.045, 0.40 + 0.04 * s, 0.045), str_, rz=s * 3).b((s * 0.175, 0.20 - 0.02 * s, -0.585), (0.055, 0.08, 0.055), tip)
        a.cyl(0.62, 0.035, 0.035, 0.03, I[tip], cx=s * 0.17, cz=-0.60, axis="z", sides=10)
    return a


def pouch(a, col, edge):
    a.slab([(-0.40, -0.18), (0.40, -0.18), (0.58, -0.46), (0.58, -0.74), (-0.58, -0.74), (-0.58, -0.46)], -0.555, -0.49, col)
    for s in (-1, 1):
        a.slab([(s * 0.385, -0.20), (s * 0.42, -0.20), (s * 0.585, -0.46), (s * 0.585, -0.50), (s * 0.555, -0.46)], -0.575, -0.54, edge)
    return a.b((0, -0.175, -0.56), (0.80, 0.03, 0.03), edge)


def arm(col, rib, rib2, extra=None):
    a = ribs(P3(), -0.62, 1.05, 1.05, 0.17, rib, rib2, 7)
    a.b((0, -0.51, 0), (1.09, 0.07, 1.09), col)
    return extra(a) if extra else a


def sneaker(up, acc, sole="sole", lace="sole", cuff=None, cuff2=None, pocket=None, side=1):
    a = P3().b((0, -0.9625, -0.07), (1.06, 0.125, 1.22), sole).b((0, -0.885, -0.07), (1.065, 0.03, 1.225), acc)
    # taban bacağın altından (y=-1) 0,025 aşağıda: aynı düzlemde kalırsa titrer
    a.b((0, -0.76, 0.06), (1.03, 0.22, 0.98), up).b((0, -0.81, -0.53), (1.02, 0.13, 0.26), up).b((0, -0.835, -0.66), (0.98, 0.09, 0.06), sole)
    a.b((0, -0.66, -0.36), (0.52, 0.12, 0.30), up, rx=24)
    for k in range(3):
        a.b((0, -0.655 - 0.035 * k, -0.47 - 0.055 * k), (0.50, 0.03, 0.045), lace)
    a.b((side * 0.525, -0.76, 0.0), (0.03, 0.10, 0.50), acc)
    # tabanın altı: kauçuk plaka ve tırtıklar (oturunca düz beyaz taban etek gibi görünüyordu)
    a.b((0, -1.030, -0.07), (0.94, 0.025, 1.10), "gum")
    for k in range(5):
        for q in (-1, 1):
            a.b((q * 0.205, -1.046, -0.50 + 0.155 * k), (0.40, 0.022, 0.075), "coco", ry=q * 24)
    a.b((0, -1.046, 0.335), (0.74, 0.022, 0.20), "coco")
    if cuff:
        a.b((0, -0.585, 0), (1.09, 0.15, 1.09), cuff)
        a.b((0, -0.515, 0), (1.10, 0.02, 1.10), cuff2 or cuff)
    if pocket:
        a.b((side * 0.535, 0.02, 0.0), (0.10, 0.44, 0.58), pocket[0]).b((side * 0.56, 0.20, 0.0), (0.12, 0.14, 0.62), pocket[1]).b((side * 0.625, 0.18, 0.0), (0.02, 0.06, 0.06), "steel2")
    return a


def cans(col, pad, acc, r=(0.82, 1.03), y0=0.0):
    """Kulaklık: iki katmanlı bant, yastık, kapak ve renkli halka; saçın dışından geçer."""
    a = P3(); n = 28
    for k in range(n):
        t = math.pi * (k + 0.5) / n
        x, y = r[0] * math.cos(t), y0 + 0.16 + (r[1] - 0.16) * math.sin(t)
        d = math.degrees(math.atan2((r[1] - 0.16) * math.cos(t), -r[0] * math.sin(t)))
        L = math.pi * r[0] / n * 1.22
        a.b((x, y, 0), (L, 0.09, 0.22), col, rz=d)
        if 5 <= k < n - 5:
            a.b((x * 0.965, y - 0.05, 0), (L, 0.06, 0.17), pad, rz=d)
    for s in (-1, 1):
        a.b((s * (r[0] - 0.13), y0, 0), (0.22, 0.50, 0.46), pad).b((s * (r[0] + 0.03), y0, 0), (0.13, 0.42, 0.40), col)
        a.b((s * (r[0] + 0.10), y0, 0), (0.04, 0.24, 0.22), acc).b((s * (r[0] + 0.02), y0 + 0.24, 0), (0.09, 0.14, 0.14), "steel2")
    return a


def wear(name, look, head, hair=None, tone=None):
    build(name, "kubo", look["paint"], dict(Torso=look["torso"], Head=head, **{p: look["arm"](1 if "Right" in p else -1) for p in ("Right Arm", "Left Arm")},
          **{p: look["leg"](1 if "Right" in p else -1) for p in ("Right Leg", "Left Leg")}), keep=())
    if hair:                                                                    # motorun kendi saç modeli, dokusu yeniden renklendirilir
        who, key = hair
        a = [q for q in json.load(open(os.path.join(A, who, "avatar.json")))["accessories"] if key in q["name"]][0]
        im = np.array(Image.open(os.path.join(A, who, a["texture"])).convert("RGBA")).astype(float)
        g = im[..., :3].mean(-1); g = g / max(1.0, np.percentile(g, 97))
        im[..., :3] = np.clip(rgb(tone) * (0.45 + 0.75 * g)[..., None], 0, 255)
        Image.fromarray(im.astype("uint8")).save(os.path.join(A, name, "acc_hair.png"))
        jp = os.path.join(A, name, "avatar.json"); d = json.load(open(jp))
        d["accessories"].append(dict(a, name="Kubo Hair", texture="acc_hair.png", tint=[1.0, 1.0, 1.0])); json.dump(d, open(jp, "w"))


# ------------------------------------------------------------ A: krem kapüşonlu
t = pouch(hood(ribs(P3(), -0.92, 1.985, 1.06, 0.15, "oat2", "oat3", 19), "oat", "oat2", "oat2", "terra"), "oat2", "oat3").b((-0.62, 0.28, -0.515), (0.22, 0.14, 0.04), "terra")
LA = dict(paint=paint_k(hx("oat"), hx("oat"), hx("coco")), torso=t, arm=lambda s: arm("oat", "oat2", "oat3"),
          leg=lambda s: sneaker("bone", "terra", cuff="coco2", cuff2="coco", pocket=("coco2", "coco"), side=s))
wear("kubo_a", LA, cans("terra", "coco2", "bone"), ("red", "Messy"), "#5a3a28")

# ------------------------------------------------------------ B: kolej ceketi
t = hood(ribs(P3(), -0.92, 1.985, 1.06, 0.15, "bone", "wine", 19), "ash", "ash2", "ash2")
for s in (-1, 1):
    t.slab([(s * 0.30, -0.84), (s * 0.40, -0.84), (s * 0.40, 0.66), (s * 0.30, 0.58)], -0.545, -0.49, "wine2")
    t.b((s * 0.68, -0.42, -0.515), (0.05, 0.34, 0.04), "bone", rz=-s * 24)
    for k in range(4):
        t.cyl(-0.68 + k * 0.32, 0.05, 0.045, 0.045, I["bone"], cx=s * 0.35, cz=-0.54, axis="z", sides=14)
t.b((-0.57, 0.22, -0.53), (0.08, 0.34, 0.06), "bone").b((-0.68, 0.30, -0.53), (0.08, 0.20, 0.058), "bone", rz=42).b((-0.68, 0.14, -0.53), (0.08, 0.20, 0.058), "bone", rz=-42)     # K
LB = dict(paint=paint_k(hx("wine"), hx("bone"), hx("ink"), hx("ash"), neck=2), torso=t,
          arm=lambda s: arm("bone2", "bone", "wine", lambda a: a.b((0, 0.97, 0), (0.72, 0.07, 0.98), "wine").b((0, -0.36, 0), (1.03, 0.07, 1.03), "wine")),
          leg=lambda s: sneaker("bone", "wine", cuff="ink2", cuff2="ink", side=s))
wear("kubo_b", LB, cans("bone", "ink", "wine"), ("red", "Messy"), "#5a3a28")
wear("kubo_k", LB, cans("bone", "ink", "wine", r=(0.80, 0.74)))                    # ANA KUBO (kullanıcı seçti): kolej ceketi, kel

# ------------------------------------------------------------ C: şişme yelek
t = hood(P3(), "ink2", "ink", "ink", "bone")
for k in range(5):
    y = -0.76 + k * 0.30
    for s in (-1, 1):
        t.b((s * 0.60, y, -0.53), (0.74, 0.27, 0.15), "rust").b((s * 0.60, y + 0.145, -0.505), (0.74, 0.03, 0.10), "rust2")
    if k < 4:
        t.b((0, y, 0.53), (1.94, 0.27, 0.15), "rust").b((0, y + 0.145, 0.505), (1.94, 0.03, 0.10), "rust2")
for s in (-1, 1):
    t.b((s * 0.215, -0.16, -0.56), (0.035, 1.46, 0.10), "steel2").b((s * 0.62, -0.50, -0.615), (0.40, 0.035, 0.03), "rust2", rz=s * 12)
t.b((0.62, 0.18, -0.615), (0.20, 0.11, 0.03), "bone")
LC = dict(paint=paint_k(hx("rust"), hx("ink2"), hx("sand"), hx("ink2"), neck=2), torso=t, arm=lambda s: arm("ink2", "ink", "ink2"),
          leg=lambda s: sneaker("ink", "rust", cuff="sand2", cuff2="sand", pocket=("sand2", "sand"), side=s))
wear("kubo_c", LC, cans("bone", "ink", "rust"), ("red", "Messy"), "#5a3a28")

# ------------------------------------------------------------ D: kot ceket + bere
t = P3()
for s in (-1, 1):
    t.slab([(s * 0.10, 0.44), (s * 0.40, 0.50), (s * 0.84, 1.02), (s * 0.52, 1.10), (s * 0.34, 0.98)], -0.64, -0.44, "sher")
    t.b((s * 0.72, 1.03, 0.06), (0.24, 0.17, 0.92), "sher", rz=-s * 8)
    t.b((s * 0.62, 0.17, -0.525), (0.42, 0.34, 0.05), "denim2").b((s * 0.62, 0.31, -0.545), (0.45, 0.11, 0.06), "denim").cyl(0.29, 0.03, 0.03, 0.03, I["gum"], cx=s * 0.62, cz=-0.57, axis="z", sides=12)
    t.b((s * 0.335, -0.18, -0.52), (0.07, 1.20, 0.05), "denim2").b((s * 0.80, -0.45, -0.51), (0.025, 0.72, 0.03), "gum", rz=s * 6)
for k in range(4):
    t.cyl(-0.70 + k * 0.30, 0.04, 0.04, 0.03, I["gum"], cx=0.335, cz=-0.54, axis="z", sides=12)
t.b((0, 1.02, 0.50), (1.40, 0.20, 0.24), "sher").b((0, -0.92, 0), (1.985, 0.14, 1.06), "denim2").b((0, 0.42, 0.505), (1.7, 0.03, 0.03), "denim2")
LD = dict(paint=paint_k(hx("denim"), hx("denim"), hx("ink"), hx("bone"), neck=2), torso=t, arm=lambda s: P3().b((0, -0.60, 0), (1.10, 0.20, 1.10), "sher").b((0, -0.47, 0), (1.06, 0.05, 1.06), "denim2").b((0, 0.98, 0), (0.7, 0.06, 0.96), "denim2"),
          leg=lambda s: sneaker("bone", "must", sole="gum", cuff="ink2", cuff2="ink", side=s))
h = cans("ink2", "ink", "must", r=(0.86, 0.98))
h.c(0.26, 0.77, 0.78, 0.22, "must2").c(0.48, 0.75, 0.70, 0.20, "must").c(0.68, 0.70, 0.46, 0.17, "must")
for k in range(26):
    a_ = 2 * math.pi * k / 26
    h.b((0.785 * math.cos(a_), 0.37, 0.785 * math.sin(a_)), (0.05, 0.20, 0.07), "must", ry=-math.degrees(a_))
for x in (-0.34, -0.12, 0.10, 0.32):
    h.b((x, 0.23, -0.64), (0.24, 0.17, 0.10), "dkhair", rz=14)
for s in (-1, 1):
    h.b((s * 0.62, 0.12, -0.36), (0.10, 0.34, 0.22), "dkhair")
h.b((0, 0.05, 0.62), (1.14, 0.42, 0.12), "dkhair")
wear("kubo_d", LD, h)
print("Kubo görünüşleri hazır")
