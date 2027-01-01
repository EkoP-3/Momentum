"""Dolandırıcı bölümü: Gary Plunk (plunk, hapis kıyafetli plunk_jail), bıyıklı Kubo (kubo_stache), karton robot Kubo (kubo_bot). Kullanım (motor kökünde): python make_scam_cast.py"""
import glob, os, re, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
_s = open(os.path.join(HERE, "make_kubo_looks.py")).read().replace("os.path.abspath(__file__)", repr(os.path.join(HERE, "x")))
_s = _s[:_s.index('wear("kubo_k"')]; _s = re.sub(r"^wear\(.*$", "", _s, flags=re.M); exec(_s)
C.update(gsh="#e3b84a", gsh2="#c99a2f", gtie="#3c6e8f", gtie2="#2b526c", ghair="#8a4a2a", ghair2="#a8613a", gtro="#5b5347", gshoe="#33291f", hs="#23262d", hs2="#4a505c", tagw="#f7f2e4", red="#d8302f", jail="#e8742a", jail2="#c65c18", box="#c39a63", box2="#a67d48", boxd="#7a5a32", foil="#c9ced6", foil2="#9aa1ac", white="#ffffff", tape="#e9dcb8", blue="#3f7fd0", mst="#3a2a22", bulb="#ffcf3a", nvy="#26324f", stub="#c79a7c")
PAL[:] = list(C.values()); I.update({k: i for i, k in enumerate(C)})
SKG = skin_of("mayor")


def copyfaces(who):
    os.makedirs(os.path.join(A, who, "faces"), exist_ok=True)
    for p in glob.glob(os.path.join(A, "kubo_k", "faces", "*.png")): shutil.copy(p, os.path.join(A, who, "faces"))


def paint_g(jail):
    def fn(part, x, y, z, n):
        if part == "Head": return cloth(SKG, x, y, z, 0.02)
        if "Leg" in part: return folds(cloth(C["jail" if jail else "gtro"], x, y, z), x, y, z, part)
        c = folds(cloth(C["jail" if jail else "gsh"], x, y, z), x, y, z, part); side = z if abs(n[0]) > 0.5 else x
        if not jail: put(c, np.abs((side * 2.6) % 1 - 0.5) < 0.05, C["gsh2"])
        if not jail and part == "Torso": m = (np.abs(x) > 0.72) & (y > 0.30) & (y < 0.72); c[m] = c[m] * 0.86                       # ter lekesi
        if "Arm" in part: put(c, y < (0.25 if jail else 0.10), SKG)
        return c
    return fn


def gtorso(jail, mess=0):
    t = P3()
    for s in (-1, 1): t.slab([(s * 0.05, 0.86), (s * 0.32, 0.68), (s * 0.44, 1.02), (s * 0.12, 1.05)], -0.60, -0.48, "jail2" if jail else "gsh2")
    if jail:
        t.b((0, 0.05, -0.515), (0.05, 1.5, 0.05), "jail2").b((0.42, 0.34, -0.53), (0.60, 0.22, 0.05), "tagw")
        for k in range(5): t.b((0.22 + 0.10 * k, 0.34, -0.56), (0.05, 0.13, 0.02), "hs")
        return t.b((0, -0.95, 0), (2.02, 0.09, 1.04), "jail2")
    if mess: t.b((0.10, 0.80, -0.505), (0.34, 0.34, 0.03), "white")                                                  # açık yaka
    if mess < 2: t.slab([(-0.10, 0.74 - 0.14 * mess), (0.10, 0.74 - 0.14 * mess), (0.08, 0.56 - 0.14 * mess), (-0.08, 0.56 - 0.14 * mess)], -0.64, -0.51, "gtie2").slab([(-0.07, 0.56 - 0.14 * mess), (0.07, 0.56 - 0.14 * mess), (0.19 + 0.16 * mess, -0.42), (0.02 + 0.2 * mess, -0.62), (-0.13 + 0.14 * mess, -0.42)], -0.60, -0.51, "gtie")          # gevşek kravat
    for k in range(3 if mess < 2 else 0): t.b((0.0 + (0.02 + 0.07 * mess) * k, 0.34 - 0.10 * mess - 0.28 * k, -0.605), (0.20 + 0.04 * k, 0.05, 0.02), "gtie2", rz=24)
    t.b((-0.52, 0.24, -0.53), (0.46, 0.44, 0.06), "gsh2").b((-0.52, 0.45, -0.54), (0.48, 0.05, 0.07), "gsh")
    for k, c_ in enumerate(("red", "blue", "hs")): t.b((-0.64 + 0.11 * k, 0.50, -0.55), (0.05, 0.22, 0.05), c_)                    # cepte üç kalem
    t.b((0.50, 0.34, -0.55), (0.46, 0.28, 0.04), "tagw").b((0.50, 0.44, -0.575), (0.46, 0.08, 0.02), "blue").b((0.50, 0.31, -0.575), (0.32, 0.05, 0.02), "hs")
    return t.b((0, -0.93, 0), (2.03, 0.13, 1.05), "gshoe").b((0, -0.93, -0.54), (0.20, 0.15, 0.05), "gold")


