"""Bebek odası ve koridor. +x ekranın solu, kamera +y tarafında."""
import math, os, random, sys
sys.path[:0] = [os.path.expanduser("~/town-story-engine/bounce/render")]
import bpy
import sets as S, snack_kit as Q, snack_rooms as R
from sets import Batch, emit_mat
from snack_kit import P, fin, grain
rad = math.radians
WY = -5.0; CRIB = (4.5, -2.7); TANK = (-3.3, -4.0, 3.2); H = 9.6


def ball(name, r, m, loc=(0, 0, 0), parent=None, sx=1, sy=1, sz=1):
    o = Q.lathe(name, [(r * math.sin(math.pi * i / 16), -r * math.cos(math.pi * i / 16)) for i in range(17)], m, parent, 32, loc); o.scale = (sx, sy, sz); return o


def star(name, r, m, loc, parent=None, d=0.06, rot=0.0):
    p = [((r if i % 2 == 0 else r * 0.45) * math.sin(math.pi * i / 5), (r if i % 2 == 0 else r * 0.45) * math.cos(math.pi * i / 5)) for i in range(10)]; vs = [(x, d, z) for x, z in p] + [(x, 0, z) for x, z in p] + [(0, d * 1.6, 0)]
    fs = [(i, 20, (i + 1) % 10) for i in range(10)] + [(i, (i + 1) % 10, 10 + (i + 1) % 10, 10 + i) for i in range(10)]
    me = bpy.data.meshes.new(name); me.from_pydata(vs, [], fs); me.materials.append(m); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); o.location = loc; o.parent = parent; o.rotation_euler = (0, rad(rot), 0); return o


def crib():
    cx, cy = CRIB; w, d = 3.7, 2.7; B = Batch("crib"); wd = P("#f6f1e6", 0.4, coat=0.2); wd2 = grain("cribw", "#c58d57", "#dcab75", "x", 0.4, 0.2)
    for sx in (-1, 1):
        for sy in (-1, 1): B.box((cx + sx * w / 2, cy + sy * d / 2, 1.75 if sy < 0 else 1.45), (0.2, 0.2, 3.5 if sy < 0 else 2.9), wd2)
    for sy, top in ((-1, 3.4), (1, 2.75)):
        B.box((cx, cy + sy * d / 2, top), (w, 0.2, 0.2), wd2); B.box((cx, cy + sy * d / 2, 0.85), (w, 0.16, 0.2), wd)
        for i in range(9): B.box((cx - w / 2 + w * (i + 1) / 10, cy + sy * d / 2, (0.85 + top) / 2), (0.11, 0.11, top - 0.85), wd)
    for sx in (-1, 1):
        B.box((cx + sx * w / 2, cy, 2.75), (0.18, d, 0.2), wd2); B.box((cx + sx * w / 2, cy, 0.85), (0.16, d, 0.2), wd)
        for i in range(6): B.box((cx + sx * w / 2, cy - d / 2 + d * (i + 1) / 7, 1.8), (0.11, 0.11, 1.8), wd)
    B.box((cx, cy, 0.95), (w - 0.15, d - 0.15, 0.12), wd2); B.box((cx, cy, 1.25), (w - 0.25, d - 0.25, 0.5), P("#fdfbf4", 0.9)); fin(B, 0.035)
    p = S.box("pillow", (cx, cy - 0.75, 1.78), (1.9, 1.0, 0.42), P("#cfe3f7", 0.95), bevel=0.18); p.rotation_euler = (rad(-28), 0, 0)


def mobile():
    x, y = CRIB[0], CRIB[1] - 0.3; B = Batch("mob"); m = P("#f6f1e6", 0.4); B.box((x, y, 8.3), (0.04, 0.04, 2.6), m); B.box((x, y, 6.95), (2.0, 0.09, 0.09), m); B.box((x, y, 6.95), (0.09, 2.0, 0.09), m); fin(B, 0.02)
    for i, (dx, dy, c) in enumerate(((0.95, 0, "#ffd45c"), (-0.95, 0, "#8fd6b4"), (0, 0.95, "#f39aa8"), (0, -0.95, "#8fb6ee"))):
        S.box("mst", (x + dx, y + dy, 6.6 - 0.12 * (i % 2)), (0.025, 0.025, 0.7), m, bevel=0.0); star("mob%d" % i, 0.34, P(c, 0.5), (x + dx, y + dy, 6.1 - 0.12 * (i % 2)), rot=15 * i)


