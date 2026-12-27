"""Getting a snack at 3 AM: hand-keyed, wordless. SHOT=<name> python bounce/run.py story.py ...
Seconds are local to each shot; ORDER is the running order. +x is screen left, yaw 90 walks to screen right."""
import math, os, random, sys
B = os.path.expanduser("~/town-story-engine/bounce")
sys.path[:0] = [os.path.join(B, "core")]
import anim  # noqa: E402
LK = {"base": "hall_night", "ambient": {"color": "#7f8fd8", "strength": 0.42}, "exposure": 0.38, "dof": [[16.0, 0.8], [10.0, 3.0], [5.5, 5.0]]}
ORDER = [("bed_a", 1.95), ("hall_a1", 1.35), ("hall_a2", 2.35), ("pantry_a", 1.6), ("kitchen_a", 1.9),
         ("bed_b", 1.35), ("hall_b1", 2.05), ("hall_brick", 2.15), ("hall_plank", 2.3), ("pantry_b", 1.35), ("kitchen_b1", 2.2), ("kitchen_b2", 2.35), ("chip_close", 0.95), ("street", 1.9), ("finale", 3.55), ("family", 1.9)]
SETS = dict(bed="snack_bed", hall="snack_hall", pantry="snack_kitchen", kitchen="snack_kitchen", chip="snack_kitchen", street="snack_street", finale="snack_kitchen", family="snack_kitchen")
Z = {c: 0.0 for c in anim.ALL if c not in ("root.x", "root.y", "root.yaw", "root.ground", "root.pivot", "root.z")}


def pose(**k):
    """Full pose: everything not named goes to 0. la ra ll rl + _s swing _r raise _t twist _b bend; tp tr tw hn ht hl sq hs."""
    m = dict(la="larm", ra="rarm", ll="lleg", rl="rleg"); c = dict(s="swing", r="raise", t="twist", b="bend"); d = dict(Z)
    short = dict(tp="torso.pitch", tr="torso.roll", tw="torso.twist", hn="head.nod", ht="head.turn", hl="head.tilt", sq="root.squash", hs="head.squash")
    for a, v in k.items():
        d[short.get(a) or (m[a[:2]] + "." + c[a[3]])] = v
    return d


def quake(cam, ts, amp=0.5, dur=0.34, seed=1):
    r = random.Random(seed); N = [(r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-1, 1)) for _ in range(400)]
    def fn(t):
        o = [0, 0, 0]
        for q in ts:
            u = t - q
            if 0 <= u < dur:
                k = amp * (1 - u / dur) ** 1.6; n = N[int(t * 24) % 400]; o = [o[0] + n[0] * k * 0.7, o[1] + n[1] * k - (k if u < 0.05 else 0), o[2] + n[2] * k * 3.2]
        return dict(tx=o[0], tz=o[1], roll=o[2])
    cam.layer(fn)


def breathe(a, amp=1.0, f=0.9):
    a.layer(lambda s, t: {"root.squash": 0.012 * amp * math.sin(t * 6.28 * f), "torso.pitch": 0.8 * amp * math.sin(t * 6.28 * f + 1), "head.nod": 0.9 * amp * math.sin(t * 6.28 * f + 2)})


def tremble(a, t0, t1, amp=2.0, chans=("head.tilt", "torso.roll", "larm.raise", "rarm.raise", "lleg.swing")):
    def fn(s, t):
        if not t0 <= t < t1:
            return {}
        k = amp * min(1, (t - t0) / 0.15 + 0.3); return {c: k * math.sin(t * (70 + 9 * i) + i * 1.7) * (0.6 if c.startswith("torso") else 1) for i, c in enumerate(chans)}
    a.layer(fn)


def stomp(a, t, k=1.0):
    """Squash on a loud contact, stretch right after."""
    a.key(t - 0.05, {"root.squash": 0.06 * k}); a.key(t + 0.035, {"root.squash": -0.17 * k}, "out"); a.key(t + 0.17, {"root.squash": 0.07 * k}); a.key(t + 0.3, {"root.squash": 0.0})


def cam(s, keys):
    s.cam = anim.PathCamera(keys); return s.cam


def actor(s, *a, **k):
    x = s.actor(*a, **k); x.lag = dict.fromkeys(x.lag, 0.0); return x


def faces(a, *fs):
    for t, f in fs:
        a.face(max(0, t), "snk_" + f)


