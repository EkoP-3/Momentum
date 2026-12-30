"""Buzlu tavuk, telefon, kurutma makinesi, çekiç, kova. blender_render stage(ctx) çağırır."""
import math, os, random, sys
HERE = os.path.dirname(os.path.realpath(__file__)); sys.path[:0] = [HERE, os.path.expanduser("~/town-story-engine/bounce/render")]
import bpy
import snack_stage as T, snack_kit as Q, sets as S, evening as N
from snack_stage import Vector, Matrix, Euler, emit_mat, rad, sm
from snack_kit import P, fin
from sets import Batch
from evening import ball, FX, KY, FF, Z0
O = bpy.data.objects
fr = lambda K, t: max(1, min(K.n, int(round(t * K.fps)) + 1))  # noqa: E731


def ice_mat():
    m = bpy.data.materials.get("ice")
    if m: return m
    m = bpy.data.materials.new("ice"); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (0.25, 0.62, 0.95, 1); b.inputs["Roughness"].default_value = 0.08; b.inputs["Coat Weight"].default_value = 1.0
    w = nt.nodes.new("ShaderNodeLayerWeight"); w.inputs["Blend"].default_value = 0.35; n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = 2.6; a = nt.nodes.new("ShaderNodeMath"); a.operation = "MULTIPLY_ADD"; a.inputs[1].default_value = 0.45; c = nt.nodes.new("ShaderNodeMath"); c.operation = "MULTIPLY"; c.inputs[1].default_value = 0.42
    nt.links.new(n.outputs[0], c.inputs[0]); nt.links.new(w.outputs["Facing"], a.inputs[0]); nt.links.new(c.outputs[0], a.inputs[2]); nt.links.new(a.outputs[0], b.inputs["Alpha"]); m.surface_render_method = "BLENDED"; m.use_transparency_overlap = False; return m


def chicken(name="chick", ice=True):
    """Whole raw chicken in a block of ice; origin at the centre of the block, 2.0 x 1.35 x 1.4, label faces +y."""
    e = Q.empty(name); sk, sk2, bone = P("#f0a184", 0.5, coat=0.3), P("#e68c6c", 0.5, coat=0.3), P("#fff6e6", 0.5); c = Q.empty(name + "c", parent=e); ball("cb", 0.50, sk, (0.06, 0, -0.06), c, 1.35, 0.98, 0.92); ball("cb2", 0.40, sk, (0.32, 0, 0.06), c, 1.0, 1.05, 0.98)
    for s in (-1, 1):
        l = Q.empty("leg", (-0.34, s * 0.34, 0.02), c); l.rotation_euler = (rad(s * -14), rad(-52), 0); ball("dr", 0.25, sk2, (0, 0, 0.12), l, 1.05, 1.0, 1.45); ball("dr2", 0.12, sk2, (0, 0, 0.44), l, 1, 1, 1.5); ball("bn", 0.085, bone, (0.05, 0, 0.66), l); ball("bn2", 0.085, bone, (-0.05, 0, 0.66), l); w = ball("wg", 0.20, sk2, (0.34, s * 0.46, 0.0), c, 1.5, 0.6, 0.8); w.rotation_euler = (0, rad(25), 0)
    if ice:
        b = S.box(name + "ice", (0, 0, 0), (2.0, 1.35, 1.4), ice_mat(), bevel=0.13); b.parent = e; b.visible_shadow = True; w = P("#f7fcff", 0.95); r = random.Random(4)
        for i in range(12): sx, sy, sz = r.choice((-1, 1)), r.choice((-1, 1)), r.choice((-1, 1, 1)); a = r.random(); p = ((sx * 0.92, sy * 0.60, (r.random() - 0.5) * 1.2), ((r.random() - 0.5) * 1.8, sy * 0.60, sz * 0.62), (sx * 0.92, (r.random() - 0.5) * 1.1, sz * 0.62))[i % 3]; ball("fz", r.uniform(0.08, 0.15), w, p, e, 1.4, 0.9, 0.8)
        lb = S.box("lab", (0.05, 0.69, -0.38), (1.36, 0.02, 0.40), P("#fffdf4", 0.6), bevel=0); lb.parent = e; Q.text("CHICKEN", 0.25, P("#d8302f", 0.6), e, (0.05, 0.705, -0.38), 0.004)
    return e


