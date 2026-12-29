"""The baby finally fell asleep: konuşmasız. Kural: bebek uyanmayacak. +x ekranın solu; yaw 90 ekranın sağına yürür."""
import importlib.util, math, os
HERE = os.path.dirname(os.path.realpath(__file__))
sp = importlib.util.spec_from_file_location("qt3", os.path.join(HERE, "..", "quiet-3am", "story.py")); Y = importlib.util.module_from_spec(sp); sp.loader.exec_module(Y)
Z, anim, pose, cam, actor, breathe, face, kick, tiptoe = Y.Z, Y.anim, Y.pose, Y.cam, Y.actor, Y.breathe, Y.face, Y.kick, Y.tiptoe
ORDER = [("cry", 2.25), ("lay", 5.0), ("duck", 4.5), ("phone", 3.75), ("dance", 6.5)]
SETS = dict(cry="nb_room", lay="nb_room", duck="nb_room", phone="nb_room", dance="nb_hall")
LK = dict(base="hall", exposure=0.0, contrast=0.12, sat=1.05, dof=[[16.0, 0.4], [10.0, 2.0], [5.5, 4.0]])
CRADLE = dict(la_s=20, ra_s=20, la_b=48, ra_b=48, la_t=40, ra_t=-40, la_r=-4, ra_r=-4)
P = lambda k: anim.PathCamera(k)  # noqa: E731


def cry(s):
    """First frame: full scream. Then the switch goes off."""
    z = 1.3; k = actor(s, "k", "kubo_k", x=0.6, y=0.6, yaw=0); s.stage_data.update(sleep=z); t = 0.0; i = 0
    while t < z: k.key(t, pose(tr=9 * (-1) ** i, tp=2, hl=-10 * (-1) ** i, hn=5, sq=-0.04 if i % 2 else 0.02, **CRADLE)); t += 0.21; i += 1
    k.key(z, pose(tr=0, hn=2, sq=0.0, **CRADLE)); k.key(z + 0.12, pose(tp=-5, hn=0, sq=0.05, **CRADLE), "out"); k.key(z + 0.35, pose(tp=0, hn=16, **CRADLE)); k.key(z + 0.6, pose(hn=16, **CRADLE)); k.key(2.0, pose(tp=-3, hn=-3, sq=0.03, **CRADLE)); k.key(2.25, pose(tp=-2, hn=-2, **CRADLE))
    face(k, (0, "worried"), (z, "shock"), (z + 0.55, "epic")); cam(s, [[0, -2.4, 9.6, 4.9, 0.8, 0, 3.6, 50, 0], [z, -2.2, 8.9, 4.7, 0.8, 0, 3.65, 48, 0], [2.25, -2.1, 8.6, 4.6, 0.8, 0, 3.7, 47, 0]])


