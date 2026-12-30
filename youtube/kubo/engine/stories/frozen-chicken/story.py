"""Mom said take out the chicken: konuşmasız. Kural: tavuk çözülmeden anne gelmemeli. +x ekranın solu; yaw 90 ekranın sağına bakar."""
import importlib.util, math, os
HERE = os.path.dirname(os.path.realpath(__file__))
sp = importlib.util.spec_from_file_location("qt3", os.path.join(HERE, "..", "quiet-3am", "story.py")); Y = importlib.util.module_from_spec(sp); sp.loader.exec_module(Y)
Z, anim, pose, cam, actor, breathe, face, kick = Y.Z, Y.anim, Y.pose, Y.cam, Y.actor, Y.breathe, Y.face, Y.kick
ORDER = [("text", 2.75), ("freezer", 3.0), ("dry", 1.75), ("hen", 2.25), ("bonk", 2.25), ("lights", 2.0), ("behind", 2.25), ("knew", 3.75)]
LK = dict(base="hall", exposure=0.0, contrast=0.12, sat=1.08, dof=[[16.0, 0.4], [10.0, 1.8], [5.5, 3.6]])
P = lambda k: anim.PathCamera(k)  # noqa: E731
FX = -3.95
HOLD = dict(la_s=48, ra_s=48, la_b=34, ra_b=34, la_r=6, ra_r=6)


def text(s):
    """Feet up, laughing. Ding."""
    pv, dg, bk, fl = 0.75, 0.95, 1.8, 2.0; s.stage_data.update(pov=pv, ding=dg, back=bk, fly=fl); k = actor(s, "k", "kubo_k", x=6.0, y=-1.05, yaw=-6); k.key(0, {"root.z": 1.62, "root.pivot": 1})
    A = dict(ll_s=112, rl_s=106, ll_r=5, rl_r=3, ll_b=6, rl_b=10, tp=-13, ra_s=62, ra_b=66, ra_t=10, la_s=150, la_r=34, la_b=100); t = 0.0; i = 0
    while t < pv: k.key(t, pose(hn=(-8, 3)[i % 2], hl=5, sq=(0.02, -0.02)[i % 2], tr=(2, -2)[i % 2], **A)); t += 0.15; i += 1
    k.key(pv, pose(**A)); k.key(bk, pose(hn=8, **A)); k.key(fl - 0.03, pose(hn=8, **A)); J = dict(ll_s=70, rl_s=112, ll_r=24, rl_r=24, ll_b=40, rl_b=10, la_s=150, ra_s=150, la_r=34, ra_r=34, la_b=20, ra_b=20); k.key(fl + 0.14, pose(tp=-4, hn=-12, sq=0.08, **J), "out"); k.key(2.45, pose(tp=8, hn=4, sq=-0.02, **dict(J, ll_s=100, rl_s=60, la_s=120, ra_s=120))); k.key(2.75, pose(tp=10, hn=4, **dict(J, ll_s=60, rl_s=96, la_s=110, ra_s=110)))
    k.key(fl, {"root.z": 1.62}); k.key(fl + 0.24, {"root.z": 3.1}, "out"); k.key(2.75, {"root.z": 2.5}, "in"); face(k, (0, "laugh"), (dg + 0.1, "shock"), (fl, "scream"))
    c1 = P([[0, 1.7, 9.2, 5.0, 5.8, -0.2, 3.9, 46, 0], [pv, 2.0, 8.6, 4.9, 5.8, -0.2, 3.95, 45, 0]]); c2 = P([[pv, 6.0, -0.35, 4.98, 6.0, 1.3, 4.70, 58, 0], [bk, 6.0, -0.20, 4.95, 6.0, 1.3, 4.70, 58, 0]]); c3 = P([[bk, 3.0, 9.2, 5.0, 5.9, -0.6, 4.6, 46, 0], [2.75, 2.9, 9.6, 5.0, 5.9, -0.6, 5.1, 49, 0]]); s.cam = c1; s.cuts += [(pv, c2), (bk, c3)]; kick(c3, [fl], 0.3)