def ghead(jail, mess=0):
    h = P3()
    for s in (-1, 1):                                                                                              # yanlarda saç, tepe açık
        h.b((s * 0.625, 0.06, 0.18), (0.12, 0.52, 0.70), "ghair").b((s * 0.67, 0.00, 0.20), (0.06, 0.34, 0.56), "ghair2").b((s * 0.27, 0.335, -0.635), (0.33, 0.085, 0.07), "ghair", rz=-s * 6)
    h.b((0, 0.06, 0.60), (1.24, 0.56, 0.12), "ghair")
    for k in range(5): h.b((-0.30 + 0.15 * k, 0.615, 0.02), (0.045, 0.05, 0.96), "ghair2", ry=10, rz=4)                            # taranmış beş tel
    if mess:                                                                                                       # sakal gölgesi, dağılmış saç
        for s_ in (-1, 1): h.b((s_ * 0.36, -0.40, -0.618), (0.46, 0.16, 0.03), "stub").b((s_ * 0.60, -0.22, -0.56), (0.05, 0.50, 0.14), "stub")
        h.b((0, -0.47, -0.618), (0.5, 0.12, 0.03), "stub")
        for k in range(4 + 3 * mess): h.b((-0.34 + 0.11 * k, 0.72 + 0.05 * (k % 2), 0.10 * (k % 3)), (0.045, 0.24 + 0.05 * (k % 3), 0.05), "ghair2", rz=-28 + 9 * k)
    if mess == 2:                                                                                                  # kravat alnında
        h.b((0, 0.44, -0.60), (1.28, 0.15, 0.07), "gtie").b((0, 0.44, 0.60), (1.30, 0.15, 0.07), "gtie").b((0.64, 0.44, 0), (0.06, 0.15, 1.24), "gtie").b((-0.64, 0.44, 0), (0.06, 0.15, 1.24), "gtie").b((0.70, 0.14, 0.34), (0.05, 0.66, 0.20), "gtie2", rx=-12).b((0.70, 0.20, 0.10), (0.05, 0.50, 0.16), "gtie", rx=14)
    if not jail:
        n = 22
        for k in range(n):
            a = math.pi * (k + 0.5) / n; x, y = 0.76 * math.cos(a), 0.10 + 0.66 * math.sin(a); h.b((x, y, 0.02), (0.13, 0.06, 0.13), "hs", rz=math.degrees(math.atan2(0.66 * math.cos(a), -0.76 * math.sin(a))))
        for s in (-1, 1): h.b((s * 0.74, 0.02, 0.02), (0.15, 0.36, 0.34), "hs2").b((s * 0.83, 0.02, 0.02), (0.06, 0.24, 0.22), "hs")
        h.b((0.72, -0.24, -0.30), (0.05, 0.06, 0.66), "hs", rx=24).b((0.60, -0.37, -0.66), (0.26, 0.06, 0.06), "hs", ry=20).b((0.46, -0.38, -0.72), (0.14, 0.12, 0.12), "hs2")      # mikrofon kolu
    return h