def lay(s):
    """Down like a bomb. But the baby has the string."""
    rel, bk, tw, pk, sh = 1.15, 1.55, 2.95, 3.6, 4.35; s.stage_data.update(rel=rel, back=bk, twang=tw, peek=pk, shut=sh); k = actor(s, "k", "kubo_k", x=2.0, y=-2.2, yaw=-70); A = dict(la_s=66, ra_s=66, la_b=20, ra_b=20, la_t=16, ra_t=-16); D = dict(la_s=62, ra_s=62, la_b=4, ra_b=4, la_t=12, ra_t=-12)
    k.key(0, pose(tp=8, ht=16, **A)); k.key(rel - 0.1, pose(tp=26, ht=18, hn=-6, sq=-0.05, **D)); k.key(rel, pose(tp=26, ht=18, hn=-6, sq=-0.05, **D)); U = dict(la_s=36, ra_s=36, la_b=60, ra_b=60, la_r=42, ra_r=42); k.key(rel + 0.22, pose(tp=0, ht=24, **U)); k.key(bk, pose(tp=0, ht=30, **U))
    for i, (t, x) in enumerate(((bk + 0.35, 1.3), (bk + 0.7, 0.6), (bk + 1.05, -0.1))):                                  # backs off, the string follows
        q = dict(ll_s=-20 if i % 2 else 16, rl_s=16 if i % 2 else -20); k.key(t - 0.17, pose(tp=-4 - 5 * i, ht=26, **dict(U, **{("rl_s" if i % 2 else "ll_s"): 20, ("rl_b" if i % 2 else "ll_b"): 50}))); k.key(t, pose(tp=-6 - 6 * i, ht=26, hn=-4 * i, **dict(U, **q))); k.key(t - 0.3, {"root.x": x + 0.85}); k.key(t, {"root.x": x})
    st = dict(la_s=30, ra_s=30, la_b=60, ra_b=60, la_r=30, ra_r=30, ll_s=16, rl_s=-20); k.key(tw - 0.05, pose(tp=-20, ht=24, hn=4, sq=0.06, **st)); k.key(tw + 0.08, pose(tp=-6, ht=24, hn=0, **st)); k.key(tw + 0.15, pose(tp=-26, ht=24, hn=-34, sq=0.10, la_s=60, ra_s=60, la_r=60, ra_r=60, la_b=20, ra_b=20, ll_s=26, rl_s=-16), "out"); k.key(tw + 0.45, pose(tp=-6, ht=20, hn=0, sq=-0.04, la_s=20, ra_s=20, la_b=40, ra_b=40, ll_s=6, rl_s=-6)); k.key(5.0, pose(tp=4, ht=-8, hn=6, la_s=20, ra_s=20, la_b=60, ra_b=60))
    face(k, (0, "worried"), (rel + 0.25, "joy"), (bk + 0.75, "shock"), (tw + 0.08, "laugh"), (tw + 0.42, "shock"))
    c1 = P([[0, 6.3, 9.8, 6.6, 2.7, -2.2, 3.5, 48, 0], [bk, 6.3, 10.2, 6.6, 2.4, -2.2, 3.5, 48, 0], [tw, 6.2, 11.8, 6.4, 1.5, -2.2, 3.6, 50, 0], [pk - 0.1, 6.2, 11.8, 6.4, 1.4, -2.2, 3.6, 50, 0]]); c2 = P([[pk - 0.1, 3.7, 3.2, 6.1, 4.15, -2.8, 3.2, 38, 0], [5.0, 3.8, 2.3, 5.8, 4.15, -2.8, 3.2, 36, 0]]); s.cam = c1; s.cuts.append((pk - 0.1, c2)); kick(c1, [tw + 0.08], 0.45)


def duck(s):
    """One foot, one duck, and the longest squeak ever."""
    h, r0, r1 = 0.55, 1.95, 3.6; x0 = -2.0; k = actor(s, "k", "kubo_k", x=0, y=1.0, yaw=62); s.stage_data.update(hit=h, r0=r0, r1=r1, dx=-2.35, dy=2.15, dyaw=22); tiptoe(k, x0 + 1.4, 1.4, [0.02, h], y=1.0, yaw=62, ht=-24)
    F = dict(ll_s=-22, ll_b=22, rl_s=34, rl_b=30); k.key(h + 0.07, pose(tp=-7, ht=-24, hn=-6, sq=0.05, la_s=8, ra_s=8, la_b=30, ra_b=30, la_r=58, ra_r=58, **F), "out"); fr = dict(tp=-4, la_s=8, ra_s=8, la_b=30, ra_b=30, la_r=48, ra_r=48); k.key(h + 0.25, pose(ht=-24, **fr, **F)); k.key(r0, pose(ht=-24, **fr, **F))
    k.key(r1, pose(ht=-22, tp=-10, la_s=8, ra_s=8, la_b=24, ra_b=24, la_r=70, ra_r=70, ll_s=-12, ll_b=8, rl_s=62, rl_b=64), "linear"); k.key(r1 + 0.12, pose(ht=-20, tp=-6, sq=0.05, la_r=74, ra_r=74, ll_s=-10, rl_s=72, rl_b=84)); k.key(4.05, pose(ht=-14, tp=6, sq=-0.05, la_s=16, ra_s=16, la_b=20, ra_b=20, ll_s=-10, rl_s=20, rl_b=6)); k.key(4.5, pose(ht=-14, tp=2, la_s=10, ra_s=10, la_b=14, ra_b=14, ll_s=-10, rl_s=20, rl_b=6)); k.key(r1 + 0.15, {"root.x": x0, "root.y": 1.0}); k.key(4.05, {"root.x": x0 - 0.35, "root.y": 0.4})
    Z.tremble(k, r0, r1, 1.6); face(k, (0, "worried"), (h, "shock"), (r0, "worried"), (r1 + 0.1, "shock"), (4.0, "joy"))
    w = P([[0, -8.0, 11.4, 5.4, -0.6, -0.6, 3.5, 52, 0], [r0, -7.9, 11.1, 5.3, -0.6, -0.6, 3.5, 51, 0]]); q = P([[r0, -5.6, 9.4, 1.9, -2.3, 1.6, 1.15, 34, 0], [r1 - 0.35, -5.2, 8.3, 1.8, -2.3, 1.6, 1.2, 32, 0]]); w2 = P([[r1 - 0.35, -7.9, 11.0, 5.3, -0.7, -0.6, 3.5, 51, 0], [4.5, -7.8, 10.8, 5.2, -0.8, -0.6, 3.5, 51, 0]]); s.cam = w; s.cuts += [(r0, q), (r1 - 0.35, w2)]; kick(w, [h], 0.5)