# ================================================================== A: how I think I look
def bed_a(s):
    k = actor(s, "k", "kubo_k", x=1.75, y=-2.2, yaw=90)
    k.key(0, {"root.pivot": 1, "root.z": 1.95}); lie = pose(tp=-90, la_r=6, ra_r=6); k.key(0, lie); k.key(0.62, lie)
    st = dict(ll_s=90, rl_s=90, la_r=6, ra_r=6); k.key(0.80, pose(tp=8, ht=-50, la_s=14, ra_s=14, sq=0.12, **st), "out"); k.key(1.0, pose(tp=0, ht=-52, la_s=10, ra_s=10, **st)); k.key(1.38, pose(tp=-4, ht=-56, hl=-8, la_s=10, ra_s=10, **st))
    k.key(1.50, pose(tp=24, ht=-46, ll_s=92, rl_s=92, la_s=-50, ra_s=-50, la_b=40, ra_b=40, sq=-0.14)); k.key(1.60, pose(tp=-10, ll_s=70, rl_s=70, ll_b=80, rl_b=80, la_s=60, ra_s=60, la_b=70, ra_b=70, sq=0.16), "out"); k.key(1.95, pose(ll_s=60, rl_s=60, ll_b=110, rl_b=110, la_s=60, ra_s=60, la_b=90, ra_b=90))
    for t, x, y, z, w, g in ((0, 1.75, -2.2, 1.95, 90, 1), (1.50, 1.75, -2.2, 1.95, 90, 1), (1.62, 1.1, -1.5, 4.3, 190, 0), (1.78, -1.4, 0.6, 5.4, 420, 0), (1.95, -5.4, 2.6, 3.2, 640, 0)):
        k.key(t, {"root.x": x, "root.y": y, "root.z": z if g else z - 1.2, "root.yaw": w, "root.ground": g}, "linear")
    k.nospring(["root", "torso", "legs", "arms"], 1.5, 3)
    k.layer(lambda a, t: {"torso.roll": 2.2 * math.sin(t * 75) * (0.12 < t < 0.5), "root.z": 0.05 * abs(math.sin(t * 60)) * (0.12 < t < 0.5)})      # stomach growl
    faces(k, (0, "awake"), (0.30, "awake_l"), (0.46, "awake_r"), (0.60, "awake"), (0.80, "cool"), (1.12, "wink"), (1.36, "cool"))
    s.cam = anim.PathCamera([[0, 2.9, -0.36, 9.6, 2.9, -0.91, 2.9, 67, 90], [0.62, 2.95, -0.36, 9.4, 2.95, -0.91, 2.9, 65.5, 90]])
    c2 = anim.PathCamera([[0.62, 1.2, 7.6, 4.9, 1.9, -2.2, 3.8, 45, 0], [0.86, 1.0, 7.0, 4.9, 1.6, -2.0, 4.1, 43, 0], [1.5, 0.9, 6.7, 4.8, 1.5, -2.0, 4.1, 42, 0], [1.95, 0.0, 7.6, 4.7, -0.9, 0, 4.2, 48, -4]]); s.cuts.append((0.62, c2))


def hall_a1(s):
    X = 9.0; k = actor(s, "k", "kubo_k", x=X - 0.2, y=-5.6, yaw=20)
    k.key(0, pose(tr=16, hl=8, ht=-8, la_s=20, ra_s=-20, la_b=30)); k.key(0.16, pose(tr=22, hl=10, ht=-30, la_s=30, ra_s=-20, la_b=40)); k.key(0.32, pose(tr=22, hl=10, ht=30, la_s=30, ra_s=-20, la_b=40)); k.key(0.44, pose(tp=30, sq=-0.16, ll_s=40, rl_s=40, ll_b=70, rl_b=70, la_s=-60, ra_s=-60))
    ball = pose(ll_s=105, rl_s=105, ll_b=125, rl_b=125, la_s=75, ra_s=75, la_b=95, ra_b=95, hn=35); ball.pop("torso.pitch"); k.key(0.60, ball); k.key(0.98, ball)
    ninja = dict(tp=26, hn=-20, ht=-30, ll_s=92, ll_b=96, rl_s=-28, rl_b=70, la_s=30, la_b=100, ra_s=-55, ra_b=20); k.key(1.10, pose(sq=-0.06, **ninja), "out"); k.key(1.35, pose(**dict(ninja, ht=-36)))
    k.key(0.98, {"torso.pitch": 386}, "smooth"); k.key(0.981, {"torso.pitch": 26}, "linear"); k.nospring(["torso", "root"], 0.42, 1.1)
    for t, x, y, z, w in ((0, X - 0.2, -5.5, 0, 20), (0.42, X - 0.2, -5.0, 0, 30), (0.52, X - 0.6, -3.9, 0.5, 60), (0.74, 6.6, 0.0, 2.0, 88), (0.92, 4.8, 0.9, 0.0, 90), (1.12, 3.2, 1.0, 0, 72), (1.35, 2.9, 1.0, 0, 70)):
        k.key(t, {"root.x": x, "root.y": y, "root.z": z, "root.yaw": w}, "linear" if t < 1.1 else "out")
    faces(k, (0, "cool_l"), (0.2, "cool_r"), (0.36, "cool"), (1.0, "cool_r"))
    cam(s, [[0, 6.6, 7.6, 3.4, 8.6, -4, 4.2, 46, 2], [0.45, 6.3, 7.8, 3.2, 8.3, -3.6, 3.9, 47, 2], [0.8, 4.8, 9.6, 2.6, 6.2, 0, 2.6, 50, -2], [1.12, 3.0, 9.3, 2.3, 3.6, 0.6, 2.4, 47, -2], [1.35, 2.7, 8.9, 2.3, 3.3, 0.6, 2.4, 46, -2]])