def frames(K, who, part):
    P_ = K.c["rigs"][who]["parts"][part]; o = {}
    for f, t in K.ts(): K.c["scene"].frame_set(f); o[f] = P_.matrix_world.copy()
    K.c["scene"].frame_set(1); return o


def yawof(M): return {f: m.to_euler("XYZ").z for f, m in M.items()}


def mid(K, ob, who="k", off=(0, 0.2, 0), t0=-1.0, t1=1e9, rest=None, yaw=0.0, tilt=None, roll=None):
    A, B, Y = K.hands(who, "Left Arm"), K.hands(who, "Right Arm"), yawof(frames(K, who, "Torso"))
    def at(t):
        f = fr(K, t); w = Y[f]; return (A[f].to_translation() + B[f].to_translation()) / 2 + Matrix.Rotation(w, 3, "Z") @ Vector(off), Euler((rad(tilt(t) if tilt else 0), rad(roll(t) if roll else 0), w + rad(yaw))).to_quaternion()
    def fn(t):
        if not t0 <= t < t1 and rest: return rest(t)
        l, q = at(t); return dict(loc=l, quat=q, scale=1.0)
    K.bake(ob, fn); return at


def phone_ob(name, s=1.0):
    e = Q.empty(name); S.box(name + "b", (0, 0, 0), (0.66, 0.09, 1.20), P("#15161c", 0.2, coat=0.8), bevel=0.05).parent = e; out = []
    for i in (0, 1):
        q = Q.quad(name + "s%d" % i, [(0.29, 0.052 + 0.004 * i, -0.545), (-0.29, 0.052 + 0.004 * i, -0.545), (-0.29, 0.052 + 0.004 * i, 0.545), (0.29, 0.052 + 0.004 * i, 0.545)], Q.image_mat(name + "m%d" % i, "fc_msg%d.png" % i, 0.6, 0.85), e); out.append(q)
    return e, out


def text(K):
    """Feet on the table, laughing at a video. Then a second message."""
    a = K.a; p, (m0, m1) = phone_ob("ph"); c0, c1 = a["pov"], a["back"]; H = K.hands("k", "Right Arm", (0, 0, -1.0)); K.show(m1, a["ding"]); R = Euler((rad(-14), 0, rad(150))).to_quaternion()
    def fn(t):
        l = H[fr(K, t)].to_translation()
        if c0 <= t < c1: u = t - a["ding"]; j = 0.03 * math.sin(u * 90) * (0 <= u < 0.35); return dict(loc=(6.0 + j, 1.20, 4.72), rot=(-8, 0, 180), scale=1.0)
        if t < a["fly"]: return dict(loc=l + Vector((0, 0.18, 0.45)), quat=R, scale=1.0)
        u = t - a["fly"]; q = H[fr(K, a["fly"])].to_translation(); return dict(loc=q + Vector((0.8 * u, 1.4 * u, 0.45 + 7.5 * u - 9 * u * u)), rot=(500 * u, 300 * u, 150), scale=1.0)
    K.bake(p, fn); p.scale = (1, 1, 1)


def fog(K, t0, at, n=10, seed=2, dy=2.0, dur=1.1, s=0.5):
    r = random.Random(seed); m = emit_mat("fog", "#e6f6ff", 0.7, 0.20)
    for i in range(n):
        b = t0 + r.uniform(0, 0.35); x, z, q, v = r.uniform(-1.2, 1.2), r.uniform(-0.2, 1.2), r.uniform(0.6, 1.2) * s, r.uniform(0.6, 1.2); o = ball("fog", 1.0, m); o.visible_shadow = False
        K.bake(o, lambda t, b=b, x=x, z=z, q=q, v=v: (lambda u: dict(loc=(at[0] + x * (1 + 0.6 * u), at[1] + dy * v * u, at[2] + z - 1.1 * u * u), scale=q * math.sin(math.pi * min(1, max(0, u))) + 0.001 if 0 <= u <= 1 else 0.001))((t - b) / dur))


