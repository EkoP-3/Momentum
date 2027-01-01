"""I Bet My Company On A Card Game. SHOT=<ad>. +x ekranın solu, kamera +y'de; yaw 0 kameraya, 90 ekranın sağına, -90 soluna bakar."""
import importlib.util, math, os, sys
HERE = os.path.dirname(os.path.realpath(__file__)); sys.path.insert(0, HERE)
sp = importlib.util.spec_from_file_location("snk4", os.path.join(HERE, "..", "snack-3am", "story.py")); Z = importlib.util.module_from_spec(sp); sp.loader.exec_module(Z)
import shots as X  # noqa: E402
anim, pose, actor, breathe, tremble, quake = Z.anim, Z.pose, Z.actor, Z.breathe, Z.tremble, Z.quake
LK = dict(base="hall", exposure=0.05, contrast=0.12, sat=1.10, dof=[[16.0, 0.3], [10.0, 1.2], [5.5, 2.6]])
SIT = dict(ll_s=88, rl_s=88, ll_b=86, rl_b=86)
ST = dict(la_s=4, ra_s=4, la_r=5, ra_r=5, la_b=12, ra_b=12)
W_ = [dict(ll_s=34, ll_b=14, rl_s=-26, rl_b=26, la_s=-26, la_b=20, ra_s=28, ra_b=30), dict(ll_s=-26, ll_b=26, rl_s=34, rl_b=14, la_s=28, la_b=30, ra_s=-26, ra_b=20)]


def cam(s, a, b=None, shake=(), amp=0.3, mid=()):
    s.cam = anim.PathCamera([[0, *a, 0], *[[t, *q, 0] for t, q in mid], [s.duration, *(b or a), 0]])
    if shake: quake(s.cam, shake, amp, 0.3)


def sit(a, z=1.2, **k): a.key(0, {"root.z": z, "root.pivot": 1}); a.key(0, pose(**dict(SIT, **k)))


def walk(a, t0, t1, p0, p1, yaw, dt=0.24, **k):
    i = 0; t = t0
    while t < t1 - 0.03: a.key(t, pose(**dict(W_[i % 2], tp=4, sq=0.02 if i % 2 else -0.01, **k))); t += dt; i += 1
    a.key(t0, {"root.x": p0[0], "root.y": p0[1], "root.yaw": yaw}); a.key(t1, {"root.x": p1[0], "root.y": p1[1]}, "linear")


def bet(s):
    """İlk kare: Kubo oyuncak uçağını ve bütün fişlerini masaya sürer."""
    k = actor(s, "k", "kubo_boss", x=0, y=-0.95); breathe(k, 0.6); A = dict(la_r=-4, ra_r=-4, la_b=8, ra_b=8); k.key(0, pose(tp=8, la_s=44, ra_s=44, **A)); k.key(0.30, pose(tp=4, la_s=40, ra_s=40, sq=0.03, **A)); k.key(0.92, pose(tp=27, hn=-16, la_s=64, ra_s=64, sq=-0.02, **A)); k.key(1.45, pose(tp=27, hn=-16, la_s=64, ra_s=64, **A)); k.key(1.85, pose(tp=10, hn=-2, la_s=34, ra_s=34, la_b=40, ra_b=40)); k.key(s.duration, pose(tp=13, hn=2, la_s=34, ra_s=34, la_b=40, ra_b=40))
    k.face(0, "epic"); k.face(1.9, "worried"); cam(s, (-0.9, 8.2, 5.5, 0, 0.2, 3.25, 47), (-0.5, 7.4, 5.1, 0, 0.0, 3.45, 45), (0.92,), 0.10); s.stage_data.update(push=(0.30, 0.92), card=1.62)


def planes(s):
    k = actor(s, "k", "kubo_boss", x=-1.25, y=2.3, yaw=14); breathe(k, 0.7); B = dict(la_s=62, la_b=62, la_r=-6, la_t=10); k.key(0, pose(ra_s=10, ra_b=12, **B)); k.key(0.20, pose(ra_s=20, ra_b=40, **B)); k.key(0.50, pose(ra_s=40, ra_r=62, ra_b=6, tr=3, ht=-22, **B), "out"); k.key(1.25, pose(ra_s=40, ra_r=66, ra_b=6, tr=3, ht=-26, **B)); k.key(1.65, pose(ra_s=52, ra_b=60, hn=10, **B)); k.key(s.duration, pose(ra_s=52, ra_b=56, hn=8, **B))
    k.face(0, "happy"); k.face(0.9, "grin"); cam(s, (-3.0, 14.2, 5.6, 0.5, -3, 4.3, 56), (-2.2, 11.2, 5.0, 0.3, -2, 4.0, 53)); s.stage_data.update(clip=1)