def hall_a2(s):
    k = actor(s, "k", "kubo_k", x=5.0, y=0.9, yaw=78); T1 = 0.62; n = 9                            # ninja run
    for i in range(n + 1):
        up = i % 2; k.key(T1 * i / n, pose(tp=34, hn=-26, ht=-24, la_s=-88, ra_s=-88, la_r=16, ra_r=16, ll_s=58 if up else -46, rl_s=-46 if up else 58, ll_b=40 if up else 74, rl_b=74 if up else 40), "linear")
    for t, p in ((0.80, dict(tp=-6, ht=20, hn=4, ll_s=24, rl_s=-18, la_s=40, ra_s=40, la_b=80, ra_b=80)), (0.96, dict(tp=10, ht=20, ll_s=60, ll_b=95, la_s=44, ra_s=50, la_b=95, ra_b=85)), (1.10, dict(tp=8, ht=16, ll_s=26, rl_s=-24, rl_b=20, la_s=50, ra_s=44, la_b=85, ra_b=95)), (1.22, dict(tp=26, ht=-20, sq=-0.18, ll_s=52, rl_s=40, ll_b=92, rl_b=80, la_s=-70, ra_s=-70, la_b=10, ra_b=10))):
        k.key(t, pose(**p))
    tuck = pose(ll_s=100, rl_s=100, ll_b=115, rl_b=115, la_s=60, ra_s=60, la_b=100, ra_b=100, hn=30); star = pose(ll_r=16, rl_r=16, la_r=88, ra_r=88, ll_b=14, rl_b=14, hn=-10); tuck.pop("torso.pitch"); star.pop("torso.pitch")
    k.key(1.40, tuck, "out"); k.key(1.62, star); k.key(1.80, tuck); land = dict(tp=36, hn=-34, ht=-26, ll_s=96, ll_b=100, rl_s=-20, rl_b=84, la_s=64, ra_s=-120, ra_r=22, sq=-0.08); k.key(1.94, pose(**land), "out"); k.key(2.35, pose(**land))
    k.key(1.26, {"torso.pitch": 20}); k.key(1.88, {"torso.pitch": 386}, "smooth"); k.key(1.881, {"torso.pitch": 26}, "linear"); k.nospring(["torso", "root"], 1.24, 1.93)
    for t, x, z, w in ((0, 5.2, 0, 78), (T1, -1.0, 0, 74), (0.76, -1.6, 0, 40), (1.22, -3.5, 0, 74), (1.58, -6.5, 3.5, 84), (1.94, -9.6, 0, 70), (2.35, -9.7, 0, 68)):
        k.key(t, {"root.x": x, "root.y": 0.9, "root.yaw": w}, "linear"); k.key(t, {"root.z": z}, {1.58: "out", 1.94: "in"}.get(t, "linear"))
    faces(k, (0, "cool_r"), (1.2, "cool"), (1.94, "cool_r"), (2.12, "cool"))
    cam(s, [[0, 3.4, 10.8, 3.0, 4.7, 0, 3.0, 48, -3], [0.55, -0.2, 10.4, 3.2, 0.1, 0, 3.2, 47, -2], [0.95, -2.0, 9.6, 3.6, -2.2, 0, 3.4, 45, 0], [1.24, -4.0, 9.6, 2.8, -4.0, 0, 3.2, 47, 2], [1.6, -6.3, 11.0, 1.9, -6.5, 0, 4.1, 58, 3], [1.94, -8.9, 9.6, 1.9, -9.2, 0.4, 2.7, 46, 1], [2.35, -9.0, 8.6, 1.9, -9.5, 0.6, 2.6, 43, 0]])


def pantry_a(s):
    k = actor(s, "k", "kubo_k", x=0.05, y=0.9, yaw=180); g = 1.22; s.stage_data.update(grab=g)
    k.key(0, pose(la_r=62, ra_r=62, la_s=30, ra_s=30, tp=4)); k.key(0.12, pose(la_r=62, ra_r=62, la_s=30, ra_s=30, tp=4)); k.key(0.5, pose(la_r=96, ra_r=96, la_s=-10, ra_s=-10, tp=-4, hn=-4)); k.key(0.72, pose(la_s=-10, ra_s=-10, la_r=30, ra_r=30, hl=6)); k.key(0.96, pose(tp=8, la_s=20, ra_s=30))
    k.key(1.04, pose(tp=10, la_s=96, la_t=-6, ra_s=30, ra_b=30)); k.key(g, pose(tp=14, la_s=96, la_t=-6, ra_s=92, ra_t=-16, ht=10)); k.key(1.4, pose(tp=-2, la_s=40, ra_s=60, ra_b=80, ht=6, hl=6)); k.key(1.6, pose(tp=-4, la_s=20, ra_s=56, ra_b=96, hl=8))
    for t, y in ((0, 0.9), (0.7, 0.3), (1.0, -0.7), (1.6, -0.3)):
        k.key(t, {"root.y": y})
    faces(k, (0, "cool"), (0.8, "cool_l"), (0.98, "cool_r"), (1.3, "wink")); breathe(k, 0.6)
    cam(s, [[0, 0.05, -4.78, 3.85, 0, 1, 4.3, 84, 0], [0.7, 0.05, -4.76, 3.85, 0, 1, 4.3, 82, 0], [1.6, 0.0, -4.7, 3.85, 0, 1, 4.35, 78, 0]])


def kitchen_a(s):
    k = actor(s, "k", "kubo_k", x=-2.5, y=-0.9, yaw=8); s.stage_data.update(toss=0.18, catch=0.74, shades=0.86); L = dict(tr=5, hl=6, ll_r=10, ra_r=8)
    for t, p in ((0, dict(la_s=46, la_b=70)), (0.1, dict(la_s=30, la_b=64, sq=-0.05)), (0.2, dict(la_s=74, la_b=74, hn=-14, sq=0.05)), (0.4, dict(la_s=56, la_b=64, hn=-30)), (0.66, dict(la_s=62, la_b=74, hn=-6)), (0.78, dict(la_s=40, la_b=74, sq=-0.04)), (0.95, dict(la_s=46, la_b=78)), (1.24, dict(la_s=46, la_b=78, hn=6)), (1.34, dict(la_s=46, la_b=78, hn=-10)),
                 (1.55, dict(la_s=44, la_b=78, hn=-6, ht=-14, tr=8, hl=10)), (1.9, dict(la_s=44, la_b=78, hn=-6, ht=-16, tr=8, hl=10))):
        k.key(t, pose(**dict(L, **p)))
    faces(k, (0, "cool"), (0.8, "wink"), (1.0, "cool")); breathe(k, 0.5)
    cam(s, [[0, -1.8, 8.6, 3.7, -3.3, -1.2, 4.3, 50, -3], [0.8, -1.9, 7.6, 3.9, -3.2, -1.2, 4.3, 48, -1], [1.24, -1.85, 6.4, 4.0, -2.75, -1.0, 4.35, 43, 0], [1.42, -1.95, 5.4, 4.1, -2.65, -1.0, 4.45, 41, 2], [1.9, -2.0, 5.1, 4.1, -2.65, -1.0, 4.45, 40, 3]])


