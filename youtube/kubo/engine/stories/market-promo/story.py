"""Uzun market videosunun dikey tanıtımı: 3D çekimler (SHOT=<ad>). Set, eşya ve poz araçları market-tricks'ten gelir. +x ekranın solu."""
import importlib.util, os, sys
HERE = os.path.dirname(os.path.realpath(__file__)); sys.path.insert(0, HERE)
import tempo as X  # noqa: E402
sp = importlib.util.spec_from_file_location("mkstory", HERE + "/../market-tricks/story.py"); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M)
kubo, boss, face, ky, pop, walk, shake, track, pose, anim = M.kubo, M.boss, M.face, M.ky, M.pop, M.walk, M.shake, M.track, M.pose, M.anim
IDLE, HIPS, PUSH, BK = M.IDLE, M.HIPS, M.PUSH, M.BK; ZONE = {}; FN = {}
def shot(z): return lambda f: (ZONE.__setitem__(f.__name__, z), FN.__setitem__(f.__name__, f), f)[-1]
def sync(s, l, w=None, n=1): return X.at(l, w, n) - s.t0
def cam(s, *K): s.cam = anim.PathCamera([[float(k[0]) * s.duration if isinstance(k[0], str) else k[0]] + list(k[1:8]) + [k[8] if len(k) > 8 else 0] for k in K]); return s.cam


@shot("checkout")
def p_open(s):
    """Same list, two receipts: the short one stops, the long one runs across the floor toward us."""
    k = kubo(s, 0, 2.2, 0); a, b = sync(s, 0, "same", 2), sync(s, 0, "list"); w = dict(la_s=44, ra_s=44, la_b=26, ra_b=26, la_r=58, ra_r=58); ky(k, 0, **dict(w, tp=-3, hn=-2)); ky(k, 0.25, **dict(w, tp=-4)); pop(k, a, dict(w, tp=-4), dict(w, tp=4, hn=16, ht=26)); ky(k, b + 0.05, **dict(w, tp=5, hn=20, ht=26))
    face(k, (0, "happy"), (a, "worried"), (b, "shock")); s.stage_data.update(r0=-0.35, r1=s.duration - 0.15); cam(s, (0, 0.5, 17.4, 6.2, 0.0, 2.6, 3.5, 50), (a, 0.4, 16.9, 6.5, 0.0, 2.8, 3.3, 50), ("1", 0.6, 16.6, 7.6, 0.1, 3.4, 2.8, 51))


TILL = ((0, 0.2, 16.4, 5.4, 0.1, -0.6, 4.55, 47), ("1", 0.15, 15.0, 5.4, 0.1, -0.6, 4.6, 46.5))
@shot("checkout")
def p_47(s):
    k = kubo(s, 2.45, 1.0, -8); m = boss(s, -1.75, -4.4, 6); a, b = sync(s, 1, "fortyseven"), sync(s, 1, "dollars"); w = dict(la_s=20, ra_s=20, la_b=50, ra_b=50, la_r=26, ra_r=26, tp=-6); u = dict(la_s=34, ra_s=34, la_r=74, ra_r=74, la_b=46, ra_b=46, tp=-10, hn=-6); g = dict(la_s=60, ra_s=60, la_r=88, ra_r=88, la_b=34, ra_b=34, tp=7, hn=6)
    ky(k, 0, **w); pop(k, a, w, u, k=1.5); pop(k, b, u, g); face(k, (0, "worried"), (a, "shock"), (b + 0.05, "scream")); ky(m, 0, **HIPS); face(m, (0, "joy")); cam(s, *TILL); shake(s, [a + 0.05], 0.3); s.stage_data["on"] = a


@shot("checkout")
def p_17(s):
    """Same picture, second trip: small pile, small number, worried manager."""
    k = kubo(s, 2.45, 1.0, -8); m = boss(s, -1.75, -4.4, 6); a = sync(s, 2, "not"); ky(k, 0, **IDLE); ky(k, a, **IDLE); pop(k, a, IDLE, dict(IDLE, la_r=26, ra_r=26, tp=-7, hn=-4, hl=6), k=1.6); k.key(a, {"root.z": 0}); k.key(a + 0.18, {"root.z": 0.8}, "out"); k.key(a + 0.38, {"root.z": 0}, "in"); face(k, (0, "grin"), (a, "smug")); ky(m, 0, **IDLE); pop(m, a, IDLE, dict(la_s=50, ra_s=50, la_r=40, ra_r=40, la_b=50, ra_b=50, tp=-9)); face(m, (0, "happy"), (a, "shock")); cam(s, *TILL); s.stage_data["on"] = a