gl = lambda: P3().b((0, -0.955, -0.07), (1.05, 0.09, 1.20), "hs").b((0, -0.82, -0.10), (1.04, 0.20, 1.12), "gshoe").b((0, -0.70, 0), (1.05, 0.06, 1.05), "gshoe")  # noqa: E731
for nm, j, mess in (("plunk", False, 0), ("plunk_2", False, 1), ("plunk_3", False, 2), ("plunk_jail", True, 0)):
    ar = lambda: P3().b((0, 0.27 if j else 0.12, 0), (1.10, 0.10, 1.10), "jail2" if j else "gsh2")  # noqa: E731
    w = ar(); ar2 = ar()
    if not j: w.b((0, -0.52, 0), (1.08, 0.12, 1.08), "hs").b((0.55, -0.52, 0), (0.05, 0.28, 0.30), "gold")                          # saat
    build(nm, "mayor", paint_g(j), {"Torso": gtorso(j, mess), "Head": ghead(j, mess), "Right Arm": ar2, "Left Arm": w, "Right Leg": gl(), "Left Leg": gl()}, keep=()); copyfaces(nm)

h = cans("bone", "ink", "wine", r=(0.80, 0.74))
for s in (-1, 1): h.b((s * 0.15, -0.165, -0.645), (0.32, 0.14, 0.10), "mst", rz=s * 8).b((s * 0.37, -0.20, -0.64), (0.19, 0.10, 0.09), "mst", rz=-s * 30).b((s * 0.46, -0.13, -0.635), (0.07, 0.13, 0.08), "mst")
wear("kubo_stache", LB, h); copyfaces("kubo_stache")

b = P3().b((0, 0.16, 0), (1.62, 1.50, 1.50), "box").b((0, 0.925, 0), (1.66, 0.05, 1.54), "box2").b((0, 0.955, 0), (0.24, 0.03, 1.56), "tape").b((0, 0.70, -0.765), (0.24, 0.45, 0.02), "tape")
for s in (-1, 1):
    b.cyl(0.33, 0.25, 0.25, 0.08, I["foil"], cx=s * 0.36, cz=-0.79, axis="z", sides=26).cyl(0.33, 0.19, 0.19, 0.05, I["white"], cx=s * 0.36, cz=-0.83, axis="z", sides=26).cyl(0.33, 0.085, 0.085, 0.04, I["hs"], cx=s * 0.34, cz=-0.86, axis="z", sides=20)
    b.b((s * 0.86, 0.20, 0), (0.12, 0.40, 0.40), "foil2").b((s * 0.95, 0.20, 0), (0.08, 0.26, 0.26), "red")
b.b((0, -0.22, -0.77), (0.94, 0.28, 0.04), "hs")
for k in range(6): b.b((-0.38 + 0.152 * k, -0.22, -0.795), (0.10, 0.20, 0.03), "foil")
b.b((0.30, 1.18, 0), (0.05, 0.46, 0.05), "foil2", rz=-8).cyl(1.46, 0.12, 0.12, 0.20, I["red"], cx=0.27, sides=18).b((-0.40, 1.06, 0), (0.05, 0.24, 0.05), "foil2").cyl(1.20, 0.08, 0.08, 0.14, I["bulb"], cx=-0.40, sides=16)
def foil(col, rib, rib2, extra=None):
    a = P3()
    for k in range(6): a.b((0, 0.72 - 0.27 * k, 0), (1.10, 0.16, 1.10), "foil" if k % 2 else "foil2")
    return a