def phone(s):
    """Mom calls. The fish answers."""
    ring, up, th, pl, cut, die = 0.3, 0.72, 1.55, 1.9, 2.1, 2.95; s.stage_data.update(ring=ring, up=up, throw=th, plop=pl, cut=cut, die=die); k = actor(s, "k", "kubo_k", x=-1.0, y=-1.0, yaw=-6)
    n = dict(la_s=8, ra_s=8, la_b=12, ra_b=12); k.key(0, pose(tp=0, ht=-4, **n)); k.key(ring, pose(tp=0, ht=-4, **n)); k.key(ring + 0.08, pose(tp=-5, hn=-6, sq=0.07, la_r=26, ra_r=26, la_b=20, ra_b=20), "out"); k.key(up - 0.12, pose(tp=6, ra_s=20, ra_b=40, la_s=-14, la_b=30)); H = dict(la_s=48, la_b=54, la_r=16, la_t=4, ra_s=40, ra_b=60, ra_r=24); k.key(up + 0.08, pose(hn=8, ht=-10, **H)); k.key(1.2, pose(hn=8, ht=-10, **H)); k.key(1.36, pose(ht=-26, tr=6, tp=-6, **dict(H, la_s=40, la_r=-10, la_b=96))); k.key(th, pose(ht=-34, tr=-10, tp=4, **dict(H, la_s=60, la_r=46, la_b=10)), "in"); k.key(th + 0.14, pose(ht=-34, tr=-12, tp=6, la_s=40, la_r=62, ra_s=20, ra_r=30)); k.key(cut, pose(ht=-34, tr=-8, la_s=30, la_r=50, ra_s=20, ra_r=26)); k.key(3.75, pose()); k.key(cut - 0.03, {"root.x": -1.0}); k.key(cut, {"root.x": 1.5}, "linear"); k.nospring(["root"], cut - 0.1, 4)
    face(k, (0, "joy"), (ring + 0.02, "shock"), (up + 0.1, "worried"), (1.25, "shock")); c1 = P([[0, -5.6, 10.6, 5.2, -0.7, -1.4, 3.7, 52, 0], [cut, -5.5, 10.2, 5.1, -1.1, -1.6, 3.8, 49, 0]]); x, y, z = -3.3, -4.0, 3.2; c2 = P([[cut, x - 0.35, y + 5.0, z + 1.15, x + 0.1, y, z + 0.92, 43, 0], [3.75, x - 0.3, y + 4.6, z + 1.1, x + 0.1, y, z + 0.92, 41, 0]]); s.cam = c1; s.cuts.append((cut, c2)); kick(c1, [ring + 0.05], 0.3)