# ================================================================== B: how I actually sound
def bed_b(s):
    h = 0.80; x, y = 1.0, 2.0; k = actor(s, "k", "kubo_k", x=x, y=y, yaw=62); s.stage_data.update(hit=h, fx=x - 1.1, fy=y + 0.6)
    a = dict(la_r=62, la_b=20, ra_s=-30, ra_r=24, ra_b=30, ht=-26); u = dict(la_b=30, ra_b=30, ra_s=-40, rl_s=28, ll_s=-20, ll_b=20)
    k.key(0, pose(tp=-8, rl_s=62, rl_b=70, ll_b=8, hn=24, **a)); k.key(0.45, pose(tp=-4, rl_s=50, rl_b=36, ll_b=14, hn=28, **a)); k.key(h - 0.06, pose(tp=2, rl_s=34, rl_b=10, ll_s=-14, ll_b=24, hn=26, **a)); k.key(h, pose(tp=6, rl_s=30, rl_b=6, ll_s=-20, ll_b=26, hn=22, **a))
    k.key(h + 0.05, pose(tp=-8, la_r=130, ra_r=62, hn=-12, ht=-26, hs=0.25, **u)); k.key(h + 0.25, pose(la_r=118, ra_r=50, ht=-28, hs=0.06, **u)); k.key(1.35, pose(la_r=112, ra_r=46, ht=-28, **u))
    stomp(k, h, 1.1); tremble(k, 0.0, h, 1.6); tremble(k, h + 0.12, 1.4, 3.0); faces(k, (0, "panic_d"), (h, "panic"), (h + 0.28, "panic_l"), (h + 0.44, "panic"))
    c = cam(s, [[0, 0.6, 10.2, 1.5, 1.1, 1.2, 3.0, 50, -2], [h, 0.55, 9.5, 1.4, 1.0, 1.2, 2.9, 48, -2], [h + 0.1, 0.5, 9.0, 1.6, 0.9, 1.2, 3.2, 52, 3], [1.35, 0.4, 8.8, 2.0, 0.8, 1.2, 3.0, 50, 2]]); quake(c, [h], 0.95, 0.45)


def hall_b1(s):
    st = [0.22, 0.66, 1.06]; x0, dx = 4.4, 1.75; k = actor(s, "k", "kubo_k", x=x0, y=0.9, yaw=66); feet = []; A = dict(la_r=78, la_b=24, ra_s=-34, ra_r=20, ra_b=34, ht=-26)
    k.key(0, pose(tp=4, ll_s=54, ll_b=78, rl_b=6, hn=16, **A)); k.key(0, {"root.x": x0 + 0.9})
    for i, t in enumerate(st):
        L, Q = ("ll", "rl") if i % 2 == 0 else ("rl", "ll"); x = x0 - i * dx
        k.key(t, pose(**{L + "_s": 28, L + "_b": 4, Q + "_s": -24, Q + "_b": 22}, tp=6, hn=6, tr=5 if i % 2 else -5, **A), "in"); k.key(t, {"root.x": x}, "linear"); k.key(t + 0.08, pose(**{L + "_s": 26, Q + "_s": -24, Q + "_b": 22}, tp=-6, hn=-8, hs=0.14, **dict(A, la_r=112, ra_r=44, ra_s=-50))); k.key(t + 0.14, {"root.x": x - 0.1})
        if i < len(st) - 1:
            m = (t + st[i + 1]) / 2 + 0.06; k.key(m, pose(**{Q + "_s": 50, Q + "_b": 76, L + "_b": 10}, tp=2, hn=14, **A)); k.key(m, {"root.x": x - dx * 0.5})
        stomp(k, t, 0.9); feet.append([t, x - 0.75, 0.9 + (0.45 if L == "rl" else -0.45)])
    e = st[-1]; W = dict(ll_s=26, rl_s=-24, rl_b=16); k.key(e + 0.3, pose(tp=-4, ht=-26, la_r=60, la_b=60, ra_s=-10, ra_r=20, ra_b=60, **W)); k.key(e + 0.42, pose(tp=-8, ht=-22, la_s=40, ra_s=34, la_r=20, ra_r=10, la_b=110, ra_b=104, **W)); k.key(2.05, pose(tp=-8, ht=-30, la_s=42, ra_s=36, la_r=18, ra_r=10, la_b=114, ra_b=108, **W)); tremble(k, e + 0.3, 2.1, 2.6)
    for t in st:
        faces(k, (t - 0.22, "panic_d"), (t, "panic"))
    faces(k, (e + 0.4, "panic_r"), (e + 0.72, "panic")); s.stage_data.update(steps=st, falls=[st[1] + 0.02, st[2] + 0.03, 9, 9], feet=feet)
    c = cam(s, [[0, 2.8, 11.0, 2.6, 3.6, 0, 3.7, 50, 1], [0.66, 1.7, 10.7, 2.5, 2.3, 0, 3.7, 50, -1], [1.06, 0.4, 10.2, 2.4, 0.8, 0, 3.7, 50, 1], [1.45, -0.1, 9.0, 3.4, 0.1, 0, 3.8, 48, 0], [2.05, -0.2, 7.9, 3.7, 0.15, 0, 3.9, 46, 0]]); quake(c, st, 0.8, 0.34)


