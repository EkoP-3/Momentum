"""Akşam mutfağı: gece setinin gündüze yakın, sıcak ışıklı hali; açılan dondurucu ve camlı arka kapı. +x ekranın solu."""
import math, os, sys
sys.path[:0] = [os.path.expanduser("~/town-story-engine/bounce/render")]
import bpy
import sets as S, snack_kit as Q, snack_rooms as R
from sets import Batch, emit_mat
from snack_kit import P, fin
rad = math.radians
KY = R.KY; FX = -3.95; FF = KY + 2.3; Z0, Z1 = 3.0, 6.1; DX, DW, DH = -8.0, 3.2, 7.2


def ball(name, r, m, loc=(0, 0, 0), parent=None, sx=1, sy=1, sz=1):
    o = Q.lathe(name, [(r * math.sin(math.pi * i / 16), -r * math.cos(math.pi * i / 16)) for i in range(17)], m, parent, 28, loc); o.scale = (sx, sy, sz); return o


def handle(B, x, y, z, h):
    st = P("#c9ccd2", 0.18, 1.0); B.box((x, y + 0.32, z), (0.13, 0.13, h), st)
    for q in (-1, 1): B.box((x, y + 0.2, z + q * (h / 2 - 0.12)), (0.13, 0.24, 0.13), st)


def fridge():
    fr, sh, ins = P("#e8ddc4", 0.25, coat=0.6), P("#d8ccb0", 0.35), P("#a9cfe6", 0.4, coat=0.3); B = Batch("fc_shell"); yc = (KY + FF) / 2; d = FF - KY; top = Z1 + 0.25
    for s in (-1, 1): B.box((FX + s * 1.55, yc, top / 2 + 0.05), (0.2, d, top - 0.1), sh)
    B.box((FX, yc, top - 0.08), (3.3, d, 0.24), sh); B.box((FX, yc, Z0 - 0.12), (3.0, d, 0.2), sh); B.box((FX, KY + 0.06, 3.3), (3.0, 0.12, 6.4), sh); B.box((FX, yc, 0.18), (3.2, d - 0.1, 0.3), P("#2b2e38", 0.7)); B.box((FX, FF + 0.16, (Z0 + 0.2) / 2), (3.24, 0.32, Z0 - 0.4), fr); handle(B, FX + 1.3, FF + 0.3, Z0 - 0.95, 0.9); fin(B, 0.07, 3)
    I = Batch("fc_in"); zc = (Z0 + Z1) / 2; h = Z1 - Z0
    for s in (-1, 1): I.box((FX + s * 1.43, yc, zc), (0.06, d - 0.1, h), ins)
    I.box((FX, KY + 0.14, zc), (2.9, 0.06, h), ins); I.box((FX, yc, Z0 + 0.02), (2.9, d - 0.1, 0.06), ins); I.box((FX, yc, Z1 - 0.06), (2.9, d - 0.1, 0.06), ins); fin(I, 0.02)
    w = P("#f7fcff", 0.9)                                                       # frost on the walls and corners
    for i, (x, y, z, r) in enumerate(((1.35, 0.5, 0.1, .30), (-1.35, 0.7, 0.1, .34), (1.4, 1.3, 0.05, .24), (-1.4, 1.6, 0.05, .26), (1.42, 1.5, 2.9, .13), (-1.42, 1.7, 2.9, .14), (1.42, 1.9, 1.5, .16), (-1.42, 1.9, 1.2, .18))): ball("frost%d" % i, r, w, (FX + x, KY + y, Z0 + z), None, 1.3, 1.2, 0.7)
    for i in range(6): Q.lathe("icicle", [(0, -0.35 - 0.1 * (i % 3)), (0.07, 0), (0, 0.02)], P("#d8f1ff", 0.1, coat=1.0), None, 12, (FX - 1.1 + 0.44 * i, FF - 0.12, Z1 - 0.08))
    b = Batch("fc_peas"); b.box((FX - 0.95, KY + 1.0, Z0 + 0.42), (0.7, 0.9, 0.75), P("#4f9e4b", 0.6)); b.box((FX - 0.95, KY + 1.0, Z0 + 0.95), (0.66, 0.85, 0.26), P("#3c7bd0", 0.6)); fin(b, 0.08, 3)
    D = Q.empty("fc_door", (FX - 1.62, FF + 0.02, 0)); L = Batch("fc_doorm"); L.box((1.62, 0.16, (Z0 + top) / 2 - 0.02), (3.24, 0.32, top - Z0 + 0.08), fr); L.box((1.62, -0.03, zc), (2.8, 0.08, h - 0.2), ins); L.box((1.62, -0.14, Z0 + 0.5), (2.6, 0.24, 0.1), ins); handle(L, 2.92, 0.3, zc - 0.2, 1.4); Q.adopt(fin(L, 0.07, 3), D)
    for i, (dx, z, s, r_) in enumerate(((0.9, 5.4, 0.8, 4), (2.0, 5.6, 0.7, -5))):
        w_, h_ = 0.5 * s, 0.62 * s; e = Q.empty("fdraw", (dx, 0.335, z), D); Q.quad("fdraw", [(w_, 0, -h_), (-w_, 0, -h_), (-w_, 0, h_), (w_, 0, h_)], Q.image_mat("fdm%d" % i, "snack_draw%d.jpg" % i, 0.8), e); e.rotation_euler = (0, rad(r_), 0)
        m = Q.lathe("fmag", [(0, 0), (0.09, 0), (0.09, 0.05), (0, 0.07)], P(("#ffd23f", "#c8322f")[i], 0.3, coat=0.5), e, 16, (0, 0.01, h_ - 0.08)); m.rotation_euler = (-math.pi / 2, 0, 0)
    t = Batch("fc_top"); t.box((FX + 0.6, KY + 1.46, top + 0.82), (0.7, 0.05, 0.55), P("#fff6e0", 0.7), yaw=8); t.box((FX + 0.6, KY + 1.46, top + 0.30), (0.7, 0.05, 0.2), P("#c8322f", 0.7), yaw=8); t.box((FX + 0.6, KY + 1.2, top + 0.68), (0.95, 0.5, 1.3), P("#e98a2e", 0.7), yaw=8); t.box((FX - 0.7, KY + 1.1, top + 0.32), (1.2, 0.9, 0.6), P("#b98b57", 0.9), yaw=-6); fin(t, 0.04)


