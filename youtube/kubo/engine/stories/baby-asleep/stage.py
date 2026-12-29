"""Bebek, ip, ördek, telefon, balık. blender_render stage(ctx) çağırır. Bebek ayrı bir kukla: kökü tabanında, yüzü +y."""
import math, os, random, sys
HERE = os.path.dirname(os.path.realpath(__file__)); sys.path[:0] = [HERE, os.path.expanduser("~/town-story-engine/bounce/render")]
import bpy
import snack_stage as T, snack_kit as Q, sets as S, nursery as N
from snack_stage import Vector, Matrix, Euler, emit_mat, rad, sm
from snack_kit import P
from nursery import ball, star
SKIN = "#f2c199"; ONE = "#8fd6b4"; ONE2 = "#6fbf9a"


def bez(t, *K):
    """Piecewise smooth value from (time, value) keys."""
    if t <= K[0][0]: return K[0][1]
    for (a, x), (b, y) in zip(K, K[1:]):
        if t <= b:
            u = (t - a) / (b - a); u = u * u * (3 - 2 * u); return x + (y - x) * u if not isinstance(x, tuple) else tuple(p + (q - p) * u for p, q in zip(x, y))
    return K[-1][1]


def face_patch(name, parent, r=0.625, h=1.16, z=0.60):
    n, w = 28, rad(56); vs, fs, uv = [], [], []
    for i in range(n + 1):
        u = i / n; a = (0.5 - u) * 2 * w; vs += [(r * math.sin(a), r * math.cos(a), z - h / 2), (r * math.sin(a), r * math.cos(a), z + h / 2)]
    for i in range(n): fs.append((2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2)); uv += [(i / n, 0), (i / n, 1), ((i + 1) / n, 1), ((i + 1) / n, 0)]
    me = bpy.data.meshes.new(name); me.from_pydata(vs, [], fs); l = me.uv_layers.new(name="UVMap")
    for k, q in enumerate(uv): l.data[k].uv = q
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = 0.7; t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(os.path.join(Q.GEN, name + ".png"), check_existing=True); t.extension = "CLIP"
    nt.links.new(t.outputs[0], b.inputs["Base Color"]); nt.links.new(t.outputs[1], b.inputs["Alpha"]); m.surface_render_method = "DITHERED"; me.materials.append(m); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); o.parent = parent; o.visible_shadow = False
    for f in me.polygons: f.use_smooth = True
    return o