def hall_brick(s):
    h = 0.36; hops = [1.30, 1.56, 1.82, 2.08]; k = actor(s, "k", "kubo_k", x=-2.3, y=0.9, yaw=66); A = dict(la_r=70, la_b=30, ra_s=-34, ra_r=20, ra_b=34, ht=-24)
    k.key(0, pose(ll_s=52, ll_b=70, rl_b=8, hn=8, **A)); k.key(h - 0.08, pose(ll_s=36, ll_b=20, rl_s=-16, rl_b=20, hn=4, **A)); k.key(h, pose(ll_s=28, ll_b=4, rl_s=-24, rl_b=20, **A), "in"); k.key(0, {"root.x": -2.0}); k.key(h, {"root.x": -2.75}, "linear")
    k.key(0.52, pose(ll_s=24, rl_s=-20, rl_b=16, ht=-44, la_r=100, ra_r=54, ra_s=-20, la_b=20, ra_b=20, tp=-6, hs=0.32, sq=0.10), "out"); k.key(0.72, pose(ll_s=20, rl_s=-14, ht=-50, tp=4, hs=-0.10, sq=-0.10, la_s=20, ra_s=20, la_r=30, ra_r=30, la_b=60, ra_b=60)); k.key(1.10, pose(ll_s=20, rl_s=-14, ht=-50, tp=8, hs=-0.16, sq=-0.14, la_s=24, ra_s=24, la_r=24, ra_r=24, la_b=70, ra_b=70))
    g = dict(ll_s=88, ll_b=110, la_s=52, la_b=30, ht=-28, tp=-4); k.key(1.18, pose(ra_r=70, ra_s=-30, ra_b=30, hs=0.36, hn=-16, sq=0.16, **g), "out")
    for i, t in enumerate(hops):
        k.key(t, pose(rl_b=16, ra_r=36, ra_s=-20, ra_b=40, hs=0.12, hn=-6, sq=-0.14, **g)); k.key(t + 0.13, pose(rl_s=-8, rl_b=30, ra_r=74, ra_s=-20, ra_b=20, hs=0.3, hn=-14, sq=0.1, tr=10 if i % 2 else -10, **g), "out")
    for i, (t, z) in enumerate(((1.14, 0), (1.22, 0.9), (1.30, 0), (1.43, 1.3), (1.56, 0), (1.69, 1.3), (1.82, 0), (1.95, 1.2), (2.08, 0))):
        k.key(t, {"root.z": z}, "out" if i % 2 else "in"); k.key(t, {"root.x": -2.75 - (0.0 if t < 1.3 else 1.1 * (t - 1.2))}, "linear")
    k.key(0, {"root.yaw": 66}); k.key(1.1, {"root.yaw": 60}); k.key(1.3, {"root.yaw": 34}); k.key(2.15, {"root.yaw": 8}); tremble(k, 0.56, 1.16, 3.4); faces(k, (0, "panic"), (h + 0.02, "dead"), (0.60, "hold"), (1.16, "ouch"))
    s.stage_data.update(bx=-3.55, by=0.45, steps=hops, feet=[[t, -2.9 - 1.1 * (t - 1.2), 1.2] for t in hops])
    c1 = anim.PathCamera([[0, -3.0, 5.2, 0.9, -3.2, 0.4, 0.8, 40, 6], [0.44, -3.1, 4.6, 0.8, -3.3, 0.4, 0.7, 38, 6]]); c2 = anim.PathCamera([[0.44, -3.6, 5.6, 4.3, -2.8, 0.9, 4.3, 42, 0], [0.6, -3.6, 5.5, 4.2, -2.8, 0.9, 4.2, 43, 0], [1.14, -3.5, 4.9, 3.9, -2.8, 0.9, 3.75, 41, 0]])
    c3 = anim.PathCamera([[1.14, -2.9, 9.6, 1.7, -2.9, 0.9, 3.7, 58, -4], [2.15, -3.4, 9.0, 1.8, -3.5, 0.9, 3.7, 57, 4]]); s.cam = c1; s.cuts += [(0.44, c2), (1.14, c3)]; quake(c1, [h], 0.10, 0.1); quake(c3, hops, 0.5, 0.26)


def hall_plank(s):
    h, c, lf = 0.42, 0.98, 1.78; k = actor(s, "k", "kubo_k", x=-3.3, y=0.9, yaw=70); s.stage_data.update(hit=h, catch=c, last=lf, fx=-5.2); A = dict(la_r=74, la_b=24, ra_s=-34, ra_r=20, ra_b=34)
    k.key(0, pose(ll_s=50, ll_b=74, rl_b=8, ht=-26, hn=14, **A)); k.key(h, pose(ll_s=30, ll_b=4, rl_s=-26, rl_b=20, ht=-26, hn=10, **A), "in"); k.key(h + 0.1, pose(ll_s=28, rl_s=-24, rl_b=18, ht=-10, hn=-14, tp=-8, la_r=120, ra_r=50, ra_s=-20, hs=0.22))
    k.key(h + 0.24, pose(tp=34, ll_s=60, ll_b=80, rl_s=-10, rl_b=60, la_s=-40, ra_s=-40, ht=-10, hn=-20, sq=-0.14)); D = dict(tp=84, hn=-62, ht=-34, ll_s=-8, rl_s=8, ll_b=10, rl_b=24, la_s=172, ra_s=-24, ra_r=16); k.key(h + 0.40, pose(sq=0.12, **D), "out"); k.key(c, pose(**D)); F = dict(D, tp=88, ht=-46)
    k.key(c + 0.16, pose(**dict(F, hn=-66))); k.key(1.45, pose(**F)); k.key(lf - 0.1, pose(**dict(F, hn=-58))); k.key(lf + 0.04, pose(**dict(F, tp=84, hn=-74, hs=0.3, ll_s=-24, rl_s=-24))); k.key(2.3, pose(**F))
    for t, x, z in ((0, -2.7, 0), (h, -3.6, 0), (h + 0.24, -4.3, 0), (h + 0.40, -5.4, 1.4), (c, -6.9, 0.14), (c + 0.2, -7.25, 0.0), (2.3, -7.25, 0.0)):
        k.key(t, {"root.x": x, "root.y": 1.5 if t > h + 0.2 else 0.9}, "linear" if t < 1 else "out"); k.key(t, {"root.z": z}, "smooth")
    k.key(h + 0.2, {"root.yaw": 70}); k.key(h + 0.4, {"root.yaw": 74}); k.key(c + 0.3, {"root.yaw": 58}); stomp(k, h, 0.9); tremble(k, h + 0.05, h + 0.2, 3)
    faces(k, (0, "panic_d"), (h, "dead"), (h + 0.12, "panic_r"), (c, "panic"), (c + 0.26, "relief"), (lf - 0.24, "awake"), (lf, "dead"))
    v = cam(s, [[0, -3.6, 10.6, 2.0, -3.8, 0, 3.1, 54, 0], [h, -4.8, 10.8, 2.0, -5.0, 0, 3.1, 55, 0], [0.8, -7.2, 10.8, 2.0, -7.2, 0, 3.1, 55, -2], [c, -8.6, 10.6, 1.9, -8.5, 0.6, 2.4, 50, 0], [1.45, -8.8, 9.6, 1.8, -8.6, 0.8, 2.2, 46, 0], [2.3, -8.4, 10.4, 2.0, -8.1, 0.4, 2.9, 51, 0]]); quake(v, [h, lf], 0.8, 0.34); quake(v, [c], 0.3, 0.2)


