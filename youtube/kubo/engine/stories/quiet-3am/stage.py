"""Props and lights for the quiet-3am shots; builds on render/snack_stage.py."""
import math, os, sys
sys.path[:0] = [os.path.expanduser("~/town-story-engine/bounce/render")]
import snack_stage as T
from snack_stage import Q, R, P, S, Vector, Matrix, Euler, emit_mat, rad, sm, bpy, fin
from sets import Batch


def vase():
    v = T.vase(); v.location = (R.HX["console"] + 0.2, R.WY + 0.85, 2.84)


def shoes(x, y, yaw, col, s=1.0):
    e = Q.empty("shoe", (x, y, 0.0)); B = Batch("shoe")
    for q in (-0.3, 0.3):
        B.box((q, 0, 0.06), (0.42, 1.0, 0.12), P("#f1ede2", 0.6)); B.box((q, -0.12, 0.26), (0.38, 0.72, 0.32), P(col, 0.7)); B.box((q, 0.3, 0.19), (0.38, 0.34, 0.18), P(col, 0.7)); B.box((q, 0.12, 0.40), (0.2, 0.3, 0.05), P("#f1ede2", 0.7))
    Q.adopt(fin(B, 0.05), e); e.rotation_euler = (0, 0, rad(yaw)); e.scale = (s,) * 3


def home_hall():
    """Signs that people live here: Kubo's room, shoes, laundry, a ball, coats, a ceiling lamp."""
    y = R.WY; x = R.HX["door"]; B = Batch("kroom"); B.box((x, y + 0.42, 8.15), (2.5, 0.12, 0.86), P("#7a2436", 0.5)); fin(B, 0.05); Q.text("KUBO", 0.5, P("#f7efda", 0.6), loc=(x, y + 0.50, 8.15))
    shoes(6.55, y + 1.25, 8, "#c8322f"); shoes(-6.9, y + 1.2, -6, "#4a3528", 1.35); shoes(-8.5, y + 1.2, 5, "#c65b7c", 1.1)
    L = Batch("basket"); w = P("#d9c49a", 0.8); bx, by = 4.2, y + 1.35
    for k in range(5):
        for s in (-1, 1):
            L.box((bx, by + s * 0.68, 0.2 + 0.32 * k), (1.9, 0.08, 0.2), w); L.box((bx + s * 0.92, by, 0.2 + 0.32 * k), (0.08, 1.4, 0.2), w)
    for a in (-0.9, -0.3, 0.3, 0.9):
        for s in (-1, 1):
            L.box((bx + a, by + s * 0.70, 0.86), (0.1, 0.1, 1.7), w)
    L.box((bx, by, 0.1), (1.8, 1.3, 0.1), w); fin(L, 0.02)
    for i, (dx, dy, z, a, c, q) in enumerate(((-0.35, 0.1, 1.55, 14, "#3c6f9c", (1.1, 0.9, 0.34)), (0.4, -0.1, 1.62, -20, "#f1ede2", (0.95, 1.0, 0.3)), (0.05, 0.25, 1.86, 35, "#c8322f", (1.0, 0.7, 0.26)), (0.75, 0.62, 1.42, 4, "#d9a53c", (0.42, 0.18, 0.9)))):
        o = S.box("cloth%d" % i, (bx + dx, by + dy, z), q, P(c, 0.95), yaw=a, bevel=0.1); o.rotation_euler[1] = rad(8 * (-1) ** i)
    Q.lathe("ball", [(0.62 * math.sin(math.pi * i / 20), 0.62 - 0.62 * math.cos(math.pi * i / 20)) for i in range(21)], P("#e98a2e", 0.7), None, 40, (1.75, y + 1.2, 0))
    C = Batch("ceil"); C.box((1.6, 0.4, 8.95), (0.08, 0.08, 1.2), P("#1c1d22")); fin(C, 0.01, 1); Q.lathe("ceilsh", [(0.15, 0.9), (0.9, 0.1), (0.95, 0.0), (0.86, 0.0), (0.1, 0.8)], P("#efe3c8", 0.8), None, 40, (1.6, 0.4, 7.6))


