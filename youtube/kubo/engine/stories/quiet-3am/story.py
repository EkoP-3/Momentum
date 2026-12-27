"""Trying to be quiet at 3 AM: one rule. Snoring = safe. A noise stops the snoring and everything freezes.
Kubo is small in the frame, poses are few and held, faces are the classic Roblox set. +x is screen left."""
import importlib.util, math, os
HERE = os.path.dirname(os.path.realpath(__file__))
sp = importlib.util.spec_from_file_location("snk3", os.path.join(HERE, "..", "snack-3am", "story.py")); Z = importlib.util.module_from_spec(sp); sp.loader.exec_module(Z)
anim, pose, cam, actor, breathe, LK, SIT, B = Z.anim, Z.pose, Z.cam, Z.actor, Z.breathe, Z.LK, Z.SIT, Z.B
ORDER = [("step", 3.5), ("lego", 3.75), ("pots", 4.0), ("bite", 4.0), ("reveal", 4.25), ("family", 1.75)]
SETS = dict(step="snack_hall", lego="snack_hall", pots="snack_kitchen", bite="snack_kitchen", reveal="snack_kitchen", family="snack_kitchen")
PAWS = dict(la_s=14, ra_s=14, la_b=92, ra_b=92, la_r=8, ra_r=8)                       # sneaking hands in front of the chest


def face(a, *fs):
    for t, f in fs:
        a.face(max(0, t), f)


def kick(c, ts, amp):
    Z.quake(c, ts, amp, 0.3)


def tiptoe(k, x0, dx, ts, y=0.9, yaw=72, ht=-26):
    """Slow cartoon tiptoe: knee high, hold, foot down softly. ts = landing times; first pose is already mid step."""
    prev = 0.0
    for i, t in enumerate(ts):
        L, Q = ("ll", "rl") if i % 2 == 0 else ("rl", "ll"); up = prev + (t - prev) * 0.5; x = x0 - i * dx
        k.key(up - 0.04 if i else 0, pose(**{L + "_s": 78, L + "_b": 88, Q + "_s": -8, Q + "_b": 6}, tp=12, ht=ht, hn=4, sq=0.05, **PAWS)); k.key(up + 0.08, pose(**{L + "_s": 80, L + "_b": 84, Q + "_s": -10, Q + "_b": 6}, tp=13, ht=ht, hn=4, sq=0.06, **PAWS))
        k.key(up - 0.04 if i else 0, {"root.x": x + dx * 0.62}); k.key(t, pose(**{L + "_s": 26, L + "_b": 6, Q + "_s": -26, Q + "_b": 26}, tp=8, ht=ht, hn=6, sq=-0.03, **PAWS)); k.key(t, {"root.x": x}); prev = t
    k.key(0, {"root.y": y, "root.yaw": yaw, "root.z": 0})


def step(s):
    """Sneaks past MOM & DAD. The third step is a gunshot of a floorboard."""
    b = 1.0; k = actor(s, "k", "kubo_k", x=3.6, y=0.9, yaw=58); tiptoe(k, 3.2, 1.6, [0.42, b], yaw=58, ht=-30); s.stage_data.update(hit=b, fx=1.3)
    F = dict(ll_s=-26, ll_b=26, rl_s=26, rl_b=6); k.key(b + 0.07, pose(tp=-7, ht=-26, hn=-8, sq=0.05, la_s=8, ra_s=8, la_b=30, ra_b=30, la_r=58, ra_r=58, **F), "out")
    fr = dict(tp=-4, sq=0.0, la_s=6, ra_s=6, la_b=34, ra_b=34, la_r=44, ra_r=44, **F); k.key(b + 0.2, pose(ht=-26, **fr)); k.key(1.62, pose(ht=-26, **fr)); k.key(1.86, pose(ht=-52, **fr)); k.key(2.72, pose(ht=-52, **fr))      # faces us, only the eyes go to the door
    k.key(3.0, pose(tp=10, ht=0, hn=10, sq=-0.07, la_s=20, ra_s=20, la_b=20, ra_b=20, **F)); k.key(3.5, pose(tp=6, ht=-20, hn=4, la_s=30, ra_s=30, la_b=50, ra_b=50, **F))
    face(k, (0, "worried"), (b, "shock"), (2.76, "worried"))
    c = cam(s, [[0, 1.3, 13.2, 4.3, 1.4, 0, 4.0, 50, 0], [b, 0.9, 12.9, 4.2, 0.8, 0, 4.0, 50, 0], [1.2, 0.8, 12.6, 4.2, 0.6, 0, 4.0, 49, 0], [3.5, 0.7, 12.0, 4.1, 0.5, 0, 3.9, 48, 0]]); kick(c, [b], 0.55)