def baby(K, faces):
    """faces: [(t, name)]. Returns dict of sub-empties: root, head, arms, legs."""
    e = Q.empty("baby"); o, o2, sk = P(ONE, 0.9), P(ONE2, 0.9), P(SKIN, 0.6); g = dict(root=e); e.scale = (0.92,) * 3; ball("bbody", 0.56, o, (0, 0, 0.62), e, 1.0, 0.86, 1.12); ball("bbelly", 0.42, P("#fff4dc", 0.95), (0, 0.20, 0.62), e, 0.95, 0.80, 1.12)
    h = g["head"] = Q.empty("bhead", (0, 0, 1.12), e)
    Q.lathe("bskull", [(0.40, 0.0), (0.54, 0.05), (0.60, 0.16), (0.615, 0.35), (0.615, 0.85), (0.58, 1.02), (0.46, 1.12), (0, 1.15)], sk, h, 48)
    pr = [(0.50, -0.03), (0.62, 0.02), (0.675, 0.14), (0.69, 0.35), (0.69, 0.88), (0.64, 1.09), (0.50, 1.20), (0.25, 1.235), (0.02, 1.24)]; n = 40; a0 = rad(58); vs, fs = [], []          # hood, open at the face
    for r, z in pr:
        for k in range(n + 1): a = a0 + (2 * math.pi - 2 * a0) * k / n; vs.append((r * math.sin(a), r * math.cos(a), z))
    for i in range(len(pr) - 1): fs += [(i * (n + 1) + k, i * (n + 1) + k + 1, (i + 1) * (n + 1) + k + 1, (i + 1) * (n + 1) + k) for k in range(n)]
    c = len(vs); vs += [(r * math.sin(a), r * math.cos(a), z) for r, z in pr[4:] for a in [-a0 + 2 * a0 * k / 12 for k in range(13)]]
    fs += [(c + (i + 0) * 13 + k, c + i * 13 + k + 1, c + (i + 1) * 13 + k + 1, c + (i + 1) * 13 + k) for i in range(1, len(pr) - 5) for k in range(12)]
    me = bpy.data.meshes.new("bhood"); me.from_pydata(vs, [], fs); me.materials.append(o); q = bpy.data.objects.new("bhood", me); bpy.context.scene.collection.objects.link(q); q.parent = h; md = q.modifiers.new("s", "SOLIDIFY"); md.thickness = 0.05; md.offset = -1
    for f in me.polygons: f.use_smooth = True
    for s in (-1, 1): ball("bear", 0.21, o, (s * 0.44, -0.05, 1.22), h, 1, 0.6, 1); ball("bear2", 0.13, P("#fff4dc", 0.95), (s * 0.44, 0.05, 1.23), h, 1, 0.5, 1)
    F = sorted(faces); used = sorted({f for _, f in F})
    for f in used:
        p = face_patch("bf_" + f, h)
        for fr, t in K.ts(): p.hide_render = [x for a, x in F if a <= t + 1e-6][-1] != f; p.keyframe_insert("hide_render", frame=fr)
    for nme, s in (("la", 1), ("ra", -1)):                                    # +x side is the viewer's left
        a = g[nme] = Q.empty("b" + nme, (s * 0.46, 0.05, 0.98), e); ball("barm", 0.19, o, (0, 0, -0.27), a, 1, 1, 1.75); ball("bcuff", 0.17, o2, (0, 0, -0.50), a, 1, 1, 0.5); ball("bhand", 0.165, sk, (0, 0, -0.62), a)
    for nme, s in (("ll", 1), ("rl", -1)): a = g[nme] = Q.empty("b" + nme, (s * 0.25, 0.08, 0.28), e); ball("bleg", 0.22, o, (0, 0.05, -0.18), a, 1, 1, 1.35); ball("bfoot", 0.21, o2, (0, 0.13, -0.42), a, 0.95, 1.35, 0.75)
    return g


def torso(K, who="k"):
    T_ = K.c["rigs"][who]["parts"]["Torso"]; out = {}
    for f, t in K.ts(): K.c["scene"].frame_set(f); out[f] = T_.matrix_world.copy()
    K.c["scene"].frame_set(1); return out


def attach(K, ob, M, off):
    """off(t) -> (x, y, z, yaw, pitch[, roll]) in the torso's space."""
    def fn(t):
        x, y, z, w, p, *r = off(t); l, q, _ = (M[int(round(t * K.fps)) + 1] @ Matrix.Translation((x, y, z)) @ Euler((rad(p), rad(r[0] if r else 0), rad(w))).to_matrix().to_4x4()).decompose(); return dict(loc=l, quat=q)
    K.bake(ob, fn)


def flail(K, g, on, amp=1.0):
    """Crying: arms up and shaking, legs kicking; else hanging. on(t) -> 0..1"""
    for nme, s in (("la", 1), ("ra", -1)): K.bake(g[nme], lambda t, s=s: dict(rot=(20 + on(t) * (70 + 30 * math.sin(t * 23 + s)) * amp, -s * (14 + on(t) * 82), 0)))
    for nme, s in (("ll", 1), ("rl", -1)): K.bake(g[nme], lambda t, s=s: dict(rot=(24 + on(t) * 34 * math.sin(t * 21 + 1.6 * s), 0, 0)))
    K.bake(g["head"], lambda t: dict(rot=(on(t) * (12 + 5 * math.sin(t * 27)) - (1 - on(t)) * 10, on(t) * 7 * math.sin(t * 19) + (1 - on(t)) * 9, 0)))


def tears(K, parent, t0, t1, n=14, seed=1):
    r = random.Random(seed); m = P("#58b8f5", 0.15, coat=0.6)
    for i in range(n):
        s = 1 if i % 2 else -1; b = t0 + (t1 - t0) * (i / n) - 0.15; vx, vz = s * r.uniform(1.5, 2.6), r.uniform(1.6, 2.8); d = ball("tear", 0.085, m, (0, 0, 0), parent, 1, 1, 1.35)
        def fn(t, b=b, vx=vx, vz=vz, s=s): u = t - b; ok = 0 <= u < 0.55 and t0 - 0.2 <= t < t1; return dict(loc=(s * 0.40 + vx * u, 0.62 + 0.5 * u, 0.62 + vz * u - 6.5 * u * u), scale=1.0 if ok else 0.001)
        K.bake(d, fn)