@shot("aisle1")
def p_fell(s):
    """The cart fills itself up: one more thing on every beat."""
    k = kubo(s, 0, 2.6, 90); walk(k, 0, s.duration, 9.0, 2.7, 3.6, 2.7, PUSH, 2.4, 30, 90, stop=False); T = [sync(s, 3, w) for w in ("time", "fell", "every", "trick", "shelf")]; face(k, (0, "happy"), (T[0], "sparkle"), (T[2], "love"), (T[4], "worried")); track(s, k); s.stage_data["fall"] = T
    cam(s, (0, -5.2, 5.0, 5.4, 5.2, 2.0, 3.6, 58), ("1", -7.6, 4.6, 5.4, 2.6, 2.4, 3.5, 56))


@shot("aisle1")
def p_shelf(s):
    """One vertical drop: the price at eye level, then the price on the floor."""
    a, q, d, f, p, z = sync(s, 5, "five"), sync(s, 5, "the"), sync(s, 5, "by"), sync(s, 5, "floor"), sync(s, 5, "two"), s.duration; k = kubo(s, 0.75, -0.5, 104); lo = dict(tp=84, hn=-54, la_s=70, ra_s=70, la_r=30, ra_r=30, ll_s=-6, rl_s=6)
    up = dict(IDLE, tp=8, hn=2); ky(k, 0, **dict(IDLE)); pop(k, a, IDLE, up); ky(k, d - 0.05, **up); ky(k, d + 0.42, **lo); ky(k, p, **lo); pop(k, p, lo, dict(lo, hl=16, hn=-62)); k.key(d - 0.05, {"root.yaw": 104, "root.x": 0.75}); k.key(d + 0.42, {"root.yaw": 92, "root.x": 1.5}); face(k, (0, "happy"), (a, "love"), (d, "sus"), (p + 0.05, "sparkle"))
    s.stage_data.update(bunny=[-1.15, -1.7], hop=p + 0.1); cam(s, (0, -3.6, 9.4, 5.2, -0.55, -2.5, 4.6, 44), (a, -3.6, 8.8, 5.1, -0.6, -2.5, 4.5, 43), (d - 0.05, -3.6, 8.5, 5.1, -0.65, -2.5, 4.5, 42), (d + 0.40, -3.8, 8.2, 2.4, -0.6, -2.4, 2.35, 42), (z, -3.8, 7.6, 2.3, -0.65, -2.4, 2.25, 41))


@shot("aisle3")
def p_box(s):
    k = kubo(s, 0.9, 0.4, 10); t = sync(s, 6, "turns") - 0.05; b = sync(s, 6, "same"); h = dict(la_s=4, la_b=10, ra_s=70, ra_b=40, ra_r=10); ky(k, 0, **h); pop(k, b, h, dict(h, hl=-8, hn=2)); ky(k, t, **dict(h, hl=-8, hn=2)); pop(k, t + 0.42, dict(h, hl=-8), dict(h, tp=-8, hn=-5)); face(k, (0, "happy"), (b, "joy"), (t, "happy"), (t + 0.45, "shock")); s.stage_data["turn"] = t
    cam(s, (0, 2.0, 11.6, 4.7, 1.7, 0.3, 3.95, 46), (t, 1.9, 11.0, 4.6, 1.7, 0.3, 4.0, 44), (t + 0.25, 2.0, 10.0, 4.6, 1.75, 0.4, 4.15, 42), ("1", 2.0, 9.7, 4.6, 1.75, 0.4, 4.15, 41))


@shot("checkout")
def p_beat(s):
    k = kubo(s, 0.4, 1.6, 0); a, b = sync(s, 7, "tricks"), sync(s, 7, "beat"); lo = dict(la_s=20, ra_s=20, la_b=60, ra_b=60, tp=14, hn=6, ll_b=20, rl_b=20); up = dict(la_s=160, ra_s=160, la_r=26, ra_r=26, la_b=8, ra_b=8, tp=-8, hn=-10); ky(k, 0, **IDLE); ky(k, b - 0.35, **IDLE); ky(k, b - 0.05, **lo); pop(k, b, lo, up, k=1.8); s.stage_data["hit"] = b + 0.5
    k.key(b, {"root.z": 0}); k.key(b + 0.22, {"root.z": 1.7}, "out"); k.key(b + 0.46, {"root.z": 0}, "in"); k.key(b + 0.54, pose(**dict(up, sq=-0.12))); k.key(b + 0.70, pose(**up)); face(k, (0, "smug"), (a, "grin"), (b, "laugh")); cam(s, (0, 0.9, 12.4, 2.1, 0.4, 1.2, 3.9, 50), ("1", -0.4, 11.6, 2.0, 0.4, 1.2, 4.3, 50)); shake(s, [b + 0.47], 0.35)