def pantry_b(s):
    go, g = 1.12, 0.98; k = actor(s, "k", "kubo_k", x=0.05, y=0.7, yaw=180); s.stage_data.update(go=go, grab=g)
    for t, p in ((0, dict(la_r=52, ra_r=52, la_s=40, ra_s=40, tp=8, hn=4)), (0.78, dict(la_r=90, ra_r=90, tp=-2, hs=-0.08)), (0.86, dict(tp=10, ra_s=60, la_s=10, ra_r=10, la_r=14)), (g, dict(tp=14, ra_s=92, ra_t=-16, la_s=10, la_r=14, ht=8)), (1.10, dict(ra_s=60, ra_b=60, la_s=30, la_r=20)), (1.2, dict(tp=-10, ra_s=56, ra_b=80, la_s=100, la_r=20, hn=-20, hs=0.3)), (1.35, dict(tp=-14, ra_s=56, ra_b=80, la_s=120, la_r=20, hn=-24, hs=0.3))):
        k.key(t, pose(**p))
    for t, y in ((0, 0.8), (0.8, 0.2), (g, -0.7), (1.35, 0.1)):
        k.key(t, {"root.y": y})
    tremble(k, 0.05, 0.80, 3.2); tremble(k, g + 0.05, go, 2.4); faces(k, (0, "hold"), (0.42, "panic_l"), (0.58, "panic_r"), (0.76, "panic"), (g, "panic_l"), (go - 0.04, "dead"), (go + 0.1, "ouch"))
    c = cam(s, [[0, 0.05, -4.78, 3.85, 0, 1, 4.3, 84, 0], [0.8, 0.05, -4.76, 3.85, 0, 1, 4.3, 80, 0], [1.35, 0.0, -4.7, 3.85, 0, 1, 4.35, 80, 0]]); quake(c, [0.1, 0.24, 0.38, 0.52, 0.66], 0.06, 0.2); quake(c, [go], 0.2, 0.3)


def kitchen_b1(s):
    go, hat, stop = 0.06, 0.92, 1.80; k = actor(s, "k", "kubo_k", x=0, y=0.4, yaw=172); s.stage_data.update(go=go, hat=hat, spin=0.98, stop=stop, lid=[1.35, 3.0]); G = dict(la_s=48, la_b=88); S = dict(G, ll_s=88, rl_s=88, ll_r=14, rl_r=14)
    for t, p, e in ((0, dict(G, tp=-10, ra_s=120, ra_r=20, hn=-20), "smooth"), (0.22, dict(G, tp=-18, ra_s=150, ra_r=40, ll_s=20, rl_s=-10), "smooth"), (0.36, dict(G, tp=24, hn=20, ra_s=100, ra_b=80, ll_s=40, rl_s=20, ll_b=60, rl_b=50, sq=-0.1), "smooth"), (0.62, dict(S, tp=20, hn=20, ra_s=40, ra_b=90, sq=-0.2), "in"), (0.8, dict(S, tp=4, hn=4, ra_s=20, ra_b=30, sq=0.06), "smooth"), (hat, dict(S, hn=-4, ra_s=16, ra_b=20), "smooth"),
                    (hat + 0.04, dict(S, tp=10, hn=14, ra_s=30, ra_b=30, sq=-0.2, hs=-0.22), "out"), (hat + 0.24, dict(S, ra_s=14, ra_b=20, sq=0.03), "smooth"), (1.5, dict(S, hn=6, ht=-20, ra_s=14, ra_b=20), "smooth"), (1.68, dict(S, tp=-6, hn=8, ht=-22, ra_s=-20, ra_b=10, ll_s=124, ll_r=26), "smooth"), (stop, dict(S, tp=8, hn=8, ht=-22, ra_s=20, ra_b=20, ll_s=86, ll_r=34), "in"), (2.2, dict(S, tp=4, ra_s=20, ra_b=20, ll_s=86, ll_r=34), "smooth")):
        k.key(t, pose(**p), e)
    for t, w, y in ((0, 172, 0.2), (0.12, 172, 0.3), (0.42, 14, 0.6), (0.62, 10, 0.7)):
        k.key(t, {"root.yaw": w, "root.y": y})
    k.nospring(["root"], 0, 3); faces(k, (0, "ouch"), (0.8, "dead"), (1.3, "dead_l"), (1.62, "panic_l"), (stop, "panic"), (stop + 0.2, "dead"))
    c = cam(s, [[0, 0.2, 11.4, 3.6, 0, -1, 4.2, 52, 0], [0.5, 0.2, 11.2, 3.2, 0, -0.6, 3.6, 50, 0], [0.95, 0.4, 10.4, 2.6, 0.2, 0, 2.6, 46, 0], [2.2, 0.6, 9.4, 2.4, 0.4, 0.4, 2.3, 43, 0]]); quake(c, [0.34, 0.46, 0.58, 0.7], 0.4, 0.3); quake(c, [hat, stop], 0.33, 0.2)