def broke(s):
    """Kasayı ters çevirir: tek bozuk para düşer."""
    c = X.L("broke", "broke", 5) - 0.32; k = actor(s, "k", "kubo_boss", x=0, y=1.0, yaw=6); H = dict(la_s=54, ra_s=54, la_r=-8, ra_r=-8, la_b=30, ra_b=30); k.key(0, pose(**H)); t = 0.12; i = 0
    while t < c: k.key(t, pose(**dict(H, la_s=52 + 12 * (i % 2), ra_s=52 + 12 * (i % 2), sq=0.03 if i % 2 else -0.03, hn=8))); t += 0.13; i += 1
    k.key(c + 0.15, pose(**dict(H, la_s=52, ra_s=52, hn=18, tp=4))); k.key(s.duration, pose(**dict(H, la_s=52, ra_s=52, hn=22, tp=5))); k.face(0, "sus"); k.face(c + 0.1, "shock"); cam(s, (-1.5, 8.4, 4.9, 0, 0.9, 3.35, 44), (-1.2, 7.7, 4.5, 0, 0.9, 3.0, 43)); s.stage_data.update(coin=c)


def duo(s, fx=1.65, kx=-1.25):
    f = actor(s, "f", "fueler", x=fx, y=-0.2, yaw=-8); k = actor(s, "k", "kubo_boss", x=kx, y=0.7, yaw=-26); breathe(f, 0.6); breathe(k, 0.6, 1.0); return f, k


def bill(s):
    """Fatura yere kadar açılır."""
    u = 0.42; f, k = duo(s); H = dict(la_s=96, ra_s=96, la_r=-4, ra_r=-4, la_b=10, ra_b=10); f.key(0, pose(**dict(H, la_s=70, ra_s=70, la_b=50, ra_b=50))); f.key(u, pose(**H), "out"); f.key(s.duration, pose(**H)); f.face(0, "sus"); f.face(1.2, "smug"); k.key(0, pose(**ST)); k.key(u + 0.2, pose(**ST)); k.key(u + 0.38, pose(tp=-12, sq=0.06, la_s=40, ra_s=40, la_r=50, ra_r=50, la_b=60, ra_b=60), "out"); n = X.L("bill", "bill", 4); k.key(n, pose(tp=18, hn=22, la_s=20, ra_s=20, la_b=40, ra_b=40)); k.key(s.duration, pose(tp=24, hn=26, la_s=20, ra_s=20, la_b=40, ra_b=40))
    k.face(0, "neutral"); k.face(u + 0.25, "shock"); k.face(n + 0.3, "terror"); cam(s, (-0.3, 11.6, 4.8, 0.35, 0, 2.95, 50), (1.0, 9.2, 3.2, 1.0, 0.4, 2.35, 49), (u + 0.20,), 0.12, mid=[(0.85, (-0.2, 11.2, 4.6, 0.40, 0, 2.9, 50)), (1.75, (0.8, 9.4, 3.3, 0.85, 0.4, 2.4, 48))]); s.stage_data.update(unroll=u)


def five(s):
    k = actor(s, "k", "kubo_boss", x=0, y=0.6, yaw=0); breathe(k, 0.5); H = dict(la_r=-4, ra_r=-4); k.key(0, pose(la_s=30, ra_s=30, la_b=40, ra_b=40, hn=6, **H)); k.key(0.24, pose(la_s=62, ra_s=62, la_b=14, ra_b=14, hn=8, tp=4, **H), "out"); k.key(s.duration, pose(la_s=60, ra_s=60, la_b=14, ra_b=14, hn=10, tp=6, **H)); k.face(0, "sad"); cam(s, (-0.5, 8.6, 4.6, 0, 0.6, 3.35, 42), (-0.3, 8.0, 4.5, 0, 0.6, 3.35, 41)); s.stage_data.update(cash=1)


