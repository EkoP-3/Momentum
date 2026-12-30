"""How Supermarkets Trick You: 3D çekimler. SHOT=<ad>. Süreler shots.py'den gelir (anlatıma bağlı). +x ekranın solu, yaw 90 ekranın sağına yürür."""
import importlib.util, math, os, sys
HERE = os.path.dirname(os.path.realpath(__file__)); sys.path.insert(0, HERE)
sp = importlib.util.spec_from_file_location("snk3", os.path.join(HERE, "..", "snack-3am", "story.py")); Z = importlib.util.module_from_spec(sp); sp.loader.exec_module(Z)
import shots as X  # noqa: E402
anim, pose, actor, breathe = Z.anim, Z.pose, Z.actor, Z.breathe
LOOK = dict(base="hall", exposure=-0.30, contrast=0.16, sat=1.12, dof=[[16.0, 0.0], [10.0, 1.6], [5.5, 3.6]])
CURB = dict(base="day", exposure=0.35, dof=[[16.0, 0.0], [10.0, 1.6], [5.5, 3.6]])
HOME = dict(base="hall", exposure=0.15, contrast=0.10, sat=1.10, dof=[[16.0, 0.0], [10.0, 1.4], [5.5, 3.2]])
FPS24 = X.FPS24                                                              # shots with fast camera travel render every frame
ZONE = {}; FN = {}
rad = math.radians
# arms: 2 hands holding in front / cart push / hanging / etc.
HOLD = dict(la_s=52, ra_s=52, la_b=42, ra_b=42, la_t=14, ra_t=-14); PUSH = dict(la_s=62, ra_s=62, la_b=14, ra_b=14); IDLE = dict(la_s=4, ra_s=4, la_r=5, ra_r=5, la_b=10, ra_b=10)
HIPS = dict(la_s=-8, ra_s=-8, la_r=38, ra_r=38, la_b=78, ra_b=78, la_t=40, ra_t=-40); CARRY = dict(la_s=42, ra_s=42, la_b=48, ra_b=48, la_t=16, ra_t=-16); HUG = dict(la_s=70, ra_s=70, la_b=70, ra_b=70, la_t=34, ra_t=-34)


def shot(zone, fps=12):
    def deco(f): ZONE[f.__name__] = zone; FN[f.__name__] = f; return f
    return deco


def kubo(s, x, y, yaw, who="kubo_k", n="k", **k):
    a = actor(s, n, who, x=x, y=y, yaw=yaw); breathe(a, 1.0); return a


def boss(s, x, y, yaw): return kubo(s, x, y, yaw, "morris", "m")


def face(a, *fs):
    for t, f in fs: a.face(max(0, t), f)


def ky(a, t, ease="smooth", **p): a.key(max(0, t), pose(**p), ease)


def pop(a, t, before, after, dt=0.16, k=1.0):
    """Anticipation, overshoot, settle: the change lands at t + dt."""
    a.key(max(0, t - 0.10), pose(**before)); q = dict(before); q["sq"] = q.get("sq", 0) - 0.07 * k; a.key(max(0.01, t), pose(**q)); r = dict(after); r["sq"] = r.get("sq", 0) + 0.06 * k; a.key(t + dt, pose(**r), "out"); a.key(t + dt + 0.18, pose(**after))