def backdoor():
    """Glass door to the yard. Origin of the leaf: hinge on the fridge side."""
    wh = P("#efe8da", 0.5, coat=0.2); B = Batch("fc_case")
    for s in (-1, 1): B.box((DX + s * (DW / 2 + 0.2), KY + 0.14, DH / 2), (0.4, 0.3, DH), wh)
    B.box((DX, KY + 0.14, DH + 0.2), (DW + 0.8, 0.3, 0.4), wh); B.box((DX, KY + 0.02, DH / 2), (DW, 0.04, DH), P("#6b5a4a", 0.9)); fin(B, 0.03); Q.quad("fc_yard", [(DX + DW / 2, KY + 0.06, 0), (DX - DW / 2, KY + 0.06, 0), (DX - DW / 2, KY + 0.06, DH), (DX + DW / 2, KY + 0.06, DH)], Q.image_mat("fc_yard", "fc_yard.png", 0.9, 0.85))
    D = Q.empty("fc_back", (DX + DW / 2 - 0.02, KY + 0.2, 0)); L = Batch("fc_leaf"); c = P("#3f7f7a", 0.45, coat=0.25); c2 = P("#336b67", 0.5); w = DW - 0.04; x = -w / 2
    L.box((x, 0, 1.55), (w, 0.2, 3.0), c); L.box((x, 0, DH - 0.35), (w, 0.2, 0.6), c)
    for s in (-1, 1): L.box((x + s * (w / 2 - 0.25), 0, DH / 2), (0.5, 0.2, DH - 0.1), c); L.box((x + s * 0.62, 0.11, 1.6), (1.0, 0.05, 2.1), c2)
    L.box((x, 0.02, 4.9), (0.1, 0.12, 3.8), c); L.box((x, 0.02, 4.9), (w - 0.8, 0.12, 0.1), c); Q.adopt(fin(L, 0.03), D); g = S.box("fc_glass", (x, -0.02, 4.9), (w - 0.9, 0.03, 3.7), emit_mat("fc_glass", "#f0a262", 0.80), bevel=0); g.parent = D; R.knob(D, -(w - 0.35), 3.0)
    M = Batch("fc_mat"); M.box((DX, KY + 1.5, 0.04), (2.8, 1.5, 0.08), P("#8a4b34", 0.95)); fin(M, 0.02)