def string(K, A, B, show, r=0.045, name="cord"):
    """Straight elastic cord between two moving points; thinner when stretched."""
    o = Q.lathe(name, [(r, 0), (r, 1)], P("#fff7e6", 0.8), None, 12); L0 = 1.2
    def fn(t):
        a, b = Vector(A(t)), Vector(B(t)); d = b - a; L = max(0.02, d.length); k = min(1.0, math.sqrt(L0 / max(L0, L))); return dict(loc=a, quat=Vector((0, 0, 1)).rotation_difference(d.normalized()), scale=(k, k, L) if show(t) else (0.001, 0.001, 0.001))
    K.bake(o, fn); knot = ball(name + "k", 0.10, P("#fff7e6", 0.8)); K.bake(knot, lambda t: dict(loc=B(t), scale=1.0 if show(t) else 0.001)); return o


HOLD0 = (0.0, 1.02, -1.62, 0, -4)


def cry(K):
    s = K.a["sleep"]; g = baby(K, [(0, "cry"), (s, "sleep")]); M = torso(K); on = lambda t: 1 - sm(t, s - 0.02, s + 0.16)  # noqa: E731
    attach(K, g["root"], M, lambda t: (0.10 * math.sin(t * 24) * on(t), HOLD0[1], HOLD0[2] + 0.05 * math.sin(t * 31) * on(t), 0, -4, 6 * math.sin(t * 17) * on(t))); flail(K, g, on); tears(K, g["head"], 0, s, 16)


def bed(): x, y = N.CRIB; return (x - 0.25, y - 0.35, 1.72)


def laid(K, g, zz=(0, 1e9), reach=0.0):
    """Asleep on the pillow: tilted back so that the face is seen over the rail."""
    x, y, z = bed(); K.bake(g["root"], lambda t: dict(loc=(x, y, z + 0.0), rot=(38, 0, 0), scale=1 + 0.015 * math.sin(t * 3.4)))


def blanket():
    x, y, z = bed(); o = S.box("blank", (x, y + 0.72, z + 0.18), (1.7, 1.25, 0.34), P("#f39aa8", 0.97), bevel=0.15); o.rotation_euler = (rad(-8), 0, 0); return o


def lay(K):
    a = K.a; rel, back, tw, pk, pc = a["rel"], a["back"], a["twang"], a["peek"], a["shut"]; g = baby(K, [(0, "sleep"), (pk, "peek"), (pc, "sleep")]); M = torso(K); x, y, z = bed()
    Hr, Hl = K.hands("k", "Right Arm", (0, 0, -1.0)), K.hands("k", "Left Arm", (0, 0, -1.0)); fr = lambda t: int(round(t * K.fps)) + 1  # noqa: E731
    qb = Euler((rad(38), 0, 0)).to_quaternion(); 
    def fn(t):
        f = fr(t); m = (Hr[f].to_translation() + Hl[f].to_translation()) / 2; c = Vector((m.x, m.y + 0.15, m.z - 0.45)); u = sm(t, rel - 0.75, rel); q0 = Euler((rad(12), 0, rad(-20))).to_quaternion(); return dict(loc=c.lerp(Vector((x, y, z)), u), quat=q0.slerp(qb, u), scale=1.0)
    K.bake(g["root"], fn); hold = lambda t: sm(t, rel - 0.4, rel) * (1 - sm(t, tw, tw + 0.1))  # noqa: E731
    K.bake(g["head"], lambda t: dict(rot=(-6, 8 * (1 - sm(t, rel, rel + 0.2)) + 6, 0)))
    K.bake(g["ra"], lambda t: dict(rot=(26 + 74 * hold(t), 14 + 62 * hold(t) - 40 * sm(t, tw, tw + 0.12) * (1 - sm(t, tw + 0.3, tw + 0.7)), 0))); K.bake(g["la"], lambda t: dict(rot=(20, -14, 0))); K.bake(g["ll"], lambda t: dict(rot=(30, 0, 0))); K.bake(g["rl"], lambda t: dict(rot=(30, 0, 0)))
    hand = {}
    for f, t in K.ts(): K.c["scene"].frame_set(f); hand[f] = g["ra"].matrix_world @ Vector((0, 0, -0.66))
    K.c["scene"].frame_set(1); A = lambda t: M[fr(t)] @ Vector((0.2, 0.62, 0.55)); HD = K.c["rigs"]["k"]["parts"]["Head"]; hf = {}  # noqa: E731
    for f, t in K.ts(): K.c["scene"].frame_set(f); hf[f] = HD.matrix_world @ Vector((0.05, 0.72, 0.1))
    K.c["scene"].frame_set(1)
    def B(t):
        f = fr(t)
        if t < tw: return hand[f]
        if t < tw + 0.09: return hand[fr(tw)].lerp(hf[f], sm(t, tw, tw + 0.08))
        u = t - tw - 0.09; return hf[f].lerp(A(t) + Vector((0, 0.05, -0.65)), sm(u, 0.05, 0.3)) + Vector((0.3 * math.sin(26 * u) * math.exp(-5 * u), 0.2 * math.exp(-6 * u), 0))
    string(K, A, B, lambda t: t >= rel - 0.5); T.shock(K, tw + 0.08, hf[fr(tw + 0.08)] + Vector((0, 0.3, 0)), "#fff3c8", 1.5, 0.22); T.puff(K, tw + 0.08, hf[fr(tw + 0.08)] + Vector((0, 0.2, 0)), 4, 0.9, 0.13, seed=3, up=0.2)


