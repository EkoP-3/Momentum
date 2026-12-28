"""Market bölümü: müdür Mister Morris ve gündelik kıyafetli anne. Kullanım (motor kökünde): python make_market_cast.py"""
import glob, os, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
_s = open(os.path.join(HERE, "make_kubo_looks.py")).read().replace("os.path.abspath(__file__)", repr(os.path.join(HERE, "x")))
exec(_s[:_s.index("\n# ------------------------------------------------------------ A:")])
C.update(shirt="#e9eef6", shirt2="#c3cfe2", apr="#2f6b4f", apr2="#245540", tie="#c8322f", tie2="#9c2422", hairb="#3a2a22", hairb2="#523b2f", tag="#f7f2e4", shoe="#2a211c", trou="#3b4152", moss="#7c8f5a", card="#d98a6a", card2="#bf6f50", blou="#f6efe2", skirt="#4f5d7a", curl="#8a5a3c", curl2="#a8734f", pearl="#f7f4ec", shoe2="#8a4a3a")
PAL[:] = list(C.values()); I.update({k: i for i, k in enumerate(C)})


def copyfaces(who):
    os.makedirs(os.path.join(A, who, "faces"), exist_ok=True)
    for p in glob.glob(os.path.join(A, "kubo_k", "faces", "*.png")): shutil.copy(p, os.path.join(A, who, "faces"))


# ---------------------------------------------------------------- müdür: gömlek, kravat, yeşil önlük, isimlik, kalem, bıyık, gözlük
SKM = skin_of("dad")
def paint_m(part, x, y, z, n):
    if part == "Head": return cloth(SKM, x, y, z, 0.02)
    if "Leg" in part: return folds(cloth(C["trou"], x, y, z), x, y, z, part)
    c = folds(cloth(C["shirt"], x, y, z), x, y, z, part); side = z if abs(n[0]) > 0.5 else x
    put(c, np.abs((side * 3.2) % 1 - 0.5) < 0.045, C["shirt2"])
    if "Arm" in part: put(c, y < 0.02, SKM)
    return c


t = P3(); t.b((0, -0.36, -0.535), (1.64, 1.24, 0.07), "apr").b((0, 0.42, -0.535), (0.98, 0.36, 0.07), "apr").b((0, 0.585, -0.54), (1.02, 0.07, 0.09), "apr2")
for s in (-1, 1):
    t.b((s * 0.46, 0.80, -0.525), (0.13, 0.46, 0.05), "apr2").b((s * 0.46, 1.01, 0), (0.13, 0.05, 1.08), "apr2").b((s * 0.30, 0.30, 0.525), (0.13, 1.5, 0.05), "apr2", rz=s * 18)
    t.slab([(s * 0.04, 0.90), (s * 0.30, 0.74), (s * 0.40, 1.02), (s * 0.10, 1.04)], -0.60, -0.49, "shirt")
t.b((0, -0.18, 0), (1.99, 0.10, 1.09), "apr2").b((0, -0.62, -0.585), (1.10, 0.46, 0.05), "apr2").b((0, -0.41, -0.60), (1.12, 0.05, 0.06), "apr").b((0, -0.62, -0.612), (0.04, 0.44, 0.02), "apr")
t.slab([(-0.09, 0.92), (0.09, 0.92), (0.07, 0.78), (-0.07, 0.78)], -0.645, -0.52, "tie2").slab([(-0.065, 0.78), (0.065, 0.78), (0.10, 0.60), (-0.10, 0.60)], -0.62, -0.52, "tie")
t.b((0.27, 0.36, -0.60), (0.46, 0.20, 0.05), "tag").b((0.27, 0.385, -0.63), (0.34, 0.04, 0.02), "tie").b((0.27, 0.325, -0.63), (0.26, 0.03, 0.02), "hairb")
for k, c_ in enumerate(("tie", "navy")): t.b((-0.32 + 0.09 * k, -0.36, -0.63), (0.05, 0.26, 0.05), c_)
h = P3().b((0, 0.10, 0.575), (1.10, 0.62, 0.17), "hairb").b((0, 0.555, 0.18), (0.98, 0.10, 0.80), "hairb")
for k in range(5): h.b((-0.36 + 0.18 * k, 0.60, 0.10), (0.10, 0.07, 0.92), "hairb2", ry=6)                              # yana taranmış teller
for s in (-1, 1):
    h.b((s * 0.625, 0.10, 0.22), (0.11, 0.54, 0.64), "hairb").b((s * 0.64, -0.08, -0.12), (0.08, 0.22, 0.10), "hairb").b((s * 0.27, 0.335, -0.635), (0.32, 0.075, 0.07), "hairb", rz=-s * 7)
    h.b((s * 0.13, -0.17, -0.645), (0.27, 0.12, 0.09), "hairb", rz=s * 9).b((s * 0.31, -0.205, -0.64), (0.15, 0.085, 0.08), "hairb", rz=-s * 24)
    for k in range(18):
        a = 2 * math.pi * k / 18; h.b((s * 0.25 + 0.195 * math.cos(a), 0.09 + 0.17 * math.sin(a), -0.665), (0.08, 0.036, 0.04), "gold", rz=math.degrees(a) + 90)
    h.b((s * 0.595, 0.10, -0.33), (0.035, 0.045, 0.62), "gold")