SIT = dict(ll_s=88, rl_s=88, ll_r=12, rl_r=12)


def kitchen_b2(s):
    pop, land = 0.98, 1.95; k = actor(s, "k", "kubo_k", x=0, y=0.7, yaw=6); s.stage_data.update(pop=pop, land=land); h = dict(SIT, la_s=62, ra_s=62, la_b=52, ra_b=52, la_t=20, ra_t=20); r = dict(SIT, ra_s=66, ra_b=30, ra_t=10, la_s=10, la_r=10)
    k.key(0, pose(hn=8, **h)); k.key(0.5, pose(hn=12, tp=10, hs=-0.08, sq=-0.06, **h)); k.key(pop - 0.02, pose(hn=16, tp=16, hs=-0.2, sq=-0.13, **h)); k.key(pop + 0.05, pose(tp=-24, hn=-22, hs=0.4, sq=0.12, la_r=104, ra_r=104, la_b=10, ra_b=10, ll_s=112, rl_s=112, ll_r=24, rl_r=24), "out"); k.key(pop + 0.3, pose(tp=-8, hn=-4, hs=0.04, la_r=78, ra_r=78, la_b=20, ra_b=20, **SIT))
    k.key(1.5, pose(la_r=50, ra_r=50, la_b=20, ra_b=20, **SIT)); k.key(1.68, pose(hn=-34, ht=-8, **r)); k.key(land, pose(hn=6, ht=-10, **r)); k.key(2.35, pose(hn=8, ht=-10, tp=4, **dict(r, ra_b=50))); tremble(k, 0.05, pop, 3.6, ("head.tilt", "larm.raise", "rarm.raise", "torso.roll"))
    faces(k, (0, "panic_d"), (0.55, "hold"), (pop, "ouch"), (pop + 0.26, "dead"), (1.62, "awake"), (land, "panic_d"), (land + 0.2, "awake"))
    c = cam(s, [[0, 0.5, 7.8, 3.0, 0.0, 0.7, 2.9, 42, 0], [pop, 0.2, 6.4, 2.9, 0.0, 0.7, 2.9, 38, 0], [pop + 0.12, 0.2, 9.6, 3.0, 0.0, 0.7, 3.3, 52, 0], [1.6, 0.2, 9.2, 3.0, 0, 0.7, 3.2, 47, 0], [2.35, 0.1, 7.8, 3.0, -0.1, 0.7, 2.9, 43, 0]]); quake(c, [pop], 0.9, 0.42)


def chip_close(s):
    b = 0.66; k = actor(s, "k", "kubo_k", x=0, y=0.7, yaw=0); s.stage_data.update(bite=b, y=1.45); r = dict(SIT, la_s=10, la_r=8)
    H1 = dict(ra_s=20, ra_r=40, ra_t=37, ra_b=104); H2 = dict(ra_s=47, ra_r=17, ra_t=52, ra_b=110); k.key(0, pose(hn=8, **H1, **r)); k.key(0.3, pose(hn=6, ra_s=26, ra_r=34, ra_t=42, ra_b=106, **r)); k.key(b - 0.06, pose(hs=0.12, **H2, **r)); k.key(b, pose(hn=4, hs=-0.22, **H2, **r), "in"); k.key(b + 0.1, pose(hs=0.14, **H1, **r)); k.key(0.95, pose(**H1, **r)); tremble(k, 0, b, 2.0, ("head.tilt", "rarm.raise"))
    faces(k, (0, "awake_l"), (0.24, "awake_r"), (0.44, "awake"), (b, "crunch"))
    c = cam(s, [[0, 0.1, 6.6, 3.0, 0, 0.7, 2.85, 36, 0], [b, 0.05, 5.4, 3.0, 0, 0.7, 2.95, 33, 0], [0.95, 0.05, 5.0, 3.0, 0, 0.7, 2.95, 34, 0]]); quake(c, [b], 0.35, 0.2)


def street(s):
    actor(s, "k", "kubo_k", x=0, y=70); w = [0.10, 0.62, 1.10]
    s.stage_data.update(home=2, waves=[[w[0], 7.0], [w[1], 13.0], [w[2], 22.0]], on=[[w[2] + .16, w[2] + .3, w[2] + .22], [w[1] + .1, w[1] + .24, w[2] + .1], [w[0], w[0] + .2, w[0] + .1], [w[1] + .2, w[2] + .12, w[1] + .3]])
    c = cam(s, [[0, 4.4, 17.0, 3.2, 4.6, -7, 5.4, 52, 0], [0.55, 3.8, 20.0, 3.8, 3.6, -7, 5.8, 54, 0], [1.9, 0.6, 33.0, 7.0, 0.2, -8, 7.0, 55, 0]]); quake(c, w, 0.7, 0.3)