def lego(s):
    """Steps on a brick and wins: not a sound. Then the picture falls."""
    h, fall = 0.75, 2.45; k = actor(s, "k", "kubo_k", x=0, y=0.9, yaw=72); tiptoe(k, -2.6, 1.6, [h]); s.stage_data.update(hit=h, fall=fall, bx=-3.6, by=0.4)
    U = dict(ll_s=84, ll_b=112, la_s=34, ra_s=34, la_b=104, ra_b=104, la_r=12, ra_r=12); k.key(h + 0.12, pose(tp=-6, ht=-40, sq=0.10, **U), "out")
    for i in range(3):                                                         # three tiny silent hops, both hands on the mouth
        t = h + 0.2 + 0.26 * i; k.key(t, pose(tp=8, ht=-46, sq=-0.09, **U)); k.key(t + 0.13, pose(tp=2, ht=-46, sq=0.05, **U)); k.key(t, {"root.z": 0}, "in"); k.key(t + 0.13, {"root.z": 0.42}, "out")
    e = h + 0.98; k.key(e, {"root.z": 0}, "in"); k.key(h, {"root.yaw": 72}); k.key(h + 0.3, {"root.yaw": 34}); st = dict(ll_s=8, rl_s=-6); k.key(e, pose(tp=8, ht=-30, sq=-0.06, **dict(U, ll_s=30, ll_b=20))); k.key(e + 0.28, pose(tp=-3, ht=-26, la_s=16, ra_s=16, la_b=16, ra_b=16, sq=0.02, **st)); k.key(fall, pose(tp=-3, ht=-26, la_s=14, ra_s=14, la_b=16, ra_b=16, **st))
    k.key(fall + 0.07, pose(tp=-6, ht=-26, hn=-8, la_s=30, ra_s=30, la_r=34, ra_r=34, la_b=40, ra_b=40, sq=0.05, **st), "out"); k.key(3.75, pose(tp=-3, ht=-26, la_s=24, ra_s=24, la_r=26, ra_r=26, la_b=40, ra_b=40, **st))
    face(k, (0, "worried"), (h, "shock"), (h + 0.14, "laugh"), (e + 0.1, "smug"), (fall, "shock"))
    c1 = anim.PathCamera([[0, -3.0, 6.6, 1.3, -3.3, 0.4, 0.9, 42, 0], [h + 0.10, -3.1, 6.1, 1.2, -3.4, 0.4, 0.8, 40, 0]]); c2 = anim.PathCamera([[h + 0.10, -3.4, 12.8, 4.2, -3.3, 0, 4.0, 50, 0], [2.2, -3.7, 12.2, 4.2, -3.7, 0, 4.0, 49, 0], [3.75, -4.0, 11.8, 4.1, -4.0, 0, 3.9, 48, 0]]); s.cam = c1; s.cuts.append((h + 0.10, c2)); kick(c2, [fall], 0.4)


