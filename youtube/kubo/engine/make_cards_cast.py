"""Card Game bölümü kadrosu (1970'ler, patron kılığında Kubo ve yan karakterler). Kullanım (motor kökünde): python make_cards_cast.py"""
import os
HERE = os.path.dirname(os.path.abspath(__file__)); src = open(os.path.join(HERE, "make_kubo_looks.py")).read()
exec(src[:src.index("# ------------------------------------------------------------ A: krem kapüşonlu")])
C.update(camel="#8a5f3c", camel2="#6f4a2d", vest="#23252e", vest2="#343845", felt="#3f5a4a", sky="#9fb7c9", sky2="#86a0b4", slate="#4b5563", hi="#f2a33a", hi2="#f6e7b0", kh="#6b7357", kh2="#555c45", gr="#b9b6b0", brn="#4a3020"); PAL = list(C.values()); I.update({k: i for i, k in enumerate(C)})
SUIT = lambda a, b, pin=None, sk=None: suit(C[a], C[b], C["bone"], C["wine"], sk or SK, pin=pin)  # noqa: E731
arms = lambda f: {"Right Arm": f(), "Left Arm": f()}  # noqa: E731
feet = lambda c, s="dkbr": {"Right Leg": shoes(c, s), "Left Leg": shoes(c, s)}  # noqa: E731
KH = lambda: cans("bone", "ink", "wine", r=(0.80, 0.74))  # noqa: E731
# Kubo, 1970'ler patronu: taba ceket, geniş bordo kravat, kel kafa ve krem kulaklık aynı
build("kubo_boss", "kubo", SUIT("camel", "ink"), dict(Torso=jacket("camel", "camel2", shirt="bone", tie="wine", btn="brn", pocket="bone"), Head=KH(), **arms(lambda: sleeve("camel", cuff="bone")), **feet("brn")), keep=())


def shirt(top, leg, skin, cuffless=False):
    return paint_k(hx(top), hx(top), hx(leg))


def vest(col, lap, tie, bow=False):
    a = P3()
    for s in (-1, 1): a.slab([(s * 0.02, -0.50), (s * 0.02, -0.96), (s * 0.97, -0.90), (s * 0.97, 0.98), (s * 0.44, 0.98)], -0.545, -0.47, col); a.slab([(s * 0.03, -0.44), (s * 0.44, 0.96), (s * 0.58, 0.96), (s * 0.12, -0.46)], -0.575, -0.50, lap); a.slab([(s * 0.05, 0.74), (s * 0.28, 0.95), (s * 0.34, 0.80), (s * 0.20, 0.60)], -0.60, -0.47, "white")
    a.b((0, 0, 0.52), (1.96, 1.94, 0.07), col); [a.cyl(y, 0.05, 0.05, 0.05, I["gold"], cx=-0.10, cz=-0.545, axis="z", sides=12) for y in (-0.55, -0.72, -0.87)]
    if bow: [a.slab([(s * 0.05, 0.76), (s * 0.30, 0.90), (s * 0.30, 0.60)], -0.67, -0.58, tie) for s in (-1, 1)]; a.b((0, 0.75, -0.645), (0.13, 0.13, 0.10), tie)
    else: a.slab([(-0.055, 0.68), (0.055, 0.68), (0.13, 0.0), (0, -0.14), (-0.13, 0.0)], -0.565, -0.48, tie); a.slab([(-0.11, 0.84), (0.11, 0.84), (0.07, 0.64), (-0.07, 0.64)], -0.63, -0.48, tie)
    return a