def dance(s):
    """Silent party in the hall. Something is on his back."""
    sh, bk, fr, cl, cr = 0.9, 2.75, 4.05, 4.4, 5.6; s.stage_data.update(shut=sh, back=bk, front=fr, climb=cl, cry=cr); k = actor(s, "k", "kubo_k", x=0, y=-5.4, yaw=0)
    for i, (t, y) in enumerate(((0.0, -4.4), (0.28, -3.5), (0.56, -2.5))): k.key(t, pose(tp=8, hn=2, la_s=-30 if i else 10, ra_s=20, ra_b=80, ll_s=(24, -20, 24)[i], rl_s=(-20, 24, -20)[i], rl_b=(20, 4, 20)[i], ll_b=(4, 20, 4)[i])); k.key(t, {"root.y": y})
    k.key(sh, pose(tp=10, hn=4, sq=-0.05, la_s=-46, la_r=12, ra_s=20, ra_b=90)); k.key(sh, {"root.y": -1.9}); k.key(sh + 0.25, pose(tp=0, la_s=6, ra_s=6)); b = 0.24; t = sh + 0.5; i = 0
    while t < cl - 0.1:
        g = i % 4; a = [dict(la_s=150, ra_s=30, la_r=20, ra_b=70, tr=9), dict(la_s=60, ra_s=60, la_b=80, ra_b=80), dict(ra_s=150, la_s=30, ra_r=20, la_b=70, tr=-9), dict(la_s=60, ra_s=60, la_b=80, ra_b=80)][g]; k.key(t, pose(sq=-0.09 if i % 2 else 0.05, hl=8 * (1 if g == 0 else -1 if g == 2 else 0), hn=6 if i % 2 else -4, tw=8 * (1 if g < 2 else -1), ll_b=26 * (g == 2), ll_s=26 * (g == 2), rl_b=26 * (g == 0), rl_s=26 * (g == 0), **a)); k.key(t, {"root.x": 0.35 * (1 if g == 0 else -1 if g == 2 else 0)}); t += b; i += 1
    for t, w in ((bk - 0.02, 0), (bk + 0.30, 180), (fr - 0.30, 180), (fr, 360)): k.key(t, {"root.yaw": w})
    q = dict(la_s=40, ra_s=40, la_b=70, ra_b=70); k.key(cl, pose(tr=0, sq=0, **q)); k.key(cl + 0.45, pose(tr=5, hl=4, la_s=14, ra_s=14, la_b=24, ra_b=24)); k.key(cl + 0.62, pose(tr=4, hl=2, ht=-40, la_s=12, ra_s=12, la_b=18, ra_b=18)); k.key(cr, pose(tr=4, hl=2, ht=-42, la_s=10, ra_s=10, la_b=14, ra_b=14)); k.key(cr + 0.12, pose(tr=-3, hl=-14, ht=-6, hn=6, sq=-0.05, la_r=20, ra_r=20), "out"); k.key(6.5, pose(tr=-3, hl=-12, ht=-4, hn=8, sq=-0.04, la_r=12, ra_r=12)); k.key(cl, {"root.x": 0}); k.nospring(["root"], 0, 7)
    face(k, (0, "worried"), (sh + 0.3, "epic"), (cl + 0.45, "shock"), (cr, "worried")); c = cam(s, [[0, -1.6, 12.4, 5.4, 0, -2, 3.8, 46, 0], [bk, -1.5, 11.2, 5.2, 0, -2, 3.7, 46, 0], [fr, -1.3, 10.4, 5.1, 0, -2, 3.8, 47, 0], [cl + 0.4, -1.2, 9.0, 4.9, 0.1, -2, 4.0, 45, 0], [6.5, -1.1, 7.8, 4.8, 0.25, -2, 4.2, 44, 0]]); kick(c, [cr], 0.35)


def build():
    n = os.environ["SHOT"]; s = anim.Scene("baby_" + n, round(dict(ORDER)[n] * 24) / 24, SETS[n]); s.look = dict(LK); s.stage = os.path.join(HERE, "stage.py"); s.stage_data = {"shot": n}; s.blur = 0.25; globals()[n](s); return s


if __name__ == "__main__":
    print(" ".join(n for n, _ in ORDER)); print(sum(round(d * 24) for _, d in ORDER), "frames")