def freezer(K):
    a = K.a; pop, land = a["pop"], a["land"]; d = O["fc_door"]; K.bake(d, lambda t: dict(rot=(0, 0, 4 + 108 * sm(t, 0.0, 0.28) + 5 * math.sin(20 * (t - 0.28)) * math.exp(-6 * max(0, t - 0.28)) * (t > 0.28)))); c = chicken(); home = Vector((FX + 0.25, KY + 1.80, Z0 + 0.76))
    def rest(t):
        k = sum(math.exp(-9 * (t - q)) * math.sin(42 * (t - q)) for q in a["tug"] if t >= q); return dict(loc=home + Vector((0.05 * k, 0.05 * k, 0.02 * abs(k))), rot=(0, 3 * k, 180), scale=1.0)
    mid(K, c, off=(0, 0.35, 0.0), t0=pop, rest=rest, yaw=0, tilt=lambda t: 40 * sm(t, pop, land)); fog(K, 0.05, (FX, FF - 0.3, Z0 + 0.4), 12); T.puff(K, land, (FX, a["ly"], 0.1), 8, 2.4, 0.4, "#e9dfcc", 5)
    r = random.Random(7); w = P("#eaf7ff", 0.2, coat=0.8)                      # ice chips when it lets go
    for i in range(22):
        o = S.box("chip", (0, 0, 0), (r.uniform(.06, .2),) * 3, w, bevel=0.01); vx, vy, vz = r.uniform(-2.5, 2.5), r.uniform(1, 6), r.uniform(0.5, 4); K.bake(o, lambda t, vx=vx, vy=vy, vz=vz: (lambda u: dict(loc=(home.x + vx * u, home.y + 0.6 + vy * u, max(0.08 if u > 0.25 else -9, home.z - 0.4 + vz * u - 9 * u * u)), rot=(400 * u, 300 * u, 0), scale=1.0 if u >= 0 else 0.001))(t - pop))
    Q.lamp_light("fi", "POINT", (FX - 0.6, KY + 1.0, Z0 + 2.2), "#cfeaff", 16, 0.4); Q.aim(Q.lamp_light("fk", "AREA", (FX + 2.5, -2.0, 8.6), "#fff0dc", 260, (3, 3)), (FX, 0, 3.6))


def dryer_ob():
    e = Q.empty("dry"); c, k = P("#e8407a", 0.3, coat=0.7), P("#2a2430", 0.4); b = Q.lathe("dr0", [(0, -0.62), (0.30, -0.55), (0.40, -0.30), (0.40, 0.10), (0.27, 0.55), (0.26, 0.95), (0.20, 0.95), (0.20, 0.6), (0, 0.6)], c, e, 32); b.rotation_euler = (rad(-90), 0, 0); n = Q.lathe("dr1", [(0.29, 0.80), (0.33, 0.80), (0.33, 1.12), (0.29, 1.12), (0.29, 0.80)], k, e, 32); n.rotation_euler = (rad(-90), 0, 0); h = S.box("dr2", (0, -0.05, -0.62), (0.28, 0.36, 0.9), c, bevel=0.08); h.parent = e; h.rotation_euler = (rad(-10), 0, 0); g = Q.lathe("drg", [(0, 0), (0.19, 0), (0.19, 0.02), (0, 0.02)], emit_mat("heat", "#ff7a2a", 3.0), e, 24, (0, 0.62, 0)); g.rotation_euler = (rad(-90), 0, 0); return e