def dresser():
    x, y, z = TANK; B = Batch("dres"); w = P("#f3ead8", 0.45, coat=0.2); f = P("#e3d5b9", 0.5); g = P("#d9a53c", 0.25, 1.0)
    B.box((x, y, z - 0.09), (4.4, 1.9, 0.18), grain("drt", "#c58d57", "#dcab75", "x", 0.4, 0.2)); B.box((x, y - 0.05, 1.65), (4.2, 1.7, 2.75), w)
    for i in range(3):
        for s in (-1, 1): B.box((x + s * 1.03, y + 0.83, 0.75 + 0.9 * i), (1.9, 0.08, 0.76), f); B.box((x + s * 1.03, y + 0.93, 0.75 + 0.9 * i), (0.4, 0.12, 0.1), g)
    for s in (-1, 1): B.box((x + s * 1.85, y, 0.14), (0.24, 1.5, 0.28), w)
    fin(B, 0.03)


def tank(x=TANK[0], y=TANK[1], z=TANK[2]):
    """Open-front tank: glowing water, sand, weeds; glass is only edges and a highlight."""
    B = Batch("tank"); e = P("#2b3440", 0.3); w, d, h = 2.1, 1.2, 1.55
    B.box((x, y - d / 2, z + 0.06 + h / 2), (w, 0.04, h), emit_mat("wat", "#2f8fd0", 0.9)); B.box((x, y, z + 0.05), (w + 0.12, d + 0.12, 0.12), e)
    for s in (-1, 1): B.box((x + s * w / 2, y, z + h / 2), (0.05, d, h), emit_mat("wats", "#3f9fdc", 0.7)); B.box((x + s * w / 2, y + d / 2, z + h / 2 + 0.05), (0.06, 0.06, h + 0.1), e)
    for q in (z + h + 0.08,): B.box((x, y + d / 2, q), (w + 0.1, 0.08, 0.1), e); B.box((x, y - d / 2, q), (w + 0.1, 0.08, 0.1), e)
    B.box((x, y, z + 0.19), (w - 0.05, d - 0.05, 0.18), P("#f0cf8a", 0.95)); fin(B, 0.015, 1)
    r = random.Random(2)
    for i, (dx, c) in enumerate(((0.75, "#3fae6a"), (0.6, "#2f8f58"), (-0.82, "#3fae6a"))):
        for k in range(5): S.box("weed", (x + dx + 0.06 * math.sin(k * 1.4 + i), y - 0.25 + 0.1 * i, z + 0.36 + 0.2 * k), (0.13 - 0.015 * k, 0.05, 0.24), P(c, 0.6), yaw=r.uniform(-20, 20), bevel=0.02)
    S.box("castle", (x - 0.45, y - 0.3, z + 0.5), (0.4, 0.3, 0.5), P("#d98a8a", 0.8), bevel=0.03); Q.lathe("roof", [(0.3, 0), (0, 0.35)], P("#8e5bd0", 0.7), None, 20, (x - 0.45, y - 0.3, z + 0.75))
    Q.lamp_light("tankl", "POINT", (x, y + 1.1, z + 1.0), "#5fc0ff", 60, 0.4)


def teddy(x, y, z=0.0, yaw=0, s=1.0, c="#a9713f"):
    e = Q.empty("teddy", (x, y, z)); e.rotation_euler = (0, 0, rad(yaw)); e.scale = (s,) * 3; m, l, k = P(c, 0.95), P("#e2bd8d", 0.95), P("#1c1512", 0.4)
    ball("tb", 0.55, m, (0, 0, 0.55), e, 1, 0.9, 1.05); ball("tt", 0.36, l, (0, 0.28, 0.55), e, 1, 0.75, 1.1); ball("th", 0.45, m, (0, 0.05, 1.42), e); ball("tm", 0.2, l, (0, 0.42, 1.34), e, 1.1, 0.8, 0.85); ball("tn", 0.07, k, (0, 0.58, 1.42), e)
    for q in (-1, 1): ball("te", 0.17, m, (q * 0.34, 0.02, 1.80), e); ball("ty", 0.055, k, (q * 0.17, 0.46, 1.56), e); ball("tl", 0.24, m, (q * 0.42, 0.5, 0.25), e, 0.9, 1.5, 0.9); ball("ta", 0.2, m, (q * 0.6, 0.15, 0.8), e, 0.8, 0.9, 1.5)


def blocks(x, y, L=(("A", "#e0524d", 0, 0, 10), ("B", "#4f8fd6", 0.95, 0.1, -14), ("C", "#f2b53a", 0.45, 0.82, 6))):
    for ch, c, dx, z, yw in L:
        b = S.box("blk", (x + dx, y, z + 0.4), (0.78, 0.78, 0.78), P(c, 0.6), yaw=yw, bevel=0.06); t = Q.text(ch, 0.6, P("#fff8e8", 0.6), b, (0, 0.395, 0.0), 0.012)