h.b((0, 0.11, -0.665), (0.11, 0.036, 0.04), "gold")
arm = lambda: P3().b((0, 0.02, 0), (1.09, 0.12, 1.09), "shirt2")  # noqa: E731
leg = lambda: P3().b((0, -0.955, -0.07), (1.05, 0.09, 1.20), "hairb2").b((0, -0.82, -0.10), (1.04, 0.20, 1.12), "shoe").b((0, -0.72, -0.44), (0.60, 0.04, 0.30), "trou")  # noqa: E731
build("morris", "dad", paint_m, {"Torso": t, "Head": h, "Right Arm": arm(), "Left Arm": arm(), "Right Leg": leg(), "Left Leg": leg()}, keep=()); copyfaces("morris")

# ---------------------------------------------------------------- anne: hırka, bluz, inci kolye, kısa dalgalı saç
SKW = skin_of("mom")
def paint_w(part, x, y, z, n):
    if part == "Head": return cloth(SKW, x, y, z, 0.02)
    if "Leg" in part: return folds(cloth(C["skirt"], x, y, z), x, y, z, part)
    c = folds(cloth(C["card"], x, y, z), x, y, z, part); put(c, np.abs((x if abs(n[2]) > 0.5 else z) * 7 % 1 - 0.5) < 0.10, C["card2"])
    if part == "Torso" and n[2] < -0.5: m = np.abs(x) < 0.33; c[m] = cloth(C["blou"], x, y, z)[m]
    if "Arm" in part: put(c, y < -0.66, SKW)
    return c


t = P3()
for s in (-1, 1): t.b((s * 0.37, 0.0, -0.52), (0.10, 1.96, 0.06), "card2").b((s * 0.68, -0.55, -0.525), (0.42, 0.40, 0.06), "card2").b((s * 0.68, -0.37, -0.54), (0.44, 0.06, 0.06), "card")
for k in range(4): t.cyl(0.52 - k * 0.38, 0.05, 0.05, 0.04, I["pearl"], cx=0.37, cz=-0.57, axis="z", sides=12)
for k in range(9): a = math.pi * (0.12 + 0.76 * k / 8); t.cyl(0.98 - 0.30 * math.sin(a), 0.048, 0.048, 0.07, I["pearl"], cx=0.36 * math.cos(a), cz=-0.53, axis="z", sides=10)
t.b((0, -0.95, 0), (1.98, 0.10, 1.07), "card2")
h = P3().b((0, 0.56, 0.04), (1.18, 0.16, 1.14), "curl").b((0, 0.02, 0.60), (1.22, 1.10, 0.20), "curl")
for s in (-1, 1):
    h.b((s * 0.64, 0.02, 0.16), (0.16, 1.02, 0.86), "curl").b((s * 0.67, -0.44, 0.10), (0.18, 0.30, 0.74), "curl2").b((s * 0.36, 0.46, -0.60), (0.50, 0.17, 0.12), "curl", rz=s * 12).b((s * 0.655, -0.12, -0.36), (0.10, 0.10, 0.10), "gold")
    for k in range(3): h.b((s * 0.72, 0.36 - 0.32 * k, 0.20), (0.06, 0.16, 0.66), "curl2")
arm = lambda: P3().b((0, -0.62, 0), (1.08, 0.12, 1.08), "card2")  # noqa: E731
leg = lambda: P3().b((0, -0.955, -0.05), (1.04, 0.09, 1.14), "coco").b((0, -0.83, -0.08), (1.04, 0.18, 1.10), "shoe2")  # noqa: E731
build("mom_day", "mom", paint_w, {"Torso": t, "Head": h, "Right Arm": arm(), "Left Arm": arm(), "Right Leg": leg(), "Left Leg": leg()}, keep=()); copyfaces("mom_day")
print("market kadrosu hazır")
from PIL import Image as _I, ImageOps as _O                                   # kapak: sola bakan sevinçli yüz
_O.mirror(_I.open(os.path.join(A, "kubo_k", "faces", "epic.png"))).save(os.path.join(A, "kubo_k", "faces", "epic_l.png"))