def dry(K):
    """Full blast. One drop."""
    a = K.a; c = chicken(); cx, cy, cz = 5.9, 1.35, 3.37; [setattr(o, "hide_render", True) for o in O if o.name.startswith(("fr.", "fruit")) or o.name == "fr" or (o.parent and o.parent.name.startswith("fruit"))]; K.bake(c, lambda t: dict(loc=(cx + 0.012 * math.sin(t * 80) * (t < a["off"]), cy, cz), rot=(0, 0, 6))); e = dryer_ob(); H, M = K.hands("k", "Right Arm", (0, 0, -1.05)), frames(K, "k", "Torso"); tgt = Vector((cx, cy, cz + 0.15))
    def pose_(t):
        p = H[fr(K, t)].to_translation() + Vector((0, 0.05, 0.62)); d = (tgt - p); return p, d
    def fn(t): p, d = pose_(t); j = 0.02 * math.sin(t * 110) * (t < a["off"]); return dict(loc=p + Vector((j, 0, j)), quat=d.normalized().to_track_quat("Y", "Z"), scale=1.0)
    K.bake(e, fn); r = random.Random(2); m = emit_mat("wind", "#ffb45e", 1.4, 0.55)
    for i in range(16):
        b, dx, dz = r.uniform(0, 0.24), r.uniform(-0.32, 0.32), r.uniform(-0.28, 0.32); o = S.box("wd", (0, 0, 0), (0.035, 0.6, 0.035), m, bevel=0); o.visible_shadow = False
        def w(t, b=b, dx=dx, dz=dz): p, d = pose_(t); u = ((t + b) % 0.24) / 0.24; q = d.normalized(); return dict(loc=p + q * (1.2 + u * max(0.1, d.length - 1.9)) + Vector((dx * (0.5 + u), 0, dz * (0.5 + u))), quat=q.to_track_quat("Y", "Z"), scale=1.0 if t < a["off"] else 0.001)
        K.bake(o, w)
    q = ball("drop", 0.10, P("#58b8f5", 0.1, coat=1.0)); x, y = cx - 0.25, cy + 0.74; t0 = a["drop"]
    def dr(t):
        if t < t0 - 0.35: return dict(loc=(x, y, cz + 0.25), scale=0.001)
        z = cz + 0.25 - 0.55 * sm(t, t0 - 0.35, t0); u = max(0, t - t0); z2 = z - 14 * u * u; return dict(loc=(x, y, z2), scale=(0.9, 0.9, 1.35) if z2 > 2.72 else (0.001,) * 3)
    K.bake(q, dr); T.shock(K, t0 + 0.2, (x, y, 2.70), "#9fdcff", 0.5, 0.25, False)


def hen(K):
    """Sits on it like a hen; it freezes to the seat of the pants."""
    a = K.a; c = chicken(); up = a["up"]; M = frames(K, "k", "Torso"); base = Vector((a["x"], a["y"], 0.72)); q0 = Euler((0, 0, rad(a["cyaw"]))).to_quaternion(); q1 = M[fr(K, 2.2)].to_quaternion().inverted() @ Euler((0, 0, rad(a["cyaw"] + 6))).to_quaternion()
    def fn2(t):                                                                  # on the floor, then hanging off his backside
        u = sm(t, up + 0.02, up + 0.2); m = M[fr(K, t)]; return dict(loc=base.lerp(m @ Vector((0, -1.32, -0.95)), u), quat=q0.slerp(m.to_quaternion() @ q1, u))
    K.bake(c, fn2); r = random.Random(3); B = Batch("nest")                       # nest of kitchen towels
    for i in range(26): an = 2 * math.pi * i / 26 + r.uniform(-.1, .1); d = r.uniform(1.25, 1.5); B.box((a["x"] + d * math.cos(an), a["y"] + 0.85 * d * math.sin(an), 0.16 + 0.16 * (i % 3) * (math.sin(an) < 0.2)), (0.75, 0.42, 0.26), P(("#f3efe2", "#e5746f", "#7fb0c9", "#f2c14e")[i % 4], 0.95), yaw=math.degrees(an) + 90 + r.uniform(-20, 20))
    fin(B, 0.10, 3); m = emit_mat("br", "#eaf7ff", 0.8, 0.35); HD = frames(K, "k", "Head")
    for j, t0 in enumerate(a["breath"]):
        for i in range(4):
            o = ball("br", 1.0, m); o.visible_shadow = False; dx = r.uniform(-.2, .2); K.bake(o, lambda t, t0=t0, i=i, dx=dx: (lambda u: dict(loc=HD[fr(K, t0)] @ Vector((dx * (1 + u), 0.9 + 1.0 * u + 0.12 * i, -0.62 + 0.35 * u)), scale=(0.12 + 0.05 * i) * math.sin(math.pi * u) + 0.001 if 0 < u < 1 else 0.001))((t - t0) / 0.5))