def home_kitchen():
    """The corner by the fridge: back door with a moonlit pane, mat, boots, bin, wall clock, cat bowl."""
    y, x = R.KY, -8.0; B = Batch("bdoor"); w = P("#efe8da", 0.6); R.casing(B, x, 3.0, 7.0, w, y); B.box((x, y + 0.10, 3.5), (2.9, 0.16, 6.9), P("#3f6f8c", 0.5, coat=0.2)); B.box((x, y + 0.20, 5.1), (2.0, 0.10, 2.5), w); B.box((x, y + 0.27, 5.1), (1.7, 0.06, 2.2), emit_mat("bd_sky", "#2d469c", 1.4)); B.box((x, y + 0.32, 5.1), (0.1, 0.06, 2.2), w); B.box((x, y + 0.32, 5.1), (1.7, 0.06, 0.1), w); B.box((x, y + 0.20, 1.8), (2.0, 0.08, 1.9), P("#37627c", 0.5))
    B.box((x + 1.15, y + 0.3, 3.4), (0.22, 0.24, 0.22), P("#d9a53c", 0.25, 1.0)); B.box((x, y + 1.6, 0.03), (3.0, 1.7, 0.06), P("#7a4a2b", 0.95)); B.box((x, y + 1.6, 0.045), (2.6, 1.3, 0.06), P("#a87245", 0.95)); fin(B, 0.03); Q.text("HOME", 0.62, P("#3a2416", 0.9), loc=(x, y + 1.6, 0.085), rot=(0, 0, math.pi))
    shoes(-9.35, y + 3.0, 60, "#3f6b58", 1.2)
    Q.lathe("bin", [(0, 0), (0.62, 0), (0.72, 1.9), (0.76, 1.92), (0.76, 2.05), (0.4, 2.3), (0, 2.34)], P("#b8574a", 0.55), None, 40, (-6.1, y + 3.0, 0)); Q.bowl("catb", 0.42, "#c8322f").location = (-5.2, y + 3.4, 0.02)


def step(K):
    home_hall(); a = K.a; h = a["hit"]; T.hall_frames(K, (h,)); vase(); T.bricks(-3.6, 0.6, 6, 0.9, 4)
    T.puff(K, h, (a["fx"], 1.3, 0.1), 7, 1.3, 0.22, seed=2)


def lego(K):
    home_hall()
    a = K.a; T.bricks(a["bx"], a["by"], 6, 0.9, 4); T.hall_frames(K, (a["fall"] + 0.42,), (9, 9, a["fall"] - 0.40, 9)); vase()


def bag_in(K, part, w=1.2, h=1.65, **k):
    b = Q.chips(w=w, h=h); K.carry(b, "k", part, (0.0, -0.1, -1.55), (0, 0, 0), upright=True, **k); return b


def pots(K):
    home_kitchen()
    a = K.a; T.pantry_doors(K, lambda t: 96.0); T.play(K, "pots", T.pantry_items(), a["go"]); bag_in(K, "Right Arm", t0=a["grab"], rest=lambda t: dict(loc=T.BAG0, quat=Euler((rad(-6), 0, rad(14))).to_quaternion())); T.halo(K, (T.BAG0[0] - 0.1, -4.5, 4.1), "#ffcf5a", lambda t: 26.0)
    l = Q.lid("spin", 0.72, "#c8322f"); ts, te, at, go = a["spin"], a["stop"], a["lid"], a["go"]; p0 = Vector((-1.2, -3.0, 6.2)); p1 = Vector((at[0], at[1], 0.6)); r0 = go + 0.15
    def sp(t):                                                                 # flies out with the pots, then keeps ringing alone
        if t < ts:
            u = max(0.0, (t - r0) / (ts - r0)); p = p0.lerp(p1, u); p.z = p0.z + (p1.z - p0.z) * u * u; return dict(loc=p, rot=(500 * u, 120 * u, 0), scale=1.0 if t >= r0 else 0.001)
        u = min(1.0, (t - ts) / (te - ts)); an = 34 * (1 - u) ** 1.2; ph = 360 * (2.2 * u + 5.5 * u ** 2.6); n = Vector((math.cos(rad(ph)) * math.sin(rad(an)), math.sin(rad(ph)) * math.sin(rad(an)), math.cos(rad(an)))); return dict(loc=(at[0], at[1], 0.02 + 0.7 * math.sin(rad(an))), quat=Vector((0, 0, 1)).rotation_difference(n), scale=1.0)
    K.bake(l, sp); T.puff(K, go + 0.45, (0, -1.2, 0.1), 10, 3.0, 0.4, seed=5)