def freezer(s):
    """Seen from inside the freezer: he pulls, it does not, then it does."""
    tg, pp, ld, ly = [0.85, 1.2], 1.6, 2.05, 5.2; s.stage_data.update(tug=tg, pop=pp, land=ld, ly=ly); k = actor(s, "k", "kubo_k", x=FX, y=-1.0, yaw=180); G = dict(la_s=74, ra_s=74, la_r=-2, ra_r=-2, la_b=4, ra_b=4); st = dict(ll_s=-14, rl_s=16)
    k.key(0, pose(tp=4, la_s=60, ra_s=10, la_r=30, hn=4)); k.key(0.3, pose(tp=0, hn=-6, la_s=20, ra_s=20, la_r=20, ra_r=20)); k.key(0.5, pose(tp=2, hn=2, la_s=20, ra_s=20, la_r=20, ra_r=20)); k.key(0.68, pose(tp=5, hn=-8, **G, **st))
    for t in tg: k.key(t - 0.06, pose(tp=5, hn=-8, **G, **st)); k.key(t + 0.05, pose(tp=-12, hn=-10, tr=5, sq=0.03, **G, **st)); k.key(t + 0.2, pose(tp=5, hn=-8, **G, **st))
    k.key(pp - 0.08, pose(tp=-20, hn=-16, sq=0.05, **G, **st)); k.key(pp, pose(tp=-20, hn=-16, sq=0.05, **G, **st)); fly = dict(la_s=80, ra_s=80, la_b=14, ra_b=14, la_r=-2, ra_r=-2); k.key(pp + 0.2, pose(tp=-6, hn=10, ll_s=70, rl_s=50, ll_r=14, rl_r=14, **fly), "out"); L = dict(ll_s=96, rl_s=90, ll_r=20, rl_r=20); k.key(ld, pose(tp=-10, hn=6, sq=-0.14, **fly, **L)); k.key(ld + 0.14, pose(tp=-24, hn=14, sq=0.05, **fly, **L)); k.key(ld + 0.4, pose(tp=-12, hn=4, **fly, **L)); k.key(3.0, pose(tp=-12, hn=4, **fly, **L))
    for t, y, z in ((0, -1.0, 0), (pp, -1.0, 0), (pp + 0.22, 2.0, 1.1), (ld, ly, -1.5), (3.0, ly + 0.2, -1.5)): k.key(t, {"root.y": y, "root.z": z}, "linear" if t in (ld,) else "smooth")
    k.key(0, {"root.pivot": 0, "root.ground": 1}); k.key(pp, {"root.ground": 0}, "linear"); k.nospring(["root"], 0, 4); Z.tremble(k, tg[1] + 0.2, pp, 2.0)
    face(k, (0, "worried"), (0.34, "shock"), (tg[0] - 0.05, "laugh"), (tg[0] + 0.2, "worried"), (tg[1], "laugh"), (pp, "scream"), (ld, "laugh"), (ld + 0.55, "dizzy")); c = cam(s, [[0, FX + 0.35, -4.62, 5.35, FX, -0.6, 3.95, 78, 0], [pp, FX + 0.35, -4.62, 5.35, FX, -0.6, 3.9, 76, 0], [ld, FX + 0.35, -4.62, 5.35, FX, 3.0, 3.2, 66, 0], [3.0, FX + 0.35, -4.62, 5.35, FX, 3.2, 3.1, 60, 0]]); kick(c, [tg[0], tg[1]], 0.10); kick(c, [pp], 0.18); kick(c, [ld], 0.35)


def dry(s):
    off, dr = 1.1, 1.2; s.stage_data.update(off=off, drop=dr); k = actor(s, "k", "kubo_k", x=8.2, y=-1.4, yaw=32); Hp = dict(la_s=-8, la_r=40, la_b=80, la_t=40); A = dict(ra_s=78, ra_b=24, ra_r=2, ra_t=-6); k.key(0, pose(tp=6, hn=6, ht=14, **A, **Hp)); k.key(0.5, pose(tp=10, hn=6, ht=14, hl=-5, **A, **Hp)); k.key(off, pose(tp=9, hn=6, ht=14, hl=5, **A, **Hp)); k.key(off + 0.2, pose(tp=13, hn=12, ht=12, **dict(A, ra_s=60), **Hp)); k.key(1.75, pose(tp=14, hn=12, ht=12, **dict(A, ra_s=60), **Hp)); Z.tremble(k, 0, off, 0.8); face(k, (0, "evil"), (off, "shock"), (1.5, "worried"))
    cam(s, [[0, 4.6, 11.2, 5.9, 6.8, 0, 3.9, 49, 0], [off, 4.7, 10.4, 5.8, 6.7, 0, 3.9, 48, 0], [off + 0.25, 5.0, 8.9, 5.6, 6.5, 0.3, 3.9, 46, 0], [1.75, 5.0, 8.6, 5.6, 6.5, 0.3, 3.9, 45, 0]])


