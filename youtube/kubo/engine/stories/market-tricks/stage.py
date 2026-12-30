"""Çekimlerin eşyaları: elde tutulan ürünler, araba, fiş, parıltılar. blender_render stage(ctx) çağırır."""
import math, os, random, sys
HERE = os.path.dirname(os.path.realpath(__file__)); sys.path[:0] = [HERE, os.path.expanduser("~/town-story-engine/bounce/render")]
import bpy
import snack_stage as T, snack_kit as Q, sets as S, market_kit as M
from snack_stage import Vector, Matrix, Euler, emit_mat, rad, sm
from snack_kit import P, fin
from sets import Batch
G = {}


def cart_on(K, load=(), stop=None):
    """The cart rides in front of whoever pushes it."""
    c = M.cart(); tr = K.a["cart"]; g = K.a.get("cart_gap", 1.0); stop = K.a.get("cart_stop", stop)
    def fn(t):
        i = min(len(tr) - 1, int(round((t if stop is None else min(t, stop)) * K.fps))); x, y, w = tr[i]; a = rad(w); return dict(loc=(x - math.sin(a) * g, y + math.cos(a) * g, 0), rot=(0, 0, w))
    K.bake(c, fn)
    for i, (n, x, y, z, yw, lie) in enumerate(load): o = M.item(n, parent=c); o.location = (x, y, z); o.rotation_euler = (rad(lie), 0, rad(yw))
    return c