def asleep(K):
    """Background baby for the duck shot."""
    g = baby(K, [(0, "sleep")]); laid(K, g); [K.bake(g[n], lambda t, s=s: dict(rot=(24, -s * 16, 0))) for n, s in (("la", 1), ("ra", -1))]; [K.bake(g[n], lambda t: dict(rot=(30, 0, 0))) for n in ("ll", "rl")]; blanket(); return g


def duck_ob(s=1.0):
    e = Q.empty("duck"); y, o, k = P("#ffd21f", 0.35, coat=0.5), P("#f07d1a", 0.4, coat=0.4), P("#1a1512", 0.2, coat=0.8); b = Q.empty("dbody", parent=e)
    ball("d1", 0.55, y, (0, 0, 0.42), b, 1.05, 1.25, 0.78); t = ball("d2", 0.24, y, (0, -0.68, 0.68), b, 1.1, 1.0, 0.7); t.rotation_euler = (rad(-35), 0, 0); ball("d3", 0.40, y, (0, 0.28, 1.05), b); ball("d4", 0.17, o, (0, 0.70, 0.98), b, 1.25, 1.1, 0.42)
    for s_ in (-1, 1): ball("de", 0.075, k, (s_ * 0.19, 0.60, 1.17), b); ball("dw", 0.27, P("#f7bd10", 0.4, coat=0.4), (s_ * 0.52, -0.05, 0.50), b, 0.4, 1.25, 0.75); ball("dh", 0.025, P("#ffffff", 0.2), (s_ * 0.19 - 0.02, 0.665, 1.20), b)
    e.scale = (s,) * 3; return e, b


def duck(K):
    a = K.a; hit, r0, r1 = a["hit"], a["r0"], a["r1"]; asleep(K); e, b = duck_ob(0.88); e.location = (a["dx"], a["dy"], 0.02); e.rotation_euler = (0, 0, rad(a.get("dyaw", 25)))
    def sq(t):
        if t < hit - 0.03: return 1.0
        if t < hit + 0.05: return 1 - 0.62 * sm(t, hit - 0.03, hit + 0.05)
        if t < r0: return 0.38 + 0.03 * math.sin(t * 40) * math.exp(-6 * (t - hit))
        if t < r1: u = (t - r0) / (r1 - r0); return 0.38 + 0.60 * u + 0.012 * math.sin(t * 60)
        u = t - r1; return 1 + 0.10 * math.sin(22 * u) * math.exp(-7 * u)
    K.bake(b, lambda t: dict(scale=(1 + 0.45 * (1 - sq(t)), 1 + 0.35 * (1 - sq(t)), sq(t)), rot=(0, 0, 0))); T.shock(K, hit, (a["dx"], a["dy"] + 0.4, 0.5), "#fff3c8", 2.0, 0.24)