def pots(s):
    """Takes the bag like a bomb expert, turns, one happy step, and everything behind lets go."""
    g, go = 0.7, 1.72; k = actor(s, "k", "kubo_k", x=0, y=-0.4, yaw=172); s.stage_data.update(grab=g, go=go, lid=[-2.3, 2.2], spin=go + 0.75, stop=go + 1.7)
    G = dict(la_s=4, la_b=14, ra_s=30, ra_b=76, la_r=7, ra_r=3); k.key(0, pose(tp=8, ra_s=60, ra_b=50, la_s=30, la_b=80)); k.key(0.45, pose(tp=13, ra_s=92, ra_t=-14, la_s=30, la_b=80)); k.key(g, pose(tp=13, ra_s=92, ra_t=-14, la_s=30, la_b=80)); k.key(1.0, pose(tp=2, **G)); k.key(1.3, pose(tp=0, hn=2, **G))
    k.key(1.5, pose(ll_s=60, ll_b=70, rl_s=-6, tp=6, sq=0.04, **G)); k.key(go, pose(ll_s=22, rl_s=-20, rl_b=16, tp=4, **G)); q = dict(ll_s=22, rl_s=-20, rl_b=16, **G); k.key(go + 0.09, pose(tp=10, hn=10, sq=-0.10, **q), "out"); k.key(go + 0.9, pose(tp=8, hn=8, sq=-0.07, **q)); k.key(go + 1.2, pose(tp=0, **q)); k.key(4.0, pose(tp=0, **q))
    for t, w, y in ((0, 172, -0.4), (g, 172, -0.7), (0.85, 172, -0.2), (1.25, 4, 0.9), (1.35, 4, 1.0), (go, 4, 2.6), (4.0, 4, 2.6)):
        k.key(t, {"root.yaw": w, "root.y": y})
    k.nospring(["root"], 0, 4); face(k, (0, "worried"), (0.95, "epic"), (go + 0.06, "laugh"), (go + 0.95, "shock"))
    c = cam(s, [[0, 0.3, 14.2, 4.4, 0, -1, 4.2, 50, 0], [1.4, 0.3, 14.0, 4.3, 0, -0.6, 4.1, 50, 0], [4.0, 0.2, 13.2, 4.0, 0, 0, 3.8, 49, 0]]); kick(c, [go + 0.32, go + 0.5], 0.3)


def bite(s):
    """The slowest bag opening in history, one chip, one crunch, and the light goes on."""
    b, on = 2.75, 3.3; tug = [0.35, 0.85, 1.3]; k = actor(s, "k", "kubo_k", x=0, y=1.6, yaw=0); s.stage_data.update(tug=tug, take=1.75, bite=b, click=on); h = dict(SIT, la_s=48, la_b=72, la_t=22)
    k.key(0, pose(hn=8, ra_s=48, ra_b=72, ra_t=22, **h))
    for t in tug:
        k.key(t - 0.05, pose(hn=8, ra_s=48, ra_b=72, ra_t=22, **h)); k.key(t + 0.07, pose(hn=4, sq=0.03, ra_s=48, ra_b=66, ra_t=14, ra_r=8, **h)); k.key(t + 0.24, pose(hn=8, ra_s=48, ra_b=70, ra_t=18, ra_r=4, **h))
    k.key(1.75, pose(hn=12, ra_s=46, ra_b=80, ra_t=30, **h)); up = dict(ra_s=47, ra_r=17, ra_t=52, ra_b=110); k.key(2.2, pose(hn=0, **dict(h, **up))); k.key(b - 0.05, pose(hn=-3, **dict(h, **up))); k.key(b, pose(hn=6, sq=-0.04, **dict(h, **up)), "in"); dn = dict(ra_s=30, ra_r=6, ra_t=20, ra_b=60); k.key(b + 0.2, pose(hn=0, **dict(h, **dn))); k.key(on, pose(hn=0, **dict(h, **dn))); k.key(on + 0.07, pose(hn=-5, sq=0.05, **dict(h, **dn)), "out"); k.key(on + 0.35, pose(ht=0, **dict(h, **dn))); k.key(on + 0.55, pose(ht=-52, **dict(h, **dn))); k.key(4.0, pose(ht=-54, **dict(h, **dn)))
    face(k, (0, "worried"), (tug[0], "laugh"), (tug[0] + .26, "worried"), (tug[1], "laugh"), (tug[1] + .26, "worried"), (tug[2], "laugh"), (tug[2] + .26, "worried"), (1.85, "evil"), (b, "neutral"), (on + 0.05, "shock"))
    c = cam(s, [[0, 0.3, 12.2, 4.0, 0, 0.8, 3.2, 47, 0], [2.4, 0.2, 10.8, 3.7, 0, 0.8, 3.1, 45, 0], [b + 0.1, 0.2, 10.4, 3.6, 0, 0.8, 3.1, 45, 0], [4.0, 0.2, 10.4, 3.6, 0, 0.8, 3.1, 46, 0]]); kick(c, [b], 0.22)


def seated(a):
    a.key(0, {"root.z": 1.59, "root.pivot": 1})