def ask(s):
    v = actor(s, "v", "investor", x=0, y=0, yaw=-22); sit(v, la_s=40, ra_s=40, la_b=60, ra_b=60, la_t=10, ra_t=10); breathe(v, 0.5); v.face(0, "neutral"); v.key(1.1, pose(**dict(SIT, la_s=40, ra_s=40, la_b=60, ra_b=60, ht=-14))); k = actor(s, "k", "kubo_boss", x=3.05, y=1.15, yaw=48)
    P_ = dict(la_s=70, ra_s=70, la_r=-22, ra_r=-22, la_b=66, ra_b=66); k.key(0, pose(**ST)); k.key(0.30, pose(tp=-3, **dict(ST, ra_s=70, ra_b=20))); k.key(0.62, pose(tp=16, ra_s=64, ra_b=6, la_s=10), "out"); k.key(0.95, pose(tp=6, **P_)); k.key(1.25, pose(tp=10, sq=-0.04, hl=6, **P_)); k.key(1.55, pose(tp=5, sq=0.02, hl=-6, **P_)); k.key(1.85, pose(tp=10, sq=-0.04, hl=6, **P_)); k.key(s.duration, pose(tp=8, **P_)); k.face(0, "happy"); k.face(0.85, "cute"); k.face(1.45, "teary")
    cam(s, (-0.6, 11.0, 5.0, 1.45, 0.4, 3.15, 50), (-0.2, 9.9, 4.7, 1.40, 0.4, 3.2, 49)); s.stage_data.update(paper=(0.45, 0.72))


def no(s):
    h = X.L("no", "no", 2) + 0.06; v = actor(s, "v", "investor", x=0, y=0, yaw=0); B = dict(SIT, la_s=34, la_b=60, la_t=10); v.key(0, {"root.z": 1.2, "root.pivot": 1}); v.key(0, pose(**dict(B, ra_s=100, ra_b=40, tp=2))); v.key(h - 0.14, pose(**dict(B, ra_s=136, ra_b=30, tp=-4, sq=0.03)), "out"); v.key(h, pose(**dict(B, ra_s=50, ra_b=8, tp=16, hn=-6, sq=-0.04)), "in"); v.key(h + 0.20, pose(**dict(B, ra_s=50, ra_b=8, tp=16, hn=-6))); v.key(h + 0.38, pose(**dict(B, ra_s=92, ra_b=50, ra_r=24, tp=4)), "out"); v.key(s.duration, pose(**dict(B, ra_s=90, ra_b=52, ra_r=26, tp=3))); v.face(0, "neutral"); v.face(h, "sus")
    cam(s, (-0.5, 8.3, 6.2, 0.1, 1.2, 3.62, 53), (-0.3, 7.5, 5.9, 0.1, 1.3, 3.55, 52), (h,), 0.42); s.stage_data.update(stamp=h)


def home(s):
    a = X.L("home", "home", 4) + 0.02; k = actor(s, "k", "kubo_boss", x=-2.3, y=2.6, yaw=-90); walk(k, 0, a, (-2.3, 2.6), (0.55, 2.6), -74, 0.22); D = s.duration; k.key(a + 0.05, pose(**ST)); k.key(a + 0.18, pose(ht=-40, hn=-10, **ST)); k.key(a + 0.18, {"root.yaw": -60, "root.x": 0.6}); k.key(a + 0.36, {"root.yaw": 78, "root.x": 0.55}, "out"); k.key(a + 0.34, pose(tp=-4, **W_[0])); k.key(D, pose(tp=12, **W_[1])); k.key(D, {"root.x": -0.35}, "in"); k.face(0, "sad"); k.face(a + 0.1, "sus"); k.face(a + 0.28, "evil")
    cam(s, (0.2, 15.2, 4.4, 0, 0, 4.55, 52), (0.0, 14.2, 4.4, 0, 0, 4.6, 52)); s.stage_data.update(case=1)


def vegas(s): cam(s, (-5, 17, 7.5, 1.0, -14, 1.4, 50), (-9, 15, 10.5, -3.2, -16, -1.8, 52)); s.stage_data.update(fly=1)