def walk(a, t0, t1, x0, y0, x1, y1, arms=None, freq=2.1, amp=30, yaw=None, tp=5, stop=True, **ex):
    """Steps from one point to another; arms: fixed arm pose (else they swing)."""
    n = max(1, round((t1 - t0) * freq)); yw = math.degrees(math.atan2(-(x1 - x0), y1 - y0)) if yaw is None else yaw; a.key(t0, {"root.yaw": yw})
    for i in range(2 * n + 1):
        u = i / (2 * n); t = t0 + (t1 - t0) * u; s = 1 if (i // 2) % 2 == 0 else -1; con = i % 2 == 0; A = amp if con else 0; e = 0 if (stop and i == 2 * n) else 1
        q = dict(ll_s=s * A * e, rl_s=-s * A * e, ll_b=(0 if con else (46 if s < 0 else 4)) * e, rl_b=(0 if con else (46 if s > 0 else 4)) * e, tp=tp * e, sq=(-0.03 if con else 0.025) * e, tr=(0 if con else 2.0 * s) * e)
        q.update(arms if arms else dict(la_s=-s * A * 0.8 * e, ra_s=s * A * 0.8 * e, la_b=16, ra_b=16)); q.update(ex); a.key(t, pose(**q)); a.key(t, {"root.x": x0 + (x1 - x0) * u, "root.y": y0 + (y1 - y0) * u}, "linear")


VERT = os.environ.get("VERT")      # dikey tanıtım Short'u: aynı çekim, dar kadraja göre kamera
VCAM = {
    "l_sign": [(0, 3.0, 6.4, 1.6, 0, -3, 5.6, 64), (1.9, 1.6, 5.6, 4.6, 0, -4, 7.4, 58), ("1", 0.3, 4.4, 7.0, 0, -4.4, 7.8, 52)],
    "l_think": [(0, -1.0, 14.6, 5.0, 1.0, 2.6, 4.9, 50), (2.6, 0.2, 13.4, 4.9, 1.1, 3.8, 4.8, 46), ("1", 0.8, 12.6, 4.9, 1.2, 4.2, 4.8, 44)],
    "l_only": [(0, -0.7, 17.0, 5.6, -0.8, 3.4, 4.9, 60), ("1", -0.8, 16.0, 5.4, -0.9, 3.4, 4.8, 58)],
    "l_flat": [(0, 1.3, 14.2, 5.2, 1.3, 4.2, 5.0, 40), ("1", 1.3, 13.8, 5.2, 1.3, 4.2, 5.0, 40)],
    "l_zero": [(0, 0.8, 14.2, 5.6, 2.1, 3.6, 4.5, 49), ("1", 1.1, 12.8, 5.4, 2.1, 3.6, 4.4, 47)],
}


def cam(s, *K):
    """Keys: (t, x, y, z, tx, ty, tz, fov[, roll]); t as a fraction of the shot when it is a string like '1'."""
    if VERT: K = VCAM.get(os.environ.get("SHOT")) or [tuple(k[:7]) + (min(70, k[7] * 1.4),) + tuple(k[8:]) for k in K]
    s.cam = anim.PathCamera([[float(k[0]) * s.duration if isinstance(k[0], str) else k[0]] + list(k[1:8]) + [k[8] if len(k) > 8 else 0] for k in K]); return s.cam


def push(s, a, dz=0.6, dx=0.0, dy=None, dfov=0.0):
    """Slow move toward the target for the whole shot. a = (x, y, z, tx, ty, tz, fov)."""
    x, y, z, tx, ty, tz, f = a; L = math.dist((x, y, z), (tx, ty, tz)); k = dz / L; b = (x + (tx - x) * k + dx, y + (ty - y) * k, z + (tz - z) * k, tx, ty, tz, f + dfov); return cam(s, (0, *a), ("1", *b))


def shake(s, ts, amp=0.25): Z.quake(s.cam, ts, amp, 0.3)


def track(s, a, name="cart", gap=1.0):
    """Hand the actor's path to the stage, one entry per frame (the cart follows it)."""
    n = int(round(s.duration * s.fps_)); s.stage_data[name] = [[a.sample(i / s.fps_)[c] for c in ("root.x", "root.y", "root.yaw")] for i in range(n)]; s.stage_data[name + "_gap"] = gap


def sync(s, line, word=None, nth=1): return X.at(line, word, nth) - s.t0


# ================================================================== giriş
@shot("entrance")
def e_enter(s):
    k = kubo(s, 0, -7.0, 0); arm = dict(la_s=62, la_b=62, la_r=4, ra_s=60, ra_b=66, ra_r=4); walk(k, 0, 2.3, 0, -6.6, 0.8, 0.6, None, 2.0, 32); t = sync(s, 7, "twenty")
    st = dict(IDLE); pop(k, 2.35, st, dict(HIPS, tp=-5, hn=-5)); u = dict(la_s=8, la_r=4, la_b=12, ra_s=62, ra_b=46, ra_r=44, tp=-3); w = sync(s, 7, "one"); k.key(2.3, {"root.yaw": 0})
    pop(k, t - 0.1 if t > 2.7 else 2.75, dict(HIPS, tp=-5, hn=-5), u); pop(k, w, u, dict(ra_s=62, ra_b=46, ra_r=44, la_s=62, la_b=46, la_r=44)); face(k, (0, "happy"), (2.4, "grin"), (sync(s, 7, "what"), "smug")); s.stage_data.update(bill=t - 0.05, list=w)
    cam(s, (0, 5.5, 10.0, 2.0, 0, -5, 3.4, 40), (2.4, 4.4, 9.6, 2.3, 0.8, 0.6, 3.6, 38), ("1", 3.6, 9.0, 3.0, 0.8, 0.6, 3.9, 35))


@shot("entrance")
def e_cart(s):
    k = kubo(s, 2.6, 0.6, -30); m = boss(s, -9.0, 0.2, -90); face(k, (0, "smug"), (0.42, "shock"), (1.6, "neutral")); face(m, (0, "joy"), (1.0, "grin")); walk(m, 0, 0.55, -10.5, 0.4, -4.7, 0.4, PUSH, 4.2, 34, -90)
    m.key(0.7, pose(tp=12, **PUSH)); m.key(0.95, pose(tp=-2, hn=2, **PUSH)); up = dict(PUSH, ra_s=150, ra_r=22, ra_b=26, tp=-3); pop(m, 1.15, PUSH, up); track(s, m, gap=1.15)
    ky(k, 0, **IDLE); pop(k, 0.42, IDLE, dict(la_s=30, ra_s=30, la_r=34, ra_r=34, la_b=50, ra_b=50, tp=-9)); ky(k, 1.5, **dict(IDLE, tp=-4)); k.key(0.4, {"root.x": 2.6}); k.key(0.65, {"root.x": 3.3}, "out"); k.key(0.3, {"root.yaw": -30}); k.key(0.5, {"root.yaw": 62})
    cam(s, (0, -1.0, 13.0, 4.6, -0.6, 0.2, 3.2, 38), (0.6, -1.2, 12.8, 4.6, -1.4, 0.2, 3.2, 37), ("1", -1.4, 12.0, 4.4, -1.6, 0.2, 3.3, 36)); shake(s, [0.6], 0.3)


@shot("entrance")
def e_smile(s):
    m = boss(s, 0, 0.4, 6); up = dict(HIPS, tp=-3); ky(m, 0, **up); a, b = sync(s, 9, "manager"), sync(s, 9, "remember"); ky(m, a, ht=12, **up); ky(m, b - 0.05, ht=12, **up); pop(m, b + 0.1, dict(up, ht=12), dict(up, ht=0, tp=6, hn=6)); face(m, (0, "happy"), (b + 0.15, "evil"))
    s.stage_data["glint"] = b + 0.55; cam(s, (0, 2.6, 8.2, 4.8, 0, 0.4, 4.3, 32), (b, 2.0, 7.6, 4.7, 0, 0.4, 4.4, 30), (b + 0.35, 0.7, 5.6, 4.7, 0, 0.4, 4.65, 27), ("1", 0.5, 5.3, 4.7, 0, 0.4, 4.7, 26))


@shot("entrance")
def e_basket(s):
    k = kubo(s, 0.4, 0.4, 0); b = sync(s, 10, "took"); L = dict(IDLE, ht=44, hn=16); ky(k, 0, **L); ky(k, b - 0.5, **L); ky(k, b - 0.3, **dict(IDLE, ht=-46, hn=-2)); ky(k, b, **dict(IDLE, ht=-46, hn=-2)); pop(k, b + 0.05, dict(IDLE, ht=-46), dict(PUSH, tp=8)); k.key(b, {"root.yaw": 0, "root.x": 0.4}); k.key(b + 0.2, {"root.yaw": 90, "root.x": 0.2})
    face(k, (0, "neutral"), (b - 0.3, "shock"), (b + 0.15, "joy")); s.stage_data.update(take=b + 0.2); walk(k, b + 0.55, s.duration + 0.02, 0.2, 0.4, -4.5, 0.4, PUSH, 2.8, 32, 90, stop=False); track(s, k, gap=1.0)
    cam(s, (0, 1.6, 12.4, 4.4, -0.6, 0.4, 2.9, 36), (b + 0.5, 1.4, 12.0, 4.4, -0.9, 0.4, 2.9, 36), ("1", 1.0, 11.6, 4.4, -2.4, 0.4, 2.9, 36))


# ================================================================== 4.99
@shot("aisle1")
def n_aisle(s):
    k = kubo(s, 15, 1.0, 90); a = 2.0; walk(k, 0, a, 14.5, 1.0, 8.6, 1.0, PUSH, 2.3, 32, 90); L = dict(PUSH, tp=-4); face(k, (0, "happy"), (a - 0.1, "shock")); pop(k, a, PUSH, dict(PUSH, tp=-6, ht=-62, hn=4)); track(s, k)
    cam(s, (0, 13.5, 11.5, 5.4, 8.0, -1, 3.4, 40), (a, 10.6, 11.0, 5.0, 6.2, -1, 3.4, 38), ("1", 10.0, 10.2, 4.9, 6.2, -1, 3.6, 37))


@shot("aisle1")
def n_tag(s):
    """Kubo rises behind the shelf edge like a sunrise; the price tag is the star."""
    k = kubo(s, 5.7, -1.0, 168); cam(s, (0, 8.6, 1.9, 5.1, 6.0, -3, 4.15, 34), ("1", 6.9, 0.9, 4.25, 6.05, -3, 3.9, 24)); k.key(0, {"root.x": 7.9}); ky(k, 0, **IDLE); k.show(0, False); s.stage_data["spark"] = sync(s, 12, "four")


@shot("aisle1")
def n_joy(s):
    k = kubo(s, 6.0, -0.6, 12); a = sync(s, 13, "four"); b = sync(s, 13, "basically"); d = dict(HOLD, tp=4, hn=10); u = dict(la_s=150, la_r=18, la_b=16, ra_s=66, ra_b=60, tp=-6, hn=-6); ky(k, 0, **d); pop(k, a, d, u, k=1.4); k.key(a, {"root.z": 0}); k.key(a + 0.2, {"root.z": 0.9}, "out"); k.key(a + 0.42, {"root.z": 0}, "in")
    pop(k, b, u, dict(la_s=20, la_r=50, la_b=40, ra_s=66, ra_b=60, tp=2, hl=10, ht=-10)); face(k, (0, "sparkle"), (a, "joy"), (b, "smug")); s.stage_data["item"] = ["sprinkles", "Right Arm", 1.0]; push(s, (4.0, 7.2, 4.5, 5.6, -1.2, 4.0, 36), 0.9)


@shot("aisle1")
def n_penny(s):
    """The manager gives him one cent on a velvet cushion."""
    k = kubo(s, 3.2, 0.2, 62); m = boss(s, -1.6, 0.2, -66); g = sync(s, 17, "penny"); q = sync(s, 17, "quarter"); lo = dict(HOLD, tp=2); ky(m, 0, **dict(HOLD, la_s=20, ra_s=20)); pop(m, g - 0.35, dict(HOLD, la_s=20, ra_s=20), dict(HOLD, la_s=66, ra_s=66, la_b=20, ra_b=20, tp=14, hn=8)); ky(k, 0, **IDLE)
    pop(k, g, IDLE, dict(la_s=60, ra_s=60, la_b=80, ra_b=80, la_r=14, ra_r=14, tp=8, hn=14)); pop(k, q - 0.25, dict(la_s=60, ra_s=60, la_b=80, ra_b=80, la_r=14, ra_r=14, tp=8, hn=14), dict(la_s=78, ra_s=78, la_r=30, ra_r=30, la_b=24, ra_b=24, tp=-8, hn=2), k=1.5)
    face(m, (0, "smug"), (q, "evil")); face(k, (0, "neutral"), (g, "sparkle"), (q - 0.2, "love")); s.stage_data.update(show=g - 0.35, big=q - 0.25); cam(s, (0, 1.4, 11.0, 4.5, 0.8, 0.2, 3.6, 34), (g, 1.0, 9.8, 4.4, 0.8, 0.2, 3.6, 32), ("1", 0.7, 8.6, 4.4, 0.8, 0.2, 3.9, 32))


@shot("aisle1")
def n_round(s):
    k = kubo(s, 6.0, -0.4, 10); W = lambda w, n=1: sync(s, 18, w, n)  # noqa: E731
    h = dict(la_s=4, la_r=5, la_b=10, ra_s=66, ra_b=58, hn=10); ky(k, 0, **h); r = W("round"); pop(k, r, h, dict(h, la_s=128, la_b=30, la_r=10, hn=-2)); f = W("five"); u = dict(h, la_s=66, la_r=60, la_b=30, hn=-6, tp=-5); pop(k, f, dict(h, la_s=128, la_b=30, la_r=10), u); e = W("see"); hu = dict(h, la_s=58, la_b=96, la_t=40, tp=16, hn=16); pop(k, e, u, hu); g = W("good"); pop(k, g, hu, dict(h, la_s=40, la_b=60, tp=-2, hn=-2))
    face(k, (0, "neutral"), (r, "talk"), (f, "scream"), (e, "pain"), (g, "cry")); s.stage_data["item"] = ["sprinkles", "Right Arm", 1.0]; cam(s, (0, 4.6, 7.6, 4.4, 5.8, -0.8, 4.0, 34), (f - 0.1, 4.8, 7.2, 4.4, 5.8, -0.8, 4.0, 33), (f + 0.12, 5.0, 5.4, 4.5, 5.9, -0.8, 4.3, 32), (e, 5.1, 5.6, 4.4, 5.9, -0.8, 4.2, 33), ("1", 4.7, 7.0, 4.2, 5.9, -0.8, 3.9, 34)); shake(s, [f + 0.1], 0.22)


@shot("aisle1")
def n_toss(s):
    """Deadpan: looks at us, drops them in the cart."""
    k = kubo(s, 5.0, 0.4, 0); h = dict(ra_s=4, ra_r=5, ra_b=10, la_s=70, la_r=30, la_b=20); ky(k, 0, **h); d = sync(s, 19, "round") ; ky(k, d, **h); ky(k, d + 0.12, **dict(h, la_s=84, la_r=44, la_b=0)); face(k, (0, "neutral")); s.stage_data.update(drop=d + 0.02, cart=[[3.6, 0.6, 90]], cart_gap=0.0); cam(s, (0, 3.6, 9.6, 5.0, 3.9, 0.4, 3.2, 35), ("1", 3.7, 9.0, 4.9, 3.9, 0.4, 3.3, 34))


# ================================================================== göz hizası
@shot("aisle1")
def y_flour(s):
    k = kubo(s, 7.5, 1.2, 90); b = 1.15; walk(k, 0, b, 7.2, 1.2, 2.6, 1.2, PUSH, 2.8, 34, 90); track(s, k); pop(k, b, PUSH, dict(la_s=78, ra_s=50, la_r=30, ra_r=30, la_b=30, ra_b=40, ht=-50, tp=-7), k=1.4); face(k, (0, "happy"), (b, "joy")); s.stage_data["cart_stop"] = b
    cam(s, (0, 5.6, 11.0, 4.8, 3.6, -1, 3.7, 38), (b, 2.6, 10.4, 4.7, 1.0, -1, 3.8, 36), ("1", 2.2, 9.8, 4.6, 1.0, -1.2, 3.9, 35))


@shot("aisle1")
def y_front(s):
    """From inside the shelf: Kubo's face framed by two bags of flour."""
    k = kubo(s, 0.55, 1.6, 180); g = sync(s, 20, "golden"); ky(k, 0, **IDLE); k.key(0, {"root.y": 2.2}); k.key(0.8, {"root.y": 0.5}, "out"); pop(k, g, dict(IDLE, tp=6), dict(la_s=78, ra_s=78, la_b=22, ra_b=22, la_r=10, ra_r=10, tp=10)); ky(k, 0.8, **dict(IDLE, tp=6)); face(k, (0, "neutral"), (0.7, "sparkle"), (g, "love")); s.stage_data["gap"] = 1
    cam(s, (0, 0.5, -5.0, 4.95, 0.55, 2, 4.55, 40), ("1", 0.58, -4.6, 4.9, 0.55, 2, 4.5, 37))


@shot("aisle1")
def y_reveal(s):
    """Starts on the one bag at eye level, then the view opens: flour above, flour below."""
    k = kubo(s, 1.9, 0.8, 180); a, b = sync(s, 21, "wasnt"), sync(s, 21, "without"); ky(k, 0, **IDLE); ky(k, a, **IDLE); pop(k, a + 0.05, IDLE, dict(IDLE, tp=-6)); ky(k, b, **dict(IDLE, tp=-2)); n = X.at(21, "moving") - s.t0; ky(k, n, ht=0, **IDLE); ky(k, n + 0.25, ht=38, **IDLE); ky(k, n + 0.55, ht=-38, **IDLE); ky(k, n + 0.8, ht=0, hn=-10, **IDLE)
    cam(s, (0, -0.55, 0.6, 5.0, -0.5, -3, 4.6, 34), (a - 0.1, -0.55, 0.9, 5.0, -0.5, -3, 4.6, 35), (a + 0.9, -2.6, 12.4, 6.6, -0.4, -2, 4.2, 42), ("1", -3.6, 11.6, 6.4, -0.4, -2, 4.2, 40)); s.stage_data["blink"] = [a + 0.3, a + 0.7]


@shot("aisle1")
def y_low(s):
    """Floor level: the cheap bag, the dust bunny, and Kubo's upside-down face."""
    k = kubo(s, -5.4, -1.2, -90); a = sync(s, 23, "also"); ky(k, 0, tp=86, hn=-52, la_s=80, ra_s=80, la_r=30, ra_r=30, ll_s=-4, rl_s=4); ky(k, a, tp=86, hn=-52, la_s=80, ra_s=80, la_r=30, ra_r=30); ky(k, a + 0.2, tp=86, hn=-62, hl=14, la_s=80, ra_s=80, la_r=30, ra_r=30); face(k, (0, "neutral"), (a, "shock")); k.key(0, {"root.x": -7.5}); k.key(0.9, {"root.x": -7.5}); k.key(1.4, {"root.x": -4.5}, "out")
    s.stage_data.update(bunny=[-0.35, -2.1], hop=sync(s, 23, "dust")); cam(s, (0, 3.0, 3.9, 1.0, -0.9, -2.9, 1.5, 38), ("1", 1.4, 3.6, 0.95, -1.2, -2.9, 1.6, 38))


@shot("aisle1")
def y_sad(s): s.stage_data.update(bunny=[-0.35, -2.1], sad=1); cam(s, (0, -0.9, 1.2, 1.25, -1.45, -3, 1.2, 25), ("1", -1.0, 0.7, 1.25, -1.45, -3, 1.2, 24))


@shot("aisle1")
def y_look(s):
    k = kubo(s, 0.0, -0.2, 170); d, u, g = sync(s, 25, "down"), sync(s, 25, "up"), sync(s, 25, "decide"); ky(k, 0, **dict(IDLE)); pop(k, d, IDLE, dict(IDLE, tp=30, hn=34, ll_s=-10, rl_s=10)); pop(k, u, dict(IDLE, tp=30, hn=34, ll_s=-10, rl_s=10), dict(IDLE, tp=-14, hn=-30)); pop(k, g, dict(IDLE, tp=-14, hn=-30), dict(la_s=4, la_b=10, ra_s=70, ra_b=112, ra_t=20, tp=0, hn=2))
    cam(s, (0, 7.0, 3.2, 4.9, 0, -1.8, 3.9, 38), (d + 0.25, 6.8, 3.2, 3.6, 0, -2.0, 2.4, 38), (u + 0.25, 6.6, 3.4, 3.6, 0, -2.0, 5.2, 40), (g + 0.2, 6.6, 3.8, 4.7, 0, -1.8, 4.0, 38), ("1", 6.4, 3.8, 4.7, 0, -1.8, 4.0, 37)); face(k, (0, "neutral"))


@shot("aisle1")
def y_grab(s):
    k = kubo(s, 0.2, 0.0, 14); g = sync(s, 26, "looking"); ky(k, 0, **CARRY); ky(k, g - 0.1, **CARRY); pop(k, g, CARRY, dict(CARRY, hl=16, hn=8, tp=-3)); face(k, (0, "smug"), (g, "love")); s.stage_data["hug"] = "flour_gold"; push(s, (-2.0, 8.0, 4.4, 0.1, -0.4, 3.7, 35), 1.0)


# ================================================================== en fazla sekiz
@shot("peaches")
def l_glow(s):
    """The sign's golden light falls on his face; he turns slowly."""
    k = kubo(s, 2.6, 6.2, 60); ky(k, 0, **IDLE); k.key(0.5, {"root.yaw": 60}); k.key(1.6, {"root.yaw": 176}); ky(k, 0.4, ht=0, **IDLE); ky(k, 0.8, ht=50, **IDLE); ky(k, 1.6, ht=0, hn=-8, **IDLE); face(k, (0, "neutral"), (0.7, "shock")); s.stage_data["glow"] = 1
    cam(s, (0, 6.6, 11.8, 4.8, 1.6, 2, 4.6, 40), ("1", 4.4, 12.6, 4.6, 0.8, 0, 5.2, 42))


@shot("peaches")
def l_sign(s):
    e = sync(s, 28, "limit"); cam(s, (0, 3.0, 6.4, 1.6, 0, -3, 5.6, 48), (e, 1.6, 5.6, 4.6, 0, -4, 7.4, 40), ("1", 0.6, 3.6, 7.0, 0, -4.4, 8.0, 34)); s.stage_data.update(shine=e)


@shot("peaches")
def l_flat(s): k = kubo(s, 1.6, 4.2, 0); ky(k, 0, **IDLE); face(k, (0, "neutral")); k.key(s.duration - 0.35, pose(ht=0, **IDLE)); k.key(s.duration - 0.1, pose(ht=-22, **IDLE)); push(s, (1.4, 11.6, 4.9, 1.5, 4.2, 4.5, 27), 0.35)


@shot("peaches")
def l_think(s):
    k = kubo(s, 1.6, 4.2, 150); a, b, c = sync(s, 30, "why"), sync(s, 30, "unless"), sync(s, 30, "too"); TH = dict(la_s=40, la_b=80, la_t=34, ra_s=62, ra_b=118, ra_t=24, hn=6); ky(k, 0, **IDLE); k.key(0, {"root.yaw": 150}); k.key(a - 0.1, {"root.yaw": 150}); k.key(a + 0.2, {"root.yaw": 22}, "out"); pop(k, a, IDLE, TH)
    pop(k, b, TH, dict(TH, tp=8, hn=10, hl=8)); pop(k, c, dict(TH, tp=8, hn=10, hl=8), dict(la_s=96, ra_s=96, la_r=34, ra_r=34, la_b=60, ra_b=60, tp=-8, hn=-6), k=1.5); face(k, (0, "neutral"), (a, "sus"), (c, "epic")); cam(s, (0, -1.6, 13.2, 4.6, 1.2, 2.6, 4.6, 38), (b, -0.4, 11.2, 4.6, 1.5, 3.8, 4.3, 33), ("1", 0.6, 9.8, 4.6, 1.6, 4.2, 4.4, 31))


@shot("peaches")
def l_only(s):
    m = boss(s, -4.2, 3.4, -30); st = dict(la_s=6, la_b=10, ra_s=88, ra_b=4, ra_r=4, tp=-3); k = kubo(s, 1.6, 4.0, -112); ky(k, 0, **IDLE); ky(m, 0, **IDLE); m.key(0, {"root.x": -9.0, "root.yaw": -90}); m.key(0.3, {"root.x": -3.4, "root.yaw": -80}, "out"); pop(m, 0.32, dict(IDLE, tp=10), st, k=1.4); ky(m, s.duration - 0.5, **dict(st, hn=6)); face(m, (0, "neutral"), (1.4, "smug")); face(k, (0, "shock"))
    cam(s, (0, -0.6, 11.6, 4.8, -1.2, 3.4, 3.9, 36), ("1", -0.9, 10.6, 4.7, -1.4, 3.4, 4.0, 35)); shake(s, [0.34], 0.2)


@shot("peaches")
def l_take(s):
    """Arms full of eight cans: the tower sways, he does not care."""
    k = kubo(s, 1.2, 3.4, 8); ky(k, 0, **CARRY); k.key(0, {"root.x": 1.2}); g = sync(s, 32, "eight"); pop(k, 0.05, CARRY, dict(CARRY, tp=-6, hl=-8)); pop(k, g, dict(CARRY, tp=-6, hl=-8), dict(CARRY, tp=-8, hl=10), k=1.3); face(k, (0, "furious"), (g, "laugh")); s.stage_data["tower"] = 1; push(s, (3.6, 11.6, 4.6, 1.2, 3.0, 4.3, 38), 1.0)


@shot("peaches")
def l_zero(s):
    k = kubo(s, 1.4, 3.8, 10); z = sync(s, 35, "zero"); n = sync(s, 35, "ask"); a = dict(IDLE); ky(k, 0, **dict(a, hn=14)); pop(k, n, dict(a, hn=14), dict(la_s=60, la_b=100, la_t=30, ra_s=4, ra_b=10, hn=-8, hl=10)); pop(k, z, dict(la_s=60, la_b=100, la_t=30, ra_s=4, ra_b=10, hn=-8, hl=10), dict(IDLE, tp=10, hn=22)); face(k, (0, "worried"), (n, "neutral"), (z, "sad"))
    s.stage_data.update(cart=[[3.9, 4.9, 90]], cart_gap=0.0); cam(s, (0, 0.2, 12.6, 5.2, 0.4, 3.6, 3.6, 36), ("1", 0.5, 11.2, 5.0, 0.6, 3.6, 3.5, 34))


# ================================================================== küçülen kutu
@shot("aisle3")
def s_duck(s):
    """Old friends meet: Kubo holds the box up like a baby."""
    k = kubo(s, 0.8, 0.6, 40); a, b, c = sync(s, 37, "cereal"), sync(s, 37, "friend"), sync(s, 37, "price"); up = dict(la_s=92, ra_s=92, la_b=20, ra_b=20, la_r=4, ra_r=4, hn=-8, tp=-6); lo = dict(CARRY, tp=2); walk(k, 0, 0.8, 5.0, 0.6, 1.4, 0.6, HOLD, 2.8, 30, 90); ky(k, 0.85, **lo); k.key(1.1, {"root.yaw": 56})
    pop(k, a, lo, up, k=1.3); ky(k, b - 0.05, **up); pop(k, b, up, dict(CARRY, hl=14)); q = sync(s, 37, "same"); pop(k, q, dict(CARRY, hl=14), dict(la_s=70, ra_s=70, la_b=30, ra_b=30, hn=2)); face(k, (0, "happy"), (a, "joy"), (b, "love"), (q, "happy")); s.stage_data["hold"] = "cereal"
    cam(s, (0, 6.0, 10.8, 4.6, 2.0, -0.6, 3.8, 38), (1.0, 4.4, 9.8, 4.4, 0.8, -0.2, 4.0, 36), (q, 2.6, 9.0, 4.4, 0.4, 0.2, 4.0, 33), ("1", 1.8, 8.4, 4.5, 0.3, 0.4, 4.0, 31))


@shot("aisle3")
def s_turn(s):
    """The box turns sideways. It is as thin as a phone. Silence."""
    k = kubo(s, 1.6, 0.4, 14); t = 1.0; h = dict(la_s=4, la_b=10, ra_s=70, ra_b=40, ra_r=10); ky(k, 0, **h); ky(k, t, **h); pop(k, t + 0.75, h, dict(h, tp=-7, hn=-5)); ky(k, 2.6, **dict(h, tp=-4)); ky(k, 2.9, **dict(h, tp=10, hn=12, hl=10)); face(k, (0, "happy"), (t + 0.8, "neutral"), (t + 1.5, "shock")); s.stage_data.update(turn=t); cam(s, (0, 1.6, 9.2, 4.5, 2.35, 0.3, 4.1, 30), ("1", 1.9, 8.2, 4.5, 2.35, 0.4, 4.1, 29))


@shot("aisle3")
def s_tag(s): cam(s, (0, 0.6, 4.8, 4.9, 1.0, -3, 4.3, 34), ("0.45", 1.6, 1.8, 4.2, 1.8, -3, 3.8, 26), ("1", 1.85, -0.2, 3.80, 1.85, -3, 3.68, 22)); s.stage_data["tagx"] = 1


@shot("aisle3")
def s_love(s):
    k = kubo(s, 1.0, 0.8, 6); a = sync(s, 43, "duck"); h = dict(CARRY, hn=12); ky(k, 0, **h); ky(k, a - 0.4, **h); pop(k, a - 0.3, h, dict(h, hl=14, hn=16)); face(k, (0, "neutral"), (a - 0.3, "love")); s.stage_data["hold"] = "cereal"; push(s, (-0.6, 9.4, 4.6, 0.9, 0.8, 4.0, 32), 1.0)


# ================================================================== süt
@shot("dairy")
def m_far(s):
    """A tiny Kubo and a very long floor."""
    k = kubo(s, 5.5, 26.0, 180); walk(k, 0, s.duration, 4.6, 14.0, 3.6, 5.0, None, 2.4, 34, 176, stop=False); cam(s, (0, 10.0, 38.0, 6.0, 2.0, 0, 5.4, 34), ("1", 8.6, 35.0, 5.6, 1.6, 0, 5.2, 34)); s.stage_data["deep"] = 1


@shot("dairy")
def m_walk(s):
    k = kubo(s, 9.0, 5.0, 90); a = sync(s, 44, "walk"); w = dict(la_s=70, la_r=30, la_b=20, ra_s=-20, ra_b=16); walk(k, 0, s.duration, 10.5, 4.6, -1.5, 4.6, None, 2.2, 34, 90, stop=False, ht=-30); face(k, (0, "smug"), (a, "neutral")); cam(s, (0, 9.6, 14.6, 4.2, 9.2, 3, 3.6, 36), ("1", -0.6, 14.4, 4.2, -1.4, 3, 3.6, 36))


@shot("dairy")
def m_back(s):
    k = kubo(s, 6.0, 3.0, 90); b = sync(s, 46, "met"); h = dict(la_s=4, la_b=10, ra_s=64, ra_b=64, ra_t=20); walk(k, 0, b, 9.5, 3.0, 1.2, 3.0, h, 2.2, 32, 90); pop(k, b + 0.02, h, dict(h, tp=-6, ht=-20)); face(k, (0, "happy"), (b, "shock")); s.stage_data["item"] = ["milk", "Right Arm", 1.0]; s.stage_data["fishx"] = -5.4; cam(s, (0, 8.0, 12.2, 4.4, 6.6, 1.8, 3.8, 36), (b, 0.8, 12.0, 4.4, -0.8, 1.8, 3.8, 36), ("1", 0.4, 11.4, 4.4, -1.6, 1.8, 3.9, 35))


@shot("dairy")
def m_fish(s): s.stage_data.update(sing=0.5, fishx=-5.4); cam(s, (0, -3.6, 6.8, 4.9, -5.4, 0.4, 5.0, 33), ("1", -4.6, 5.4, 4.9, -5.35, 0.4, 5.0, 31))


@shot("dairy")
def m_price(s):
    k = kubo(s, -2.6, 1.6, -112); ky(k, 0, **dict(IDLE, tp=8, hn=4)); a = sync(s, 48, "nine"); pop(k, a, dict(IDLE, tp=8, hn=4), dict(la_s=70, ra_s=70, la_b=70, ra_b=70, la_r=20, ra_r=20, tp=16, hn=0), k=1.3); face(k, (0, "sparkle"), (a, "love")); s.stage_data.update(sing=0.0, fishx=-5.4); push(s, (-1.4, 9.4, 4.6, -4.2, 0.8, 4.3, 32), 1.0)


@shot("dairy")
def m_honest(s):
    k = kubo(s, 0.4, 3.4, 0); a, b, c = sync(s, 49, "honest"), sync(s, 49, "trick"), sync(s, 49, "really"); ky(k, 0, **IDLE); q = dict(la_s=30, la_r=30, la_b=60, ra_s=70, ra_b=104, ra_t=40, hn=4); pop(k, a, IDLE, q); n = dict(IDLE, ht=0, hn=2); pop(k, b, q, n); pop(k, c, n, dict(CARRY, hl=12, hn=6)); face(k, (0, "neutral"), (c, "sparkle")); s.stage_data.update(hugfish=c, item=None); push(s, (0.2, 11.4, 4.7, 0.4, 3.4, 4.2, 30), 0.8)


@shot("dairy")
def m_batt(s):
    k = kubo(s, 0.0, 3.2, 10); a = sync(s, 50, "batteries"); h = dict(la_s=74, la_b=84, la_t=34, ra_s=70, ra_b=50); ky(k, 0, **h); pop(k, a, h, dict(h, ra_s=76, ra_r=34, ra_b=40)); face(k, (0, "happy"), (sync(s, 50, "ninetyeight"), "worried")); s.stage_data["batt"] = a; push(s, (1.8, 10.8, 4.6, 0.0, 3.0, 3.9, 34), 0.7)


# ================================================================== açılış
SITC = dict(ll_s=98, rl_s=98, ll_b=74, rl_b=74, ll_r=6, rl_r=6)
CARTS = dict(grandma=(9.2, 1.0), dad=(3.4, 1.0), tess=(-2.4, 1.0))


@shot("checkout")
def h_total(s):
    """First frame: the number, his face, a mile of receipt."""
    a, b = sync(s, 0, "fortyseven"), sync(s, 0, "twelve"); k = kubo(s, 2.1, 1.2, -8); m = boss(s, -1.5, -4.5, 6); w = dict(la_s=20, ra_s=20, la_b=50, ra_b=50, la_r=26, ra_r=26, tp=-6); ky(k, 0, **w); pop(k, a, w, dict(la_s=34, ra_s=34, la_r=74, ra_r=74, la_b=46, ra_b=46, tp=-10, hn=-6), k=1.5); pop(k, b, dict(la_s=34, ra_s=34, la_r=74, ra_r=74, la_b=46, ra_b=46, tp=-10, hn=-6), dict(la_s=120, ra_s=120, la_r=20, ra_r=20, la_b=88, ra_b=88, tp=8, hn=8)); face(k, (0, "shock"), (a + 0.1, "scream"), (b + 0.1, "pain"))
    ky(m, 0, **HIPS); face(m, (0, "joy")); c = cam(s, (0, 1.2, 11.2, 4.7, 0.3, -0.4, 4.0, 36), (a, 1.0, 10.8, 4.7, 0.2, -0.4, 4.1, 36), (a + 0.14, 0.5, 9.4, 4.7, 0.0, -0.4, 4.4, 36), ("1", 0.3, 8.9, 4.7, -0.1, -0.4, 4.5, 35)); shake(s, [a + 0.05, b], 0.35)


@shot("checkout")
def h_wallet(s):
    k = kubo(s, 0.6, 1.6, 4); t = sync(s, 1, "twenty"); q = dict(la_s=74, la_b=44, la_r=20, ra_s=4, ra_b=10, tp=2, hn=4); ky(k, 0, **q); pop(k, t, q, dict(q, la_s=80, hl=10, hn=10)); face(k, (0, "sad")); push(s, (0.0, 9.0, 4.8, 0.0, 1.8, 4.0, 30), 0.6)


@shot("checkout")
def h_haul(s):
    k = kubo(s, 3.4, 2.4, 40); f = sync(s, 3, "singing"); walk(k, 0, f - 0.1, 8.0, 2.4, 1.6, 2.4, CARRY, 2.2, 28, 80); k.key(f - 0.05, {"root.yaw": 80}); k.key(f + 0.15, {"root.yaw": -14}); pop(k, f + 0.1, CARRY, dict(CARRY, tp=-8, ht=18)); face(k, (0, "worried"), (f, "shock")); s.stage_data["fish"] = f
    cam(s, (0, 4.4, 12.4, 4.3, 5.2, 1.0, 3.3, 38), (f - 0.1, 0.2, 12.0, 4.3, 0.2, 1.0, 3.4, 38), (f + 0.2, -0.6, 11.4, 4.4, -0.7, 1.4, 3.7, 36), ("1", -0.8, 10.8, 4.4, -0.8, 1.4, 3.8, 35))


@shot("checkout")
def h_boss(s):
    m = boss(s, -0.8, -4.0, 6); a, b = sync(s, 5, "robbed"), sync(s, 5, "lied"); w1 = dict(HIPS, ra_s=120, ra_r=30, ra_b=30, hl=8); w2 = dict(HIPS, ra_s=120, ra_r=54, ra_b=20, hl=8); ky(m, 0, **HIPS); pop(m, a - 0.1, HIPS, w1); [ky(m, a + 0.3 + 0.18 * i, **(w2 if i % 2 == 0 else w1)) for i in range(5)]; face(m, (0, "happy"), (b, "grin")); push(s, (1.6, 6.2, 5.2, -0.4, -4.0, 4.6, 30), 1.2)


@shot("checkout")
def h_crowd(s):
    """Everybody in line has the same full cart and the same empty face."""
    for i, (n, (x, y)) in enumerate(CARTS.items()): a = kubo(s, x + 2.6, y, 90, n, "p%d" % i); ky(a, 0, **dict(PUSH, hn=8)); t = 0.9 + 0.5 * i; ky(a, t, ht=0, **dict(PUSH, hn=8)); ky(a, t + 0.3, ht=-58, **dict(PUSH, hn=4)); face(a, (0, "neutral"), (t + 0.2, ["worried", "sad", "shock"][i]))
    m = boss(s, -4.6, -4.4, 10); ky(m, 0, **HIPS); face(m, (0, "smug")); s.stage_data["carts"] = [(x + 1.6, y) for x, y in CARTS.values()]; cam(s, (0, -3.0, 13.5, 5.6, 0.6, 0.6, 3.2, 38), ("1", 3.6, 14.5, 5.6, 4.0, 0.6, 3.2, 40))


# ================================================================== kasa
@shot("checkout")
def c_queue(s):
    k = kubo(s, 11.2, 1.0, 90)
    for i, (n, x) in enumerate((("dad", 5.4), ("grandma", -0.4))): a = kubo(s, x, 1.0, 90, n, "p%d" % i); ky(a, 0, **dict(PUSH, hn=8)); face(a, (0, "neutral"))
    ky(k, 0, **dict(PUSH, hn=4)); t = sync(s, 51, "ten"); pop(k, t, dict(PUSH, hn=4), dict(PUSH, tp=14, hn=20, sq=-0.03)); face(k, (0, "neutral"), (t, "sad")); s.stage_data.update(carts=[(4.4, 1.0), (-1.4, 1.0)], mycart=(10.2, 1.0)); cam(s, (0, -2.0, 15.0, 6.0, 0.0, 0, 3.2, 38), ("1", 6.2, 13.6, 5.2, 8.0, 0.4, 3.2, 37))


@shot("checkout")
def c_bored(s):
    k = kubo(s, 5.4, 1.4, 170); b, t, g = sync(s, 51, "bored"), sync(s, 51, "still"), sync(s, 51, "chocolate"); h = dict(IDLE, hn=16, tp=8); k.key(0, {"root.yaw": 20}); k.key(t + 0.2, {"root.yaw": 20}); k.key(t + 0.7, {"root.yaw": -62}); ky(k, 0, **h); ky(k, b, **dict(h, hl=14)); ky(k, t, **dict(h, hl=14)); ky(k, t + 0.5, **dict(IDLE, ht=-30)); ky(k, g - 0.2, **dict(IDLE, ht=-20, la_s=30)); pop(k, g, dict(IDLE, ht=-20, la_s=30), dict(IDLE, la_s=78, la_b=16, tp=8), k=1.2)
    face(k, (0, "sad"), (b, "blank"), (t + 0.4, "sus"), (g, "sparkle")); s.stage_data["got"] = g + 0.12; cam(s, (0, 3.6, 10.6, 4.8, 5.2, 1.0, 3.8, 34), (t, 4.2, 10.4, 4.6, 5.6, 0.8, 3.7, 34), ("1", 4.6, 9.8, 4.4, 6.4, 0.2, 3.5, 34))


@shot("checkout")
def c_wall(s): cam(s, (0, 9.6, 4.8, 1.8, 7.8, -2, 1.6, 36), ("1", 6.2, 5.0, 4.8, 7.4, -2, 3.9, 36))


@shot("checkout")
def c_total(s):
    m = boss(s, -4.0, -4.2, 8); k = kubo(s, 2.4, 1.0, 160); a = sync(s, 54, "fortyseven"); ky(k, 0, **IDLE); pop(k, a + 0.1, IDLE, dict(la_s=20, ra_s=20, la_r=26, ra_r=26, la_b=40, ra_b=40, tp=-8), k=1.3); ky(m, 0, **IDLE); pop(m, a, IDLE, dict(IDLE, ra_s=86, ra_r=-10, ra_b=20, tp=6)); face(m, (0, "happy"), (a, "joy")); s.stage_data["on"] = a; cam(s, (0, 1.6, 10.4, 5.2, -0.8, -2, 4.4, 36), (a, 1.2, 9.8, 5.2, -1.0, -2, 4.5, 35), (a + 0.14, 0.4, 7.4, 5.1, -1.6, -2, 4.8, 34), ("1", 0.2, 6.9, 5.1, -1.7, -2, 4.8, 33)); shake(s, [a + 0.05], 0.3)


@shot("checkout")
def c_had(s): k = kubo(s, 0.6, 1.4, 0); ky(k, 0, **IDLE); ky(k, 0.5, **dict(IDLE, hn=4)); face(k, (0, "teary")); push(s, (0.4, 7.4, 4.7, 0.6, 1.4, 4.5, 26), 0.6)


@shot("checkout")
def c_back(s): m = boss(s, -0.6, -4.0, 6); ky(m, 0, **IDLE); t = sync(s, 56, "back"); q = dict(HUG, tp=10, hl=12); pop(m, 0.15, IDLE, q); face(m, (0, "smug"), (t, "evil")); push(s, (0.6, 4.6, 5.0, -0.5, -4.0, 4.7, 27), 0.8)


@shot("dairy")
def c_bye(s):
    k = kubo(s, 4.0, 1.0, 70); w = sync(s, 57, "sang"); d = s.duration - 0.75; walk(k, 0, d - 0.3, 6.0, 1.4, -2.6, 1.4, dict(CARRY, hn=12, tp=6), 1.5, 24, 84); k.key(d - 0.25, {"root.yaw": 84}); k.key(d - 0.05, {"root.yaw": 150}); r_ = dict(IDLE, hn=20, tp=10); pop(k, d, dict(CARRY, hn=12, tp=6), r_); face(k, (0, "teary"), (w, "sob")); s.stage_data.update(fishx=-3.6, down=d + 0.02); cam(s, (0, 4.8, 12.0, 4.4, 4.8, 1, 3.8, 36), (d, -1.6, 11.6, 4.5, -2.8, 0.6, 3.9, 36), ("1", -1.8, 11.2, 4.5, -3.0, 0.6, 4.0, 35))


# ================================================================== kaldırım
def seat(s, x=1.4, yaw=0, who="kubo_k", n="k"): k = kubo(s, x, 0.6, yaw, who, n); k.key(0, {"root.z": 0.02, "root.y": 0.7}); return k


@shot("curb")
def r_curb(s):
    k = seat(s); b = dict(SITC, la_s=30, ra_s=30, la_b=60, ra_b=60, la_t=20, ra_t=-20, tp=14, hn=22); ky(k, 0, **b); t = sync(s, 58, "cake"); ky(k, t, **b); ky(k, t + 0.3, **dict(b, tp=18, hn=28, sq=-0.03)); face(k, (0, "sad"), (t, "cry")); cam(s, (0, 1.6, 30.0, 8.0, 0.8, 0, 4.2, 34), ("1", 1.6, 24.0, 6.2, 1.2, 0, 3.6, 33))


@shot("curb")
def r_ring(s):
    k = seat(s); g, m = sync(s, 59, "rang"), sync(s, 59, "mom"); b = dict(SITC, la_s=30, ra_s=30, la_b=60, ra_b=60, la_t=20, ra_t=-20, tp=14, hn=22); c = dict(b, ra_s=66, ra_b=76, ra_t=6, tp=4, hn=8); ky(k, 0, **b); [ky(k, 0.45 + 0.07 * i, **dict(b, tr=1.6 * (-1) ** i)) for i in range(6)]; pop(k, g, b, c); pop(k, m, c, dict(c, tp=-4, hn=2)); face(k, (0, "sad"), (0.5, "neutral"), (m, "worried")); s.stage_data["ring"] = g + 0.1
    cam(s, (0, 3.0, 11.6, 3.4, 1.4, 0.6, 2.6, 36), ("1", 2.2, 9.0, 3.4, 1.2, 0.6, 3.0, 32))


@shot("snack_kitchen")
def r_mom(s):
    """Mom at home, party flags already up."""
    w = kubo(s, 7.4, -1.4, 20, "mom_day", "w"); a, b = sync(s, 60, "really"), sync(s, 60, "want"); p = dict(ra_s=96, ra_b=112, ra_t=30, ra_r=12, la_s=10, la_b=20, hl=-6); ky(w, 0, **p); pop(w, a, p, dict(p, la_s=62, la_r=34, la_b=40, hn=-3)); pop(w, b, dict(p, la_s=62, la_r=34, la_b=40, hn=-3), dict(p, la_s=66, la_b=92, la_t=34, hl=8, hn=6)); face(w, (0, "joy"), (a, "happy"), (b, "love")); push(s, (4.6, 9.4, 4.9, 6.8, -1.4, 4.2, 38), 1.2)


@shot("curb")
def r_say(s):
    k = seat(s, yaw=16); b = dict(SITC, la_s=30, la_b=60, la_t=20, ra_s=88, ra_b=108, ra_t=30, ra_r=10, tp=2); a = sync(s, 61, "absolutely"); ky(k, 0, **b); ky(k, a - 0.1, **b); pop(k, a, b, dict(b, tp=-6, hn=-6, la_s=70, la_r=30), k=1.3); face(k, (0, "happy"), (sync(s, 61, "right"), "worried"), (a, "shock")); push(s, (-0.6, 8.4, 3.4, 1.2, 0.6, 3.0, 31), 0.8)


@shot("curb")
def r_bin(s):
    k = seat(s); f, c, t = sync(s, 62, "fine"), sync(s, 62, "curb"), sync(s, 62, "trash"); b = dict(SITC, la_s=30, ra_s=30, la_b=60, ra_b=60, la_t=20, ra_t=-20, tp=8, hn=4); u = dict(b, ra_s=110, ra_r=24, ra_b=40, tp=0); ky(k, 0, **u); ky(k, f + 0.2, **u); ky(k, f + 0.5, **b); ky(k, t, **b); ky(k, t + 0.25, **dict(b, ht=46)); ky(k, t + 0.8, **dict(b, ht=46)); l = s.duration - 0.7; pop(k, l, b, dict(b, la_s=66, la_b=70, la_t=6, hn=16)); face(k, (0, "joy"), (f + 0.3, "neutral"), (t + 0.2, "blank"), (l, "sus")); s.stage_data["list"] = l + 0.08
    cam(s, (0, 1.4, 7.6, 3.4, 1.4, 0.6, 3.1, 30), (f + 0.2, 1.5, 7.8, 3.4, 1.4, 0.6, 3.1, 30), (t, 2.2, 13.4, 3.6, 2.4, 0, 2.7, 36), (l, 2.2, 13.4, 3.6, 2.4, 0, 2.7, 36), ("1", 1.0, 5.6, 4.2, 0.7, 1.2, 3.2, 28))


@shot("curb")
def r_up(s):
    """He stands up into the shot and marches to the doors."""
    k = seat(s, 0.6); b = dict(SITC, la_s=66, la_b=70, la_t=6, ra_s=30, ra_b=60, tp=8); ky(k, 0, **b); t = 0.55; st = dict(la_s=30, la_b=60, ra_s=6, ra_b=10, tp=-4, hn=-4); pop(k, t, b, st, 0.2, 1.4); k.key(t, {"root.z": 0.02, "root.yaw": 0}); k.key(t + 0.2, {"root.z": 0.5, "root.yaw": 0}); k.key(t + 0.65, {"root.yaw": 0}); k.key(t + 0.9, {"root.yaw": 180}); walk(k, t + 0.95, s.duration, 0.6, 0.6, 0.3, -3.2, None, 2.8, 36, 180, stop=False); face(k, (0, "sus"), (t, "furious")); cam(s, (0, 0.8, 9.6, 3.0, 0.6, 0, 3.0, 36), ("1", 0.8, 10.6, 2.6, 0.5, 0, 4.0, 38))


# ================================================================== rövanş
BK = dict(la_s=8, la_r=16, la_b=6)


@shot("entrance")
def R_again(s):
    k = kubo(s, 5.2, 1.0, 62); m = boss(s, -7.0, 0.6, -90); walk(m, 0, 0.6, -10.5, 0.6, -5.4, 0.6, PUSH, 4.0, 34, -90); up = dict(PUSH, ra_s=150, ra_r=22, ra_b=26, tp=-3); pop(m, 0.9, PUSH, up); ky(k, 0, **dict(IDLE, tp=-3)); face(k, (0, "smug")); face(m, (0, "joy")); track(s, m); cam(s, (0, -0.6, 14.2, 5.0, -0.2, 0.4, 3.5, 38), ("1", -0.6, 13.6, 5.0, -0.6, 0.4, 3.5, 37)); shake(s, [0.62], 0.35)


@shot("entrance")
def R_bask(s): k = kubo(s, 0.4, 1.4, 6); a = sync(s, 67); u = dict(la_s=86, la_r=30, la_b=0, ra_s=4, ra_b=10, tp=-5); ky(k, 0, **dict(IDLE, **BK)); pop(k, max(0.12, a - 0.05), dict(IDLE, **BK), u, k=1.4); face(k, (0, "epic")); push(s, (0.0, 9.6, 4.4, -0.2, 1.4, 3.7, 34), 0.5)


@shot("aisle1")
def R_spr(s):
    k = kubo(s, 8.0, 0.6, 90); f, g = sync(s, 68, "five"), sync(s, 68, "goodbye"); w = dict(ra_s=10, ra_b=16, **BK); walk(k, 0, 0.9, 10.4, 0.6, 7.2, 0.6, w, 2.4, 30, 90); k.key(1.0, {"root.yaw": 90}); k.key(1.2, {"root.yaw": 24}); q = dict(w, ra_s=60, ra_b=100, ra_t=26, hn=2); pop(k, 1.2, w, dict(w, ht=14, hn=-6)); pop(k, f, dict(w, ht=14, hn=-6), q); k.key(g, {"root.yaw": 24}); k.key(g + 0.18, {"root.yaw": 90}); by = dict(w, ra_s=96, ra_r=40, ra_b=20); pop(k, g, q, by); walk(k, g + 0.4, s.duration + 0.05, 7.2, 0.6, 5.0, 0.6, by, 2.6, 30, 90, stop=False); face(k, (0, "smug"), (f, "sus"), (g, "epic")); cam(s, (0, 6.4, 10.4, 4.7, 6.6, -0.6, 3.9, 37), (g, 5.8, 9.4, 4.7, 6.3, -0.6, 4.0, 35), ("1", 5.0, 9.8, 4.7, 5.4, -0.6, 3.9, 36))


@shot("aisle1")
def R_flour(s):
    k = kubo(s, -0.4, -0.4, 150); d, h, p = sync(s, 69, "down"), sync(s, 69, "hello"), sync(s, 69, "two"); k.key(0, {"root.yaw": 120}); k.key(d, {"root.yaw": 120}); lo = dict(tp=58, hn=-24, ll_s=-10, rl_s=10, la_s=30, la_b=20, ra_s=60, ra_r=30); ky(k, 0, **IDLE); pop(k, d, IDLE, lo); pop(k, h, lo, dict(lo, ra_s=80, ra_r=50, hl=12)); g = p - 0.25; pop(k, g, lo, dict(la_s=8, la_b=10, ra_s=86, ra_b=36, ra_r=10, tp=-6), k=1.5); k.key(g, {"root.yaw": 120}); k.key(g + 0.2, {"root.yaw": 8}); face(k, (0, "happy"), (h, "joy"), (g, "grin")); s.stage_data.update(bunny=[-1.95, -1.9], hop=h, got=g + 0.05); cam(s, (0, 0.6, 9.6, 4.4, -0.4, -1, 3.8, 34), (d + 0.25, 0.6, 9.4, 2.4, -1.0, -1.6, 2.5, 40), (g, 0.6, 9.2, 2.4, -1.0, -1.6, 2.5, 40), (g + 0.25, 0.6, 9.0, 4.2, -0.5, -0.6, 3.8, 33), ("1", 0.5, 8.6, 4.2, -0.5, -0.6, 3.9, 32))


@shot("checkout")
def R_music(s):
    m = boss(s, 2.6, -1.0, 62); a, b = sync(s, 70, "noticed"), sync(s, 70, "slowed"); ky(m, 0, **IDLE); k0 = dict(IDLE, ra_s=60, ra_b=110, ra_t=26, hn=4); pop(m, a, IDLE, k0); tn = dict(IDLE, la_s=66, la_b=16, la_t=20, tp=10, hn=6); pop(m, b - 0.25, k0, tn); ky(m, b + 0.1, **tn); ky(m, b + 0.7, **dict(tn, tr=8, hl=10)); face(m, (0, "neutral"), (a, "sus"), (b + 0.2, "evil")); s.stage_data["turn"] = b + 0.05; cam(s, (0, 0.6, 8.8, 4.9, 1.2, -1, 4.3, 36), (b, 0.4, 7.4, 4.7, 0.2, -1, 4.2, 34), ("1", 0.0, 6.4, 4.6, -0.2, -1, 4.2, 33))


@shot("aisle1")
def R_walk(s):
    """Everyone wades through honey. Kubo just walks."""
    for i, (n, x, y) in enumerate((("grandma", 5.0, -0.8), ("dad", -1.0, 3.4), ("tess", -7.0, -0.6))): a = kubo(s, x, y, 90, n, "p%d" % i); walk(a, -0.4 * i, s.duration + 0.5, x, y, x - 1.6, y, dict(la_s=20, ra_s=-14, la_b=20, ra_b=20), 0.42, 30, 90, stop=False); face(a, (0, "sleep"))
    k = kubo(s, 12.0, 1.4, 90); walk(k, 0, s.duration, 11.5, 1.4, -8.5, 1.4, dict(ra_s=10, ra_b=20, **BK), 2.7, 38, 90, stop=False); face(k, (0, "smug")); cam(s, (0, 7.0, 15.0, 4.8, 6.0, 0.6, 3.3, 40), ("1", -5.0, 15.0, 4.8, -5.6, 0.6, 3.3, 40))


@shot("aisle1")
def R_sugar(s): k = kubo(s, 5.0, -0.7, 116); a = sync(s, 72, "big"); lo = dict(tp=34, hn=-6, ll_s=-8, rl_s=8, ra_s=30, ra_b=40, **BK); ky(k, 0, **dict(IDLE, **BK)); pop(k, 0.25, dict(IDLE, **BK), lo); face(k, (0, "neutral"), (a, "sus")); cam(s, (0, -0.6, 7.0, 3.6, 3.2, -1.6, 2.9, 40), ("1", -0.4, 6.2, 3.4, 3.1, -1.7, 2.8, 39))


@shot("dairy")
def R_eggs(s):
    k = kubo(s, 6.4, 2.4, 90); m = boss(s, -2.6, -0.3, -24); walk(k, 0, 0.75, 9.0, 2.4, 5.0, 2.4, dict(ra_s=10, ra_b=20, **BK), 2.8, 32, 90); lo = dict(tp=70, hn=20, ll_s=-10, rl_s=10, la_s=20); up = dict(la_s=78, la_r=20, la_b=30, ra_s=130, ra_r=36, ra_b=20, tp=-6); ky(m, 0, **lo); pop(m, 0.42, lo, up, k=1.6); pop(k, 0.75, dict(ra_s=10, ra_b=20, **BK), dict(ra_s=30, ra_r=30, ra_b=40, tp=-8, **BK)); face(m, (0, "grin"), (0.4, "laugh")); face(k, (0, "happy"), (0.7, "shock"), (1.6, "blank")); s.stage_data["egg"] = [-2.6, 1.8]; cam(s, (0, 1.6, 13.0, 4.8, 1.2, 0.6, 3.5, 38), ("1", 1.0, 12.0, 4.8, 0.9, 0.6, 3.6, 37)); shake(s, [0.5], 0.25)


@shot("dairy")
def R_one(s): k = kubo(s, 0.4, 2.6, 0); a = sync(s, 74, "one"); q = dict(ra_s=62, ra_b=50, **BK); ky(k, 0, **q); pop(k, a, q, dict(q, ra_s=74, hn=4, tp=-3)); face(k, (0, "blank"), (a, "smug")); push(s, (0.0, 9.0, 4.6, 0.5, 2.6, 4.0, 28), 0.5)


@shot("dairy")
def R_mont(s): s.stage_data.update(b=sync(s, 75, "butter"), m=sync(s, 75, "milk")); cam(s, (0, 0.2, 8.8, 4.4, 0.2, 1.0, 2.75, 40), ("1", 0.2, 8.2, 4.2, 0.2, 1.0, 2.75, 40))


@shot("dairy")
def R_long(s): k = kubo(s, 2.0, 6.0, 0); walk(k, 0, s.duration, 2.6, -1.0, 1.6, 7.0, dict(ra_s=10, ra_b=20, **BK), 2.2, 32, 6, stop=False); face(k, (0, "neutral")); cam(s, (0, 0.6, 19.0, 4.6, 1.6, 0, 3.6, 34), ("1", 0.4, 20.0, 4.6, 1.4, 0, 3.6, 34))


@shot("dairy")
def R_fish(s): s.stage_data["fishx"] = -3.6; cam(s, (0, -2.4, 7.4, 4.9, -3.6, 0.4, 5.0, 34), (0.5, -3.0, 4.8, 4.9, -3.4, 0.4, 5.0, 31), ("1", -3.1, 4.4, 4.9, -3.35, 0.4, 5.0, 30))


@shot("dairy")
def R_eye(s):
    """He walks past without breaking eye contact. The fish's head follows."""
    k = kubo(s, 3.0, 2.2, 90); h = sync(s, 77, "hardest"); w = sync(s, 77, "walking"); arm = dict(ra_s=6, ra_b=12, **BK); X0 = -3.6
    walk(k, 0, h + 0.2, 2.6, 2.4, -7.6, 2.4, arm, 1.15, 26, 90); n = int(round(s.duration * s.fps_))
    for i in range(0, n + 1, 2):
        t = i / s.fps_; x = k.sample(t)["root.x"]; k.key(t, {"head.turn": max(-88, min(88, 90 + math.degrees(math.atan2(X0 - x, 3.0))))})
    pop(k, h + 0.35, arm, dict(arm, tp=12, hn=24)); face(k, (0, "blank"), (w, "teary"), (h + 0.3, "sob")); s.stage_data.update(fishx=X0, kx=[k.sample(i / s.fps_)["root.x"] for i in range(n)]); cam(s, (0, 0.0, 12.4, 4.6, 0.2, 1, 4.0, 36), (h, -5.0, 11.4, 4.6, -5.6, 1, 4.0, 35), ("1", -5.8, 9.6, 4.6, -6.6, 1.4, 4.0, 32))


@shot("checkout")
def R_ceil(s):
    k = kubo(s, 8.0, 1.0, 90); c, g, l = sync(s, 78, "chocolate"), sync(s, 78, "gum"), sync(s, 78, "looked"); w = dict(ra_s=6, ra_b=12, **BK); walk(k, 0, s.duration, 11.0, 0.8, 3.6, 0.8, w, 1.3, 26, 90, stop=False); [k.key(t, {"head.nod": v}) for t, v in ((0, 0), (l - 0.05, 0), (l + 0.2, -42), (s.duration, -44))]; [k.key(t, {"head.turn": v}) for t, v in ((0, 0), (c - 0.1, 0), (c + 0.1, 60), (g - 0.1, 60), (g + 0.12, -50), (l - 0.05, -50), (l + 0.15, 0))]; face(k, (0, "neutral"), (c, "sus"), (g, "worried"), (l, "blank")); cam(s, (0, 8.6, 11.8, 4.4, 9.0, 0, 3.6, 38), (l, 6.0, 11.0, 4.2, 6.4, 0, 3.7, 37), ("1", 4.4, 10.0, 3.6, 4.8, 0, 4.2, 38))


@shot("checkout")
def R_total(s):
    m = boss(s, -4.0, -4.2, 8); k = kubo(s, 5.4, 0.9, 120); a = sync(s, 79, "sixteen"); ky(k, 0, **IDLE); ky(m, 0, **IDLE); pop(m, a, IDLE, dict(IDLE, ra_s=60, ra_b=40, tp=10, hn=10)); face(m, (0, "neutral"), (a, "shock")); s.stage_data["on"] = a; cam(s, (0, 1.4, 10.6, 5.2, 0.4, -2, 4.2, 38), (a, 1.0, 10.0, 5.2, -0.4, -2, 4.4, 37), (a + 0.16, 0.2, 7.6, 5.1, -1.5, -2, 4.8, 35), ("1", 0.0, 7.0, 5.1, -1.6, -2, 4.8, 34)); shake(s, [a + 0.05], 0.2)


@shot("checkout")
def R_five(s):
    k = kubo(s, 0.6, 1.0, 10); a, b = sync(s, 80, "five"), sync(s, 80, "three"); e = s.duration; q = dict(IDLE, la_s=70, la_r=44, la_b=10, tp=-4); ky(k, 0, **IDLE); pop(k, a, IDLE, q); u = dict(IDLE, ra_s=74, ra_b=44, ra_r=16, hn=4); pop(k, b, q, u); face(k, (0, "happy"), (a, "joy"), (b, "sparkle")); s.stage_data["cash"] = b + 0.1; cam(s, (0, 2.2, 11.0, 4.9, 2.0, 0, 3.9, 38), (b, 1.6, 10.0, 4.8, 1.4, 0, 4.0, 36), ("1", 0.4, 8.4, 4.7, 0.6, 0.6, 4.0, 32))


@shot("checkout")
def R_how(s): m = boss(s, -0.6, -4.0, 6); ky(m, 0, **IDLE); q = dict(IDLE, tp=14, hn=-4, la_s=30, ra_s=30, la_r=20, ra_r=20, la_b=60, ra_b=60); pop(m, sync(s, 81), IDLE, q); face(m, (0, "shock")); push(s, (0.6, 4.8, 5.0, -0.5, -4.0, 4.7, 27), 0.8)


@shot("checkout")
def R_list(s): k = kubo(s, 0.6, 1.4, 0); q = dict(IDLE, ra_s=78, ra_b=44, ra_r=8); ky(k, 0, **IDLE); pop(k, 0.12, IDLE, q, k=1.2); face(k, (0, "grin")); push(s, (0.6, 8.2, 4.7, 1.0, 1.4, 4.2, 30), 0.7)


@shot("checkout")
def R_mother(s): m = boss(s, -0.6, -4.0, -6); a, b = sync(s, 83, "huh"), sync(s, 83, "mother"); q = dict(IDLE, ra_s=60, ra_b=112, ra_t=26, hn=8); ky(m, 0, **q); ky(m, b - 0.1, **q); pop(m, b, q, dict(IDLE, tp=8, hn=18, hl=10)); face(m, (0, "neutral"), (b, "sad")); push(s, (-1.6, 4.8, 5.0, -0.7, -4.0, 4.7, 28), 0.7)


@shot("checkout")
def R_even(s):
    """Both hold up their lists."""
    k = kubo(s, 3.35, 1.4, 58); m = boss(s, -3.15, 1.4, -58); o = sync(s, 84, "traps"); q = dict(IDLE, ra_s=70, ra_b=50, ra_r=20); q2 = dict(IDLE, la_s=70, la_b=50, la_r=20); ky(k, 0, **q2); ky(m, 0, **IDLE); pop(m, o, IDLE, q); q = q2; w = sync(s, 84, "one"); ky(k, w, **q); ky(k, w + 0.3, **dict(q, hn=-14)); ky(k, w + 0.5, **dict(q, hn=6)); face(k, (0, "smug")); face(m, (0, "neutral"), (o, "worried"), (w, "smug")); s.stage_data["own"] = o + 0.08; push(s, (0.2, 13.8, 4.8, 0.1, 1.4, 3.8, 35), 1.2)


# ================================================================== son numara
@shot("checkout")
def z_won(s):
    k = kubo(s, 0.4, 1.6, 0); a, b = sync(s, 85, "won"), sync(s, 85, "beat"); lo = dict(la_s=20, ra_s=20, la_b=60, ra_b=60, tp=14, hn=6, ll_b=20, rl_b=20); up = dict(la_s=160, ra_s=160, la_r=26, ra_r=26, la_b=8, ra_b=8, tp=-8, hn=-10); ky(k, 0, **lo); pop(k, a, lo, up, k=1.8)
    for t in (a, b + 0.1): k.key(t, {"root.z": 0}); k.key(t + 0.2, {"root.z": 1.5}, "out"); k.key(t + 0.42, {"root.z": 0}, "in"); k.key(t + 0.41, pose(**up)); k.key(t + 0.50, pose(**dict(up, sq=-0.10))); k.key(t + 0.65, pose(**up))
    face(k, (0, "grin"), (a, "laugh")); cam(s, (0, 0.8, 9.6, 1.8, 0.4, 1.4, 3.8, 42), ("1", -0.4, 9.0, 1.8, 0.4, 1.4, 4.2, 42)); shake(s, [a + 0.45, b + 0.55], 0.25)


@shot("checkout")
def z_treat(s):
    k = kubo(s, 4.6, 0.6, -40); a, g = sync(s, 85, "should"), sync(s, 85, "something"); k.key(0, {"root.yaw": 10}); k.key(a - 0.1, {"root.yaw": 10}); k.key(a + 0.25, {"root.yaw": -66}); q = dict(IDLE, tp=-4); ky(k, 0, **q); r_ = dict(IDLE, la_s=78, la_b=10, tp=10); ky(k, g - 0.3, **dict(IDLE, tp=4)); pop(k, g, dict(IDLE, tp=4), r_); face(k, (0, "joy"), (a + 0.2, "sparkle"), (g, "love")); s.stage_data["got"] = g + 0.12; cam(s, (0, 2.8, 10.6, 4.6, 4.6, 0.6, 3.9, 35), (a, 3.0, 10.4, 4.6, 5.0, 0.4, 3.8, 35), ("1", 3.8, 9.4, 4.4, 5.8, 0, 3.6, 33))


@shot("checkout")
def z_you(s):
    """The world stops. He sees the chocolate in his own hand, then looks at us."""
    k = kubo(s, 3.6, 0.8, 6); a, b, c = sync(s, 86, "sneakiest"), sync(s, 86, "store"), s.duration - 0.75; h = dict(IDLE, la_s=66, la_b=52, la_r=4); ky(k, 0, **h); ky(k, a, **dict(h, hn=16, ht=22)); ky(k, b, **dict(h, hn=16, ht=22)); ky(k, c - 0.1, **dict(h, hn=16, ht=22)); pop(k, c, dict(h, hn=16, ht=22), dict(h, hn=2, ht=0)); face(k, (0, "love"), (0.7, "neutral"), (a, "worried"), (c, "blank")); cam(s, (0, 3.4, 10.4, 4.7, 3.2, 0.8, 4.0, 34), (c - 0.05, 3.3, 7.4, 4.7, 3.3, 0.8, 4.2, 30), (c + 0.18, 3.4, 5.9, 4.7, 3.45, 0.8, 4.4, 28), ("1", 3.4, 5.7, 4.7, 3.45, 0.8, 4.4, 28))


@shot("checkout")
def z_paying(s):
    k = kubo(s, 4.6, 0.4, -58); a, b = sync(s, 89, "saving"), sync(s, 89, "leaves"); h = dict(IDLE, la_s=66, la_b=52); p_ = dict(IDLE, la_s=80, la_b=6, tp=10); ky(k, 0, **h); pop(k, a, h, p_); ky(k, a + 0.5, **p_); ky(k, a + 0.85, **IDLE); k.key(b - 0.2, {"root.yaw": -58}); k.key(b + 0.1, {"root.yaw": 14}); pop(k, b, IDLE, dict(IDLE, tp=-4, hn=-3)); face(k, (0, "sad"), (a, "neutral"), (b, "smug")); s.stage_data["put"] = a + 0.35; cam(s, (0, 3.0, 9.8, 4.6, 5.0, 0.2, 3.8, 34), (b, 3.0, 9.4, 4.6, 4.8, 0.2, 3.8, 33), ("1", 3.6, 8.6, 4.7, 4.6, 0.4, 4.1, 30))


@shot("entrance")
def z_pocket(s):
    k = kubo(s, 0.4, 1.6, 0); p_ = sync(s, 90, "pocket"); l = sync(s, 90, "left"); h = dict(IDLE, ra_s=66, ra_b=52, la_s=6, la_r=12, la_b=4); i_ = dict(IDLE, ra_s=8, ra_r=12, ra_b=34, ra_t=20, la_s=6, la_r=12, la_b=4); ky(k, 0, **h); pop(k, p_, h, i_); k.key(p_ + 0.5, {"root.yaw": 0}); k.key(p_ + 0.8, {"root.yaw": 178}); walk(k, p_ + 0.85, s.duration + 0.05, 0.4, 1.6, 0.0, -5.4, dict(la_s=6, la_r=12, la_b=4, ra_s=10, ra_b=16), 2.5, 34, 178, stop=False); face(k, (0, "happy"), (p_, "smug")); s.stage_data["in"] = p_ + 0.08; cam(s, (0, 0.6, 9.8, 4.4, 0.4, 1.4, 3.8, 32), (p_ + 0.4, 0.6, 10.2, 4.4, 0.4, 1.0, 3.8, 33), ("1", 0.4, 13.0, 4.6, 0.1, -3, 4.0, 38))


# ================================================================== ev
@shot("snack_kitchen")
def o_cake(s):
    k = kubo(s, 7.2, -1.1, 0); a, c, d = sync(s, 91, "cake"), sync(s, 91, "crooked"), sync(s, 91, "homemade"); q = dict(la_s=40, ra_s=40, la_r=40, ra_r=40, la_b=30, ra_b=30, tp=6, hn=8); ky(k, 0, **dict(IDLE, tp=8, hn=14)); pop(k, a, dict(IDLE, tp=8, hn=14), q, k=1.3); pop(k, c, q, dict(q, hl=16)); pop(k, d, dict(q, hl=16), dict(HIPS, tp=-5, hn=-4)); face(k, (0, "neutral"), (a, "joy"), (c, "smug"), (d, "grin")); cam(s, (0, 6.6, 5.6, 4.4, 7.3, 1.2, 3.5, 36), (a, 6.6, 6.4, 4.7, 7.2, 0.8, 3.8, 38), ("1", 6.0, 9.6, 5.2, 7.0, 0, 4.0, 40))


@shot("snack_kitchen")
def o_mom(s):
    k = kubo(s, 8.8, -1.1, 24); w = kubo(s, 5.8, -1.1, -24, "mom_day", "w"); a, b, c = sync(s, 92, "perfect"), sync(s, 92, "got"), sync(s, 92, "sale"); q = dict(HUG, la_s=100, ra_s=100, la_b=100, ra_b=100, hn=8); ky(w, 0, **IDLE); pop(w, 0.7, IDLE, q); pop(w, a, q, dict(la_s=74, ra_s=74, la_r=36, ra_r=36, la_b=20, ra_b=20, hl=8)); pop(w, b, dict(la_s=74, ra_s=74, la_r=36, ra_r=36, la_b=20, ra_b=20, hl=8), dict(IDLE, ra_s=20, la_s=60, la_r=34)); pop(w, c, dict(IDLE, ra_s=20, la_s=60, la_r=34), dict(la_s=140, ra_s=140, la_r=30, ra_r=30, la_b=20, ra_b=20, tp=-5))
    ky(k, 0, **IDLE); pop(k, a, IDLE, dict(HIPS, tp=-5)); pop(k, c, dict(HIPS, tp=-5), dict(IDLE, tp=-8, hn=2)); face(k, (0, "happy"), (a, "grin"), (b + 0.3, "neutral"), (c, "shock")); face(w, (0, "sparkle"), (a, "love"), (b, "joy"), (c, "laugh")); push(s, (5.6, 11.6, 5.0, 7.2, -0.6, 4.0, 40), 1.4)


@shot("snack_kitchen")
def o_bag(s):
    k = kubo(s, 8.8, -1.1, 40); w = kubo(s, 6.0, -1.1, 20, "mom_day", "w"); u = 0.75; ky(k, 0, **IDLE); pop(k, u + 0.1, IDLE, dict(la_s=120, ra_s=120, la_r=26, ra_r=26, la_b=88, ra_b=88, tp=-10), k=1.6); q = dict(IDLE, ra_s=70, ra_r=30, ra_b=10); ky(w, 0, **IDLE); pop(w, 0.35, IDLE, q); face(k, (0, "worried"), (u + 0.1, "scream")); face(w, (0, "joy")); s.stage_data["up"] = u; cam(s, (0, 5.0, 11.4, 4.9, 6.2, 0, 4.0, 40), (u, 4.8, 11.0, 4.9, 5.8, 0, 4.0, 39), (u + 0.18, 4.3, 9.2, 5.0, 5.4, 0.4, 4.4, 38), ("1", 4.2, 8.8, 5.0, 5.4, 0.4, 4.4, 38)); shake(s, [u + 0.05], 0.3)


@shot("snack_kitchen")
def o_end(s):
    """Peaches rain onto the table. He stares at us. The camera backs away while the fish sings."""
    k = kubo(s, 8.8, -1.1, 10); w = kubo(s, 6.0, -1.1, 0, "mom_day", "w"); c = max(0.25, sync(s, 94) - 0.3); ky(w, 0, **IDLE); up = dict(la_s=140, ra_s=140, la_r=30, ra_r=30, la_b=20, ra_b=20, tp=-5); pop(w, c, IDLE, up); e = s.duration; ky(k, 0, **dict(IDLE, ht=30)); ky(k, c + 2.2, **dict(IDLE, ht=30)); ky(k, c + 2.6, **dict(IDLE, ht=0, hn=2))
    t = c + 1.2; i = 0
    while t < e: ky(w, t, **dict(up, tr=5 * (-1) ** i, hl=8 * (-1) ** i)); ky(k, t, **dict(IDLE, ht=30 if t < c + 2.2 else 0, hn=2 + 4 * (i % 2) * (t > c + 5))); t += 0.45; i += 1
    face(k, (0, "scream"), (c + 0.6, "shock"), (c + 2.5, "blank")); face(w, (0, "joy"), (c, "laugh"), (c + 3, "joy")); s.stage_data["cans"] = c + 0.35; cam(s, (0, 6.0, 11.8, 5.0, 6.9, 0, 4.0, 40), (c + 2.4, 5.6, 11.4, 5.0, 6.8, 0, 4.0, 39), ("1", 4.6, 12.5, 5.5, 6.2, 0, 4.2, 50))


@shot("promo")
def o_sub(s):
    """No words: the LIMIT trick, played on the viewer. Right side of the picture stays free for the end screen."""
    k = kubo(s, -2.0, -0.4, 0); m = boss(s, 7.9, -0.9, -8); r, p = 1.75, 3.1; walk(k, 0, 1.45, -9.5, 0.6, -2.0, -0.4, None, 2.3, 32, -90); k.key(1.4, {"root.yaw": -90}); k.key(1.65, {"root.yaw": -112}); k.key(2.35, {"root.yaw": -112}); k.key(2.6, {"root.yaw": -14})
    up = dict(IDLE, ht=-20, tp=-4); ky(k, 1.5, **IDLE); pop(k, r, IDLE, up); ky(k, 2.4, **up); re = dict(IDLE, ra_s=20, ra_r=118, ra_b=8, tr=-6, hn=4); hit = dict(IDLE, ra_s=30, ra_r=70, ra_b=4, tr=10, hn=8, sq=-0.05); ky(k, p - 0.35, **IDLE); ky(k, p - 0.12, **re); ky(k, p, "in", **hit); ky(k, p + 0.22, **hit); yes = dict(la_s=8, ra_s=8, la_r=152, ra_r=152, la_b=10, ra_b=10, tp=-6); pop(k, p + 0.45, hit, yes, k=1.4)
    face(k, (0, "neutral"), (r, "shock"), (2.4, "smug"), (p + 0.1, "joy"), (p + 0.45, "laugh")); w = dict(IDLE, la_s=10, la_r=130, la_b=14); t = p + 0.95; i = 0; e = s.duration
    while t < e + 0.3: ky(k, t, **(dict(yes, sq=-0.04 if i % 2 else 0.03, tr=3 * (-1) ** i) if t < p + 2.3 else dict(w, la_r=122 + 32 * (i % 2), tr=2 * (-1) ** i, sq=-0.02 * (i % 2)))); t += 0.36; i += 1
    k.face(p + 2.4, "happy"); g = dict(HIPS, tp=-4); ky(m, 0, **HIPS); face(m, (0, "smug"), (p + 0.2, "laugh"), (p + 2.6, "happy")); pop(m, p + 0.3, HIPS, dict(la_s=8, ra_s=8, la_r=140, ra_r=140, la_b=14, ra_b=14, tp=-6), k=1.3); t = p + 1.0; i = 0
    while t < e + 0.3: ky(m, t, **(dict(la_s=8, ra_s=8, la_r=134 + 14 * (i % 2), ra_r=134 + 14 * ((i + 1) % 2), la_b=14, ra_b=14, tp=-5) if t < p + 2.2 else dict(g, hl=5 * (-1) ** (i // 2), sq=-0.015 * (i % 2)))); t += 0.40; i += 1
    s.stage_data["press"] = p; cam(s, (0, 0.2, 17.0, 5.4, 1.0, -1, 4.6, 46), (1.6, 0.8, 15.4, 5.4, 1.9, -1, 4.8, 45), (3.4, 0.8, 14.6, 5.3, 2.0, -1, 4.7, 45), ("1", 0.2, 16.4, 5.4, 0.4, -1, 4.7, 47))


@shot("aisle1")
def i_open(s):
    """First frame of the video: a supermarket, both shelves, and Kubo with a cart."""
    k = kubo(s, 0, 2.6, 90); walk(k, 0, s.duration, 7.5, 2.7, 3.4, 2.7, PUSH, 2.4, 30, 90, stop=False); face(k, (0, "happy")); track(s, k); cam(s, (0, -8.6, 3.9, 4.6, 4.0, 2.2, 3.9, 62), ("1", -7.0, 3.8, 4.5, 3.0, 2.3, 3.8, 60))


@shot("peaches")
def cover(s):
    """Thumbnail: he hugs his bargain, the manager behind him knows better."""
    k = kubo(s, -1.9, 5.0, 12); ky(k, 0, **dict(CARRY, tp=-4, hl=6)); face(k, (0, "epic")); m = boss(s, 1.6, 3.7, 16); ky(m, 0, **dict(HIPS, tp=6, hl=10)); face(m, (0, "grin")); s.blur = 0.0
    cam(s, (0, 0.9, 15.2, 5.3, 1.35, 5.0, 4.9, 33.5))


@shot("void")
def trap(s):
    """Second thumbnail: a price tag as bait on a giant mousetrap."""
    k = kubo(s, -2.25, -0.1, -32); ky(k, 0, **dict(IDLE, tp=9, hn=-2, hl=-7, ht=12, ra_s=64, ra_r=0, ra_b=0, la_s=20, la_r=14, la_b=20)); face(k, (0, "epic_l"))
    m = boss(s, 1.32, -2.3, 14); ky(m, 0, **dict(HOLD, la_s=58, ra_s=58, la_b=40, ra_b=40, tp=12, hn=6, hl=6)); face(m, (0, "grin")); s.blur = 0.0
    cam(s, (0, 0.1, 9.7, 5.7, 0.05, 0.0, 3.45, 32))


@shot("void")
def save(s):
    """Third thumbnail: $47 receipt against $17 receipt."""
    k = kubo(s, 0, 0, 0); ky(k, 0, tp=-2, hn=2, hl=-5, ht=-8, la_s=38, ra_s=38, la_b=26, ra_b=26, la_r=74, ra_r=74); face(k, (0, "epic")); s.blur = 0.0
    cam(s, (0, 0.0, 11.6, 4.1, 0.0, 0.0, 3.86, 28))


SPR = {"cover": 0.25, "trap": 1 / 12, "save": 1 / 12}


def build():
    n = os.environ["SHOT"]; f = 24 if n in FPS24 else 12; s = anim.Scene("mk_" + n, X.dur(n) if n in X.T else SPR[n], ZONE[n] if ZONE[n][:5] == "snack" else "mk_" + ZONE[n]); s.fps_ = f; s.t0 = X.start(n) if n in X.T else 0; s.look = CURB if ZONE[n] == "curb" else HOME if ZONE[n] == "snack_kitchen" else LOOK
    s.stage = os.path.join(HERE, "stage.py"); s.stage_data = {"shot": n}; s.blur = 0.22; FN[n](s); return s


def sprite(order, who, name, x, fov=30, tz=2.75):
    def f(s):
        if who:
            a = actor(s, "k" if who[:4] == "kubo" else "m", who); a.spring = {}; s.stage_data["order"] = [o[0] for o in order]
            for i, (n, fc, yw, p) in enumerate(order):
                t = i / 12
                for u in (t - 0.02 if i else 0, t + 0.05): a.key(max(0, u), pose(**p)); a.key(max(0, u), {"root.yaw": yw})
                a.face(max(0, t - 0.02), fc)
        else: s.stage_data["order"] = order
        cam(s, (0, 0.0, x, tz + 0.5, 0, 0, tz, fov)); s.blur = 0.0
    f.__name__ = name; ZONE[name] = "void"; FN[name] = f; SPR[name] = len(order) / 12


SPR = globals().get("SPR", {})
def wk(i):
    q = [(30, 0, 0), (12, 0, 46), (-30, 0, 0), (-12, 46, 0)][i]; return dict(ll_s=q[0], rl_s=-q[0], ll_b=q[1], rl_b=q[2], tp=5, la_s=-q[0] * 0.8, ra_s=q[0] * 0.8, la_b=16, ra_b=16)
KP = [("stand", "neutral", 0, IDLE), ("happy", "joy", 0, dict(IDLE, tp=-3)), ("cheer", "laugh", 0, dict(la_s=150, ra_s=150, la_r=28, ra_r=28, la_b=14, ra_b=14, tp=-6)), ("think", "sus", 12, dict(IDLE, la_s=40, la_b=70, la_t=30, ra_s=60, ra_b=112, ra_t=24, hn=5)), ("sad", "sad", 0, dict(IDLE, tp=8, hn=14)), ("shock", "shock", 0, dict(la_s=50, ra_s=50, la_r=40, ra_r=40, la_b=50, ra_b=50, tp=-9)), ("smug", "smug", -8, dict(HIPS, tp=-4)), ("shrug", "worried", 0, dict(la_s=46, ra_s=46, la_r=44, ra_r=44, la_b=70, ra_b=70, hl=10)), ("look", "sus", 40, dict(IDLE, ra_s=66, ra_b=34, tp=12, hn=8)), ("pointR", "grin", 0, dict(IDLE, la_s=88, la_r=72, la_b=2, tp=-2)), ("pointL", "grin", 0, dict(IDLE, ra_s=88, ra_r=72, ra_b=2, tp=-2)), ("up", "sparkle", 0, dict(IDLE, tp=-12, hn=-22)), ("dizzy", "dizzy", 0, dict(IDLE, tr=8, hl=14))] + [("walk%d" % i, "smug", 74, wk(i)) for i in range(4)] + [("sit", "worried", 0, dict(SITC, la_s=30, ra_s=30, la_b=60, ra_b=60, tp=8)), ("write", "happy", 24, dict(IDLE, ra_s=60, ra_b=60, la_s=50, la_b=70, tp=12, hn=16)), ("flat", "blank", 0, IDLE)]
MP = [("stand", "happy", 0, IDLE), ("proud", "joy", 0, dict(HIPS, tp=-5)), ("evil", "evil", 0, dict(HUG, tp=8)), ("wave", "grin", 0, dict(HIPS, ra_s=130, ra_r=34, ra_b=24)), ("shock", "shock", 0, dict(la_s=50, ra_s=50, la_r=40, ra_r=40, la_b=50, ra_b=50, tp=-9)), ("pointL", "smug", 0, dict(IDLE, ra_s=88, ra_r=72, ra_b=2, tp=-2)), ("sad", "worried", 0, dict(IDLE, tp=8, hn=12))]
IT = ["sprinkles", "flour_gold", "flour_plain", "sugar", "eggs", "butter", "milk", "can", "cereal", "thin", "choc", "gum", "cookies", "crackers", "cart", "basket", "fish", "fish2", "cake", "bunny", "coin"]
sprite(KP, "kubo_k", "sp_kubo", 13.0); sprite(MP, "morris", "sp_morris", 13.0); sprite(IT, None, "sp_items", 8.0, 24, 1.3)
REF = lambda f: [("front", f, 0, IDLE), ("side", f, 38, IDLE), ("back", f, 180, IDLE)]      # kapak için karakter referansları
sprite(REF("epic"), "kubo_k", "ref_kubo", 13.0, 29, 2.75); sprite(REF("grin"), "morris", "ref_morris", 13.0, 29, 2.75)
PP = [("epic", "epic", 8, dict(IDLE)), ("grin", "grin", 8, dict(IDLE))]
sprite(PP, "kubo_k", "pp_kubo", 12.0, 17.5, 3.95)                      # kanal profil resmi: videodaki model, kafa ve gövde (oran değiştirme)
if __name__ == "__main__":
    print(" ".join(n for n in X.ORDER if n[:2] != "d_" and n not in FN) or "eksik yok"); print(len(FN), "çekim yazıldı"); print("sprites", " ".join(SPR))
