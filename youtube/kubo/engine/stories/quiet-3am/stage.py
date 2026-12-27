"""Props and lights for the quiet-3am shots; builds on render/snack_stage.py."""
import math, os, sys
sys.path[:0] = [os.path.expanduser("~/town-story-engine/bounce/render")]
import snack_stage as T
from snack_stage import Q, R, P, S, Vector, Matrix, Euler, emit_mat, rad, sm, bpy, fin
from sets import Batch


def vase():
    v = T.vase(); v.location = (R.HX["console"] + 0.2, R.WY + 0.85, 2.84)


def step(K):
    a = K.a; h = a["hit"]; T.hall_frames(K, (h,)); vase(); T.bricks(-3.6, 0.6, 6, 0.9, 4)
    T.loose_plank(K, 3.1, -0.1, 0.9, lambda t: 0.0 if t < h else 7 * math.exp(-10 * (t - h)) * abs(math.sin((t - h) * 26))); T.puff(K, h, (a["fx"], 1.3, 0.1), 7, 1.3, 0.22, seed=2)


def lego(K):
    a = K.a; T.bricks(a["bx"], a["by"], 6, 0.9, 4); T.hall_frames(K, (a["fall"] + 0.42,), (9, 9, a["fall"] - 0.40, 9)); vase()


def bag_in(K, part, w=1.2, h=1.65, **k):
    b = Q.chips(w=w, h=h); K.carry(b, "k", part, (0.0, -0.1, -1.55), (0, 0, 0), upright=True, **k); return b


def pots(K):
    a = K.a; T.pantry_doors(K, lambda t: 96.0); T.play(K, "pots", T.pantry_items(), a["go"]); bag_in(K, "Right Arm", t0=a["grab"], rest=lambda t: dict(loc=T.BAG0, quat=Euler((rad(-6), 0, rad(14))).to_quaternion())); T.halo(K, (T.BAG0[0] - 0.1, -4.5, 4.1), "#ffcf5a", lambda t: 26.0)
    l = Q.lid("spin", 0.72, "#c8322f"); ts, te, at, go = a["spin"], a["stop"], a["lid"], a["go"]; p0 = Vector((-1.2, -3.0, 6.2)); p1 = Vector((at[0], at[1], 0.6)); r0 = go + 0.15
    def sp(t):                                                                 # flies out with the pots, then keeps ringing alone
        if t < ts:
            u = max(0.0, (t - r0) / (ts - r0)); p = p0.lerp(p1, u); p.z = p0.z + (p1.z - p0.z) * u * u; return dict(loc=p, rot=(500 * u, 120 * u, 0), scale=1.0 if t >= r0 else 0.001)
        u = min(1.0, (t - ts) / (te - ts)); an = 34 * (1 - u) ** 1.2; ph = 360 * (2.2 * u + 5.5 * u ** 2.6); n = Vector((math.cos(rad(ph)) * math.sin(rad(an)), math.sin(rad(ph)) * math.sin(rad(an)), math.cos(rad(an)))); return dict(loc=(at[0], at[1], 0.02 + 0.7 * math.sin(rad(an))), quat=Vector((0, 0, 1)).rotation_difference(n), scale=1.0)
    K.bake(l, sp); T.puff(K, go + 0.45, (0, -1.2, 0.1), 10, 3.0, 0.4, seed=5)


def bite(K):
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