def hen(s):
    """Brooding on it. Then he gets up, and so does the chicken."""
    up = 1.2; s.stage_data.update(up=up, x=1.0, y=1.0, cyaw=0, breath=[0.25, 0.75]); k = actor(s, "k", "kubo_k", x=0.15, y=1.0, yaw=58); k.key(0, {"root.z": -0.42, "root.pivot": 1, "root.ground": 0}); W = lambda a: dict(la_r=30 + a, ra_r=16 + a, la_b=112, ra_b=104, la_s=-6, ra_s=-22, la_t=60, ra_t=-60, ht=-30)  # noqa: E731
    S_ = dict(ll_s=84, rl_s=84, ll_r=10, rl_r=10, ll_b=80, rl_b=80); t = 0.0; i = 0
    while t < 0.9: k.key(t, pose(hn=(-4, 8)[i % 2], tp=(2, 6)[i % 2], sq=(0.02, -0.03)[i % 2], **W((34, 0)[i % 2]), **S_)); t += 0.15; i += 1
    Z.tremble(k, 0, up, 1.4); k.key(up - 0.12, pose(tp=24, hn=10, ht=-30, la_s=30, ra_s=30, la_b=20, ra_b=20, **S_)); U = dict(ll_s=4, rl_s=-4, ll_r=6, rl_r=6, la_s=14, ra_s=-16, la_r=24, ra_r=12, la_b=10, ra_b=4); k.key(up, pose(tp=20, hn=6, ht=-30, la_s=40, ra_s=40, la_b=20, ra_b=20, **S_)); k.key(up + 0.24, pose(tp=8, sq=0.05, ht=-30, **U)); k.key(1.6, pose(tp=8, ht=-10, **U)); k.key(1.85, pose(tp=8, ht=-62, hn=14, tw=-14, **U)); k.key(2.25, pose(tp=8, ht=-64, hn=14, tw=-14, **U))
    for t, z, w in ((up, -0.42, 58), (up + 0.24, 0.05, 62), (1.5, 0.0, 72), (2.25, 0.0, 74)): k.key(t, {"root.z": z, "root.yaw": w})
    face(k, (0, "joy"), (0.8, "worried"), (up + 0.2, "smug"), (1.8, "shock")); cam(s, [[0, 1.6, 11.0, 4.2, 0.35, 0.4, 3.0, 45, 0], [up, 1.4, 10.4, 4.1, 0.35, 0.4, 3.1, 45, 0], [1.6, 1.2, 11.4, 4.3, 0.6, 0.4, 3.4, 46, 0], [2.25, 1.1, 11.0, 4.2, 0.65, 0.4, 3.4, 45, 0]])


def bonk(s):
    h, b = 0.42, 1.3; s.stage_data.update(hit=h, brk=b, cx=-1.75, cy=1.35, cyaw=-12, ang=[(0, -30, ""), (0.2, -62, ""), (h, 104, "in"), (h + 0.1, 96, ""), (b, 98, ""), (b + 0.25, 40, ""), (2.25, 30, "")]); k = actor(s, "k", "kubo_k", x=1.6, y=0.7, yaw=78); st = dict(ll_s=24, rl_s=-24, rl_b=10)
    k.key(0, pose(tp=-6, la_s=150, ra_s=150, la_b=30, ra_b=30, la_r=-6, ra_r=-6, hn=-4, **st)); k.key(0.2, pose(tp=-16, la_s=172, ra_s=172, la_b=40, ra_b=40, la_r=-6, ra_r=-6, hn=-8, sq=0.07, **st)); D = dict(la_s=56, ra_s=56, la_b=6, ra_b=6, la_r=-6, ra_r=-6); k.key(h, pose(tp=26, hn=-10, sq=-0.08, **D, **st), "in"); k.key(h + 0.1, pose(tp=22, hn=-6, **D, **st)); k.key(b, pose(tp=18, hn=-4, **D, **st)); E_ = dict(la_s=62, ra_s=62, la_b=48, ra_b=48, la_r=-4, ra_r=-4); k.key(b + 0.3, pose(tp=0, hn=6, **E_, **st)); k.key(1.8, pose(tp=0, hn=6, **E_, **st)); k.key(1.95, pose(tp=0, hn=4, ht=-46, **E_, **st)); k.key(2.25, pose(tp=0, hn=4, ht=-48, **E_, **st))
    Z.tremble(k, h, b, 7.0, ("head.tilt", "torso.roll", "larm.raise", "rarm.raise", "lleg.swing", "head.turn")); face(k, (0, "furious"), (h, "laugh"), (b, "shock"), (1.85, "worried")); c = cam(s, [[0, -3.4, 11.4, 4.8, -0.1, 0.6, 3.8, 52, 0], [h, -3.2, 10.8, 4.5, -0.55, 0.6, 3.4, 50, 0], [b, -3.1, 10.5, 4.4, -0.55, 0.6, 3.4, 49, 0], [2.25, -3.0, 10.2, 4.4, -0.4, 0.6, 3.4, 48, 0]]); kick(c, [h], 0.5)