def phone_ob(name, on=True):
    e = Q.empty(name); S.box(name + "b", (0, 0, 0), (0.62, 0.09, 1.16), P("#15161c", 0.2, coat=0.8), bevel=0.05).parent = e; d = Q.empty(name + "d", parent=e)
    S.box(name + "s", (0, 0.045, 0), (0.54, 0.02, 1.04), emit_mat(name + "s", "#234a8f", 1.5), bevel=0.0).parent = d; w = emit_mat(name + "w", "#ffffff", 2.4); Q.text("MOM", 0.22, w, d, (0, 0.066, 0.26), 0.003); Q.text("calling...", 0.085, w, d, (0, 0.066, 0.09), 0.003)
    for s, c in ((1, "#e8413a"), (-1, "#35c759")): o = Q.lathe(name + "c", [(0, 0), (0.095, 0), (0.095, 0.015), (0, 0.016)], emit_mat(name + c, c, 1.8), d, 20, (s * 0.14, 0.058, -0.30)); o.rotation_euler = (-math.pi / 2, 0, 0)
    return e, d


def fish(K, look=None):
    x, y, z = N.TANK; e = Q.empty("fish"); o, o2, k = P("#ff7a2a", 0.4, coat=0.5), P("#ffb03a", 0.5), P("#15110f", 0.2, coat=0.8); ball("f1", 0.26, o, (0, 0, 0), e, 1.35, 0.7, 1.0); ball("f1s", 0.255, P("#fff4e6", 0.5), (0.02, 0, 0), e, 0.35, 0.74, 1.02); tl = Q.empty("ftail", (0.32, 0, 0), e); ball("f2", 0.2, o2, (0.12, 0, 0), tl, 0.8, 0.22, 1.25); ball("f3", 0.13, o2, (0, 0, 0.25), e, 1.2, 0.25, 0.8)
    for s in (-1, 1): ball("fe", 0.085, P("#ffffff", 0.3), (-0.20, s * 0.135, 0.07), e); ball("fp", 0.045, k, (-0.235, s * 0.20, 0.07), e)
    ball("fm", 0.05, P("#c9471a", 0.6), (-0.345, 0, -0.05), e, 0.6, 1.2, 0.8); t0 = 1e9 if look is None else look
    def fn(t):
        u = sm(t, t0, t0 + 0.25); sw = 0.55 * math.sin(t * 1.3 + 0.4); px = x + (sw if t < K.a.get("cut", 1e9) else 0.55 + 0.05 * math.sin(t * 2)) * (1 - u) + 0.52 * u; w = 180 * (0 if math.cos(t * 1.3 + 0.4) < 0 or t >= K.a.get("cut", 1e9) else 1); return dict(loc=(px, y + 0.25, z + 1.02 + 0.05 * math.sin(t * 3)), rot=(0, 0, (w if u == 0 else w * (1 - u) + 0 * u)))
    K.bake(e, fn); K.bake(tl, lambda t: dict(rot=(0, 0, 26 * math.sin(t * 13)))); return e


def bubbles(K, at, t0, n=12, seed=4, r=0.35, top=1.3):
    rn = random.Random(seed); m = emit_mat("bub", "#c9f0ff", 1.1)
    for i in range(n):
        b = t0 + rn.uniform(0, 0.55); dx = rn.uniform(-r, r); q = rn.uniform(0.03, 0.075); o = ball("bub", q, m); K.bake(o, lambda t, b=b, dx=dx, q=q: dict(loc=(at[0] + dx + 0.03 * math.sin(t * 9 + dx * 20), at[1], min(at[2] + (t - b) * 1.7, at[2] + top)), scale=1.0 if 0 <= t - b < top / 1.7 else 0.001))


def splash(K, at, t0, n=16, seed=6):
    rn = random.Random(seed); m = emit_mat("spl", "#8fdcff", 0.9)
    for i in range(n):
        vx, vy, vz = rn.uniform(-2, 2), rn.uniform(0.3, 2.4), rn.uniform(3, 6); o = ball("spl", rn.uniform(0.04, 0.09), m); K.bake(o, lambda t, vx=vx, vy=vy, vz=vz: dict(loc=(at[0] + vx * (t - t0), at[1] + vy * (t - t0), at[2] + vz * (t - t0) - 9 * (t - t0) ** 2), scale=1.0 if 0 <= t - t0 < 0.62 else 0.001))