def last(s):
    g = X.L("last", "last", 3); k = actor(s, "k", "kubo_boss", x=0, y=-0.95); d = actor(s, "d", "dealer", x=0, y=4.75, yaw=180); breathe(d, 0.5); A = dict(la_s=14, la_b=16); k.key(0, pose(ra_s=40, ra_b=40, **A)); k.key(0.35, pose(tp=6, ra_s=46, ra_b=30, **A)); k.key(0.85, pose(tp=24, ra_s=58, ra_b=4, **A)); k.key(1.25, pose(tp=8, ra_s=34, ra_b=40, **A)); k.key(s.duration, pose(tp=10, ra_s=34, ra_b=40, **A))
    B = dict(la_s=36, ra_s=36, la_b=44, ra_b=44); d.key(0, pose(**B)); d.key(g - 0.15, pose(**B)); d.key(g + 0.10, pose(tp=8, **dict(B, ra_s=40, la_s=40))); d.key(g + 0.65, pose(tp=24, hn=-10, la_s=56, ra_s=56, la_b=6, ra_b=6)); d.key(s.duration, pose(tp=10, **B)); d.face(0, "neutral"); d.face(g + 0.5, "smug"); k.face(0, "worried"); cam(s, (-4.6, -5.9, 7.9, -0.25, 1.7, 3.0, 50), (-4.0, -5.6, 7.5, -0.2, 1.9, 3.0, 48)); s.stage_data.update(pay=(0.35, 0.85), chips=(g + 0.10, g + 0.65))


def table(s):
    k = actor(s, "k", "kubo_boss", x=0, y=-0.95); k.key(0, pose(tp=6, hn=14, la_s=36, ra_s=36, la_b=30, ra_b=30)); k.key(s.duration, pose(tp=14, hn=18, la_s=36, ra_s=36, la_b=30, ra_b=30)); k.face(0, "worried"); cam(s, (1.5, 4.5, 9.0, 0.1, 1.15, 2.5, 50), (-0.6, 4.2, 8.0, 0, 1.0, 2.6, 46)); s.stage_data.update(deal=(0.10, 0.42, 0.74, 1.06), pile=1)


def sweat(s):
    D = s.duration; r = D - 0.42; k = actor(s, "k", "kubo_boss", x=0, y=-0.95); k.key(0, pose(tp=10, hn=4, la_s=36, ra_s=36, la_b=30, ra_b=30)); k.key(0.55, pose(tp=12, hn=6, la_s=36, ra_s=36, la_b=30, ra_b=30)); k.key(0.85, pose(tp=16, hn=4, la_s=36, ra_s=54, la_b=30, ra_b=6)); k.key(r, pose(tp=14, hn=2, la_s=36, ra_s=54, la_b=30, ra_b=8)); k.key(D, pose(tp=4, la_s=36, ra_s=88, la_b=30, ra_b=10), "in"); tremble(k, 0, r, 0.9, ("head.tilt", "larm.raise", "rarm.raise")); k.face(0, "worried"); k.face(0.8, "terror")
    cam(s, (0.45, 6.0, 4.9, 0, -0.6, 3.75, 38), (0.3, 5.3, 4.75, 0, -0.6, 3.95, 33)); s.stage_data.update(pile=1, hit=(0.06, 0.38), flip=(r, D), sweat=1)


def partner(s, **k): p = actor(s, "p", "partner", x=0, y=0, yaw=0); sit(p, **k); breathe(p, 0.5); return p


def monday(s):
    H = dict(la_s=58, ra_s=58, la_r=-7, ra_r=-7, la_b=28, ra_b=28); o = X.L("monday", "monday", 4); p = partner(s, **H); q = dict(SIT, **H); p.key(0.5, pose(hn=4, **q)); p.key(o, pose(hn=10, **q)); p.key(s.duration - 0.45, pose(hn=12, **q)); p.key(s.duration - 0.22, pose(tp=-8, hn=-2, sq=0.06, **q), "out"); p.key(s.duration, pose(tp=-6, hn=0, sq=0.02, **q)); p.face(0, "sad"); p.face(s.duration - 0.40, "shock"); cam(s, (0.3, 9.0, 5.0, 0, 0.6, 3.5, 44), (1.5, 9.6, 5.1, -0.1, 0.4, 3.5, 46)); s.stage_data.update(sheet=1)


def sum_(s):
    H = dict(la_s=58, ra_s=58, la_r=-7, ra_r=-7, la_b=28, ra_b=28); p = partner(s, **H); q = dict(SIT, **H); p.key(s.duration, pose(hn=12, **q)); p.face(0, "shock"); tremble(p, 0.6, s.duration, 0.15, ("larm.swing", "rarm.swing")); cam(s, (0.05, 0.60, 4.6, 0, 2.15, 3.26, 68), (0.0, 0.62, 4.54, 0, 2.15, 3.20, 65)); s.stage_data.update(sheet=1)