def lights(s):
    cr, sw, op = 0.3, 1.05, 1.5; s.stage_data.update(car=cr, dark=1.35, swap=sw, open=op); k = actor(s, "k", "kubo_k", x=-4.4, y=1.2, yaw=10); k.key(0, pose(tp=4, hn=8, **HOLD)); k.key(cr, pose(tp=4, hn=8, **HOLD)); k.key(cr + 0.1, pose(tp=-6, hn=-6, sq=0.07, **HOLD), "out"); k.key(0.6, pose(ht=-58, **HOLD))
    for i, t in enumerate((0.72, 0.84, 0.96)): k.key(t, pose(ht=(58, -50, 40)[i], tr=(6, -6, 4)[i], ll_s=(40, -10, 40)[i], ll_b=(60, 0, 60)[i], rl_s=(-10, 40, -10)[i], rl_b=(0, 60, 0)[i], **HOLD))
    B = dict(la_s=-40, ra_s=-40, la_r=2, ra_r=2, la_b=0, ra_b=0); k.key(sw, pose(tp=4, **HOLD)); k.key(sw + 0.16, pose(tp=8, sq=-0.05, **B)); k.key(1.45, pose(tp=0, **B)); k.key(2.0, pose(tp=2, hn=-2, **B))
    for t, w in ((0, 10), (sw + 0.1, 10), (1.5, 146), (2.0, 150)): k.key(t, {"root.yaw": w})
    k.nospring(["root"], 0, 3); Z.tremble(k, 1.45, 2, 1.2); face(k, (0, "worried"), (cr, "shock"), (sw + 0.1, "worried")); c = cam(s, [[0, -4.0, 13.6, 5.2, -5.6, -0.6, 3.8, 50, 0], [2.0, -4.4, 13.2, 5.4, -5.6, -0.6, 3.8, 51, 0]]); kick(c, [cr], 0.2)


def behind(s):
    """Mom leans, he leans. The block drips."""
    s.stage_data.update(drips=[0.15, 0.6, 1.0, 1.45, 1.8]); k = actor(s, "k", "kubo_k", x=-3.9, y=1.7, yaw=156); w = actor(s, "w", "mom_day", x=-7.3, y=-1.3, yaw=-24); B = dict(la_s=-40, ra_s=-40, la_r=2, ra_r=2)
    M = dict(ra_s=-8, ra_r=38, ra_b=78, ra_t=-40, la_s=6, la_r=10, la_b=6)
    w.key(0, pose(tp=0, **M)); L = dict(tp=8, tr=-14, hl=-14, ht=-6); R = dict(tp=8, tr=14, hl=14, ht=6); w.key(0.35, pose(**M)); w.key(0.6, pose(**dict(L, **M))); w.key(0.95, pose(**dict(L, **M))); w.key(1.2, pose(**dict(R, **M))); w.key(1.6, pose(**dict(R, **M))); w.key(1.85, pose(tp=0, hn=-4, **M)); w.key(2.25, pose(tp=0, hn=-4, **M))
    k.key(0, pose(tp=0, **B)); k.key(0.45, pose(**B)); k.key(0.68, pose(tr=10, **B)); k.key(1.0, pose(tr=10, **B)); k.key(1.28, pose(tr=-10, **B)); k.key(1.65, pose(tr=-10, **B)); k.key(1.9, pose(tr=0, sq=0.02, **B)); k.key(2.25, pose(**B))
    for t, x in ((0, -3.9), (0.45, -3.9), (0.68, -3.65), (1.0, -3.65), (1.28, -4.35), (1.65, -4.35), (1.9, -3.95)): k.key(t, {"root.x": x})
    k.nospring(["root"], 0, 3); Z.tremble(k, 0, 2.25, 1.6); breathe(w, 0.6); face(k, (0, "worried")); face(w, (0, "joy"), (0.4, "sus"), (1.9, "smug")); cam(s, [[0, -4.9, 13.4, 5.6, -5.05, 0, 3.7, 53, 0], [2.25, -5.0, 12.4, 5.4, -5.15, 0, 3.7, 52, 0]])