LBB = dict(LB); LBB["arm"] = lambda s: foil(0, 0, 0); _t = P3().b((0, 0.05, -0.56), (1.50, 1.44, 0.14), "box").b((0, 0.05, 0.56), (1.50, 1.44, 0.14), "box").b((0, 0.30, -0.64), (1.14, 0.56, 0.04), "hs")
for k, c_ in enumerate(("red", "bulb", "blue", "apr" if "apr" in C else "white")): _t.cyl(0.36, 0.10, 0.10, 0.06, I[c_], cx=-0.40 + 0.27 * k, cz=-0.67, axis="z", sides=18)
for k in range(5): _t.b((-0.40 + 0.20 * k, 0.15, -0.67), (0.12, 0.05, 0.03), "foil")
_t.b((0, -0.38, -0.64), (0.90, 0.08, 0.03), "boxd").b((0, -0.54, -0.64), (0.60, 0.08, 0.03), "boxd")
for s in (-1, 1): _t.b((s * 0.55, 0.98, 0), (0.24, 0.07, 1.26), "tape")
LBB["torso"] = _t; wear("kubo_bot", LBB, b); copyfaces("kubo_bot"); 
def paint_p(part, x, y, z, n):
    if part == "Head": return cloth(SKG, x, y, z, 0.02)
    c = folds(cloth("#26324f" if "Leg" not in part else "#1d2740", x, y, z), x, y, z, part)
    if "Arm" in part: put(c, y < -0.66, SKG)
    return c


def cop(nm, mus):
    t = P3().b((0, -0.90, 0), (2.03, 0.18, 1.06), "hs").b((0, -0.90, -0.55), (0.30, 0.22, 0.05), "gold").b((-0.5, 0.36, -0.53), (0.24, 0.30, 0.05), "gold").b((-0.5, 0.36, -0.56), (0.12, 0.15, 0.03), "bulb").b((0.5, 0.36, -0.53), (0.46, 0.13, 0.05), "foil").b((0, 0.05, -0.515), (0.05, 1.6, 0.04), "hs")
    for s in (-1, 1): t.slab([(s * 0.04, 0.86), (s * 0.32, 0.66), (s * 0.44, 1.02), (s * 0.12, 1.05)], -0.60, -0.48, "hs").b((s * 0.5, 0.02, -0.53), (0.44, 0.07, 0.05), "hs").b((s * 0.72, -0.88, -0.54), (0.30, 0.34, 0.14), "hs")
    h = P3().b((0, 0.62, 0), (1.36, 0.20, 1.36), "hs").b((0, 0.84, 0.02), (1.66, 0.30, 1.62), "nvy" if "nvy" in C else "gtie2").b((0, 0.53, -0.84), (1.10, 0.06, 0.44), "hs", rx=-10).b((0, 0.80, -0.82), (0.24, 0.26, 0.06), "gold")
    for s in (-1, 1): h.b((s * 0.625, 0.16, 0.10), (0.10, 0.50, 0.90), "mst"); h.b((s * 0.27, 0.335, -0.635), (0.33, 0.07, 0.06), "mst", rz=-s * 4)
    h.b((0, 0.10, 0.60), (1.24, 0.60, 0.12), "mst")
    if mus: h.b((-0.18, -0.15, -0.645), (0.36, 0.13, 0.10), "mst", rz=-10).b((0.18, -0.15, -0.645), (0.36, 0.13, 0.10), "mst", rz=10)
    ar = lambda: P3().b((0, 0.97, 0), (0.8, 0.08, 1.0), "gold").b((0, -0.60, 0), (1.06, 0.10, 1.06), "hs")  # noqa: E731
    build(nm, "mayor", paint_p, {"Torso": t, "Head": h, "Right Arm": ar(), "Left Arm": ar(), "Right Leg": gl(), "Left Leg": gl()}, keep=()); copyfaces(nm)


cop("cop_a", True); cop("cop_b", False)
for w_ in ("ben", "tess", "kai", "clerk", "dex", "nora", "gendarme", "captain"): copyfaces(w_)
print("dolandırıcı kadrosu hazır")