def frame(B, x, y, z, w, h, c, bg): B.box((x, y + 0.05, z), (w, 0.1, h), P(c, 0.5)); B.box((x, y + 0.08, z), (w - 0.24, 0.1, h - 0.24), P(bg, 0.8))


def room(lk):
    S.box("under", (0, 0, -0.45), (44, 44, 0.3), P("#1d120b", 1.0), bevel=0.0)                                                # no light through the floor gaps
    white, wains = P("#f3ecdc", 0.5, coat=0.15), P("#e9dfca", 0.55); paper = R.wallpaper("nb_paper", "#8397c6", "#8fa4d0", 1.0)
    R.floor_planks("nb_fl", -14, 12, WY - 0.2, 13, (("#a8764a", "#bd8a5b"), ("#9d6c42", "#b38052"), ("#b17f52", "#c49465")))
    B = Batch("nb_wall"); XL = 8.6
    B.box((-3, WY - 0.25, H / 2 + 1.3), (24, 0.5, H - 2.6), paper); B.box((-3, WY - 0.2, 1.3), (24, 0.6, 2.6), wains); B.box((-3, WY + 0.16, 2.66), (24, 0.26, 0.2), white); B.box((-3, WY + 0.16, 0.34), (24, 0.2, 0.68), white); B.box((-3, WY + 0.2, H - 0.25), (24, 0.4, 0.5), white)
    B.box((XL + 0.25, 3, H / 2 + 1.3), (0.5, 16, H - 2.6), paper); B.box((XL + 0.2, 3, 1.3), (0.6, 16, 2.6), wains); B.box((XL - 0.16, 3, 2.66), (0.26, 16, 0.2), white); B.box((XL - 0.16, 3, 0.34), (0.2, 16, 0.68), white); B.box((XL - 0.2, 3, H - 0.25), (0.4, 16, 0.5), white); R.ceiling(40, 24, H)
    for i in range(20):
        x = 7.9 - 1.1 * i; B.box((x, WY + 0.12, 1.5), (0.07, 0.07, 2.2), white)
    wx, wz = 0.4, 6.0                                                          # window, moon, curtains
    B.box((wx, WY + 0.10, wz), (3.0, 0.24, 3.9), white); B.box((wx, WY + 0.24, wz), (2.5, 0.08, 3.4), emit_mat("nb_sky", "#26398a", 1.3)); B.box((wx, WY + 0.31, wz), (0.12, 0.08, 3.4), white); B.box((wx, WY + 0.31, wz), (2.5, 0.08, 0.12), white); B.box((wx, WY + 0.4, wz - 2.0), (3.4, 0.6, 0.16), white); B.box((wx, WY + 0.55, wz + 2.45), (4.6, 0.1, 0.1), P("#d9a53c", 0.25, 1.0))
    cu = P("#f2c14e", 0.95)
    for s in (-1, 1):
        for k in range(6): B.box((wx + s * (1.32 + 0.16 * k), WY + 0.52 + 0.10 * (k % 2), wz + 0.0), (0.18, 0.2, 4.9), cu)
    frame(B, 7.2, WY, 6.5, 1.5, 1.8, "#c58d57", "#f7efda"); frame(B, -6.7, WY, 6.6, 1.7, 1.4, "#e0524d", "#f7efda"); frame(B, -8.6, WY, 6.2, 1.3, 1.6, "#4f8fd6", "#f7efda")
    B.box((-3.3, WY + 0.55, 6.9), (3.2, 0.9, 0.14), white)                                                                    # shelf
    fin(B, 0.03); ball("moon", 0.4, emit_mat("nb_moon", "#fff3c4", 2.6), (wx - 0.6, WY + 0.27, wz + 0.95), None, 1, 0.06, 1)
    for i, (x, z, r) in enumerate(((5.6, 8.0, 0.24), (3.4, 7.3, 0.18), (2.9, 8.2, 0.26), (6.3, 5.2, 0.16), (-1.9, 8.5, 0.22), (-5.3, 8.2, 0.26), (-7.6, 8.4, 0.18))): star("ws%d" % i, r, emit_mat("wst", "#ffe27a", 1.3), (x, WY + 0.02, z), rot=20 * i)
    ball("sun", 0.42, P("#ffd45c", 0.8), (7.2, WY + 0.17, 6.45), None, 1, 0.05, 1); star("fs", 0.42, P("#4f8fd6", 0.8), (-6.7, WY + 0.13, 6.6)); ball("fh", 0.36, P("#e0524d", 0.8), (-8.6, WY + 0.17, 6.2), None, 1, 0.05, 1)
    for i, (dx, c, h) in enumerate(((1.35, "#e0524d", 1.0), (1.12, "#f2b53a", 1.15), (0.88, "#4f8fd6", 0.95), (0.63, "#8fd6b4", 1.1), (0.38, "#8e5bd0", 0.9))): S.box("bk", (-3.3 + dx, WY + 0.6, 6.97 + h / 2), (0.2, 0.7, h), P(c, 0.8), bevel=0.02)
    teddy(-4.1, WY + 0.55, 6.97, 5, 0.62, "#c9a27c")
    G = Q.lathe("rug", [(0, 0.05), (2.9, 0.05), (3.0, 0.0)], P("#f2d27a", 0.98), None, 64, (-0.7, 0.9, 0)); Q.lathe("rug2", [(1.7, 0.065), (2.3, 0.065)], P("#fff4d6", 0.98), None, 64, (-0.7, 0.9, 0)); star("rugs", 1.1, P("#fff4d6", 0.98), (-0.7, 0.9, 0.06), d=0.004).rotation_euler = (rad(-90), 0, 0)
    crib(); mobile(); dresser(); tank(); teddy(7.4, -3.6, 0, -25, 1.25); blocks(-6.9, -3.6); ball("rball", 0.6, P("#e0524d", 0.5), (1.0, -4.1, 0.6)); S.box("rbs", (1.0, -4.1, 0.6), (0.02, 0.02, 0.02), white)
    Q.lathe("lampb", [(0.32, 0), (0.32, 0.08), (0.08, 0.14), (0.08, 0.7), (0, 0.7)], P("#f3ecdc", 0.4), None, 24, (-1.7, -4.1, 3.2)); Q.lathe("lamps", [(0.55, 0.65), (0.36, 1.35)], emit_mat("nb_lamp", "#ffc676", 2.4), None, 32, (-1.7, -4.1, 3.2)); Q.lamp_light("lamp", "POINT", (-1.7, -3.2, 4.6), "#ffb45e", 190, 0.4)
    # chair with clothes, nappies
    B = Batch("nb_ch"); w = P("#f6f1e6", 0.5); cx, cy = -8.4, -2.6
    B.box((cx, cy, 1.5), (1.8, 1.7, 0.2), w); B.box((cx, cy - 0.8, 3.0), (1.8, 0.2, 2.4), w); [B.box((cx + a * 0.8, cy + b * 0.72, 0.7), (0.18, 0.18, 1.4), w) for a in (-1, 1) for b in (-1, 1)]; B.box((cx + 0.1, cy - 0.6, 3.6), (1.3, 0.75, 1.1), P("#f39aa8", 0.98)); fin(B, 0.04)
    Q.aim(Q.lamp_light("key", "AREA", (-6, 13, 11), "#ffe6c4", 1500, (9, 6)), (0, -1, 2.5)); Q.aim(Q.lamp_light("fill", "AREA", (10, 10, 9), "#9db4ff", 700, (9, 6), shadow=False), (0, -2, 3)); Q.aim(Q.lamp_light("rim", "AREA", (0.4, -4.2, 8.6), "#a8c0ff", 260, (5, 1.4)), (0, 2, 3))