def knew(s):
    sh, c1, c2, sl, ft = 0.45, 0.75, 1.6, 2.2, 2.5; s.stage_data.update(show=sh, slip=sl, foot=ft, fpos=[-3.45, 1.0, 0.35]); k = actor(s, "k", "kubo_k", x=-4.4, y=0.3, yaw=36); w = actor(s, "w", "mom_day", x=-7.7, y=-0.4, yaw=-34); B = dict(la_s=-40, ra_s=-40, la_r=2, ra_r=2)
    back = dict(la_s=-34, ra_s=-34, la_r=2, ra_r=2); G = dict(la_s=38, ra_s=38, la_b=44, ra_b=34, la_r=2, ra_r=2); w.key(0, pose(tp=2, **back)); w.key(sh - 0.05, pose(tp=6, **back)); w.key(sh + 0.24, pose(tp=-5, sq=0.05, hn=-4, **G)); w.key(sh + 0.5, pose(tp=-2, hl=8, **G)); w.key(ft, pose(tp=-2, hl=8, **G)); w.key(ft + 0.1, pose(tp=-8, hn=-10, sq=0.05, **G), "out"); w.key(ft + 0.5, pose(tp=-2, hl=10, **G)); w.key(3.75, pose(tp=-2, hl=10, **G))
    k.key(0, pose(tp=0, **B)); k.key(sh + 0.1, pose(**B)); k.key(sh + 0.3, pose(tp=-5, hn=-4, sq=0.04, **B)); k.key(c2, pose(tp=-3, **B)); k.key(sl - 0.1, pose(tp=6, hn=0, hl=-8, **B)); H = dict(la_s=62, ra_s=62, la_r=20, ra_r=20, la_b=70, ra_b=70); k.key(sl + 0.12, pose(tp=0, **H)); k.key(ft, pose(tp=0, **H)); J = dict(rl_s=78, rl_b=104, la_s=52, ra_s=52, la_b=40, ra_b=40, la_r=-2, ra_r=-2); k.key(ft + 0.09, pose(tp=-4, hn=-16, sq=0.12, la_s=30, ra_s=30, la_r=70, ra_r=70, la_b=20, ra_b=20, rl_s=30, rl_b=40), "out")
    for i in range(4): t = ft + 0.32 + 0.27 * i; k.key(t, pose(tp=12, sq=-0.08, hn=-4, **J)); k.key(t + 0.13, pose(tp=8, sq=0.05, hn=-10, **J)); k.key(t, {"root.z": 0}, "in"); k.key(t + 0.13, {"root.z": 0.45}, "out")
    k.key(ft, {"root.z": 0}); k.key(ft + 0.12, {"root.z": 0.7}, "out"); k.nospring(["root"], 0, 4); face(k, (0, "worried"), (sh + 0.2, "shock"), (c2 + 0.12, "epic"), (ft, "scream"), (ft + 0.45, "laugh")); face(w, (0, "smug"), (ft, "shock"), (ft + 0.4, "joy")); breathe(w, 0.6)
    a = P([[0, -5.0, 13.0, 5.0, -5.7, 0, 3.8, 53, 0], [c1, -5.1, 12.4, 5.0, -5.7, 0, 3.8, 53, 0]]); b = P([[c1, -3.9, 5.6, 4.7, -7.1, 0.3, 3.75, 44, 0], [c2, -4.1, 5.2, 4.6, -7.1, 0.3, 3.75, 43, 0]]); d = P([[c2, -4.8, 13.0, 5.0, -5.05, 0, 3.8, 55, 0], [3.75, -4.7, 12.0, 4.9, -4.9, 0, 3.7, 55, 0]]); s.cam = a; s.cuts += [(c1, b), (c2, d)]; kick(d, [ft], 0.45)


def build():
    n = os.environ["SHOT"]; s = anim.Scene("chick_" + n, round(dict(ORDER)[n] * 24) / 24, "fc_kitchen"); s.look = dict(LK); s.stage = os.path.join(HERE, "stage.py"); s.stage_data = {"shot": n}; s.blur = float(os.environ.get("KB_BLUR", 0.25)); globals()[n](s); return s


if __name__ == "__main__":
    print(" ".join(n for n, _ in ORDER)); print(sum(round(d * 24) for _, d in ORDER), "frames")