roll = lambda c, c2: P3().b((0, -0.28, 0), (1.10, 0.20, 1.10), c).b((0, -0.16, 0), (1.07, 0.04, 1.07), c2)  # noqa: E731
# krupiye: beyaz gömlek, koyu yelek, papyon, yeşil siperlik
visor = lambda a: a.c(0.30, 0.70, 0.70, 0.13, "felt").b((0, 0.33, -0.86), (1.05, 0.05, 0.52), "felt", rx=-9)  # noqa: E731
SK = skin_of("teacher"); build("dealer", "teacher", paint_k(hx("white"), hx("white"), hx("vest")), dict(Torso=vest("vest", "vest2", "wine", True), Head=visor(slick("brn")), **arms(lambda: P3().b((0, -0.58, 0), (1.07, 0.14, 1.07), "white").b((0, 0.05, 0), (1.06, 0.10, 1.06), "vest2")), **feet("black")), keep=())
# ortak: açık mavi gömlek, kolları sıvalı, hardal kravat, kahverengi saç ve bıyık
SK = skin_of("ben"); t = P3()
for s in (-1, 1): t.slab([(s * 0.05, 0.74), (s * 0.34, 0.98), (s * 0.44, 0.74), (s * 0.24, 0.54)], -0.60, -0.47, "sky2"); t.b((s * 0.64, 0.03, -0.53), (0.055, 1.92, 0.05), "brn")
t.slab([(-0.055, 0.68), (0.055, 0.68), (0.15, -0.28), (0, -0.42), (-0.15, -0.28)], -0.575, -0.48, "must"); t.slab([(-0.11, 0.84), (0.11, 0.84), (0.07, 0.64), (-0.07, 0.64)], -0.63, -0.48, "must"); t.b((0.62, 0.30, -0.515), (0.40, 0.36, 0.05), "sky2").b((0.66, 0.44, -0.55), (0.05, 0.22, 0.04), "red").b((0, -0.94, 0), (1.98, 0.12, 1.05), "brn").b((0, -0.94, -0.54), (0.20, 0.14, 0.05), "gold")
def prt(part, x, y, z, n):
    c = paint_k(hx("sky"), hx("sky"), hx("slate"))(part, x, y, z, n)
    if "Arm" in part: put(c, y < -0.30, SK)
    return c
build("partner", "ben", prt, dict(Torso=t, Head=beard(slick("brn"), "brn", 0), **arms(lambda: roll("sky", "sky2")), **feet("brn")), keep=())
# yatırımcı: koyu çizgili takım, kır saç
SK = skin_of("principal"); build("investor", "principal", suit(C["vest"], C["vest"], C["white"], C["felt"], SK, pin="#3b3f4c"), dict(Torso=jacket("vest", "vest2", tie="felt", clip="gold", btn="gold", pocket="white"), Head=brows(beard(slick("gr"), "gr", 0), "gr"), **arms(lambda: sleeve("vest", watch="gold")), **feet("black")), keep=())
# yakıtçı: haki tulum, turuncu yelek, kep
v = P3()
for s in (-1, 1): v.slab([(s * 0.10, -0.80), (s * 0.97, -0.80), (s * 0.97, 0.98), (s * 0.36, 0.98), (s * 0.10, 0.45)], -0.56, -0.48, "hi"); v.b((s * 0.62, 0.05, -0.575), (0.16, 1.70, 0.04), "hi2")
v.b((0, 0.08, 0.53), (1.96, 1.78, 0.07), "hi").b((0, -0.45, 0.575), (1.94, 0.16, 0.03), "hi2").b((0, -0.45, -0.585), (1.94, 0.16, 0.03), "hi2")
cap = P3().c(0.30, 0.70, 0.69, 0.16, "kh2").c(0.46, 0.68, 0.54, 0.26, "kh").b((0, 0.34, -0.86), (0.96, 0.06, 0.52), "kh2", rx=-8).b((0, 0.10, 0.45), (1.0, 0.5, 0.36), "brn")
SK = skin_of("fogg"); build("fueler", "dad", paint_k(hx("kh"), hx("kh"), hx("kh")), dict(Torso=v, Head=beard(cap, "brn", 0), **arms(lambda: P3().b((0, -0.60, 0), (1.07, 0.14, 1.07), "kh2")), **feet("dkbr")), keep=())
print("Card Game kadrosu hazır")