def build(lk):
    R.kitchen(lk)
    for o in list(bpy.data.objects):
        if o.name.split(".")[0] in ("kt_fridge", "draw", "mag", "kt_moon") or o.name.startswith(("drm",)): bpy.data.objects.remove(o)
    for o in list(bpy.data.lights):
        if o.name.startswith(("moon", "kt_win", "kt_fill")): o.energy *= 0.10
    P("#c9ccd2", 0.25, 0.9).node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.6
    fridge(); backdoor(); w = Batch("eve"); w.box((8.6, KY + 0.32, 6.6), (3.4, 0.02, 3.3), emit_mat("eve", "#f2a765", 0.85)); [w.box(c, z, P("#efe8da", 0.6)) for c, z in (((8.6, KY + 0.36, 6.6), (0.14, 0.08, 3.3)), ((8.6, KY + 0.36, 6.9), (3.4, 0.08, 0.14)))]; w.build(shadows=False)
    S.box("fc_under", (0, 3, -0.35), (40, 30, 0.3), P("#5d584e", 0.9), bevel=0)
    for o in bpy.data.objects:
        if o.type == "FONT" and o.data.body == "3:01": o.data.body = "5:55"
    F = Batch("fc_far"); wd = P("#7a4a2b", 0.5)                                 # living-room side, seen from the freezer
    F.box((-6.2, 12.4, 1.5), (3.4, 1.0, 0.18), wd); F.box((-6.2, 12.4, 2.9), (3.4, 1.0, 0.18), wd); F.box((-6.2, 12.4, 0.2), (3.4, 1.0, 0.3), wd); [F.box((-6.2 + s * 1.65, 12.4, 1.5), (0.16, 1.0, 2.9), wd) for s in (-1, 1)]
    for i, (x, h, c) in enumerate(((-7.4, 1.0, "#c8322f"), (-7.1, 1.15, "#3f8b5a"), (-6.8, 0.9, "#d9a53c"), (-6.45, 1.1, "#3c7bd0"), (-5.2, 0.7, "#e98a2e"))): F.box((x, 12.3, 1.6 + h / 2), (0.26, 0.7, h), P(c, 0.7))
    for x, z, w_, h_, c in ((-7.2, 6.4, 1.8, 2.2, "#4c8f8c"), (-4.9, 6.1, 1.5, 1.5, "#e5746f")): F.box((x, 12.95, z), (w_ + 0.3, 0.12, h_ + 0.3), P("#efe7d6", 0.5)); F.box((x, 12.88, z), (w_, 0.12, h_), P(c, 0.8)); F.box((x, 12.84, z - 0.15), (w_ * 0.45, 0.12, h_ * 0.4), P("#ffd45c", 0.8))
    fin(F, 0.03); Q.lathe("fpot", [(0, 0), (0.35, 0), (0.45, 0.6), (0, 0.6)], P("#c4673a", 0.7), None, 28, (-7.4, 12.3, 2.99)); [ball("fleaf", 0.34, P("#3f7d4c", 0.6), (-7.4 + 0.35 * math.cos(a), 12.2 + 0.2 * math.sin(a), 3.95 + 0.25 * math.sin(3 * a)), None, 0.8, 0.6, 1.4) for a in (0, 1.3, 2.5, 3.8, 5.1)]
    Q.aim(Q.lamp_light("ek", "AREA", (3, 10, 9.4), "#ffe9cc", 1050, (9, 5)), (-1, 0, 2.6)); Q.lamp_light("ef", "AREA", (0, 11.5, 7), "#ffe0c0", 360, (14, 6), (rad(62), 0, 0), shadow=False); Q.aim(Q.lamp_light("er", "AREA", (-9.6, 4.5, 8.6), "#ffb27a", 420, (3, 5)), (-4, 0, 3))