def hall(lk):
    S.box("under", (0, 0, -0.45), (44, 44, 0.3), P("#1d120b", 1.0), bevel=0.0)                                                # no light through the floor gaps
    white, wains = P("#f3ecdc", 0.5, coat=0.15), P("#e6d3b4", 0.55); paper = R.wallpaper("hb_paper", "#cfae84", "#d8ba92", 0.9); dw, dh = 3.3, 7.2
    R.floor_planks("hb_fl", -14, 14, WY - 8, 13, (("#7a4a2b", "#93603a"), ("#6f4226", "#875533"), ("#82502f", "#9c6840"))); B = Batch("hb_wall")
    for a, b in ((-14, -dw / 2), (dw / 2, 14)):
        c, w = (a + b) / 2, b - a; B.box((c, WY - 0.25, H / 2 + 1.3), (w, 0.5, H - 2.6), paper); B.box((c, WY - 0.2, 1.3), (w, 0.6, 2.6), wains); B.box((c, WY + 0.16, 2.66), (w, 0.26, 0.2), white); B.box((c, WY + 0.16, 0.34), (w, 0.2, 0.68), white)
        for k in range(8): B.box((c + (k - 3.5) * 1.5, WY + 0.12, 1.5), (0.08, 0.08, 2.2), white)
    B.box((0, WY - 0.25, dh + (H - dh) / 2), (dw, 0.5, H - dh), paper); B.box((0, WY + 0.2, H - 0.25), (28, 0.4, 0.5), white); R.casing(B, 0, dw, dh, white, WY); R.ceiling(40, 26, H)
    blue = P("#7d95c9", 0.9); B.box((0, WY - 6.0, 5), (14, 0.3, 10), blue); [B.box((s * 5.5, WY - 3, 5), (0.3, 6, 10), blue) for s in (-1, 1)]
    frame(B, 3.4, WY, 6.4, 1.5, 1.9, "#d9a53c", "#2f5d73"); frame(B, 5.3, WY, 5.8, 1.3, 1.4, "#5a3520", "#f7efda"); frame(B, -3.5, WY, 6.2, 1.8, 1.5, "#5a3520", "#6d8f63")
    fin(B, 0.03); ball("pf", 0.42, P("#ffe0b0", 0.8), (3.4, WY + 0.17, 6.3), None, 1, 0.05, 1.1); star("pf2", 0.38, P("#e0524d", 0.8), (5.3, WY + 0.13, 5.8)); ball("pf3", 0.4, P("#f2d27a", 0.8), (-3.2, WY + 0.17, 6.4), None, 1, 0.05, 1)
    G = Batch("hb_rug"); [G.box((0, 0.6, 0.02 + i * 0.012), (16 - i * 0.5, w, 0.02), P(c, 0.95)) for i, (w, c) in enumerate(((4.4, "#f0dcae"), (4.0, "#2f5d73"), (3.0, "#f0dcae"), (2.8, "#37708a")))]; fin(G, 0.005, 1)
    B = Batch("hb_tb"); wd = grain("hb_wd", "#5a3520", "#74482c", "x", 0.35, 0.35); tx = -3.6; B.box((tx, WY + 0.9, 2.6), (2.4, 1.2, 0.16), wd); [B.box((tx + a, WY + 0.9 + b, 1.3), (0.16, 0.16, 2.6), wd) for a in (-1.05, 1.05) for b in (-0.45, 0.45)]; fin(B, 0.03)
    Q.lathe("hlb", [(0.3, 0), (0.42, 0.5), (0.12, 0.95), (0, 0.95)], P("#f3ecdc", 0.3, coat=0.5), None, 28, (tx - 0.4, WY + 0.9, 2.68)); Q.lathe("hls", [(0.72, 0.9), (0.42, 1.7)], emit_mat("hb_l", "#ffcf86", 2.2), None, 32, (tx - 0.4, WY + 0.9, 2.68)); Q.lamp_light("hll", "POINT", (tx - 0.2, WY + 2.0, 4.4), "#ffb45e", 230, 0.4)
    B = Batch("hb_bk"); w = P("#d9c49a", 0.85); bx, by = 3.9, WY + 1.3                                                           # laundry, nappies
    for k in range(4): [B.box((bx, by + s * 0.68, 0.2 + 0.36 * k), (1.9, 0.08, 0.24), w) for s in (-1, 1)]; [B.box((bx + s * 0.92, by, 0.2 + 0.36 * k), (0.08, 1.4, 0.24), w) for s in (-1, 1)]
    B.box((bx, by, 0.1), (1.8, 1.3, 0.1), w); fin(B, 0.02)
    for i, (dx, dy, z, a, c, q) in enumerate(((-0.35, 0.1, 1.5, 14, "#8fd6b4", (1.1, 0.9, 0.34)), (0.4, -0.1, 1.58, -20, "#fff8ea", (0.95, 1.0, 0.3)), (0.05, 0.25, 1.82, 35, "#f39aa8", (1.0, 0.7, 0.26)))): S.box("cl%d" % i, (bx + dx, by + dy, z), q, P(c, 0.95), yaw=a, bevel=0.1).rotation_euler[1] = rad(8 * (-1) ** i)
    teddy(5.8, WY + 1.4, 0, -20, 0.9); blocks(-5.7, WY + 1.4, (("Z", "#8e5bd0", 0, 0, 12), ("Z", "#4f8fd6", -0.95, 0, -8)))
    Q.aim(Q.lamp_light("key", "AREA", (-6, 13, 11), "#ffe6c4", 1500, (9, 6)), (0, -1, 2.5)); Q.aim(Q.lamp_light("fill", "AREA", (10, 10, 9), "#a9bcff", 650, (9, 6), shadow=False), (0, -2, 3)); Q.lamp_light("inn", "POINT", (0, WY - 2.6, 6), "#8fb0ff", 260, 0.5)