@shot("checkout")
def p_treat(s):
    """His hand walks to the chocolate all by itself."""
    k = kubo(s, 4.5, 0.7, 12); a, g = sync(s, 8, "almost"), sync(s, 8, "last"); k.key(a - 0.1, {"root.yaw": 12}); k.key(a + 0.2, {"root.yaw": -72}); q = dict(IDLE, tp=-3); r = dict(IDLE, la_s=30, la_b=20, tp=2); ky(k, 0, **q); ky(k, a, **q); ky(k, g - 0.35, **r); pop(k, g, r, dict(IDLE, la_s=78, la_b=10, tp=10)); face(k, (0, "joy"), (a + 0.1, "sus"), (g, "sparkle")); s.stage_data["got"] = g + 0.12
    cam(s, (0, 6.4, 13.2, 4.9, 5.3, 0.2, 3.75, 43), (a, 7.0, 12.6, 4.8, 5.5, 0.2, 3.75, 42), ("1", 7.8, 11.2, 4.6, 5.6, 0.2, 3.7, 42))


@shot("checkout")
def p_you(s):
    """The manager shrugs: not me. Then Kubo looks at his own hand, and at us."""
    k = kubo(s, 2.3, 1.0, 4); m = boss(s, -1.0, -4.2, -4); a, b, c = sync(s, 9, "sneakiest"), sync(s, 9, "store"), sync(s, 9, "you") - 0.04; h = dict(IDLE, la_s=66, la_b=52, la_r=4); d = dict(h, hn=16, ht=22); ky(k, 0, **d); ky(k, b, **d); ky(k, b + 0.2, **dict(h, ht=-30)); ky(k, c - 0.1, **dict(h, ht=-30)); pop(k, c, dict(h, ht=-30), dict(h, hn=2, ht=-2)); face(k, (0, "love"), (a + 0.3, "sus"), (c, "shock"))
    sh = dict(la_s=46, ra_s=46, la_r=44, ra_r=44, la_b=70, ra_b=70, hl=12); ky(m, 0, **IDLE); pop(m, b + 0.05, IDLE, sh); face(m, (0, "happy"), (b, "worried")); 
    cam(s, (0, 1.6, 13.4, 5.0, 1.2, 0, 4.0, 43), (c - 0.05, 1.5, 12.8, 5.0, 1.15, 0, 4.0, 42), (c + 0.16, 1.7, 10.2, 4.8, 1.75, 0.8, 4.15, 38), ("1", 1.7, 9.8, 4.8, 1.75, 0.8, 4.15, 37))


@shot("promo")
def p_full(s):
    """The stand from the end of the long video, now with the long video on it."""
    k = kubo(s, 0.15, 1.2, -4); a = sync(s, 10, "full"); q = dict(IDLE, ra_s=140, ra_r=34, ra_b=4, tp=-5, hn=-12, ht=-22); ky(k, 0, **IDLE); pop(k, a - 0.25, IDLE, q, k=1.4); e = a + 0.75; ky(k, e, **q); pop(k, e, q, dict(IDLE, tp=5, hn=8, hl=8)); face(k, (0, "happy"), (a - 0.2, "epic"), (e, "grin")); s.stage_data["pop"] = a - 0.1
    cam(s, (0, 1.2, 17.0, 5.2, 2.0, -1, 4.95, 47), ("1", 1.5, 15.8, 5.2, 2.05, -1, 5.0, 46))


def build():
    n = os.environ["SHOT"]; f = 24 if n in X.FPS24 else 12; s = anim.Scene("pr_" + n, X.dur(n), "mk_" + ZONE[n]); s.fps_ = f; s.t0 = X.start(n); s.look = dict(M.LOOK, exposure=-0.62 if ZONE[n] == "checkout" else -0.34); s.stage = os.path.join(HERE, "stage.py"); s.stage_data = {"shot": n}; s.blur = float(os.environ.get("KB_BLUR", 0.22)); FN[n](s); return s


if __name__ == "__main__": print(" ".join(n for n in X.ORDER if n[0] == "p" and n not in FN) or "eksik yok")
