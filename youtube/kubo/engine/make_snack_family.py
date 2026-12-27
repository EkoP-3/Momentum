"""Kubo'nun pijamalı anne babası (gece atıştırması bölümü). Kullanım (motor kökünde): python make_snack_family.py"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
_s = open(os.path.join(HERE, "make_kubo_looks.py")).read().replace("os.path.abspath(__file__)", repr(os.path.join(HERE, "x")))
exec(_s[:_s.index("\n# ------------------------------------------------------------ A:")])
C.update(pjb="#aebfd8", pjb2="#54719d", pjc="#eef0f2", robe="#c77f86", robe2="#a9626b", robe3="#f1e4dc", curl="#e7a3b0", curl2="#c97a8b", brn="#4b3024", brn2="#5f3f2f", msk="#39456b", msk2="#7f8fc0", slip="#8a5f48")
PAL[:] = list(C.values()); I.update({k: i for i, k in enumerate(C)})


def pj(base, stripe, skin, robe=None, dots=False):
    """Çizgili ya da puantiyeli pijama; robe: üstüne sabahlık rengi (kol ve gövde)."""
    def fn(part, x, y, z, n):
        side = z if abs(n[0]) > 0.5 else x
        def pat(c):
            if dots:
                put(c, ((side * 4 + 0.25) % 1 - 0.5) ** 2 + ((y * 4) % 1 - 0.5) ** 2 < 0.035, stripe)
            else:
                put(c, np.abs((side * 5.0) % 1 - 0.5) < 0.13, stripe)
            return c
        if part == "Head":
            return cloth(skin, x, y, z, 0.02)
        if robe and ("Arm" in part or part == "Torso"):
            c = folds(cloth(robe, x, y, z), x, y, z, part)
            if part == "Torso" and n[2] < -0.5:
                m = np.abs(x) < 0.34; c[m] = pat(cloth(base, x, y, z))[m]
        else:
            c = folds(pat(cloth(base, x, y, z)), x, y, z, part)
        if "Arm" in part:
            put(c, y < -0.72, skin)
        return c
    return fn


def mask(a, y=0.41):
    """Alna itilmiş uyku bandı."""
    a.c(y, 0.655, 0.655, 0.09, "msk")
    for s in (-1, 1):
        a.b((s * 0.22, y - 0.01, -0.655), (0.36, 0.22, 0.09), "msk2", rz=s * 5).b((s * 0.22, y - 0.01, -0.69), (0.28, 0.15, 0.05), "msk", rz=s * 5)
    return a


def slipper(col, col2):
    return P3().b((0, -0.95, -0.08), (1.05, 0.09, 1.20), col2).b((0, -0.82, -0.34), (1.05, 0.20, 0.52), col)


# baba: Kubo gibi kel, yanlarda saç; mavi çizgili pijama
t = P3()
for s in (-1, 1):
    t.slab([(s * 0.05, 0.46), (s * 0.20, 0.44), (s * 0.60, 0.72), (s * 0.62, 1.03), (s * 0.40, 1.05)], -0.60, -0.46, "pjc")
t.b((0, -0.22, -0.515), (0.10, 1.40, 0.04), "pjb2").b((0.52, 0.12, -0.52), (0.46, 0.44, 0.05), "pjc").b((0.52, 0.32, -0.535), (0.48, 0.07, 0.05), "pjb2").b((0, 1.02, 0.42), (1.24, 0.14, 0.26), "pjc")
for k in range(4):
    t.cyl(-0.72 + k * 0.34, 0.055, 0.055, 0.04, I["pjc"], cx=0, cz=-0.55, axis="z", sides=14)
h = mask(P3())
h.b((0, 0.02, 0.58), (1.04, 0.40, 0.16), "brn")
for s in (-1, 1):
    h.b((s * 0.625, 0.06, 0.20), (0.11, 0.38, 0.62), "brn").b((s * 0.645, 0.02, 0.18), (0.10, 0.20, 0.44), "brn2")
arms_ = lambda c: {p: P3().b((0, -0.64, 0), (1.07, 0.16, 1.07), c) for p in ("Right Arm", "Left Arm")}  # noqa: E731
legs_ = lambda a, b: {p: slipper(a, b) for p in ("Right Leg", "Left Leg")}  # noqa: E731
build("kubo_dad", "dad", pj(C["pjb"], C["pjb2"], skin_of("dad")), dict(Torso=t, Head=h, **arms_("pjc"), **legs_("slip", "pjc")), keep=())

# anne: gül kurusu sabahlık, bigudiler
t = P3()
for s in (-1, 1):
    t.slab([(s * 0.10, -0.20), (s * 0.30, -0.24), (s * 0.66, 0.62), (s * 0.66, 1.03), (s * 0.40, 1.05)], -0.61, -0.46, "robe3")
t.b((0, -0.36, 0), (2.07, 0.20, 1.09), "robe2").b((0.10, -0.36, -0.57), (0.26, 0.24, 0.10), "robe3").b((0.02, -0.62, -0.555), (0.11, 0.42, 0.05), "robe3", rz=-8).b((0.22, -0.60, -0.555), (0.11, 0.36, 0.05), "robe3", rz=10).b((0, 1.03, 0.40), (1.32, 0.16, 0.30), "robe3")
h = P3().c(0.44, 0.665, 0.655, 0.20, "brn").c(0.63, 0.655, 0.50, 0.18, "brn").b((0, 0.04, 0.46), (1.06, 0.84, 0.40), "brn")
for s in (-1, 1):
    h.b((s * 0.62, 0.10, 0.12), (0.13, 0.72, 0.60), "brn")
for x, y, z in ((-0.36, 0.62, -0.46), (0.0, 0.66, -0.50), (0.36, 0.62, -0.46), (-0.32, 0.82, -0.08), (0.02, 0.86, -0.08), (0.36, 0.82, -0.08), (-0.2, 0.80, 0.30), (0.2, 0.80, 0.30)):
    h.cyl(x, 0.15, 0.15, 0.30, I["curl"], cx=y, cz=z, axis="x", sides=18) if False else h.b((x, y, z), (0.29, 0.25, 0.25), "curl", rx=22).b((x, y, z), (0.32, 0.05, 0.27), "curl2", rx=22).b((x, y, z), (0.31, 0.27, 0.05), "brn2", rx=22)
for s in (-1, 1):
    for y in (0.30, 0.02):
        h.b((s * 0.72, y, 0.10), (0.24, 0.24, 0.30), "curl", rz=s * 14).b((s * 0.72, y, 0.10), (0.26, 0.05, 0.32), "curl2", rz=s * 14)
build("kubo_mom", "mom", pj("#f4ead8", "#c77f86", skin_of("mom"), robe=C["robe"], dots=True), dict(Torso=t, Head=h, **arms_("robe3"), **legs_("curl", "robe3")), keep=())
print("Anne baba hazır")