LOAD1 = [("sprinkles", 0.5, 1.2, 2.1, 20, 80)]
LOAD2 = LOAD1 + [("flour_gold", -0.5, 1.5, 2.3, -30, 10)]
LOAD3 = LOAD2 + [("can", -0.8 + 0.72 * (i % 3), 2.4 + 0.72 * (i // 3 % 2), 2.05 + 0.86 * (i // 6), 20 * i, 0) for i in range(8)]


def facing(K, who):
    root = K.c["rigs"][who]["parts"]["Torso"]; Y = {}
    for f, t in K.ts(): K.c["scene"].frame_set(f); Y[f] = root.matrix_world.to_euler("XYZ").z
    K.c["scene"].frame_set(1); return Y


def onehand(K, ob, who, part, off=(0, 0.62, 0.35), yaw=0.0, tilt=0.0, roll=0.0, t0=-1.0, t1=1e9, rest=None):
    """An upright thing in one hand: off = right/front/up of the palm, turns with the body."""
    H = K.hands(who, part, (0, 0, -1.0)); Y = facing(K, who)
    def fn(t):
        if not t0 <= t < t1: return rest(t) if rest else dict(scale=0.001, loc=(0, 0, -20))
        f = int(round(t * K.fps)) + 1; w = Y[f]; return dict(loc=H[f].to_translation() + Matrix.Rotation(w, 3, "Z") @ Vector(off), quat=Euler((rad(tilt), rad(roll), w + rad(yaw))).to_quaternion(), scale=1.0)
    K.bake(ob, fn); return ob


def inhand(K, who="k"):
    n, part, s = K.a["item"]; return onehand(K, M.item(n, s=s), who, part)


def mid(K, who, ob, off=(0, 0.35, 0), t0=-1.0, t1=1e9, rest=None, yaw=0.0, tilt=0.0):
    """Hold something between both hands; keeps upright, turns with the body."""
    A, B = K.hands(who, "Left Arm", (0, 0, -1.0)), K.hands(who, "Right Arm", (0, 0, -1.0)); Y = facing(K, who)
    def fn(t):
        if not t0 <= t < t1 and rest: return rest(t)
        f = int(round(t * K.fps)) + 1; p = (A[f].to_translation() + B[f].to_translation()) / 2; w = Y[f]; o = Matrix.Rotation(w, 3, "Z") @ Vector(off); return dict(loc=p + o, quat=Euler((rad(tilt), 0, w + rad(yaw))).to_quaternion(), scale=1.0)
    K.bake(ob, fn); return ob


def coin(name="coin", r=0.32, txt="1", col="#c8794a"):
    e = Q.empty(name); m = P(col, 0.25, 0.9); o = Q.lathe(name + "m", [(0, -0.05), (r * 0.98, -0.05), (r, -0.03), (r, 0.03), (r * 0.98, 0.05), (r * 0.88, 0.05), (r * 0.86, 0.03), (0, 0.03)], m, e, 40); o.rotation_euler = (-math.pi / 2, 0, 0); Q.text(txt, r * 1.1, P("#7a3f1e" if col == "#c8794a" else "#6b7078", 0.35, 0.8), e, (0, 0.035, 0), 0.012); return e


def bill(name="bill", w=1.5, txt="20"):
    e = Q.empty(name); o = S.box(name, (0, 0, 0), (w, 0.02, w * 0.46), P("#8fc48a", 0.7), bevel=0); o.parent = e
    for s_ in (-1, 1): q = S.box(name, (0, s_ * 0.012, 0), (w * 0.92, 0.012, w * 0.38), P("#5f9a63", 0.7), bevel=0); q.parent = e
    Q.text(txt, w * 0.30, P("#e8f5dc", 0.6), e, (0, 0.022, 0), 0.004); return e


def sheet(name, img, w, h):
    e = Q.empty(name); M.imgq(name, 0, 0.01, 0, w, h, img, 1, e, rough=0.8); o = S.box(name + "b", (0, -0.005, 0), (w, 0.012, h), P("#f3efe2", 0.9), bevel=0); o.parent = e; return e


def sparkle(K, at, t0, n=6, r=0.9, s=0.16, col="#ffe27a", dur=0.7, seed=1):
    """Four-point stars that pop around a spot."""
    R = random.Random(seed); m = emit_mat("spark", col, 3.0)
    for i in range(n):
        e = Q.empty("st")
        for a in (0, 90): o = S.box("st", (0, 0, 0), (0.12, 0.03, 1.0), m, bevel=0); o.rotation_euler = (0, rad(a), 0); o.parent = e
        a = 2 * math.pi * i / n + R.uniform(-0.3, 0.3); q = R.uniform(0.7, 1.1) * r; d = R.uniform(0, 0.35); p = (at[0] + q * math.cos(a), at[1] + 0.1, at[2] + q * math.sin(a) * 0.8)
        K.bake(e, lambda t, d=d, p=p, i=i: dict(loc=p, rot=(0, 30 * t + 20 * i, 0), scale=max(0.001, s * 2 * math.sin(math.pi * min(1, max(0, (t - t0 - d) / dur))))))


def hide(*names):
    for o in bpy.data.objects:
        if o.name.split(".")[0] in names: o.hide_render = True


# ------------------------------------------------------------------ giriş
def e_enter(K):
    a = K.a; b, l = bill(), sheet("list", "list0", 1.0, 1.45); onehand(K, b, "k", "Right Arm", (0.95, 0.6, 0.35), roll=-8, t0=a["bill"]); onehand(K, l, "k", "Left Arm", (0.0, 0.6, 0.75), roll=6, t0=a["list"])


def e_cart(K): cart_on(K)


def e_smile(K): sparkle(K, (0.14, 1.12, 4.52), K.a["glint"], 1, 0.0, 0.22, "#ffffff", 0.5)


def e_basket(K):
    b = M.basket(); b.location = (2.9, 0.6, 0.0); b.rotation_euler = (0, 0, rad(18)); c = cart_on(K); tk = K.a["take"]; tr = K.a["cart"]; f0 = tr[min(len(tr) - 1, int(tk * K.fps))]
    def fn(t):
        i = min(len(tr) - 1, int(round(max(t, tk) * K.fps))); x, y, w = tr[i]; return dict(loc=(x - 1.0, y, 0), rot=(0, 0, 90))
    c.animation_data_clear(); K.bake(c, fn)


# ------------------------------------------------------------------ 4.99
def n_aisle(K): cart_on(K); sparkle(K, (6.0, -2.6, 4.6), 2.0, 8, 1.7, 0.2)
def n_tag(K): sparkle(K, (6.05, -2.7, 4.5), K.a["spark"], 8, 1.0, 0.13)
def n_joy(K): inhand(K); T.shock(K, 0.45, (6.0, -1.8, 4.0), "#ffe9a8", 3.2, 0.35)


def n_penny(K):
    a = K.a; e = Q.empty("cush"); B = Batch("cush"); B.box((0, 0, 0), (1.5, 1.2, 0.30), P("#8e2a5a", 0.9)); Q.adopt(fin(B, 0.14, 4), e); c = coin(); c.parent = e; c.location = (0, 0, 0.50); mid(K, "m", e, (0, 0.25, 0.30))
    K.val(c, "rotation_euler", lambda t: (0, 0, t * 3.0)); K.val(c, "scale", lambda t: (1, 1, 1) if t < a["big"] else (0.001,) * 3); q = coin("quarter", 1.5, "25¢", "#c9ced6"); K.bake(q, lambda t: dict(loc=(0.9, 1.4, 4.95 + 0.08 * math.sin(6 * t)), rot=(0, 0, 60 * math.exp(-4 * max(0, t - a["big"])) * math.cos(9 * t)), scale=max(0.001, 0.62 * (1.15 * sm(t, a["big"], a["big"] + 0.12) - 0.15 * sm(t, a["big"] + 0.12, a["big"] + 0.25))))); sparkle(K, (0.9, 1.5, 4.95), a["big"] + 0.1, 8, 1.45, 0.22, "#ffe27a", 1.2)


def n_round(K): inhand(K)


def n_toss(K):
    c = cart_on(K); o = M.item("sprinkles"); d = K.a["drop"]; H = K.hands("k", "Left Arm", (0, -0.42, -1.05)); p0 = H[int(d * K.fps) + 1].to_translation()
    def fn(t):
        if t < d: l, q, _ = H[int(round(t * K.fps)) + 1].decompose(); return dict(loc=l, quat=q)
        u = min(1, (t - d) / 0.42); z = p0.z + (2.0 - p0.z) * u + 1.5 * 4 * u * (1 - u) * 0.5; return dict(loc=(p0.x + (1.7 - p0.x) * u, p0.y + (0.5 - p0.y) * u, z), quat=Euler((rad(80 * u), 0, 0.3)).to_quaternion())
    K.bake(o, fn)


# ------------------------------------------------------------------ göz hizası
def y_flour(K): cart_on(K, LOAD1); sparkle(K, (0, -2.6, 4.7), 1.2, 10, 2.2, 0.2)


def y_front(K):
    """Take the shelf's products and back panel out of the camera's way, set two hero bags beside the gap."""
    for o in list(bpy.data.objects):
        if o.name.startswith(("g_flour_gold", "sh")) and o.type == "MESH":
            me = o.data; import bmesh; b = bmesh.new(); b.from_mesh(me)
            if o.name.startswith("g_"): kill = [f for f in b.faces if -5 < f.calc_center_median().x < 5 and f.calc_center_median().y < 0]
            else: kill = [f for f in b.faces if f.calc_center_median().y < -5.0 and f.calc_area() > 20]
            bmesh.ops.delete(b, geom=kill, context="FACES"); b.to_mesh(me); b.free()
    for x, w in ((1.72, 178), (-0.62, 184)): o = M.item("flour_gold", center=False); o.location = (x, -3.2, 3.96); o.rotation_euler = (0, 0, rad(w - 180 + (4 if x > 0 else -4)))


def y_reveal(K):
    for i, (z, x) in enumerate(((0.95, -2.1), (4.6, 0.0))): sparkle(K, (x, -2.6, z + 0.3), K.a["blink"][0] + 0.25 * i, 5, 1.2, 0.16, seed=i)


def bunny(K, sad=False):
    x, y = K.a["bunny"]; e = Q.empty("bun"); m = S._noise_mat("dust", "#a7a29b", "#8b8680", scale=30, rough=1.0); R = random.Random(2)
    for i in range(16): r = R.uniform(0.10, 0.2); Q.lathe("d", [(r * math.sin(math.pi * q / 8), r - r * math.cos(math.pi * q / 8)) for q in range(9)], m, e, 9, (R.uniform(-0.2, 0.2), R.uniform(-0.14, 0.14), R.uniform(0, 0.24)))
    for s_ in (-1, 1):
        o = Q.lathe("ear", [(0.085 * math.sin(math.pi * q / 8), 0.24 - 0.24 * math.cos(math.pi * q / 8)) for q in range(9)], m, e, 9, (s_ * 0.11, 0, 0.42)); o.rotation_euler = (0, rad(s_ * 12), 0)
        S.box("beye", (0, 0, 0), (0.07, 0.04, 0.10), P("#1b1c22", 0.2), bevel=0.02).parent = e; bpy.context.scene.collection.objects[-1].location = (s_ * 0.09, 0.26, 0.28)
    h = K.a.get("hop", 0.4); K.bake(e, lambda t: dict(loc=(x, y, 0.02 + 0.30 * abs(math.sin(math.pi * min(2, max(0, (t - h) / 0.28)))) * (1 if t < h + 0.56 else 0)), rot=(0, 0, 20), scale=1.25)); return e


def y_low(K): bunny(K)


def y_sad(K):
    """The cheap bag gets a face for one second: two dots and a small frown."""
    bunny(K); m = P("#1b1c22", 0.4)
    for s_ in (-1, 1): S.box("fe", (-1.95 + s_ * 0.17, -3.02, 1.69), (0.09, 0.05, 0.13), m, bevel=0.03)
    for i in range(7): a = math.pi * (0.2 + 0.6 * i / 6); S.box("fm", (-1.95 + 0.18 * math.cos(a), -3.02, 1.38 + 0.13 * math.sin(a)), (0.08, 0.05, 0.05), m, bevel=0.01)


def y_look(K): pass
def y_grab(K): o = M.item(K.a["hug"]); mid(K, "k", o, (0, 0.05, 0.15))


# ------------------------------------------------------------------ en fazla sekiz
def l_glow(K): Q.aim(Q.lamp_light("gold", "SPOT", (0, -3.0, 9.0), "#ffcf5a", 2600, 0.6, spot=60), (2.6, 6.0, 4.0)); K.val(bpy.data.lights["gold"], "energy", lambda t: 2600 * sm(t, 0.3, 1.3)); sparkle(K, (0, -4.2, 8.4), 0.9, 9, 2.8, 0.26, dur=1.2)
def l_sign(K): sparkle(K, (0, -4.2, 7.5), K.a["shine"] + 0.2, 8, 1.9, 0.2)
def l_flat(K): pass
def l_think(K): pass
def l_only(K): pass


def l_take(K):
    e = Q.empty("tower")
    for i in range(8): o = M.item("can", parent=e); o.location = ((i - 2) * 0.72 if i < 5 else (i - 6) * 0.72, 0, 0 if i < 5 else 0.87); o.rotation_euler = (0, 0, rad(25 * i))
    mid(K, "k", e, (0, 0.10, -0.60))
    for f, t in K.ts(): K.c["scene"].frame_set(f); e.rotation_quaternion = Euler((0, rad(3.5 * math.sin(5.2 * t)), 0)).to_quaternion() @ e.rotation_quaternion; e.keyframe_insert("rotation_quaternion", frame=f)
    K.c["scene"].frame_set(1)


def l_zero(K): cart_on(K, LOAD3)
def cover(K): l_take(K)


# ------------------------------------------------------------------ küçülen kutu
def s_duck(K): mid(K, "k", M.item(K.a["hold"], s=1.15), (0, 0.35, 0.30), yaw=-50)


def s_turn(K):
    t0 = K.a["turn"]; o = M.item("cereal", thin=True, s=1.15); H = K.hands("k", "Right Arm", (0, 0, -1.0))
    def fn(t):
        p = H[int(round(t * K.fps)) + 1].to_translation(); u = sm(t, t0, t0 + 0.6); return dict(loc=p + Vector((0.25, 0.35, 0.95)), rot=(0, 0, -4 + 94 * u))
    K.bake(o, fn)


def s_tag(K): pass
def s_love(K): mid(K, "k", M.item(K.a["hold"], s=1.2), (0, 0.05, -0.30))


# ------------------------------------------------------------------ süt
def m_far(K): pass
def m_walk(K): pass


def fishstand(K, x, sing=None):
    """A little cardboard display with the fish on it."""
    B = Batch("fst"); r, w = P("#1f5fae", 0.6), P("#ffd23f", 0.6); y = -0.6; B.box((x, y, 3.35), (3.6, 0.5, 6.7), r); B.box((x, y + 0.5, 0.5), (3.8, 1.8, 1.0), r); B.box((x, y + 0.27, 5.0), (3.2, 0.06, 2.9), w); fin(B, 0.04); M.imgq("ftag", x, y + 0.34, 3.0, 1.5, 0.94, "tag_fish"); Q.text("SING WITH SAL!", 0.36, P("#1f5fae", 0.5), loc=(x, y + 0.31, 6.08), extrude=0.03)
    e, h, j, t_ = M.fish(); e.location = (x, y + 0.52, 4.72)
    flap(K, h, j, t_, sing); return e


def notes(K, x, y, z, t0):
    """Music notes float up while he sings."""
    m = emit_mat("note", "#1f5fae", 0.8)
    for i in range(7):
        e = Q.empty("nt"); a = Q.lathe("n", [(0.13 * math.sin(math.pi * q / 8), 0.13 - 0.13 * math.cos(math.pi * q / 8)) for q in range(9)], m, e, 14); b = S.box("n", (-0.11, 0, 0.42), (0.05, 0.05, 0.62), m, bevel=0); b.parent = e; c = S.box("n", (-0.22, 0, 0.68), (0.25, 0.05, 0.12), m, bevel=0); c.parent = e
        s0 = t0 + 0.3 * i; dx = (-1) ** i * (0.8 + 0.2 * i % 3); K.bake(e, lambda t, s0=s0, dx=dx: dict(loc=(x + dx + 0.3 * math.sin(4 * (t - s0)), y + 0.6, z + 1.4 * (t - s0)), rot=(0, 15 * math.sin(5 * t), 0), scale=max(0.001, sm(t, s0, s0 + 0.15) * (1 - sm(t, s0 + 0.9, s0 + 1.2)))))


def m_back(K): onehand(K, M.item("milk", s=1.0), "k", "Right Arm", yaw=-65); fishstand(K, K.a["fishx"])
def m_fish(K): fishstand(K, K.a["fishx"], K.a["sing"]); notes(K, K.a["fishx"], 0.0, 5.2, K.a["sing"])
def m_price(K): fishstand(K, K.a["fishx"], K.a["sing"])


def m_honest(K): e, *_ = M.fish(); e2 = Q.empty("fh"); e.parent = e2; e.scale = (0.95,) * 3; mid(K, "k", e2, (0, 0.05, 0.05), t0=K.a["hugfish"] + 0.05, rest=lambda t: dict(loc=(0, 0, -30)))


def battery(parent, x):
    Q.lathe("bat", [(0, 0), (0.15, 0), (0.15, 0.42)], P("#22242b", 0.35, 0.3), parent, 20, (x, 0, -0.35)); Q.lathe("bat2", [(0.15, 0.42), (0.15, 0.62), (0.13, 0.64), (0.06, 0.64), (0.06, 0.70), (0, 0.70)], P("#d9a53c", 0.3, 0.9), parent, 20, (x, 0, -0.35))


def m_batt(K):
    e, *_ = M.fish(); e2 = Q.empty("fh"); e.parent = e2; e.scale = (0.8,) * 3; onehand(K, e2, "k", "Left Arm", (-0.45, 0.55, -0.1)); b = Q.empty("pack"); o = S.box("card", (0, -0.17, 0.05), (1.5, 0.05, 1.25), P("#d8302f", 0.6), bevel=0.02); o.parent = b; Q.text("4.98", 0.3, P("#ffd23f", 0.5), b, (0, -0.13, 0.50), 0.01)
    for i in range(4): battery(b, -0.51 + 0.34 * i)
    onehand(K, b, "k", "Right Arm", (0.55, 0.55, -0.15))


# ------------------------------------------------------------------ kasa
def till(K, txt, x=-1.75, y=-1.0, z=5.05, on=-1.0, w=2.7, big=0.74):
    """Customer display on a pole: big green numbers, readable from the back row."""
    B = Batch("till"); k = P("#17181d", 0.4); B.box((x, y, 3.8), (0.16, 0.16, 1.6), Q.STEEL()); h_ = big * 1.55; B.box((x, y, z), (w, 0.30, h_), k); B.box((x, y + 0.16, z), (w - 0.24, 0.02, h_ - 0.23), P("#0c1a12", 0.2, coat=1.0)); fin(B, 0.04)
    o = Q.text(txt, big, emit_mat("led", "#5dff9a", 2.4), loc=(x, y + 0.19, z - 0.02), extrude=0.01); o.location.z = -50 if on > 0 else z - 0.02
    if on > 0:
        for f, t in K.ts(): o.location.z = z - 0.02 if t >= on else -50; o.keyframe_insert("location", frame=f)
        T.const(o) if hasattr(T, "const") else None
    return o


BAG1 = [("cereal", 4.45, -2.35, 0, -6, 0), ("flour_gold", 3.35, -2.5, 0, 8, 0), ("milk", 2.6, -2.6, 0, 0, 0), ("sprinkles", 2.0, -2.3, 0, 0, 0)] + [("can", 4.6 - 0.74 * (i % 4), -1.55, 0.88 * (i // 4), 20 * i, 0) for i in range(8)]
BAG2 = [("flour_plain", 4.1, -2.0, 0, -6, 0), ("sugar", 3.0, -2.1, 0, 5, 0), ("milk", 2.05, -2.0, 0, 0, 0), ("eggs", 3.7, -1.35, 0, 8, 0), ("butter", 2.4, -1.35, 0, -8, 0)]


def belt(items, z=3.14):
    for n, x, y, dz, yw, _ in items: o = M.item(n, center=False); o.location = (x, y, z + dz); o.rotation_euler = (0, 0, rad(yw))


def paper(x=-0.35):
    """The long receipt: out of the printer, over the edge, across the floor."""
    pts = [(-1.6, 3.35), (-1.2, 3.42), (-0.75, 3.30), (-0.56, 3.05), (-0.52, 2.2), (-0.50, 1.2), (-0.44, 0.5), (-0.1, 0.12), (0.4, 0.05), (1.2, 0.10), (2.0, 0.04), (2.9, 0.05)]; M.ribbon("rec", pts, 1.35, "receipt1_long", x); b = Batch("prn"); b.box((x, -1.9, 3.35), (1.7, 0.9, 0.55), P("#24262c", 0.5)); fin(b, 0.05)


def fish_at(K, loc, yaw=0, sing=None, s=1.0):
    e, h, j, t_ = M.fish(); q = Q.empty("fishq"); e.parent = q; q.location = loc; q.rotation_euler = (0, 0, rad(yaw)); q.scale = (s,) * 3; flap(K, h, j, t_, sing); return q


def flap(K, h, j, t_, sing, until=1e9):
    on = lambda t: 0 if sing is None or t < sing or t > until else min(1, (t - sing) * 8)  # noqa: E731
    K.bake(h, lambda t: dict(rot=(0, 0, 42 * on(t) * (0.5 + 0.5 * math.sin(t * 7.0))))); K.bake(j, lambda t: dict(rot=(0, 24 * on(t) * abs(math.sin(t * 13.0)), 0))); K.bake(t_, lambda t: dict(rot=(0, 0, -30 * on(t) * (0.5 + 0.5 * math.sin(t * 14.0)))))


def h_total(K): belt(BAG1); fish_at(K, (3.2, -0.9, 4.15), -4, 0.4, 0.8); till(K, "$47.12", x=-2.1, y=-0.2, z=5.25, w=3.9, big=1.08); paper(-0.6)
def h_wallet(K): b = bill(w=1.9); onehand(K, b, "k", "Left Arm", (0.15, 0.45, 0.30), roll=5)


def h_haul(K):
    e = Q.empty("load")
    for i in range(8): o = M.item("can", parent=e); o.location = ((i - 2) * 0.72 if i < 5 else (i - 6) * 0.72, 0, 0 if i < 5 else 0.87); o.rotation_euler = (0, 0, rad(25 * i))
    mid(K, "k", e, (0, 0.10, -0.35)); q = fish_at(K, (0, 0, 0), 0, K.a["fish"], 0.85); H = K.hands("k", "Left Arm", (0, 0, -1.0)); a = K.a["fish"]
    K.bake(q, lambda t: dict(loc=Vector((-3.2, 2.6, 1.2 + 3.4 * sm(t, a - 0.05, a + 0.2) - 0.25 * sm(t, a + 0.2, a + 0.32))), rot=(0, 6 * math.sin(6 * t), 8), scale=1.0))


def h_boss(K): till(K, "$47.12", x=1.9, y=-1.6)
def h_crowd(K):
    R = random.Random(3); kinds = ["can", "cereal", "tissue", "cookies", "crackers", "soup", "milk", "tea", "bars"]
    for i, (x, y) in enumerate(K.a["carts"]):
        c = M.cart(); c.location = (x, y, 0); c.rotation_euler = (0, 0, rad(90))
        for j in range(12): o = M.item(R.choice(kinds), parent=c, center=False); o.location = (-0.75 + 0.75 * (j % 3), 0.8 + 0.75 * (j // 3 % 2) + 0.3 * R.random(), 1.75 + 0.95 * (j // 6)); o.rotation_euler = (0, rad(R.uniform(-9, 9)), rad(R.uniform(0, 180)))


def c_queue(K): h_crowd(K); cc = M.cart(); cc.location = (K.a["mycart"][0], K.a["mycart"][1], 0); cc.rotation_euler = (0, 0, rad(90)); [setattr(M.item(n, parent=cc), "location", (x, y, z)) for n, x, y, z, yw, l in LOAD3]


def c_bored(K):
    """His hand creeps to the chocolate all by itself."""
    o = M.item("choc", s=1.5); onehand(K, o, "k", "Left Arm", (0, 0.35, 0.25), t0=K.a["got"])


def c_wall(K): pass
def c_total(K): belt(BAG1); fish_at(K, (3.2, -0.9, 4.15), -4, None, 0.8); till(K, "$47.12", on=K.a["on"])
def c_had(K): pass
def c_back(K): till(K, "$47.12", x=1.9, y=-1.6)


def c_bye(K):
    """He carries the fish back; the fish never stops singing."""
    e, h, j, t_ = M.fish(); flap(K, h, j, t_, 0.0); q = Q.empty("fq"); e.parent = q; d = K.a["down"]; x = K.a["fishx"]
    B = Batch("fst"); r_, w = P("#1f5fae", 0.6), P("#ffd23f", 0.6); y = -0.6; B.box((x, y, 3.35), (3.6, 0.5, 6.7), r_); B.box((x, y + 0.5, 0.5), (3.8, 1.8, 1.0), r_); B.box((x, y + 0.27, 5.0), (3.2, 0.06, 2.9), w); fin(B, 0.04); M.imgq("ftag", x, y + 0.34, 3.0, 1.5, 0.94, "tag_fish"); Q.text("SING WITH SAL!", 0.36, P("#1f5fae", 0.5), loc=(x, y + 0.31, 6.08), extrude=0.03)
    mid(K, "k", q, (0, 0.25, 0.25), t1=d, yaw=-50, rest=lambda t: dict(loc=(x, y + 0.52, 4.72)))


# ------------------------------------------------------------------ kaldırım
def phone():
    e = Q.empty("ph"); b = Batch("ph"); b.box((0, 0, 0), (0.62, 0.10, 1.15), P("#17181d", 0.25, coat=0.6)); Q.adopt(fin(b, 0.06, 3), e); o = S.box("scr", (0, 0.055, 0), (0.54, 0.01, 1.04), emit_mat("phs", "#6fd08a", 1.1), bevel=0); o.parent = e; Q.text("MOM", 0.24, P("#ffffff", 0.4), e, (0, 0.07, 0.15), 0.004); return e


def r_curb(K): fly(K)


def fly(K):
    """One fly circles the bin."""
    e = S.box("fly", (0, 0, 0), (0.09, 0.06, 0.06), P("#15161a"), bevel=0.02); K.bake(e, lambda t: dict(loc=(3.9 + 1.0 * math.cos(5 * t), -0.4 + 0.7 * math.sin(5 * t), 4.2 + 0.4 * math.sin(7.3 * t))))


def r_ring(K): fly(K); a = K.a["ring"]; onehand(K, phone(), "k", "Right Arm", (0.0, 0.35, 0.55), t0=a)
def r_mom(K): bunting(); onehand(K, phone(), "w", "Right Arm", (0.0, 0.25, 0.35), yaw=90)
def r_say(K): fly(K); onehand(K, phone(), "k", "Right Arm", (-0.1, 0.2, 0.45), yaw=60)
def r_bin(K): fly(K); l = sheet("list", "list0", 1.0, 1.45); onehand(K, l, "k", "Left Arm", (0.0, 0.35, 0.55), tilt=-18, t0=K.a["list"])
def r_up(K): l = sheet("list", "list0", 1.0, 1.45); onehand(K, l, "k", "Left Arm", (0.0, 0.35, 0.55))


# ------------------------------------------------------------------ rövanş
def bask(K, who="k", part="Left Arm", load=(), at=None):
    b = M.basket()
    for n, x, y, z, yw, l in load: o = M.item(n, parent=b, center=False); o.location = (x, y, z); o.rotation_euler = (rad(l), 0, rad(yw))
    if at: b.location = at; return b
    onehand(K, b, who, part, (0.0, 0.0, -1.78), yaw=90); return b


B1 = [("flour_plain", -0.40, 0.1, 0.12, 8, 0)]
B2 = B1 + [("sugar", 0.45, -0.1, 0.12, -10, 0)]
B3 = B2 + [("eggs", 0.0, 0.28, 1.0, 5, 0)]
B4 = B3 + [("butter", 0.35, -0.3, 0.95, 80, 0), ("milk", -0.42, -0.25, 0.9, 0, 0)]


def R_again(K):
    """This time the cart is absurd: almost as tall as he is."""
    c = M.cart(); c.scale = (1.7,) * 3; tr = K.a["cart"]
    def fn(t): i = min(len(tr) - 1, int(round(t * K.fps))); x, y, w = tr[i]; return dict(loc=(x + 1.15, y, 0), rot=(0, 0, -90), scale=1.7)
    K.bake(c, fn)


def R_bask(K): bask(K)
def R_spr(K): bask(K)
def R_flour(K): bunny(K); bask(K, load=B1 if K.a.get("full") else (), at=(3.0, 0.0, 0)); o = M.item("flour_plain"); onehand(K, o, "k", "Right Arm", (0, 0.35, 0.55), t0=K.a["got"])


def R_music(K):
    """The music box behind the counter: one big knob, FAST to SLOW."""
    B = Batch("mb"); w, d = P("#5b3b26", 0.5), P("#e8d9b5", 0.6); x, y, z = -1.0, -1.7, 4.05; B.box((x, y, z), (4.2, 1.1, 1.9), w); B.box((x, y + 0.56, z), (3.9, 0.04, 1.62), d); fin(B, 0.05)
    for i in range(6): S.box("gr", (x + 1.75 - 0.18 * i, y + 0.60, z), (0.08, 0.04, 1.3), P("#3a2a1e", 0.7), bevel=0)
    Q.text("FAST", 0.27, P("#2a2b31"), loc=(x + 0.30, y + 0.60, z + 0.55), extrude=0.01); Q.text("SLOW", 0.27, P("#c8322f"), loc=(x - 1.40, y + 0.60, z + 0.55), extrude=0.01); Q.text("MUSIC", 0.30, P("#2a2b31"), loc=(x - 0.55, y + 0.60, z - 0.62), extrude=0.01)
    e = Q.empty("knob", (x - 0.55, y + 0.62, z + 0.05)); o = Q.lathe("kn", [(0, 0), (0.46, 0), (0.46, 0.22), (0.38, 0.28), (0, 0.28)], P("#c8322f", 0.35, coat=0.4), e, 32); o.rotation_euler = (-math.pi / 2, 0, 0); p = S.box("pt", (0, 0.30, 0.24), (0.09, 0.04, 0.36), P("#ffffff", 0.5), bevel=0); p.parent = e; a = K.a["turn"]
    K.bake(e, lambda t: dict(loc=(x - 0.55, y + 0.62, z + 0.05), rot=(0, 48 - 96 * sm(t, a, a + 0.7), 0)))


def R_walk(K): bask(K, load=B1)
def R_sugar(K): bask(K, load=B1)


def R_eggs(K):
    B = Batch("egt"); x, y = K.a["egg"]; B.box((x, y, 0.75), (3.8, 2.0, 1.5), P("#d8302f", 0.5)); fin(B, 0.05)
    for i in range(3):
        for j in range(3 - i): o = M.item("eggs", center=False); o.location = (x - 0.85 * (2 - i) + 1.7 * j, y + 0.35, 1.5 + 0.44 * i)
    M.imgq("egs", x, y + 1.03, 0.75, 1.9, 1.35, "sign_eggs")
    g = Q.empty("sg"); M.imgq("sgn", 0, 0.03, 1.4, 2.6, 1.85, "sign_eggs", 1, g); s1 = S.box("st", (0, -0.03, 0.4), (0.12, 0.08, 2.6), P("#b98a5a", 0.8), bevel=0); s1.parent = g; s2 = S.box("bd", (0, -0.02, 1.4), (2.6, 0.06, 1.85), P("#8a6a44", 0.8), bevel=0); s2.parent = g; onehand(K, g, "m", "Left Arm", (0, 0.2, 0.3)); bask(K, load=B2)


def R_one(K): bask(K, load=B2); o = M.item("eggs"); onehand(K, o, "k", "Right Arm", (0, 0.35, 0.30))


def R_mont(K):
    """Butter, then milk: each hops into the basket on its own price."""
    bask(K, load=B3, at=(0.2, 1.2, 0.0)); T.shock(K, K.a["b"], (0.4, 1.6, 1.4), "#fff0c0", 1.8, 0.3)
    for n, t0, x, dx, img in (("butter", K.a["b"], 0.62, 2.3, "tag_butter"), ("milk", K.a["m"], -0.26, -2.3, "tag_milk")):
        o = M.item(n, center=False); g = Q.empty("tg"); M.imgq("tg", 0, 0, 0, 1.9, 1.19, img, 1, g)
        K.bake(o, lambda t, t0=t0, x=x, dx=dx: dict(loc=(0.2 + x * 0 + dx * (1 - sm(t, t0, t0 + 0.45)) + (x - 0.2) * sm(t, t0, t0 + 0.45), 1.2, 3.6 - 2.6 * sm(t, t0 + 0.1, t0 + 0.45) + 1.2 * math.sin(math.pi * sm(t, t0, t0 + 0.45))), rot=(0, 0, 200 * (1 - sm(t, t0, t0 + 0.45))), scale=max(0.001, 1.25 * sm(t, t0 - 0.5, t0 - 0.3))))
        K.bake(g, lambda t, t0=t0, dx=dx: dict(loc=(0.2 + dx, 1.3, 4.5), rot=(0, 5 * math.sin(3 * t), 0), scale=max(0.001, sm(t, t0 - 0.5, t0 - 0.3))))


def R_long(K): bask(K, load=B4)
def R_fish(K): fishstand(K, K.a["fishx"], 0.25); notes(K, K.a["fishx"], 0.0, 5.4, 0.3)
def R_eye(K):
    fishstand(K, K.a["fishx"], None); bask(K, load=B4); h = [o for o in bpy.data.objects if o.name.startswith("fhead")][0]; tr = K.a["kx"]; x0 = K.a["fishx"]
    h.animation_data_clear(); K.bake(h, lambda t: dict(loc=(0.5, 0.28, 0), rot=(0, 0, max(-20, min(70, 40 - 14 * (tr[min(len(tr) - 1, int(t * K.fps))] - x0))))))


def R_ceil(K): bask(K, load=B4)
def R_total(K): belt(BAG2); till(K, "$16.95", on=K.a["on"])


def R_five(K):
    belt(BAG2); till(K, "$16.95"); a = K.a["cash"]; e = Q.empty("cash")
    for i in range(3): o = bill("one", 1.5, "1"); o.parent = e; o.location = (-0.28 * (i - 1), -0.05 * i, 0.05 * i); o.rotation_euler = (0, rad(-16 * (i - 1)), 0)
    onehand(K, e, "k", "Right Arm", (0.35, 0.40, 0.15), t0=a)


def R_how(K): till(K, "$16.95", x=1.9, y=-1.6)
def R_list(K): l = sheet("list", "rules", 1.5, 2.15); onehand(K, l, "k", "Right Arm", (0.28, 0.48, 0.25), roll=-4)
def R_mother(K): pass
def R_even(K): l = sheet("list", "list_m", 1.1, 1.6); onehand(K, l, "m", "Right Arm", (0.2, 0.5, 0.2), t0=K.a["own"], roll=4, yaw=40); l2 = sheet("list2", "rules", 1.1, 1.6); onehand(K, l2, "k", "Left Arm", (0.2, 0.5, 0.2), yaw=-40)


# ------------------------------------------------------------------ son numara
def z_won(K): bask(K, load=B4, at=(-2.0, 1.6, 0.0)); T.shock(K, 0.75, (0, 1.0, 5.6), "#ffe27a", 4.0, 0.4)
def z_treat(K): o = M.item("choc", s=1.5); onehand(K, o, "k", "Left Arm", (0, 0.35, 0.25), t0=K.a["got"])
def z_you(K): o = M.item("choc", s=1.5); onehand(K, o, "k", "Left Arm", (0, 0.40, 0.30))


def z_paying(K):
    o = M.item("choc", s=1.5); onehand(K, o, "k", "Left Arm", (0, 0.35, 0.25), t1=K.a["put"], rest=lambda t: dict(loc=(5.6, -1.62, 3.85)))


def z_pocket(K):
    bag(K); b = bill("one", 1.2, "1"); H_ = K.hands("k", "Right Arm", (0, 0, -1.0)); HP = lambda t: H_[int(round(t * K.fps)) + 1].to_translation()  # shrinks inside the hand: no smear
    onehand(K, b, "k", "Right Arm", (0.0, 0.3, 0.35), t1=K.a["in"], rest=lambda t: dict(loc=HP(t), scale=0.001))


def bag(K, who="k", part="Left Arm"):
    e = Q.empty("bag"); B = Batch("bag"); m = P("#c9a06a", 0.9); B.box((0, 0, -1.2), (1.5, 1.0, 1.7), m); B.box((0, 0, -0.15), (0.7, 0.08, 0.08), P("#8a6a44"))
    for s_ in (-1, 1): B.box((s_ * 0.33, 0, -0.27), (0.08, 0.08, 0.3), P("#8a6a44"))
    Q.adopt(fin(B, 0.04), e); M.imgq("blogo", 0, 0.52, -1.1, 1.2, 0.30, "sign_big", 1, e)
    for i, (n, x) in enumerate((("milk", -0.35), ("flour_plain", 0.35))): o = M.item(n, parent=e, s=0.8); o.location = (x, 0, -0.35)
    onehand(K, e, who, part, (0, 0, 0.05), yaw=0); return e


# ------------------------------------------------------------------ ev
def bunting():
    """Party flags on a string and three balloons; daylight for the kitchen."""
    C = ("#d8302f", "#ffd23f", "#3c7bd0", "#3fa66b", "#e8407a"); y = -3.4
    for i in range(17):
        u = i / 16; x = -9.5 + 20.5 * u; z = 9.2 - 1.5 * 4 * abs(((u * 2) % 1) * (1 - (u * 2) % 1)); o = Q.quad("fl%d" % i, [(x + 0.42, y, z), (x - 0.42, y, z), (x - 0.02, y, z - 0.95), (x + 0.02, y, z - 0.95)], P(C[i % 5], 0.8)); S.box("strg", (x, y - 0.02, z + 0.02), (1.3, 0.03, 0.03), P("#f4efe4"), bevel=0)
    for i, (x, z) in enumerate(((11.0, 6.8), (10.3, 7.7), (1.4, 7.0))): Q.lathe("ball", [(0.62 * math.sin(math.pi * q / 14), -0.72 * math.cos(math.pi * q / 14)) for q in range(15)], P(C[i], 0.18, coat=0.9), None, 28, (x, -2.2, z)); S.box("st", (x, -2.2, z - 1.7), (0.02, 0.02, 2.0), P("#ffffff"), bevel=0)
    Q.aim(Q.lamp_light("dayk", "AREA", (6, 9, 9.4), "#fff1d8", 1500, (9, 5)), (6, 0, 3)); Q.lamp_light("dayf", "AREA", (0, 11, 8), "#ffe9cf", 700, (8, 6), (rad(60), 0, 0))
    hide("kt_moon"); w = Batch("dayw"); w.box((8.6, -4.68, 6.6), (3.4, 0.02, 3.3), emit_mat("dayw", "#bfe2f8", 1.2)); [w.box(c, z, P("#efe8da", 0.6)) for c, z in (((8.6, -4.64, 6.6), (0.14, 0.08, 3.3)), ((8.6, -4.64, 6.9), (3.4, 0.08, 0.14)))]; w.build(shadows=False)
    for l in bpy.data.lights:
        if l.name.startswith(("moon", "kt_win")): l.energy *= 0.2


def cake(loc=(7.35, 1.6, 2.66), s=0.70):
    """Homemade: two layers, the top one slides a little, icing runs, sprinkles are missing on purpose."""
    e = Q.empty("cake", loc); e.scale = (s,) * 3; w, p, b = P("#fff6ec", 0.5, coat=0.3), P("#f4a6c0", 0.45, coat=0.4), P("#d9a765", 0.8); Q.lathe("pl", [(0, 0), (1.35, 0), (1.45, 0.08), (0, 0.08)], P("#5f8fb8", 0.25, coat=0.6), e, 48)
    Q.lathe("c1", [(0, 0.08), (1.12, 0.08), (1.14, 0.14), (1.13, 0.68), (1.05, 0.76), (0, 0.78)], w, e, 48); t = Q.lathe("c2", [(0, 0), (0.86, 0), (0.88, 0.06), (0.86, 0.56), (0.78, 0.64), (0, 0.66)], p, e, 48, (0.12, 0, 0.76)); t.rotation_euler = (0, rad(7), 0)
    R = random.Random(5)
    for i in range(16): a = 2 * math.pi * i / 16; L = R.uniform(0.14, 0.42); o = Q.lathe("dr", [(0, -L), (0.07, -L + 0.05), (0.09, 0), (0, 0.03)], p, e, 10, (0.12 + 0.87 * math.cos(a), 0.87 * math.sin(a), 0.88 - 0.10 * math.cos(a)))
    for i in range(5): o = Q.lathe("cn", [(0, 0), (0.05, 0), (0.05, 0.5), (0, 0.5)], P(("#3c7bd0", "#ffd23f", "#3fa66b", "#d8302f", "#8a3fa0")[i], 0.5), e, 10, (0.10 + 0.5 * math.cos(1.26 * i), 0.5 * math.sin(1.26 * i), 1.36)); f = Q.lathe("fl", [(0, 0), (0.05, 0.06), (0.03, 0.15), (0, 0.22)], emit_mat("flm", "#ffc04a", 6.0), e, 10, (0.10 + 0.5 * math.cos(1.26 * i), 0.5 * math.sin(1.26 * i), 1.90))
    return e


def home(K):
    hide("fr"); [setattr(o, "hide_render", True) for o in bpy.data.objects if o.name.startswith("fruit") or (o.parent and o.parent.name.startswith("fruit"))]; bunting(); return cake()


def o_cake(K): home(K)
def o_mom(K): home(K)


def sack(K, up):
    """Mom's shopping bag from Shop More, and what comes out of it."""
    e = Q.empty("sack", (4.0, 2.0, 0)); B = Batch("sack"); m = P("#c9a06a", 0.9)
    for s_ in (-1, 1): B.box((0, s_ * 0.8, 3.75), (2.2, 0.06, 2.2), m); B.box((s_ * 1.1, 0, 3.75), (0.06, 1.6, 2.2), m)
    B.box((0, 0, 1.3), (2.6, 2.0, 2.6), P("#8a5a34", 0.5)); Q.adopt(fin(B, 0.02), e); M.imgq("sl", 0, 0.86, 3.7, 1.8, 0.45, "sign_big", 1, e); f, h, j, t_ = M.fish(); q = Q.empty("fq"); f.parent = q; flap(K, h, j, t_, up)
    K.bake(q, lambda t: dict(loc=(4.0, 2.0, 3.6 + 2.0 * sm(t, up - 0.12, up + 0.12) - 0.2 * sm(t, up + 0.12, up + 0.25)), rot=(0, 5 * math.sin(6 * t), 0))); return q


def o_bag(K): home(K); sack(K, K.a["up"])


def o_end(K):
    """Eight cans land one after another on the table; the fish does not stop."""
    home(K); sack(K, -1.0)
    for i in range(8):
        t0 = K.a["cans"] + 0.22 * i; o = M.item("can", center=False); x, z = (10.6 - 0.74 * (i % 4), 2.66 + 0.87 * (i // 4)); x = 9.35 if i in (0, 4) else x
        o.rotation_euler = (0, 0, rad(30 * i)); xx = (9.0, 8.7, 5.4, 6.1)[i % 4]; yy = (0.5, 2.3, 0.6, 2.35)[i % 4]; K.bake(o, lambda t, t0=t0, xx=xx, yy=yy, i=i: dict(loc=(xx, yy, 2.66 + 0.87 * (i // 4) + 6 * max(0, 1 - (t - t0 + 0.25) / 0.25) ** 1), rot=(0, 0, 30 * i), scale=1.0 if t > t0 - 0.25 else 0.001))


# ------------------------------------------------------------------ kâğıt sahneler için kesme figürler (saydam zemin)
def thumb(name, col):
    """Blocky thumbs-up."""
    e = Q.empty(name); m, w = P(col, 0.4, coat=0.3), P("#ffffff", 0.6); B = Batch(name)
    [B.box((0.12, 0, 0.30 + 0.31 * i), (1.02 - 0.05 * abs(i - 1.5), 0.86, 0.28), m) for i in range(4)]; B.box((-0.34, 0, 0.76), (0.44, 0.84, 1.18), m); B.box((-0.30, 0, 1.72), (0.42, 0.52, 0.96), m, 0); B.box((-0.86, 0, 0.70), (0.42, 1.06, 1.30), w)
    for o in fin(B, 0.07, 3): o.parent = e
    return e


def o_sub(K):
    """Kubo slaps the button: it turns grey, the thumb turns blue, everybody is happy."""
    p = K.a["press"]; on, off = Q.empty("on"), Q.empty("off"); X0 = 1.75; gone = lambda d: dict(d, scale=0.001)  # swaps in place: no motion-blur streak
   
    for e, im, c in ((on, "sub_on", "#b81513"), (off, "sub_off", "#a9acb3")):
        b = S.box("btn", (0, 0, 0), (3.3, 0.40, 1.22), P(c, 0.4, coat=0.4), bevel=0.12); b.parent = e; M.imgq("bi", 0, 0.215, 0, 3.0, 1.0, im, parent=e, emit=0.12)
    S.box("base", (X0, -1.25, 2.66), (3.5, 1.3, 0.20), P("#2b2d33", 0.5), bevel=0.05); sq = lambda t: 1 - 0.45 * sm(t, p - 0.06, p + 0.02) * (1 - sm(t, p + 0.08, p + 0.30))
    pos = lambda t: dict(loc=(X0, -1.2, 2.95 + 0.42 * sq(t)), rot=(24, 0, 0), scale=1 + 0.10 * math.sin(math.pi * min(1, max(0, (t - p - 0.02) / 0.35))))
    K.bake(on, lambda t: pos(t) if t < p else gone(pos(t))); K.bake(off, lambda t: gone(pos(t)) if t < p else pos(t)); a, b = thumb("th0", "#c9ccd3"), thumb("th1", "#2f7be8"); q = p + 0.35
    def th(t): u = t - q; h = abs(math.sin(4.2 * u)) * math.exp(-1.5 * u) * 1.1 if u > 0 else 0; return dict(loc=(4.9, -1.3, 2.57 + h), rot=(0, 14 * math.sin(8 * u) * math.exp(-1.6 * u) if u > 0 else 0, 0), scale=1.0)
    K.bake(a, lambda t: th(t) if t < q else gone(th(t))); K.bake(b, lambda t: gone(th(t)) if t < q else th(t)); T.shock(K, p, (X0, -0.6, 3.3), "#ffe27a", 3.0, 0.4); sparkle(K, (4.9, -0.6, 4.2), q, 9, 1.6, 0.2)


def i_open(K): cart_on(K, [("cereal", 0.5, 1.2, 2.1, 20, 0), ("milk", -0.5, 1.5, 2.1, -30, 0), ("crackers", 0.2, 2.4, 2.0, 10, 0)])


def clear():
    sc = bpy.context.scene; sc.render.film_transparent = True; sc.render.image_settings.color_mode = "RGBA"


def wire(name, pts, r, m, parent=None, smooth=True):
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = r; cu.bevel_resolution = 6; cu.materials.append(m); cu.use_fill_caps = True
    sp = cu.splines.new("NURBS" if smooth else "POLY"); sp.points.add(len(pts) - 1)
    for q, v in zip(sp.points, pts): q.co = (*v, 1)
    if smooth: sp.use_endpoint_u = True; sp.order_u = 3
    o = bpy.data.objects.new(name, cu); bpy.context.scene.collection.objects.link(o); o.parent = parent; return o


def trap(K):
    """Giant mousetrap on a table; the bait is a price tag. Left of the picture is +x."""
    clear(); TZ = 2.02; dark = Q.grain("tbl", "#2a1710", "#4a2b1c", "x", 0.6, 0.05); wood = Q.grain("trapw", "#b9783e", "#dda566", "x", 0.5, 0.15); st = P("#c3c9d2", 0.22, 1.0); rope = P("#d9b98a", 0.9)
    B = Batch("table")
    for i in range(7): B.box((0, 1.35 + i * 1.3, TZ - 0.2), (30, 1.27, 0.4), dark)
    fin(B, 0.03); e = Q.empty("trap", (1.30, 2.0, TZ)); e.rotation_euler = (0, 0, rad(7)); e.scale = (0.68,) * 3; b = S.box("board", (0, 0, 0.2), (6.6, 2.9, 0.4), wood, bevel=0.07); b.parent = e
    n = 13; coil = []                                                         # spring across the board
    for i in range(n * 16 + 1): a = 2 * math.pi * i / 16; coil.append((0.35 + 0.33 * math.cos(a), -0.95 + 1.9 * i / (n * 16), 0.80 + 0.33 * math.sin(a)))
    wire("coil", coil, 0.062, st, e); wire("rod", [(0.35, -1.25, 0.80), (0.35, 1.25, 0.80)], 0.07, st, e, False)
    for y in (-1.2, 1.2): S.box("clamp", (0.35, y, 0.60), (0.24, 0.12, 0.5), st, bevel=0.03).parent = e
    L, U = 2.75, rad(24); f = lambda d, y: (0.35 + d * math.cos(U), y, 0.80 + d * math.sin(U))   # noqa: E731
    wire("bar", [f(0, -1.08), f(L - 0.25, -1.08), f(L - 0.06, -1.02), f(L, -0.85), f(L, 0.85), f(L - 0.06, 1.02), f(L - 0.25, 1.08), f(0, 1.08)], 0.085, st, e, False)
    pl = S.box("pedal", (-1.95, 0.15, 0.50), (1.9, 1.7, 0.07), P("#d6a63a", 0.28, 1.0), bevel=0.03); pl.parent = e; S.box("hinge", (-0.95, 0.15, 0.48), (0.22, 1.3, 0.16), st, bevel=0.03).parent = e
    t = Q.empty("tag", (-1.95, 0.35, 1.13), e); t.rotation_euler = (rad(-14), rad(-6), rad(-4)); w, h, d = 1.18, 0.56, 0.05
    P5 = [(-w, -h), (w - 0.35, -h), (w, -h + 0.38), (w, h - 0.38), (w - 0.35, h), (-w, h)]; vs = [(x, d, z) for x, z in P5] + [(x, -d, z) for x, z in P5]; k = len(P5)
    me = bpy.data.meshes.new("tagm"); me.from_pydata(vs, [], [tuple(range(k)), tuple(reversed(range(k, 2 * k)))] + [(i, i + k, (i + 1) % k + k, (i + 1) % k) for i in range(k)]); ym = P("#ffcf1f", 0.45).copy(); q = ym.node_tree.nodes["Principled BSDF"]; q.inputs["Emission Color"].default_value = (1.0, 0.55, 0.03, 1); q.inputs["Emission Strength"].default_value = 0.12; me.materials.append(ym)
    o = bpy.data.objects.new("tagm", me); bpy.context.scene.collection.objects.link(o); o.parent = t; md = o.modifiers.new("b", "BEVEL"); md.width = 0.035; md.segments = 3
    Q.text("$0.99", 0.80, P("#d3121a", 0.5), t, (-0.14, d + 0.012, -0.01), 0.02); ho = Q.lathe("eye", [(0.06, -0.07), (0.13, -0.07), (0.13, 0.07), (0.06, 0.07), (0.06, -0.07)], st, t, 24, (w - 0.22, 0, 0)); ho.rotation_euler = (math.pi / 2, 0, 0)
    bpy.context.view_layer.update(); eye = t.matrix_world @ Vector((w - 0.22, 0, 0)); ha, hb = [K.hands("m", p, (0, 0.1, -1.08))[1].to_translation() for p in ("Right Arm", "Left Arm")]
    print("HANDS", ha, hb, "KUBO", *[K.hands("k", p)[1].to_translation() for p in ("Right Arm", "Left Arm")], "TAG", eye); near, far = sorted((ha, hb), key=lambda v: v.x)
    wire("rope", [eye, eye.lerp(near, 0.35) + Vector((0, 0, -0.22)), eye.lerp(near, 0.75) + Vector((0, 0, -0.12)), near], 0.045, rope); wire("rope2", [near, near.lerp(far, 0.5) + Vector((0, 0.05, -0.18)), far, far + Vector((0.12, 0.05, -0.5)), far + Vector((0.05, 0.1, -0.95))], 0.045, rope)
    for o in bpy.data.lights: o.energy *= 0.52
    c = t.matrix_world.translation; Q.aim(Q.lamp_light("spot", "SPOT", (-1.6, 4.5, 11.0), "#ffe2a8", 2600, 0.5, spot=48), (-1.4, 1.6, 3.0)); Q.lamp_light("glow", "POINT", (c.x, c.y + 0.75, c.z + 0.5), "#ffc23a", 34, 0.4); Q.aim(Q.lamp_light("boss", "SPOT", (2.6, 3.0, 7.5), "#fff0d8", 700, 0.6, spot=30), (1.3, -2.0, 4.3))
    Q.aim(Q.lamp_light("rv", "AREA", (8, -5, 7), "#8a5cff", 420, (3, 7)), (1.5, -0.5, 3.8)); Q.aim(Q.lamp_light("rb", "AREA", (-8, -5, 7), "#5a7bff", 380, (3, 7)), (-2.5, 0, 3.8))


def ribbon(name, img, w, pts, x=0.0, lean=0.0, n=160):
    """Printed paper strip along a smooth path of (y, z) points, top of the print first; the print faces the outside of the path."""
    from mathutils.geometry import interpolate_bezier  # noqa: F401
    cu = bpy.data.curves.new("tmp", "CURVE"); cu.dimensions = "3D"; sp = cu.splines.new("NURBS"); sp.points.add(len(pts) - 1)
    for q, v in zip(sp.points, pts): q.co = (*v, 1)
    sp.use_endpoint_u = True; sp.order_u = 4; sp.resolution_u = 24; o = bpy.data.objects.new("tmp", cu); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update(); me = o.to_mesh(); V = [v.co.copy() for v in me.vertices]; o.to_mesh_clear(); bpy.data.objects.remove(o)
    d = [0.0]
    for a, b in zip(V, V[1:]): d.append(d[-1] + (b - a).length)
    vs, fs, uv = [], [], []
    for p in V: vs += [(p.x + w / 2, p.y, p.z), (p.x - w / 2, p.y, p.z)]
    for i in range(len(V) - 1): fs.append((2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2)); uv += [(0, 1 - d[i] / d[-1]), (1, 1 - d[i] / d[-1]), (1, 1 - d[i + 1] / d[-1]), (0, 1 - d[i + 1] / d[-1])]
    me = bpy.data.meshes.new(name); me.from_pydata(vs, [], fs); l = me.uv_layers.new(name="UVMap")
    for k, q in enumerate(uv): l.data[k].uv = q
    for f in me.polygons: f.use_smooth = True
    me.materials.append(Q.image_mat(name, img, 0.85, 0.0)); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); print("RIBBON", name, round(d[-1] / w, 2)); return o


def save(K):
    """Third thumbnail: same shopping list, two receipts, dark studio."""
    fl = P("#0d3a30", 0.22, coat=0.6); S.box("fl", (0, 0, -0.15), (60, 60, 0.3), fl, bevel=0); S.box("bk", (0, -9.0, 10), (60, 0.4, 40), P("#0b3029", 0.9), bevel=0)
    for o in bpy.data.lights: o.energy *= 0.0
    A, B = [K.hands("k", p, (0, 0.0, -1.0))[1].to_translation() for p in ("Left Arm", "Right Arm")]; h, l = (A, B) if A.x < B.x else (B, A); x = l.x + 0.42
    z = l.z + 0.12; ribbon("rl", "mk_sv_long.png", 1.95, [(x, l.y + 0.50, z), (x, l.y + 0.62, z - 0.5), (x + 0.03, l.y + 0.95, z - 1.2), (x + 0.05, l.y + 0.70, z - 2.0), (x + 0.02, l.y + 1.05, z - 2.9), (x, l.y + 0.8, z - 3.8), (x, l.y + 1.1, z - 4.3)])
    x = h.x - 0.42; z = h.z + 0.12; ribbon("rs", "mk_sv_short.png", 1.95, [(x, h.y + 0.50, z), (x, h.y + 0.60, z - 0.6), (x, h.y + 0.80, z - 1.3), (x, h.y + 0.68, z - 1.9), (x, h.y + 0.95, z - 2.4)])
    Q.aim(Q.lamp_light("key", "AREA", (-3, 13, 9.5), "#fff1dc", 1650, (6, 5)), (0, 0, 3.4)); Q.aim(Q.lamp_light("fil", "AREA", (8, 10, 5), "#cfe8ff", 420, (6, 6)), (0, 0, 3)); Q.aim(Q.lamp_light("rr", "AREA", (6, -4, 8), "#ff6a5a", 700, (2, 7)), (1.5, 0, 3.8)); Q.aim(Q.lamp_light("rg", "AREA", (-6, -4, 8), "#45ffa8", 700, (2, 7)), (-1.5, 0, 3.8)); Q.aim(Q.lamp_light("halo", "SPOT", (0, -2, 9.5), "#4fe8b0", 5200, 2.5, spot=130), (0, -9, 4.6))


def ref_kubo(K): clear()
def ref_morris(K): clear()
def sp_kubo(K):
    clear(); a = K.a["order"]
    def only(o, n): K.show(o, a.index(n) / K.fps - 0.01, (a.index(n) + 1) / K.fps - 0.01)
    m = Q.empty("mag"); g = Q.lathe("mg", [(0.52, -0.05), (0.62, -0.05), (0.62, 0.05), (0.52, 0.05), (0.52, -0.05)], P("#c9a13c", 0.3, 1.0), m, 40); g.rotation_euler = (math.pi / 2, 0, 0); q = Q.lathe("ml", [(0, -0.01), (0.52, -0.01), (0.52, 0.01), (0, 0.01)], P("#d5ecf7", 0.1, coat=1.0), m, 40); q.rotation_euler = (math.pi / 2, 0, 0); h = S.box("mh", (0, 0, -0.98), (0.17, 0.17, 0.8), P("#5b3420", 0.5), bevel=0.05); h.parent = m; onehand(K, m, "k", "Right Arm", (0.0, 0.4, 0.95)); only(m, "look")


def sp_morris(K): clear()


def pp_kubo(K): clear()


def sp_items(K):
    clear()
    for i, n in enumerate(K.a["order"]):
        if n == "cart": o = M.cart(); o.scale = (0.45,) * 3; o.location = (0, 0, 0.0); o.rotation_euler = (0, 0, rad(100))
        elif n == "basket": o = M.basket(); o.rotation_euler = (0, 0, rad(12)); o.location = (0, 0, 0.2)
        elif n in ("fish", "fish2"): o = fish_at(K, (0, 0, 1.2), 0, None if n == "fish" else -9.0)
        elif n == "thin": o = M.item("cereal", thin=True, s=1.2); o.location = (0, 0, 1.2); o.rotation_euler = (0, 0, rad(88))
        elif n == "cake": o = cake((0, 0, 0.2), 0.9)
        elif n == "bunny": o = bunny_at(K)
        elif n == "coin": o = coin("cc", 0.95); o.location = (0, 0, 1.2)
        else: o = M.item(n, s=1.2); o.location = (0, 0, 1.2); o.rotation_euler = (0, 0, rad(-14))
        T_ = i / K.fps; K.show(o, T_ - 0.01, T_ + 1 / K.fps - 0.01)


def bunny_at(K): K.a["bunny"] = [0, 0]; K.a["hop"] = 99; return bunny(K)


def stage(ctx):
    K = T.Kit(ctx); globals()[ctx["args"]["shot"]](K)