def where(s):
    a = 0.55; p = partner(s, la_s=40, ra_s=40, la_b=50, ra_b=50); Q = lambda **k: pose(**dict(SIT, **dict(dict(la_s=40, la_b=50), **k))); p.key(0.05, {"root.yaw": 0}); p.key(0.30, {"root.yaw": -34}); p.key(0.18, Q(ra_s=120, ra_b=30, tp=-4)); p.key(0.36, Q(ra_s=52, ra_b=6, tp=14, sq=-0.04), "in"); p.key(0.62, Q(ra_s=96, ra_b=4, tp=10, ra_r=10), "out"); p.key(s.duration, Q(ra_s=96, ra_b=4, tp=12, ra_r=10)); p.face(0, "shock")
    k = actor(s, "k", "kubo_boss", x=5.2, y=1.6, yaw=70); walk(k, 0, a, (5.2, 1.6), (3.55, 1.6), 62, 0.2); k.key(a + 0.10, pose(**ST)); k.key(a + 0.25, pose(tp=-8, sq=0.04, **dict(ST, la_s=20, ra_s=20, la_r=24, ra_r=24))); k.key(s.duration, pose(tp=-6, **dict(ST, la_s=20, ra_s=20, la_r=24, ra_r=24))); k.face(0, "happy"); k.face(a + 0.08, "shock"); cam(s, (0.7, 11.9, 4.9, 1.75, 0.4, 3.2, 51), (0.9, 11.2, 4.8, 1.8, 0.4, 3.25, 50), (0.36,), 0.14); s.stage_data.update(slam=0.36)


def vegas2(s):
    k = actor(s, "k", "kubo_boss", x=3.05, y=1.6, yaw=24); k.key(0, pose(**ST)); k.key(0.12, pose(**ST)); k.key(0.34, pose(sq=-0.04, tp=-3, hl=9, la_s=36, ra_s=36, la_r=48, ra_r=48, la_b=62, ra_b=62), "out"); k.key(1.0, pose(sq=-0.02, tp=-3, hl=10, la_s=36, ra_s=36, la_r=48, ra_r=48, la_b=62, ra_b=62)); k.key(s.duration, pose(hl=6, la_s=10, ra_s=10, la_b=20, ra_b=20)); k.face(0, "sus"); k.face(0.30, "grin"); cam(s, (1.6, 7.8, 4.8, 3.0, 1.6, 3.55, 42), (1.7, 7.2, 4.7, 3.0, 1.6, 3.65, 40)); s.stage_data.update(drop=0.50)


def fortune(s):
    h = X.L("fortune", "fortune", 3) - 0.16; f, k = duo(s, 1.65, -1.05); H = dict(la_s=96, ra_s=96, la_r=-4, ra_r=-4, la_b=10, ra_b=10); f.key(0, pose(**H)); f.key(s.duration, pose(**H)); f.face(0, "sus"); f.face(h + 0.12, "happy"); k.key(0, {"root.yaw": -52}); k.key(0, pose(ra_s=70, ra_b=40, la_s=8)); k.key(h - 0.14, pose(ra_s=120, ra_b=40, la_s=8, tp=-4, sq=0.04), "out"); k.key(h, pose(ra_s=78, ra_b=2, la_s=8, tp=14, sq=-0.03), "in"); k.key(h + 0.18, pose(ra_s=78, ra_b=2, la_s=8, tp=14)); k.key(h + 0.42, pose(ra_s=40, ra_b=60, la_s=8, tp=-3), "out"); k.key(h + 0.42, {"root.yaw": -20}); k.key(s.duration, pose(ra_s=36, ra_b=60, la_s=8)); k.face(0, "epic"); k.face(h + 0.2, "grin")
    cam(s, (-0.1, 11.4, 4.4, 0.45, 0, 2.85, 49), (0.1, 10.4, 4.2, 0.5, 0, 2.85, 48), (h,), 0.25); s.stage_data.update(unroll=-1, paid=h)