def bonk(K):
    a = K.a; hit, brk = a["hit"], a["brk"]; c = chicken(); K.bake(c, lambda t: dict(loc=(a["cx"], a["cy"], 0.72 + 0.10 * max(0, math.sin(30 * (t - hit))) * math.exp(-9 * max(0, t - hit)) * (t > hit)), rot=(0, 0, a["cyaw"])))
    e = Q.empty("ham"); hd = Q.empty("hamh"); h = Q.lathe("hh", [(0, -0.35), (0.09, -0.35), (0.11, 0), (0.08, 2.3), (0, 2.32)], Q.grain("hw", "#b57a42", "#d29a5e", "z", 0.4, 0.3), e, 16); st = P("#aeb6c2", 0.22, 1.0); b = S.box("hb", (0, 0, 0), (0.62, 1.25, 0.62), st, bevel=0.06); b.parent = hd
    for s in (-1, 1): q = S.box("hb2", (0, s * 0.66, 0), (0.74, 0.18, 0.74), st, bevel=0.05); q.parent = hd
    A, B, Y = K.hands("k", "Left Arm", (0, 0, -1.02)), K.hands("k", "Right Arm", (0, 0, -1.02)), yawof(frames(K, "k", "Torso")); keys = a["ang"]
    def ang(t):
        for (p, x, e_), (q, y, e2) in zip(keys, keys[1:]):
            if t <= q: u = max(0, (t - p) / (q - p)); u = u * u * u if e2 == "in" else u * u * (3 - 2 * u); v = x + (y - x) * u; break
        else: v = keys[-1][1]
        return v + (7 * math.sin(t * 95) * (1 - 0.6 * (t - hit) / (brk - hit)) if hit < t < brk else 0)
    def at(t):
        f = fr(K, t); w = Y[f]; g = rad(ang(t)); p = (A[f].to_translation() + B[f].to_translation()) / 2; R = Matrix.Rotation(w, 3, "Z") @ Matrix.Rotation(-g, 3, "X"); return p, R
    K.bake(e, lambda t: dict(loc=at(t)[0], quat=at(t)[1].to_quaternion())); print("HAMMER", hit, [round(v, 2) for v in at(hit)[0] + at(hit)[1] @ Vector((0, 0, 2.2))])
    p1, R1 = at(brk); q0 = p1 + R1 @ Vector((0, 0, 2.2)); fw = R1 @ Vector((0, 0, 1)); g0 = R1.to_quaternion()
    def hf(t):
        if t < brk: p, R = at(t); return dict(loc=p + R @ Vector((0, 0, 2.2)), quat=R.to_quaternion())
        u = t - brk; z = q0.z - 9 * u * u; fl = 1.75; k = sm(u, 0, 0.22); return dict(loc=(q0.x + (a["cx"] - q0.x) * k, q0.y + (a["cy"] - q0.y) * k, max(fl, z)), quat=g0.slerp(Euler((0, 0, Y[1] + 0.3)).to_quaternion(), k))
    K.bake(hd, hf); top = (a["cx"], a["cy"] + 0.2, 1.55); T.shock(K, hit, top, "#fff3c8", 2.6, 0.26); T.puff(K, hit, (a["cx"], a["cy"], 1.4), 5, 1.6, 0.2, "#eaf7ff", 3);


def beams(K, t0, t1, opened=None):
    """Headlights cross the door glass and the wall."""
    g = bpy.data.materials["fc_glass"].node_tree; n = next(x for x in g.nodes if x.type == "EMISSION")
    for f, t in K.ts(): n.inputs["Strength"].default_value = 0.95 + 7 * sm(t, t0, t0 + 0.15) * (1 - sm(t, t1 - 0.2, t1)); n.inputs["Strength"].keyframe_insert("default_value", frame=f)
    L = Q.lamp_light("beam", "SPOT", (N.DX, KY + 0.7, 5.2), "#fff2cf", 0.0, 0.3, spot=70); K.val(L.data, "energy", lambda t: 5200 * sm(t, t0, t0 + 0.15) * (1 - sm(t, t1 - 0.2, t1)))
    def fn(t): u = (t - t0) / (t1 - t0); return dict(quat=(Vector((-1 + 7.5 * u, 3.0, 3.2)) - Vector((N.DX, KY + 0.7, 5.2))).to_track_quat("-Z", "Y"))
    K.bake(L, fn)


def back_block(K, c, off=(0, -1.32, -0.55), **k):
    """Held behind the back: rides with the torso."""
    M = frames(K, "k", "Torso"); Rz = Matrix.Rotation(math.pi, 4, "Z")
    def at(t): l, q, _ = (M[fr(K, t)] @ Matrix.Translation(off) @ Rz).decompose(); return l, q
    return at


