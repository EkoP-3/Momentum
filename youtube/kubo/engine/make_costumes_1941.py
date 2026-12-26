"""Garbo bölümü karakterleri (1941-44). Kullanım (motor kökünde): python make_costumes_1941.py
Üniformalarda gerçek simge yok; yalnız düz renk, düğme ve apolet."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
src71 = open(os.path.join(HERE, "make_costumes_1971.py")).read()
exec(src71[:src71.index('\nSK = skin_of("dad")')])                                # P3, fit, faces, build, jacket, sleeve, shoes, slick, beard
_a = src71.index("def fedora("); exec(src71[_a:src71.index("\nroll = ", _a)])
C.update(trench="#c9a066", trench2="#a87f49", paper="#f6efdc", paper2="#e6dbc0", ink="#2a2f3d", field="#7b8478", field2="#5f685e", khaki="#a08a55", khaki2="#7f6c3f", wine="#8e2f3a", brn="#7a4e30", brn2="#5b3822")
PAL = list(C.values())
I = {k: i for i, k in enumerate(C)}
both = lambda f: {"Right Arm": f(), "Left Arm": f()}  # noqa: E731
legs = lambda f: {"Right Leg": f(), "Left Leg": f()}  # noqa: E731
HP = ("Kubo Headphones",)
KS = "#EDBF99"


# ------------------------------------------------------------ trençkot (gerçek ve kâğıt)
def coat_torso(m, d, btn, tie, shirt="white", belt=None, skirt=True):
    a = P3()
    for s in (-1, 1):
        a.slab([(s * 0.05, 0.10), (s * 0.30, 0.95), (s * 0.80, 0.95), (s * 0.74, 0.52), (s * 0.52, 0.50), (s * 0.46, 0.30)], -0.58, -0.49, d)
        a.slab([(s * 0.07, 0.78), (s * 0.28, 0.93), (s * 0.34, 0.80), (s * 0.18, 0.60)], -0.62, -0.49, shirt)
        for y in (-0.02, -0.26, -0.78):
            a.cyl(y, 0.065, 0.065, 0.06, I[btn], cx=s * 0.36, cz=-0.51, axis="z", sides=14)
        a.b((s * 0.68, -0.74, -0.52), (0.40, 0.10, 0.06), d)
    a.slab([(-0.09, 0.84), (0.09, 0.84), (0.06, 0.62), (-0.06, 0.62)], -0.65, -0.49, tie).slab([(-0.05, 0.64), (0.05, 0.64), (0.06, 0.24), (-0.06, 0.24)], -0.57, -0.49, tie)
    a.b((0, -0.50, 0), (1.98, 0.17, 1.10), belt or d).b((0, -0.50, -0.575), (0.30, 0.25, 0.05), btn).b((0, -0.50, -0.605), (0.17, 0.12, 0.03), belt or d)
    a.b((0, 0.60, 0.53), (1.90, 0.60, 0.10), d)                                # sırt pelerini
    if not skirt:                                                              # etek bacaklarda (tail): koşarken bacak eteği delmez
        return a
    for w, dz, y in ((2.02, 1.10, -1.08), (2.12, 1.20, -1.25), (2.20, 1.30, -1.42)):
        a.b((0, y, 0), (w, 0.18, dz), m)
    return a.b((0, -1.52, 0), (2.22, 0.05, 1.32), d)


def tail(m, d):
    a = shoes("dkbr")
    for y, w, dz in ((0.86, 1.06, 1.08), (0.62, 1.12, 1.14)):
        a.b((0, y, 0), (w, 0.26, dz), m)
    return a.b((0, 0.47, 0), (1.15, 0.06, 1.17), d)


def trench_paint(skin):
    def fn(part, x, y, z, n):
        c = cloth("#c9a066", x, y, z)
        if "Arm" in part:
            put(c, y < -0.66, skin)
        elif "Leg" in part:
            c = cloth("#2b2e38", x, y, z)
        return c
    return fn


def paper_paint(part, x, y, z, n):
    """Kâğıt gövde: krem zemin, her yüzün kenarında mürekkep çizgisi, hafif tarama."""
    c = cloth("#f6efdc", x, y, z, 0.03)
    hx = 1.0 if part == "Torso" else 0.5
    ink = "#2a2f3d"
    e = 0.045
    ax = int(np.argmax(np.abs(n)))
    if part != "Head":
        g = [np.abs(x) > hx - e, np.abs(y) > 1 - e, np.abs(z) > 0.5 - e]
        for i in range(3):
            if i != ax:
                put(c, g[i], ink)
        if ax != 1:
            put(c, (np.abs(((x + z + y) * 4.2) % 1 - 0.5) < 0.045) & (y < -0.55), "#8a8fa0")
    return c


sl = lambda m, d, w="white": P3().b((0, -0.50, 0), (1.09, 0.14, 1.09), d).b((0, -0.62, 0), (1.04, 0.08, 1.04), w).b((0, 0.98, 0), (0.66, 0.09, 0.94), d)  # noqa: E731
build("kubo_spy", "kubo", trench_paint(KS), dict(Torso=coat_torso("trench", "trench2", "brown", "black", belt="brown", skirt=False), Head=fedora("brn", "black"), **both(lambda: sl("trench", "trench2")), **legs(lambda: tail("trench", "trench2"))), keep=HP)
pt = lambda: coat_torso("paper", "paper2", "ink", "ink", shirt="paper", belt="ink")  # noqa: E731
psl = lambda: sl("paper", "ink", "paper2")  # noqa: E731
psh = lambda: shoes("paper2", sole="ink", lace="ink")  # noqa: E731
build("kubo_paper", "kubo", paper_paint, dict(Torso=pt(), Head=fedora("paper2", "ink"), **both(psl), **legs(psh)), keep=HP)
g = fit("x", pt())                                                              # fit kolları korumak için x keser: kanat sonra eklenir
for s in (-1, 1):                                                              # kâğıt kanat
    for col, z0, z1, o in (("paper", 0.74, 0.84, 0.0), ("ink", 0.85, 0.90, 0.09)):   # üç tüylü geniş kanat, kolun dışına taşar
        for x1, y1, w in ((3.7, 2.35, 0.50), (3.9, 1.35, 0.42), (3.3, 0.45, 0.34)):
            L = math.hypot(x1, y1 - 0.4); ux, uy = x1 / L, (y1 - 0.4) / L; nx, ny = -uy, ux; w += o; e = o
            g.slab([(s * (0.3 - nx * 0.3), 0.4 - ny * 0.3), (s * (x1 * .8 - nx * w), 0.4 + (y1 - .4) * .8 - ny * w), (s * (x1 + ux * e), y1 + uy * e), (s * (x1 * .8 + nx * w), 0.4 + (y1 - .4) * .8 + ny * w), (s * (0.3 + nx * 0.3), 0.4 + ny * 0.3)], z0, z1, col)
    g.b((s * 0.30, 0.2, 0.66), (0.2, 0.4, 0.34), "paper2")
h = P3()
for k in range(20):                                                            # hâle
    t = 2 * math.pi * k / 20
    h.b((0.72 * math.cos(t), 1.55, 0.72 * math.sin(t)), (0.14, 0.12, 0.27), "yellow", ry=-math.degrees(t))
h.b((0, 1.10, 0.72), (0.04, 0.95, 0.04), "ink")
_fit = fit
fit = lambda part, a: a if a is g else _fit(part, a)  # noqa: E731  (build yeniden kırpmasın)
build("kubo_ghost", "kubo", paper_paint, dict(Torso=g, Head=h, **both(psl), **legs(psh)), keep=HP)

for _n in ("kubo_paper", "kubo_ghost"):                                        # baş da kâğıt
    jp = os.path.join(A, _n, "avatar.json"); d = json.load(open(jp)); d["parts"]["Head"]["color"] = [0.965, 0.93, 0.85]; json.dump(d, open(jp, "w"))

# ------------------------------------------------------------ Pujol
SK = skin_of("dad")
ph = beard(brows(slick("hair"), "hair", w=0.28, t=0.06, y=0.40), "hair", 0)
v = jacket("brn", "brn2", tie="wine", btn="dkbr", pocket="cream")
build("pujol", "dad", suit("#7a4e30", "#5b3822", "#fbfbf7", "#8e2f3a", SK), dict(Torso=v, Head=ph, **both(lambda: sleeve("brn2", btn="dkbr")), **legs(lambda: shoes("dkbr"))))
faces("pujol", top=0.30)


# ------------------------------------------------------------ subaylar
def uniform(m, d, belt, tab, btn="gold", tie=None, ribbon=()):
    a = jacket(m, d, tie=tie, btn=btn, shirt="cream" if tie else d, flaps=False, btns=((0.0, -0.16), (0.0, -0.36), (0.0, -0.82)))
    a.b((0, -0.58, 0), (1.98, 0.17, 1.08), belt).b((0, -0.58, -0.56), (0.30, 0.24, 0.05), btn)
    for s in (-1, 1):
        a.b((s * 0.62, 0.16, -0.52), (0.46, 0.10, 0.06), d).b((s * 0.62, 0.02, -0.515), (0.42, 0.22, 0.04), m)
        a.slab([(s * 0.33, 0.90), (s * 0.56, 0.90), (s * 0.54, 0.70), (s * 0.40, 0.70)], -0.59, -0.49, tab)
    for i, c in enumerate(ribbon):
        a.b((0.44 + 0.17 * i, 0.32, -0.53), (0.15, 0.11, 0.05), c)
    return a


def cap(top, band, peak="black", badge="gold", tall=0.30):
    a = P3().c(0.44, 0.74, 0.74, 0.20, band).c(0.62, 0.76, 0.98, 0.18, top).c(0.80, 0.98, 0.90, 0.10, top).b((0, 0.45, -0.83), (1.0, 0.07, 0.44), peak, rx=10)
    return a.cyl(0.60, 0.10, 0.10, 0.08, I[badge], cx=0, cz=-0.78, axis="z", sides=16)


sk = skin_of("mayor")
h = brows(beard(cap("field", "field2"), "ghair", 0), "ghair", y=0.34)
for k in range(16):                                                            # tek gözlük
    t = 2 * math.pi * k / 16
    h.b((0.24 + 0.20 * math.cos(t), 0.09 + 0.20 * math.sin(t), -0.655), (0.09, 0.05, 0.05), "gold", rz=math.degrees(t) + 90)
h.b((0.47, -0.22, -0.60), (0.03, 0.44, 0.03), "gold")
UN = lambda c, s, t: suit(c, t, "#fbfbf7", "#17181e", s)  # noqa: E731
build("ger_a", "mayor", UN("#7b8478", sk, "#5f685e"), dict(Torso=uniform("field", "field2", "black", "char2", "silver", ribbon=("red", "white", "yellow")), Head=h, **both(lambda: sleeve("field2", cuff="field2", btn="silver", shoulder=("field2", "silver", 3))), **legs(lambda: P3().b((0, -0.60, -0.02), (1.06, 0.80, 1.08), "black").b((0, -0.90, -0.50), (1.0, 0.20, 0.30), "black"))))
faces("ger_a", top=0.30)
sk = skin_of("ben")
h = P3().c(0.44, 0.66, 0.655, 0.16, "hair").b((0, 0.06, 0.46), (1.02, 0.78, 0.36), "hair")
h.slab([(-0.66, 0.50), (0.66, 0.50), (0.52, 0.98), (-0.52, 0.98)], -0.42, 0.50, "field").b((0, 0.56, 0.04), (1.36, 0.16, 1.02), "field2").cyl(0.76, 0.08, 0.08, 0.06, I["silver"], cx=0, cz=-0.44, axis="z", sides=14)
brows(h, "hair", y=0.36)
for s in (-1, 1):
    for k in range(16):
        t = 2 * math.pi * k / 16
        h.b((s * 0.24 + 0.19 * math.cos(t), 0.08 + 0.19 * math.sin(t), -0.655), (0.085, 0.045, 0.05), "black", rz=math.degrees(t) + 90)
h.b((0, 0.10, -0.655), (0.10, 0.045, 0.05), "black")
build("ger_b", "ben", UN("#7b8478", sk, "#5f685e"), dict(Torso=uniform("field", "field2", "black", "char2", "silver"), Head=h, **both(lambda: sleeve("field2", cuff="field2", btn="silver")), **legs(lambda: P3().b((0, -0.60, -0.02), (1.06, 0.80, 1.08), "black").b((0, -0.90, -0.50), (1.0, 0.20, 0.30), "black"))))
faces("ger_b", top=0.30)
sk = skin_of("principal")
h = brows(beard(cap("khaki", "khaki2", peak="brown"), "orange", 0), "orange", y=0.34)
for s in (-1, 1):                                                              # kıvrık büyük bıyık
    h.b((s * 0.42, -0.10, -0.60), (0.24, 0.10, 0.12), "orange", rz=s * 38)
h.b((0, 0.02, 0.44), (1.0, 0.72, 0.34), "orange")
build("brit", "principal", UN("#a08a55", sk, "#7f6c3f"), dict(Torso=uniform("khaki", "khaki2", "brown", "red", tie="khaki2", ribbon=("blue", "white", "red")), Head=h, **both(lambda: sleeve("khaki2", cuff="khaki2", shoulder=("khaki2", "gold", 3))), **legs(lambda: shoes("brown"))))
faces("brit", top=0.30)
print("1941 karakterleri hazır")
