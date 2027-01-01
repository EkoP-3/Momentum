"""Çekimlerin hareketli eşyaları: zamanlayıcı, halı, pencere kanadı, pasta, krema, sandalye."""
import math, os, random, sys
HERE = os.path.dirname(os.path.realpath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "..", "scam-call"), os.path.expanduser("~/town-story-engine/bounce/render")]
import bpy
import gp_room as G, snack_stage as T, snack_kit as Q, sets as S
from snack_stage import Vector, Matrix, Euler, emit_mat, rad, sm
from sets import Batch
from snack_kit import P, fin
CREAM, PINK = ("#fff4e2", 0.5), ("#f08fa6", 0.5)


def bez(t, *K):
    if t <= K[0][0]: return K[0][1]
    for (a, x), (b, y) in zip(K, K[1:]):
        if t <= b: u = (t - a) / max(1e-6, b - a); u = u * u * (3 - 2 * u); return x + (y - x) * u if not isinstance(x, tuple) else tuple(p + (q - p) * u for p, q in zip(x, y))
    return K[-1][1]


def part(K, who, name):
    o = K.c["rigs"][who]["parts"][name]; out = {}
    for f, t in K.ts(): K.c["scene"].frame_set(f); out[f] = o.matrix_world.copy()
    K.c["scene"].frame_set(1); return out


def glue(K, ob, M, off, yaw=0.0, slide=None):
    def fn(t):
        d = slide(t) if slide else (0, 0, 0); l, q, _ = (M[int(round(t * K.fps)) + 1] @ Matrix.Translation([a + b for a, b in zip(off, d)]) @ Euler((0, 0, rad(yaw))).to_matrix().to_4x4()).decompose(); return dict(loc=l, quat=q)
    K.bake(ob, fn)


def dollop(name, s=1.0, seed=1, c=CREAM):
    """Kafaya ya da omuza yapışmış krema: birkaç yumuşak topak."""
    e = Q.empty(name); m = P(*c); r = random.Random(seed)
    for i in range(6): a = i * 1.05; q = r.uniform(0.16, 0.30) * s; G.blob("db", (0.26 * s * math.cos(a) * (i > 0), 0.26 * s * math.sin(a) * (i > 0), 0.05 * s + (0.16 * s if i == 0 else 0)), (q, q, q * 0.62), m, e, 16)
    return e


SPOTS = {"k": [("Head", (0.10, 0.10, 0.60), 1.15, CREAM), ("Torso", (0.55, 0.52, 0.55), 0.6, PINK)], "g": [("Head", (-0.15, 0.15, 0.78), 1.0, PINK)], "m": [("Head", (0.30, 0.1, 0.72), 0.9, CREAM), ("Torso", (-0.4, 0.52, 0.4), 0.7, PINK)], "d": [("Head", (0, 0.10, 0.70), 1.25, CREAM), ("Torso", (0.5, 0.52, 0.2), 0.7, CREAM)]}


def creamed(K, who, t0=-1.0):
    for w in who:
        for i, (pt, off, s, c) in enumerate(SPOTS[w]):
            o = dollop("cr_%s%d" % (w, i), s, ord(w) + i, c); dx = K.a.get("drip"); slide = (lambda t: (0, 0.62 * sm(t, dx, dx + 0.9), -0.10 * sm(t, dx, dx + 0.9) - 0.9 * sm(t, dx + 0.6, dx + 1.0))) if dx and w == "d" and i == 0 else None; glue(K, o, part(K, w, pt), off, slide=slide)
            if t0 > 0: K.show(o, t0)


def splats():
    """Duvarda ve koltukta krema lekeleri."""
    for i, (x, y, z, s) in enumerate(((4.3, G.YB + 0.05, 7.6, 0.9), (-3.9, G.YB + 0.05, 5.3, 0.7), (5.6, G.YB + 0.05, 4.4, 0.6))): o = dollop("sp%d" % i, s * 1.5, i + 9, (CREAM, PINK)[i % 2]); o.location = (x, y, z); o.rotation_euler = (rad(-90), 0, 0)


def fan(K, t0, at, n=46, seed=2):
    """Pasta patlaması: küçük, hızlı krema parçaları."""
    r = random.Random(seed); ms = [P(*CREAM), P(*PINK), P("#c98a4e", 0.8)]
    for i in range(n):
        s = r.uniform(0.07, 0.17); o = G.blob("bt", (0, 0, -40), (s, s, s * 0.8), ms[i % 3], None, 10); v = (r.uniform(-5.5, 5.5), r.uniform(-5.5, 4.5), r.uniform(6, 14))
        K.bake(o, lambda t, v=v: dict(loc=(at[0] + v[0] * (t - t0), at[1] + v[1] * (t - t0), at[2] + v[2] * (t - t0) - 13 * (t - t0) ** 2)) if t >= t0 else dict(loc=(0, 0, -40)))


def camera(K):
    e, c, b = G.tripod(0, K.a.get("ty", 11.0)); pr = K.a.get("press"); m = P("#0a0b0e", 0.1, coat=0.8); o = S.box("ld", (0, -0.325, 0.56), (0.62, 0.03, 0.30), m, bevel=0.01); o.parent = c; o.location = (0.42, -0.33, 0.50)
    if pr is not None:
        K.bake(b, lambda t: dict(loc=(-0.55, 0, 0.78 - (0.07 if pr <= t < pr + 0.16 else 0)))); K.bake(c, lambda t: dict(loc=(0, 0, 3.62), rot=(1.6 * math.exp(-9 * (t - pr)) * math.sin(50 * (t - pr)) if t > pr else 0, 0, 0)))
        L = S.box("lmp", (-0.30, -0.33, 0.62), (0.13, 0.05, 0.13), emit_mat("red", "#ff3b30", 5.0), bevel=0.02); L.parent = c; K.show(L, pr)
        x = Q.text("10", 0.27, emit_mat("clk", "#ff3b30", 4.0), c, (0.42, -0.36, 0.50), 0.004, rot=(math.pi / 2, 0, 0)); K.show(x, pr)
    return e, c