def reveal(s):
    """Nobody was asleep: the snoring was a phone."""
    c1, c2, tap = 1.25, 2.55, 3.45; d = actor(s, "d", "kubo_dad", x=8.4, y=-1.0); m = actor(s, "m", "kubo_mom", x=6.0, y=-1.0); s.stage_data.update(tap=tap); seated(d); seated(m)
    D = dict(SIT, la_s=50, la_t=30, ra_s=50, ra_t=30, ht=26, hn=2); M = dict(D, la_s=26, la_r=3, la_t=51, la_b=110); m.key(0, pose(**M)); m.key(4.25, pose(**M)); d.key(0, pose(**D)); d.key(c2 + 0.25, pose(**D)); r = dict(D, la_s=62, la_t=22, la_b=0, tp=10, hn=10, ht=0); d.key(tap - 0.08, pose(**dict(r, la_s=70))); d.key(tap, pose(**r), "in"); d.key(tap + 0.12, pose(**dict(r, la_s=68))); d.key(tap + 0.42, pose(**dict(D, ht=26))); d.key(4.25, pose(**dict(D, ht=26)))
    face(d, (0, "shock"), (0.75, "neutral"), (c2 + 0.3, "smug")); face(m, (0, "shock"), (0.75, "neutral"), (c2 + 0.5, "worried"))
    k1 = anim.PathCamera([[0, 7.1, 12.0, 4.6, 7.2, -0.4, 4.1, 50, 0], [c1, 7.1, 11.5, 4.5, 7.2, -0.4, 4.1, 50, 0]]); k2 = anim.PathCamera([[c1, 7.15, 6.0, 3.75, 7.15, 2.0, 3.2, 34, 0], [c2, 7.15, 5.5, 3.65, 7.15, 2.0, 3.2, 33, 0]]); k3 = anim.PathCamera([[c2, 7.1, 11.0, 4.5, 7.2, -0.4, 4.0, 49, 0], [4.25, 7.1, 10.5, 4.4, 7.2, -0.4, 4.0, 49, 0]]); s.cam = k1; s.cuts += [(c1, k2), (c2, k3)]; breathe(d, 0.3); breathe(m, 0.3, 0.8)


def family(s):
    t0 = 0.62; k = actor(s, "k", "kubo_k", x=3.5, y=0.2, yaw=-6); d = actor(s, "d", "kubo_dad", x=8.4, y=-1.0); m = actor(s, "m", "kubo_mom", x=6.0, y=-1.0); s.stage_data.update(ts=[t0])
    for a, p, o, rest in ((k, "la", "ra", dict(ra_s=30, ra_r=4, ll_b=78, rl_b=78)), (d, "ra", "la", dict(la_s=50, la_t=30)), (m, "la", "ra", dict(ra_s=50, ra_t=30))):
        lo, hi = {p + "_s": 20, p + "_r": 40, p + "_t": 37, p + "_b": 104}, {p + "_s": 47, p + "_r": 17, p + "_t": 52, p + "_b": 110}; b = dict(SIT, **rest); seated(a); a.key(0, pose(**b, **lo)); a.key(0.25, pose(**b, **lo)); a.key(t0 - 0.05, pose(hn=-3, **b, **hi)); a.key(t0, pose(hn=5, sq=-0.03, **b, **hi), "in"); a.key(t0 + 0.12, pose(**b, **hi)); a.key(t0 + 0.4, pose(**b, **lo)); a.key(1.75, pose(**b, **lo)); face(a, (0, "smug" if a is d else "neutral"), (t0, "laugh"), (t0 + 0.3, "joy" if a is k else "neutral")); breathe(a, 0.3)
    c = cam(s, [[0, 5.6, 12.7, 4.9, 5.95, 0, 3.75, 63, 0], [1.75, 5.65, 12.2, 4.8, 5.95, 0, 3.75, 62, 0]]); kick(c, [t0], 0.3)


def build():
    n = os.environ["SHOT"]; s = anim.Scene("quiet_" + n, round(dict(ORDER)[n] * 24) / 24, SETS[n]); s.look = dict(LK, exposure=0.45, ambient={"color": "#8494dc", "strength": 0.46})
    s.stage = os.path.join(HERE, "stage.py"); s.stage_data = {"shot": n}; s.blur = 0.3; globals()[n](s); return s


if __name__ == "__main__":
    print(" ".join(n for n, _ in ORDER)); print(sum(round(d * 24) for _, d in ORDER), "frames", round(sum(d for _, d in ORDER), 2), "s")
