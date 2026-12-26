"""Say My Name: komşu Walter. Kullanım (motor kökünde): python make_costumes_walter.py"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
src71 = open(os.path.join(HERE, "make_costumes_1971.py")).read()
exec(src71[:src71.index('\nSK = skin_of("dad")')])                                # P3, fit, faces, build
C.update(card="#55703f", card2="#41582f", wht="#f1eee6", slip="#8e3b45", patch="#8a5a34")
PAL = list(C.values()); I = {k: i for i, k in enumerate(C)}
SK = skin_of("dad")


def paint_w(part, x, y, z, n):
    c = cloth("#55703f", x, y, z)
    if "Arm" in part:
        put(c, y < -0.66, SK)
    elif "Leg" in part:
        c = cloth("#6b5a4a", x, y, z)
    elif part == "Torso":
        put(c, ((x * 9) % 1 < 0.10), "#4b6437")
    return c


t = P3().slab([(-0.30, 0.95), (0.30, 0.95), (0.03, -0.30), (-0.03, -0.30)], -0.53, -0.49, "cream")
for s in (-1, 1):
    t.slab([(s * 0.03, -0.32), (s * 0.12, -0.32), (s * 0.42, 0.95), (s * 0.30, 0.95)], -0.56, -0.49, "card2")
    t.slab([(s * 0.05, 0.74), (s * 0.27, 0.94), (s * 0.33, 0.78), (s * 0.17, 0.58)], -0.60, -0.49, "white")
    t.b((s * 0.56, -0.52, -0.515), (0.50, 0.40, 0.05), "card2").b((s * 0.56, -0.33, -0.535), (0.52, 0.07, 0.05), "card")
t.slab([(-0.09, -0.30), (0.09, -0.30), (0.09, -0.88), (-0.09, -0.88)], -0.55, -0.49, "card2")
for y in (-0.38, -0.58, -0.78):
    t.cyl(y, 0.06, 0.06, 0.05, I["brown"], cx=0, cz=-0.55, axis="z", sides=14)
t.slab([(-0.06, 0.66), (0.06, 0.66), (0.05, 0.56), (-0.05, 0.56)], -0.64, -0.49, "slip")          # papyon
for s in (-1, 1):
    t.slab([(s * 0.05, 0.64), (s * 0.05, 0.58), (s * 0.26, 0.50), (s * 0.26, 0.72)], -0.63, -0.605, "slip")
t.b((0, -0.94, 0), (1.98, 0.12, 1.07), "card2")
def head(mad=False):
    h = P3().b((0, 0.02, 0.45), (1.06, 0.62, 0.36), "wht")                                  # kel tepe, yanlarda kabarık beyaz saç
    for s in (-1, 1):
        h.b((s * 0.62, 0.06, 0.16), (0.22, 0.52, 0.56), "wht").b((s * 0.70, 0.10, 0.26), (0.18, 0.34, 0.34), "wht", rz=s * 14)
        if mad:
            h.b((s * 0.27, 0.30, -0.735), (0.44, 0.15, 0.09), "wht", rz=s * 22)                     # çatık kaş, gözlüğün önünde
        else:
            h.b((s * 0.27, 0.345, -0.63), (0.36, 0.13, 0.13), "wht", rz=-s * 10)                    # gür kaş
        h.b((s * 0.16, -0.185, -0.62), (0.32, 0.17, 0.14), "wht", rz=s * 14).b((s * 0.36, -0.25, -0.60), (0.18, 0.13, 0.11), "wht", rz=s * 34)   # bıyık
        for k in range(18):
            a = 2 * math.pi * k / 18
            h.b((s * 0.25 + 0.205 * math.cos(a), 0.08 + 0.205 * math.sin(a), -0.66), (0.085, 0.045, 0.05), "gold", rz=math.degrees(a) + 90)
        h.b((s * 0.60, 0.10, -0.34), (0.04, 0.05, 0.62), "gold")
    h.b((0, 0.10, -0.66), (0.11, 0.045, 0.05), "gold")
    return h


arm = lambda: P3().b((0, -0.56, 0), (1.08, 0.18, 1.08), "card2").b((0, -0.10, 0.52), (0.52, 0.52, 0.05), "patch").b((0, 0.97, 0), (0.7, 0.06, 0.96), "card2")  # noqa: E731
leg = lambda: P3().b((0, -0.955, -0.06), (1.05, 0.09, 1.18), "dkbr").b((0, -0.80, -0.12), (1.04, 0.24, 1.10), "slip").b((0, -0.66, -0.42), (0.96, 0.08, 0.5), "cream")  # noqa: E731
for nm, mad in (("walter", False), ("walter_mad", True)):
    build(nm, "dad", paint_w, {"Torso": t, "Head": head(mad), "Right Arm": arm(), "Left Arm": arm(), "Right Leg": leg(), "Left Leg": leg()}, keep=())
    faces(nm, top=0.30)
fd = os.path.join(A, "walter_mad", "faces")                                              # kızgın: kısık göz + asık ağız / sıkılı diş
lid = np.array(Image.open(os.path.join(fd, "sus.png")).convert("RGBA")); cut = int(lid.shape[0] * 0.60)
lid[:int(lid.shape[0] * 0.32), :, 3] = 0
for f in ("angry", "furious"):
    m = np.array(Image.open(os.path.join(fd, f + ".png")).convert("RGBA")); m[:cut] = lid[:cut]
    Image.fromarray(m).save(os.path.join(fd, f + ".png"))
print("Walter hazır")