def lights(K):
    a = K.a; beams(K, a["car"], a["dark"]); c = chicken(); at = back_block(K, c); sw = a["swap"]; f0 = {}; A, B, Y = K.hands("k", "Left Arm"), K.hands("k", "Right Arm"), yawof(frames(K, "k", "Torso"))
    def front(t): f = fr(K, t); return (A[f].to_translation() + B[f].to_translation()) / 2 + Matrix.Rotation(Y[f], 3, "Z") @ Vector((0, 0.15, 0.1)), Euler((0, 0, Y[f])).to_quaternion()
    def fn(t):
        if t < sw: l, q = front(t); return dict(loc=l, quat=q)
        l, q = at(t); u = sm(t, sw, sw + 0.16)
        if u >= 1: return dict(loc=l, quat=q)
        l0, q0 = front(sw); s = Matrix.Rotation(Y[fr(K, t)], 3, "Z") @ Vector((1.9, 0, 0)) * math.sin(math.pi * u); return dict(loc=l0.lerp(l, u) + s, quat=q0.slerp(q, u))
    K.bake(c, fn); d = O["fc_back"]; K.bake(d, lambda t: dict(rot=(0, 0, 62 * sm(t, a["open"], a["open"] + 0.35)))); Q.lamp_light("spill", "POINT", (N.DX, KY + 0.6, 4), "#ffbf7a", 40, 0.5)
    drip(K, lambda t: Vector(at(t)[0]), [], 0)


def drip(K, at, times, floor=0.02):
    m = P("#58b8f5", 0.1, coat=1.0)
    for i, t0 in enumerate(times):
        o = ball("dp", 0.075, m); p = Vector(at(t0)) + Vector((0.5 * math.sin(i * 2.4), 0.2 * math.cos(i * 3), -0.72)); K.bake(o, lambda t, t0=t0, p=p: (lambda u: dict(loc=(p.x, p.y, p.z - 9 * u * u), scale=(0.9, 0.9, 1.4) if u >= 0 and p.z - 9 * u * u > floor else (0.001,) * 3))(t - t0)); q = Q.lathe("pud", [(0, 0), (0.20, 0), (0.19, 0.012), (0, 0.016)], m, None, 20, (p.x, p.y, floor)); K.bake(q, lambda t, t0=t0, p=p: dict(scale=0.001 + sm(t, t0 + math.sqrt(max(0, p.z) / 9), t0 + math.sqrt(max(0, p.z) / 9) + 0.12)))


def behind(K):
    O["fc_back"].rotation_euler = (0, 0, rad(8)); c = chicken(); at = back_block(K, c); K.bake(c, lambda t: dict(loc=at(t)[0], quat=at(t)[1])); drip(K, lambda t: at(t)[0], K.a["drips"]); g = purse(K)


def purse(K):
    e = Q.empty("purse"); m, g = P("#8a3f4d", 0.45, coat=0.3), P("#d9a53c", 0.25, 1.0); b = S.box("pb", (0, 0, -0.75), (0.45, 1.15, 0.85), m, bevel=0.12); b.parent = e; S.box("pc", (0, 0.585, -0.62), (0.16, 0.03, 0.14), g, bevel=0.02).parent = e
    for y in (-0.36, 0.36): S.box("ph", (0, y, -0.18), (0.07, 0.07, 0.5), m, bevel=0.02).parent = e
    S.box("ph", (0, 0, 0.06), (0.07, 0.79, 0.07), m, bevel=0.02).parent = e; H, Y = K.hands("w", "Left Arm", (0, 0, -1.05)), yawof(frames(K, "w", "Torso")); K.bake(e, lambda t: dict(loc=H[fr(K, t)].to_translation(), rot=(0, 0, math.degrees(Y[fr(K, t)])))); return e