def phone(K):
    """The crib behind him is already empty: nobody looks there the first time."""
    a = K.a; blanket(); fish(K, a["cut"] + 0.55); up, th, pl = a["up"], a["throw"], a["plop"]; x, y, z = N.TANK; e, d = phone_ob("ph"); H = K.hands("k", "Left Arm", (0, 0.15, -1.15)); fr = lambda t: int(round(t * K.fps)) + 1  # noqa: E731
    mouth = Vector((x + 0.1, y + 0.1, z + 1.75)); p0 = H[fr(th)].to_translation(); sink = a["cut"]
    def fn(t):
        if t < up: return dict(loc=(0, 0, -20), rot=(0, 0, 0), scale=0.001)
        if t < th: j = 0.05 * math.sin(t * 95) * (math.sin(t * 7) > -0.6); return dict(loc=H[fr(t)].to_translation() + Vector((j - 0.30, 0.12, 0.10)), rot=(0, 60 * j, 0), scale=1.0)
        if t < pl: u = (t - th) / (pl - th); p = (p0 + Vector((0, 0.12, 0.35))).lerp(mouth, u); p.z += 3.2 * u * (1 - u); return dict(loc=p, rot=(0, -400 * u, 0), scale=1.0)
        v = min(1.0, (t - sink + 0.1) / 0.75) if t >= sink else 0.0; v = max(0, v); return dict(loc=(x - 0.28 + 0.08 * math.sin(v * 7) - 0.05, y + 0.25, z + 1.45 - 0.62 * v), rot=(-6, 14 * math.sin(v * 6) * (1 - v) - 8 * v, 0), scale=0.78)
    K.bake(e, fn); K.show(d, -1, a["die"]); splash(K, mouth, pl); bubbles(K, (x - 0.28, y + 0.35, z + 0.6), sink, 14, top=0.95)


def dance(K):
    a = K.a; sh, back, front, climb, cr = a["shut"], a["back"], a["front"], a["climb"], a["cry"]; d = N.R.panel_door("nbd", 3.24, 7.15, "#f3ecdc"); N.R.knob(d, -2.8, 3.5); star("dst", 0.34, P("#f2b53a", 0.5), (-1.62, 0.17, 6.62), d); Q.text("SHHH...", 0.5, P("#c9455a", 0.6), d, (-1.62, 0.18, 5.95), 0.02)
    K.bake(d, lambda t: dict(loc=(1.62, N.WY + 0.05, 0.03), rot=(0, 0, 100 * (1 - sm(t, sh - 0.55, sh)))))
    g = baby(K, [(0, "awake"), (cr, "cry")]); M = torso(K); on = lambda t: sm(t, cr, cr + 0.12)  # noqa: E731
    mid = (back + front) / 2 + 0.25
    def off(t):                                                                # on his back, facing out; later over his shoulder
        if t < front - 0.10: return (0, -0.98, -0.98, 180, 0, 5 * math.sin(t * 5))
        u = sm(t, climb, climb + 0.45); return (1.32 * u, -0.86 + 0.25 * u, -1.0 + 1.30 * u + 0.05 * math.sin(t * 30) * on(t), 0, -4, 12 * u + 4 * math.sin(t * 21) * on(t))
    attach(K, g["root"], M, off)
    for n, s in (("la", 1), ("ra", -1)): K.bake(g[n], lambda t, s=s: dict(rot=((60 + 20 * math.sin(t * 6)) * (1 - sm(t, climb, climb + 0.3)) + 95 * sm(t, climb, climb + 0.3), -s * 10, 0)))
    for n, s in (("ll", 1), ("rl", -1)): K.bake(g[n], lambda t, s=s: dict(rot=(40 + 14 * math.sin(t * 7 + s), 0, 0)))
    K.bake(g["head"], lambda t: dict(rot=(on(t) * (10 + 4 * math.sin(t * 27)), on(t) * 6 * math.sin(t * 19) + 8 * math.sin(t * 2.4) * (1 - on(t)), 0))); tears(K, g["head"], cr, 99 if False else K.n / K.fps, 10, 3)


def stage(ctx):
    K = T.Kit(ctx); globals()[ctx["args"]["shot"]](K)