def sash(K, t0=None, shut=False):
    e = G.sash(3.56); K.bake(e, lambda t: dict(loc=(0, G.YB - 0.28, 3.56 if shut else 3.56 + 2.6 * (1 - min(1, max(0, (t - t0) / 0.13)) ** 2 if t0 is not None else 1)))); u = G.sash(7.20, 1.85); u.location[1] = G.YB - 0.50


def rug(K, t0=None):
    if K.a.get("norug"): return
    e = G.rug(); K.bake(e, lambda t: dict(loc=(0.3, 4.6 + 4.4 * (1 - (1 - min(1, max(0, (t - t0) / 0.34))) ** 2 if t0 is not None else 0), 0), rot=(0, 0, 16 * sm(t, t0, t0 + 0.34) if t0 is not None else 0)))


def probe(K):
    """El ucunun düğmeye uzaklığı (yalnız ölçüm)."""
    H = K.hands("k", "RightArm" if "RightArm" in K.c["rigs"]["k"]["parts"] else [p for p in K.c["rigs"]["k"]["parts"] if "ight" in p and "rm" in p][0], (0, 0, -1.0)); f = int(round((K.a["press"] + 0.14) * K.fps)) + 1; print("EL", K.a["shot"], [round(v, 2) for v in H[f].translation], "DUGME", (-0.43, 11.0, 3.46))


def leaf(K):
    e = Q.empty("leaf"); g = P("#3f8a52", 0.7); o = S.box("st", (0, 0, 0.28), (0.07, 0.07, 0.6), P("#6b4226", 0.7), bevel=0.01); o.parent = e
    for i in range(4): v = Q.empty("lv", (0, 0, 0.24 + 0.12 * i), e); v.rotation_euler = (0, rad(58), i * 1.9); o = S.box("lf", (0, 0, 0.24), (0.05, 0.24, 0.44), g, bevel=0.02); o.parent = v
    glue(K, e, part(K, "k", "Head"), (0.22, 0, 0.50))


def office(K):
    import scam_set as W
    e = W.chair(0, 0, 0, "#3d5f70", 4.0); M = part(K, "k", "Torso"); sp = K.a.get("seat", 1.38)
    R = K.c["rigs"]["k"]["parts"]["Torso"]
    def fn(t): m = M[int(round(t * K.fps)) + 1]; l, q, _ = m.decompose(); w = q.to_euler().z; return dict(loc=(l.x, l.y, 0), rot=(0, 0, math.degrees(w))) if not K.a.get("crash") or t < K.a["crash"] else None
    last = {}
    def g(t):
        d = fn(t)
        if d: last.update(d); return d
        u = t - K.a["crash"]; return dict(loc=(last["loc"][0] - 3.2 * u, last["loc"][1] + 1.2 * u, 1.6 * u), rot=(70 * u, -120 * u, last["rot"][2] + 260 * u))
    K.bake(e, g)


def table(K):
    h = K.a.get("crash"); tb = G.table(K.a.get("tx", 1.9)); ck = G.cake(); x, y = tb.location[0], tb.location[1]
    if h is None: ck.location = (x, y, 1.36); return
    K.bake(tb, lambda t: dict(rot=(-34 * sm(t, h, h + 0.22), 0, 0), loc=(x, y - 0.6 * sm(t, h, h + 0.22), 0)))
    K.bake(ck, lambda t: dict(loc=(x, y, 1.36)) if t < h else dict(loc=(x - 2.0 * (t - h), y - 1.2 * (t - h), 1.36 + 11.0 * (t - h) - 11.5 * (t - h) ** 2), rot=(-210 * (t - h), 120 * (t - h), 0))); fan(K, h + 0.02, (x, y, 2.2))


def screen(K):
    """Makinenin arka ekranı yakından: son fotoğraf küçülür, MEMORY FULL çıkar."""
    for n, t0, t1 in (("gp_shot", -1, K.a["full"]), ("gp_full", K.a["full"], 1e9)):
        o = Q.quad(n, [(0.52, 11.275, 2.65), (-0.52, 11.275, 2.65), (-0.52, 11.275, 3.27), (0.52, 11.275, 3.27)], Q.image_mat(n + "_m", n + ".png", 0.3, 1.0)); K.show(o, t0, t1)
    B = Batch("scf"); B.box((0, 11.25, 2.96), (1.16, 0.03, 0.74), P("#0a0b0e", 0.15, coat=0.8)); fin(B, 0.01)


def stage(ctx):
    K = T.Kit(ctx); a = K.a; n = a["shot"]; late = a.get("late", 0)
    if a.get("cam"): camera(K)
    if a.get("press") is not None and os.environ.get("PROBE"): probe(K)
    sash(K, a.get("slam"), a.get("shut", late >= 2)); rug(K, a.get("slip"))
    if late < 3: table(K)
    else: splats(); creamed(K, a.get("who", "kgmd"))
    if a.get("leaf"): leaf(K)
    if a.get("office"): office(K)
    if a.get("slip"): T.puff(K, a["slip"] + 0.42, (0.2, 2.6, 0.1), 9, 2.2, 0.34, "#e9dfc8", 3, 0.5, 0.5)
    if a.get("slam"): T.puff(K, a["slam"] + 0.12, (0, G.YB + 0.5, 3.7), 7, 1.8, 0.22, "#f3ead6", 5, 0.3, 0.4)
    if a.get("full") is not None: screen(K)