def bite(K):
    home_kitchen()
    a = K.a; on, b, tk = a["click"], a["bite"], a["take"]; T.lit_kitchen(K, lambda t: 0.0 if t < on else 1.0)
    L, H = K.hands("k", "Left Arm", (0, 0, -1.02)), K.hands("k", "Right Arm", (0, 0, -1.02)); f1 = int(a["tug"][2] * K.fps) + 1; g = Q.chips(w=1.15, h=1.5); base = (L[1].to_translation() + H[1].to_translation()) / 2
    def fn(t):
        q = L[int(round(t * K.fps)) + 1].to_translation() - L[1].to_translation(); w = sum(sm(t, x, x + 0.08) * (1 - sm(t, x + 0.08, x + 0.25)) for x in a["tug"]); return dict(loc=(base.x + q.x, base.y + 0.25 + q.y, base.z - 0.25 + q.z), rot=(-14, 4 * w, 0), scale=(1 + 0.07 * w, 1 + 0.2 * w, 1.0))
    K.bake(g, fn); T.hand_chip(K, "k", "Right Arm", tk + 0.12, b, 0.3); p = H[int(b * K.fps) + 1].to_translation(); T.crumbs(K, 16, b, (p.x, p.y + 0.2, p.z), 8, (2.0, 4.5), 20.0, size=(0.05, 0.10))


def phone(K, tap=None):
    for o in bpy.data.objects:                                                  # the fruit bowl would hide the phone
        if o.name.split(".")[0] in ("fruit", "fr"):
            for q in [o] + list(o.children_recursive):
                q.hide_render = True
    e = Q.empty("phone", (7.15, 2.35, 2.66)); e.rotation_euler = (rad(-12), 0, 0); Q.adopt([S.box("ph", (0, -0.06, 0.62), (0.80, 0.09, 1.26), P("#15161c", 0.2, coat=0.8), bevel=0.05)], e); Q.adopt([S.box("phs", (0, 0.0, 0.62), (0.70, 0.02, 1.14), emit_mat("phs", "#1c2a63", 1.1), bevel=0.0)], e); y = 0.03; w = emit_mat("phw", "#ffffff", 2.0)
    Q.text("SNORING", 0.155, w, e, (0, y, 1.0), 0.003); Q.text("SOUNDS", 0.155, w, e, (0, y, 0.85), 0.003); Q.text("10 HOURS", 0.10, emit_mat("phy", "#ffd23f", 2.0), e, (0, y, 0.71), 0.003); g = emit_mat("phg", "#5fe08a", 2.2)
    for i in range(9):                                                         # level bars: alive while it plays
        o = S.box("bar%d" % i, (0, 0, 0), (0.042, 0.012, 0.30), g, bevel=0.0); o.parent = e; K.bake(o, lambda t, i=i: dict(loc=(0.26 - 0.065 * i, y, 0.42), scale=(1, 1, 0.1 if tap is not None and t >= tap else 0.25 + 0.7 * abs(math.sin(t * 5.2 + i * 0.9)) * abs(math.sin(t * 2.1)))))
    on = [Q.text("II", 0.15, w, e, (0, y, 0.16), 0.003)]; pl = Q.text("PLAY", 0.12, w, e, (0, y, 0.16), 0.003)
    K.show(on[0], -1, 1e9 if tap is None else tap); K.show(pl, 1e9 if tap is None else tap); Q.lamp_light("phl", "POINT", (7.15, 3.0, 3.3), "#7f9cff", 14.0, 0.2); return e


def reveal(K):
    T.lit_kitchen(K, lambda t: 1.0); bpy.data.objects["rule"].location = (5.35, 2.0, 2.67); phone(K, K.a["tap"]); b = Q.chips(w=1.2, h=1.6); b.location = (9.15, 0.95, 3.46); b.rotation_euler = (rad(-6), 0, rad(-14)); T.hand_chip(K, "m", "Left Arm")


def family(K):
    T.family(K); phone(K, -1)


def stage(ctx):
    K = T.Kit(ctx); globals()[ctx["args"]["shot"]](K)