def bucket():
    e = Q.empty("buck"); w, r_ = P("#fbf7ee", 0.55), P("#d8302f", 0.5); n = 20
    for i in range(n):
        a0, a1 = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n; vs = [(r * math.sin(a), r * math.cos(a), z) for r, z in ((0.72, -0.85), (0.98, 0.75)) for a in (a0, (a0 + a1) / 2, a1)]; me = bpy.data.meshes.new("bk"); me.from_pydata(vs, [], [(0, 1, 4, 3), (1, 2, 5, 4)]); me.materials.append(r_ if i % 2 else w); o = O.new("bk", me); bpy.context.scene.collection.objects.link(o); o.parent = e
    Q.lathe("rim", [(0.96, 0.70), (1.03, 0.70), (1.03, 0.80), (0.96, 0.80), (0.96, 0.70)], w, e, 48); Q.lathe("bin", [(0, 0.55), (0.95, 0.6)], P("#c98a3c", 0.8), e, 32); Q.lathe("bot", [(0, -0.85), (0.72, -0.85)], w, e, 32); cr, cr2, bn = Q.S._noise_mat("crisp", "#b8661f", "#7d3d10", scale=9, rough=0.7, detail=6), Q.S._noise_mat("crisp2", "#c57a2c", "#8d4a16", scale=9, rough=0.7, detail=6), P("#fff6e6", 0.5); r = random.Random(5)
    for i in range(9):
        an = 2 * math.pi * i / 8 + 0.3; d = 0.55 if i < 8 else 0.0; l = Q.empty("fd", (d * math.cos(an), d * math.sin(an), 0.72 + (0.22 if i == 8 else 0)), e); l.rotation_euler = (rad(-32 * math.sin(an)) * (i < 8), rad(32 * math.cos(an)) * (i < 8), an); ball("f1", 0.32, (cr, cr2)[i % 2], (0, 0, 0.05), l, 1.05, 0.95, 1.25)
        for q in range(7): b = 2 * math.pi * q / 7; ball("f3", 0.11, (cr2, cr)[i % 2], (0.27 * math.cos(b), 0.24 * math.sin(b), 0.05 + 0.18 * ((q % 3) - 1)), l)
        ball("f2", 0.13, (cr, cr2)[i % 2], (0, 0, 0.45), l, 1, 1, 1.6); ball("fb", 0.09, bn, (0.05, 0, 0.70), l); ball("fb", 0.09, bn, (-0.05, 0, 0.70), l)
    n_ = Q.empty("note", (0, 0.93, -0.06), e); n_.rotation_euler = (rad(-9.2), rad(5), 0); Q.quad("noteq", [(0.56, 0.03, -0.56), (-0.56, 0.03, -0.56), (-0.56, 0.0, 0.56), (0.56, 0.0, 0.56)], Q.image_mat("notem", "fc_note.png", 0.8), n_); return e


def knew(K):
    a = K.a; b = bucket(); sh, sl, ft = a["show"], a["slip"], a["foot"]; M = frames(K, "w", "Torso"); mt = mid(K, b, "w", (0, 0.30, -0.10), t0=sh)
    def fb(t):
        l, q = mt(t); w = M[fr(K, t)]; bk = (w @ Matrix.Translation((0.0, -1.35, -0.6))).to_translation(); u = sm(t, sh, sh + 0.22)
        if u >= 1: return dict(loc=l, quat=q, scale=0.86)
        s = (w.to_3x3() @ Vector((-2.0, 0, 0.6))) * math.sin(math.pi * u); return dict(loc=bk.lerp(l, u) + s, quat=q, scale=0.86)
    K.bake(b, fb)
    c = chicken("ch2"); at = back_block(K, c); l0, q0 = at(sl); F = Vector(a["fpos"]); z1 = 0.72
    def fc(t):
        if t < sl: l, q = at(t); return dict(loc=l, quat=q)
        T_ = ft - sl; u = (t - sl) / T_
        if u < 1: z = l0.z + (F.z + 0.72 - l0.z) * u * u; return dict(loc=(l0.x + (F.x - l0.x) * u, l0.y + (F.y - l0.y) * u, z), quat=q0)
        v = t - ft; h = 0.55 * max(0, math.sin(math.pi * min(1, v / 0.34))); g = sm(v, 0.1, 0.34); return dict(loc=(F.x + 0.9 * g, F.y + 0.2 * g, z1 + (F.z) * (1 - g) + h), quat=q0 @ Euler((0, rad(14) * math.sin(math.pi * min(1, v / 0.34)), rad(20 * g))).to_quaternion())
    K.bake(c, fc); T.shock(K, ft, (F.x, F.y + 0.8, 1.0), "#fff3c8", 2.4, 0.26); T.puff(K, ft + 0.32, (F.x + 0.9, F.y + 0.2, 0.05), 5, 1.4, 0.22, "#e9dfcc", 5); print("BLOCK", l0)


def stage(ctx):
    K = T.Kit(ctx)
    if K.a["shot"] not in ("text", "freezer"):                                 # the camera stands where the front wall is
        for o in O:
            if o.name.startswith(("kt_front", "fc_far", "fpot", "fleaf")): o.hide_render = True
    globals()[ctx["args"]["shot"]](K)