def flying(s):
    t = 0.0; k = actor(s, "k", "kubo_boss", x=1.35, y=1.0, yaw=20); p = actor(s, "p", "partner", x=-1.45, y=0.6, yaw=-16); U = dict(la_s=160, ra_s=160, la_r=20, ra_r=20, la_b=10, ra_b=10); i = 0
    while t < s.duration:
        for a, o in ((k, 0), (p, 0.10)): a.key(t + o, pose(sq=-0.07 if i % 2 == 0 else 0.07, **dict(U, la_r=20 + 8 * (i % 2), ra_r=20 + 8 * (i % 2)))); a.key(t + o, {"root.z": 0.0 if i % 2 == 0 else 0.55})
        t += 0.23; i += 1
    k.face(0, "joy"); p.face(0, "laugh"); cam(s, (0.4, 13.0, 2.6, 0, -4, 5.6, 56), (0.2, 12.6, 2.6, -0.3, -4, 6.6, 56)); s.stage_data.update(takeoff=1)


def package(s):
    h = X.L("package", "package", 4); k = actor(s, "k", "kubo_boss", x=0, y=-2.5); breathe(k, 0.6); H = dict(la_s=58, ra_s=58, la_r=2, ra_r=2, la_b=34, ra_b=34); k.key(0, pose(**H)); k.key(h - 0.25, pose(tp=-3, sq=0.03, **H)); k.key(h + 0.12, pose(tp=13, hn=-8, **dict(H, la_s=78, ra_s=78, la_b=6, ra_b=6)), "out"); k.key(s.duration, pose(tp=14, hn=-8, **dict(H, la_s=78, ra_s=78, la_b=6, ra_b=6))); k.key(h - 0.25, {"root.y": -2.5}); k.key(h + 0.12, {"root.y": -2.15}, "out"); k.face(0, "happy"); k.face(h, "joy"); cam(s, (0.2, 7.0, 4.7, 0, -1.8, 3.55, 48), (0.0, 6.2, 4.6, 0, -1.8, 3.5, 47)); s.stage_data.update(swing=(0.0, 0.42), box=1)


def fred(s):
    k = actor(s, "k", "kubo_boss", x=0, y=-1.7, yaw=-8); breathe(k, 0.6); k.key(0, pose(**ST)); n = X.L("fred", "fred", 3); k.key(n - 0.30, pose(**ST)); k.key(n, pose(ra_s=92, ra_r=10, ra_b=92, tp=-2, hl=-5), "out"); k.key(n + 0.55, pose(ra_s=92, ra_r=10, ra_b=92, tp=-2, hl=-5)); k.key(s.duration, pose(ra_s=60, ra_r=30, ra_b=40, tp=2)); k.face(0, "happy"); k.face(n, "smug"); cam(s, (-1.6, 4.6, 4.5, 0, -1.7, 3.7, 42), (-1.3, 4.1, 4.5, 0, -1.7, 3.8, 41)); s.stage_data.update(swing=(-1, -0.5), set_=1)


def fedex(s):
    n = X.L("fedex", "fedex", 2); D = s.duration; k = actor(s, "k", "kubo_boss", x=0, y=2.0); breathe(k, 0.5); k.key(0, pose(**ST)); k.key(n - 0.2, pose(sq=-0.03, **ST)); k.key(n + 0.08, pose(la_s=30, ra_s=30, la_r=78, ra_r=78, la_b=10, ra_b=10, sq=0.03, tp=-4), "out"); c = n + 0.62; k.key(c, pose(la_s=24, ra_s=24, la_r=70, ra_r=70, la_b=10, ra_b=10, tp=-3)); k.key(c + 0.18, pose(ra_s=40, ra_b=70, la_s=6)); k.key(c + 0.34, pose(ra_s=70, ra_b=60, la_s=6, sq=0.03), "out"); k.key(D, pose(ra_s=78, ra_b=20, la_s=6, tp=6)); k.face(0, "grin"); k.face(n, "epic")
    cam(s, (-0.4, 9.2, 4.5, 0, 2.0, 3.7, 42), (0.2, 13.6, 5.2, 0, -2, 4.3, 50), mid=[(n - 0.25, (-0.3, 9.4, 4.5, 0, 2.0, 3.7, 42)), (n + 0.75, (0.3, 18.5, 11.5, 0, -7, 3.6, 54)), (n + 1.0, (0.3, 18.3, 11.3, 0, -7, 3.6, 54))]); s.stage_data.update(toss=c + 0.30)


def build():
    n = os.environ["SHOT"]; s = anim.Scene("cg_" + n, X.N[n] / 24, "cg_" + X.SET[n]); s.look = dict(LK); s.stage = os.path.join(HERE, "stage.py"); s.stage_data = {"shot": n}; s.blur = 0.25; globals()[n if n != "sum" else "sum_"](s); return s