def finale(s):
    on, g0, g1 = 0.92, 2.75, 3.3; k = actor(s, "k", "kubo_k", x=0, y=0.7); d = actor(s, "d", "kubo_dad", x=8.4, y=-1.0); m = actor(s, "m", "kubo_mom", x=6.0, y=-1.0); s.stage_data.update(click=on, give=[g0, g1])
    r = dict(SIT, la_s=10, la_r=8, ra_s=20, ra_r=40, ra_t=37, ra_b=104); k.key(0, pose(**r)); k.key(on, pose(**r)); k.key(on + 0.08, pose(hs=0.26, tp=-6, **r), "out"); k.key(on + 0.2, pose(**r)); k.key(1.34, pose(ht=-62, **r)); k.key(5, pose(ht=-60, **r))
    for t in (0.16, 0.34):                                                                        # chews once, twice, stops
        k.key(t, {"head.squash": -0.12}); k.key(t + 0.08, {"head.squash": 0.02})
    for a in (d, m):
        a.key(0, {"root.z": 1.59, "root.pivot": 1})
    sit = dict(SIT, la_s=50, ra_s=50, la_t=30, ra_t=30, ht=30, hn=2); mp = dict(sit, la_s=26, la_r=3, la_t=51, la_b=110); m.key(0, pose(**mp)); m.key(5, pose(**mp)); d.key(0, pose(**sit)); d.key(g0 - 0.3, pose(**sit)); d.key(g0, pose(**dict(sit, ra_s=56, ra_t=0, ra_b=20, tp=2))); p = dict(sit, ra_s=58, ra_b=0, ra_t=-14, tp=12); d.key(g1, pose(**p)); d.key(5, pose(**p)); d.nospring(["rarm"], g0, 5)
    faces(k, (0, "crunch"), (0.52, "awake"), (on, "panic"), (1.24, "panic_l")); faces(d, (0, "full_r"), (2.1, "full"), (2.4, "full_r"), (g0, "full_lid"), (g1 + 0.1, "full_r")); faces(m, (0, "full_r"), (2.2, "full_l"), (2.55, "full_r"))
    c1 = anim.PathCamera([[0, 0.05, 5.6, 3.0, 0, 0.7, 2.95, 36, 0], [on, 0.05, 6.2, 3.0, 0, 0.7, 2.95, 37, 0], [1.26, 0.1, 6.2, 3.0, 0, 0.7, 2.95, 37, 0], [1.46, 0.6, 6.4, 3.0, 0.6, 0.7, 3.0, 38, 0]])
    c2 = anim.PathCamera([[1.46, 7.15, 10.9, 4.3, 7.35, -0.6, 4.1, 53.5, 0], [2.55, 7.15, 10.1, 4.2, 7.35, -0.6, 4.1, 53, 0]]); c3 = anim.PathCamera([[2.55, 8.3, 8.8, 4.5, 8.5, 0, 3.9, 47, 0], [3.55, 7.9, 8.4, 4.5, 8.2, 0, 3.8, 47, 0]])
    s.cam = c1; s.cuts += [(1.46, c2), (2.55, c3)]; breathe(d, 0.4); breathe(m, 0.4, 0.8)


def family(s):
    """Busted together: three chips, one CRONCH."""
    ts = [0.5, 1.45]; k = actor(s, "k", "kubo_k", x=3.5, y=0.2, yaw=-6); d = actor(s, "d", "kubo_dad", x=8.4, y=-1.0); m = actor(s, "m", "kubo_mom", x=6.0, y=-1.0); s.stage_data.update(ts=ts)
    R1, R2 = dict(ra_s=20, ra_r=40, ra_t=37, ra_b=104), dict(ra_s=47, ra_r=17, ra_t=52, ra_b=110); L1, L2 = dict(la_s=20, la_r=40, la_t=37, la_b=104), dict(la_s=47, la_r=17, la_t=52, la_b=110)
    for a, lo, hi, rest, h in ((k, L1, L2, dict(ra_s=30, ra_r=4, ll_b=78, rl_b=78), 0), (d, R1, R2, dict(la_s=50, la_t=30), 0), (m, L1, L2, dict(ra_s=50, ra_t=30), 0)):
        a.key(0, {"root.z": 1.59, "root.pivot": 1}); b = dict(SIT, ht=h, **rest)
        a.key(0, pose(**b, **lo)); a.key(0.12, pose(**b, **lo)); t0 = 0
        for t in ts:
            a.key(t - 0.24, pose(**b, **lo)); a.key(t - 0.05, pose(hs=0.1, **b, **hi)); a.key(t, pose(hs=-0.2, hn=4, **b, **hi), "in"); a.key(t + 0.1, pose(hs=0.08, **b, **hi)); a.key(t + 0.26, pose(**b, **lo))
        for q in (0.74, 0.88, 1.02):
            a.key(q, {"head.squash": 0.0}); a.key(q + 0.05, {"head.squash": -0.07})
        a.key(1.1, {"head.squash": 0.0}); breathe(a, 0.4)
    faces(k, (0, "awake_r"), (0.34, "awake"), (0.5, "crunch"), (0.76, "full")); faces(d, (0, "full"), (0.5, "crunch"), (0.76, "full"), (1.1, "full_lid")); faces(m, (0, "full"), (0.5, "crunch"), (0.76, "full"))
    for a in (k, d, m):
        faces(a, (1.45, "crunch"), (1.7, "full"))
    c = cam(s, [[0, 5.6, 12.7, 4.9, 5.95, 0, 3.75, 61, 0], [1.9, 5.65, 12.1, 4.8, 5.95, 0, 3.75, 61, 0]]); quake(c, ts, 0.6, 0.3)


def build():
    n = os.environ["SHOT"]; s = anim.Scene("snack_" + n, round(dict(ORDER)[n] * 24) / 24, SETS[n.split("_")[0]])
    s.look = LK if n != "street" else {"base": "hall_night", "ambient": {"color": "#5a6cc0", "strength": 0.5}, "exposure": 0.1, "dof": [[60.0, 0.0], [10.0, 0.0], [5.5, 0.0]]}
    s.stage = os.path.join(B, "render", "snack_stage.py"); s.stage_data = {"shot": n}; s.blur = 0.45; globals()[n](s); return s


if __name__ == "__main__":
    print(" ".join(n for n, _ in ORDER)); print(sum(round(d * 24) for _, d in ORDER), "frames", round(sum(d for _, d in ORDER), 2), "s")
