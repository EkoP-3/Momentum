"""Hareketli eşyalar: fişler ve oyuncak uçak, koliler, kasa, fatura, damga, kartlar, hesap özeti, kalkış, kapı."""
import math, os, random, sys
HERE = os.path.dirname(os.path.realpath(__file__)); sys.path[:0] = [HERE, os.path.expanduser("~/town-story-engine/bounce/render")]
import bpy
import cg_set as G, snack_stage as T, snack_kit as Q, sets as S
from snack_stage import Vector, Matrix, Euler, emit_mat, rad, sm
from sets import Batch
from snack_kit import P, fin
TZ = G.TZ; R_, L_ = "Right Arm", "Left Arm"


def bez(t, *K):
    if t <= K[0][0]: return K[0][1]
    for (a, x), (b, y) in zip(K, K[1:]):
        if t <= b: u = (t - a) / max(1e-6, b - a); u = u * u * (3 - 2 * u); return x + (y - x) * u if not isinstance(x, tuple) else tuple(p + (q - p) * u for p, q in zip(x, y))
    return K[-1][1]


def part(K, who, name):
    o = K.c["rigs"][who]["parts"][name]; out = {}
    for f, t in K.ts(): K.c["scene"].frame_set(f); out[f] = o.matrix_world.copy()
    K.c["scene"].frame_set(1); return out


def glue(K, ob, M, off, rot=(0, 0, 0), slide=None):
    E = Euler([rad(v) for v in rot]).to_matrix().to_4x4()
    def fn(t): d = slide(t) if slide else (0, 0, 0); l, q, _ = (M[int(round(t * K.fps)) + 1] @ Matrix.Translation([a + b for a, b in zip(off, d)]) @ E).decompose(); return dict(loc=l, quat=q)
    K.bake(ob, fn)


def pile(parent=None, seed=1, n=7):
    """Büyük fiş yığını; orijini masada."""
    e = Q.empty("pile", parent=parent); r = random.Random(seed); sp = [(-0.95, 0.0), (-0.58, 0.16), (-0.60, -0.20), (0.60, -0.18), (0.95, 0.02), (0.60, 0.20), (-0.98, -0.34), (0.99, -0.32)][:n]
    for i, (x, y) in enumerate(sp): [G.chip((x + r.uniform(-.012, .012), y + r.uniform(-.012, .012), 0.072 * j), i, e, 0.17) for j in range((7, 5, 8, 8, 6, 5, 4, 5)[i])]
    return e


def st_bet(K):
    a, b = K.a["push"]; e = Q.empty("bet"); pile(e); p = G.plane((0, -0.05, 0.0), 0.115, 90, e); K.bake(e, lambda t: dict(loc=(0, bez(t, (a, 0.72), (b, 1.72)), TZ))); c = G.card("ck", None, w=0.72); h = K.a["card"]
    K.bake(c, lambda t: dict(loc=bez(t, (h, (1.7, 6.6, 3.4)), (h + 0.34, (-0.95, 1.05, TZ + 0.02))), rot=(0, 180 if False else 0, bez(t, (h, -220), (h + 0.34, 12)))))


def st_planes(K):
    L = math.dist(G.B0, G.B1); y0, z0 = G.B0; y1, z1 = G.B1; ang = math.degrees(math.atan2(z1 - z0, y0 - y1))
    for i in range(7):
        o = G.parcel(0, 0, 0, 1.15, 0, None, i)
        def fn(t, i=i): u = (i / 6.0 + 0.145 * t) % 1.1666; v = min(1, u); return dict(loc=(G.BX + 0.06 * (i % 2), y0 + (y1 - y0) * v, z0 + (z1 - z0) * v - 0.02), rot=(-ang, 0, 4 * (i % 3 - 1)), scale=1.0 if 0.01 < u < 1.0 else 0.001)
        K.bake(o, fn)
    if K.a.get("clip"):
        e = Q.empty("clip"); B = Batch("cb"); B.box((0, 0, 0), (1.05, 0.06, 1.4), P("#8a5f3c", 0.6)); B.box((0, -0.045, -0.06), (0.9, 0.03, 1.16), P("#f6efdc", 0.9)); B.box((0, -0.06, 0.64), (0.4, 0.06, 0.14), P("#c9ced6", 0.3, 0.8)); Q.adopt(fin(B, 0.015), e); K.carry(e, "k", L_, (-0.30, 0.25, -1.12), (-58, 0, 0))


def st_broke(K):
    a = part(K, "k", R_); b = part(K, "k", L_); e = Q.empty("box"); B = Batch("cbx"); g, d = P("#3f6a58", 0.4, 0.3), P("#1d2422", 0.8); B.box((0, 0, 0.40), (1.9, 1.15, 0.12), g); [B.box((s * 0.90, 0, 0.05), (0.1, 1.15, 0.8), g) for s in (-1, 1)]; [B.box((0, s * 0.53, 0.05), (1.9, 0.1, 0.8), g) for s in (-1, 1)]; B.box((0, 0, 0.28), (1.7, 0.95, 0.1), d); B.box((0, 0.62, 0.2), (0.7, 0.08, 0.08), P("#c9ced6", 0.3, 0.8)); B.box((0, 0.58, -0.28), (0.22, 0.08, 0.26), P("#c8963a", 0.3, 0.8)); Q.adopt(fin(B, 0.03), e)
    lid = Q.empty("lid", (0, -0.55, -0.35), e); B = Batch("ld"); B.box((0, 0.0, -0.5), (1.9, 0.1, 1.05), g); Q.adopt(fin(B, 0.03), lid); c = K.a["coin"]
    H1, H2 = K.hands("k", R_, (0, 0, -1.05)), K.hands("k", L_, (0, 0, -1.05)); Z = {f: (H1[f].translation + H2[f].translation) / 2 for f in H1}; F = lambda t: int(round(t * K.fps)) + 1  # noqa: E731
    K.bake(e, lambda t: dict(loc=Z[F(t)] + Vector((0, 0.10, -0.05)), rot=(8 * math.sin(t * 26) if t < c else 0, 0, 0))); K.bake(lid, lambda t: dict(loc=(0, -0.55, -0.35), rot=(14 * math.sin(t * 24 + 1) if t < c else 6 * math.exp(-5 * (t - c)) * math.sin(20 * t), 0, 0)))
    o = Q.empty("coin"); q = Q.lathe("cn", [(0, -0.03), (0.17, -0.03), (0.17, 0.03), (0, 0.03)], P("#e0a93a", 0.25, 0.8), o, 24); y = Z[F(c)].y + 0.1; z = Z[F(c)].z - 0.3; fl = math.sqrt(max(0.1, 2 * (z - 0.17) / 26))
    def fn(t):
        u = t - c
        if u < 0: return dict(loc=(0, y, z + 0.1), scale=0.001)
        if u < fl: return dict(loc=(0.1, y, z - 13 * u * u), rot=(400 * u, 30, 0), scale=1)
        v = u - fl; return dict(loc=(0.1 + 1.0 * v, y + 0.5 * v, 0.17 + abs(math.sin(v * 11)) * 0.7 * math.exp(-5 * v)), rot=(90, 300 * v, 20), scale=1)
    K.bake(o, fn); m = Q.empty("moth"); w = [Q.empty("w%d" % i, (0, 0, 0), m) for i in (0, 1)]; bd = S.box("mb", (0, 0, 0), (0.07, 0.22, 0.07), P("#6a5341", 0.9), bevel=0.02); bd.parent = m
    for i, s in enumerate((-1, 1)): x = S.box("mw", (s * 0.15, 0, 0), (0.28, 0.24, 0.02), P("#cdbf9f", 0.9), bevel=0.01); x.parent = w[i]; K.bake(w[i], lambda t, s=s: dict(rot=(0, s * (35 * math.sin(t * 52) - 15), 0)))
    K.bake(m, lambda t: dict(loc=(-0.5 - 1.1 * max(0, t - c) - 0.15 * math.sin(t * 9), y + 0.9, z - 0.2 + 1.15 * max(0, t - c) + 0.12 * math.sin(t * 14)), rot=(30, 0, 30), scale=1.25 if t > c else 0.001))


def paper_(name, pic, w, h, parent=None, face=1, back="#efe7d2"):
    """Duran kâğıt: orijini üst kenarın ortası."""
    e = Q.empty(name, parent=parent); o = S.box(name + "b", (0, 0, -h / 2), (w, 0.02, h), P(back, 0.9), bevel=0); o.parent = e; f = G.img(name + "f", 0, face * 0.016, -h / 2, w * 0.985, h * 0.985, pic, e, 0.10, 0.9, face); return e, f


def st_bill(K):
    u = K.a["unroll"]; pd = K.a.get("paid"); H1, H2 = K.hands("f", R_, (0, 0, -1.0)), K.hands("f", L_, (0, 0, -1.0)); F = lambda t: int(round(t * K.fps)) + 1; w, h = 2.0, 4.05  # noqa: E731
    e, f = paper_("bill", "bill", w, h)
    if pd: e2, f2 = paper_("billp", "paid", w, h, e); K.show(e2, pd); e2.location = (0, 0.03, 0)
    K.bake(e, lambda t: dict(loc=(H1[F(t)].translation + H2[F(t)].translation) / 2 + Vector((0, 0.14, 0.12)), rot=(2.2 * math.sin(t * 7) * math.exp(-1.2 * max(0, t - max(u, 0) - .2)) if t > u else 0, 0, -8), scale=(1, 1, bez(t, (u, 0.16), (u + 0.24, 1.03), (u + 0.34, 0.97), (u + 0.44, 1.0)) if u >= 0 else 1)))
    if u >= 0: r = Q.lathe("roll", [(0, -w / 2), (0.16, -w / 2), (0.16, w / 2), (0, w / 2)], P("#e3d8bd", 0.9), None, 20); r.rotation_mode = "XYZ"; K.bake(r, lambda t: dict(loc=(H1[F(t)].translation + H2[F(t)].translation) / 2 + Vector((0, 0.16, 0.12 - h * bez(t, (u, 0.16), (u + 0.24, 1.0)))), rot=(0, 90, -8), scale=1.0 if t < u + 0.24 else 0.001))
    if pd:
        s = Q.empty("stp"); B = Batch("stp"); B.box((0, 0, -0.15), (0.9, 0.5, 0.18), P("#2f8a4e", 0.5)); B.box((0, 0, 0.1), (0.24, 0.24, 0.4), P("#6b4226", 0.4, coat=0.4)); Q.adopt(fin(B, 0.04), s); K.carry(s, "k", R_, (0, 0, -1.25))


def st_five(K):
    e = Q.empty("cash"); B = Batch("cs"); g, g2, c = P("#7fb08a", 0.85), P("#a9cdb0", 0.9), P("#f6efdc", 0.9); [B.box((0.02 * ((i * 7) % 3 - 1), 0.055 * i - 0.14, 0), (2.3, 0.05, 0.98), g if i % 2 else g2) for i in range(6)]; B.box((0, 0, 0), (1.66, 0.40, 1.02), c); Q.adopt(fin(B, 0.012), e); Q.text("$5,000", 0.40, P("#c8322f", 0.6), e, (0, 0.205, 0), 0.008); H1, H2 = K.hands("k", R_, (0, 0, -1.0)), K.hands("k", L_, (0, 0, -1.0)); K.bake(e, lambda t: dict(loc=(lambda f: (H1[f].translation + H2[f].translation) / 2 + Vector((0, 0.35, 0.05)))(int(round(t * K.fps)) + 1), rot=(-6, 0, 3 * math.sin(t * 5))))


def st_ask(K):
    a, b = K.a["paper"]; e = G.flat("loan", 0, 0, 0, 1.15, 1.45, "loan", 0, None, 0.1, 0.9); K.bake(e, lambda t: dict(loc=bez(t, (a, (2.6, 2.3, 3.0)), (b, (0.55, 2.45, 2.325))), rot=(0, 0, bez(t, (a, 60), (b, 14)))))


def st_no(K):
    h = K.a["stamp"]; a = G.flat("loan", 0.1, 2.55, 2.32, 1.75, 2.1, "loan", 3, None, 0.1, 0.9); b = G.flat("nop", 0.1, 2.55, 2.326, 1.75, 2.1, "no", 3, None, 0.1, 0.9); K.show(b, h)
    s = Q.empty("stp"); B = Batch("stp"); B.box((0, 0, 0.11), (1.25, 0.62, 0.22), P("#d2302c", 0.5)); B.box((0, 0, 0.30), (0.5, 0.34, 0.16), P("#4a2a1c", 0.4, coat=0.4)); Q.adopt(fin(B, 0.05), s); Q.lathe("sth", [(0.14, 0.36), (0.12, 0.7), (0.24, 0.95), (0.22, 1.12), (0, 1.18)], P("#4a2a1c", 0.35, coat=0.5), s, 24)
    K.bake(s, lambda t: dict(loc=bez(t, (0, (1.45, 1.85, 4.3)), (h - 0.14, (1.35, 1.8, 4.7)), (h, (0.1, 2.45, 2.34)), (h + 0.20, (0.1, 2.45, 2.34)), (h + 0.38, (1.45, 1.9, 4.0))), rot=(0, 0, bez(t, (h, 3), (h + .38, -20))))); T.puff(K, h, (0.1, 2.9, 2.45), 7, 1.3, 0.13, "#efe7d2", 4, 0.3, 0.35)


def st_home(K):
    e = Q.empty("case"); B = Batch("cse"); m = P("#8a5f3c", 0.5, coat=0.3); B.box((0, 0, -0.75), (0.5, 1.7, 1.15), m); [B.box((0, s * 0.5, -0.75), (0.53, 0.16, 1.18), P("#5a3a24", 0.5)) for s in (-1, 1)]; B.box((0, 0, -0.10), (0.1, 0.6, 0.1), P("#3a2618", 0.5)); [B.box((0, s * 0.27, -0.14), (0.1, 0.08, 0.16), P("#c8963a", 0.3, 0.8)) for s in (-1, 1)]; Q.adopt(fin(B, 0.05, 3), e)
    M = K.hands("k", L_, (0, 0, -1.0)); N = part(K, "k", "Torso"); F = lambda t: int(round(t * K.fps)) + 1; K.bake(e, lambda t: dict(loc=M[F(t)].translation, rot=(4 * math.sin(t * 13), 0, math.degrees(N[F(t)].to_euler().z))))  # noqa: E731


def st_vegas(K):
    e = Q.empty("fly"); G.plane((0, 0, -3), 1.0, 180, e, gear=False); D = K.n / K.fps; K.bake(e, lambda t: dict(loc=(6.0 - 9.5 * t / D, -14, 1.6 + 0.25 * math.sin(t * 3)), rot=(7 + 3 * math.sin(t * 2.2), -5, 8)))
    for s, c in ((1, "#ff4a3d"), (-1, "#5dff8a")): o = S.box("nv", (-2.1 * -1, s * 8.4, -0.95), (0.3, 0.3, 0.3), emit_mat("nv%d" % s, c, 5), bevel=0.08); o.parent = e
    for i in range(9):
        r = random.Random(i + 5); o = Q.empty("cl"); [setattr(S.box("c", (r.uniform(-4, 4), r.uniform(-1, 1), r.uniform(-.5, .5)), (r.uniform(3, 6), 2, r.uniform(0.9, 1.7)), P("#4a4f86", 1.0), bevel=0.4), "parent", o) for _ in range(4)]; x0, y, z = -26 + 7 * i, (-30, -24, -38)[i % 3], (9, 12.5, 11, -6)[i % 4]; K.bake(o, lambda t, x0=x0, y=y, z=z: dict(loc=(x0 + 3.5 * t, y, z)))


def bundle(parent=None):
    e = Q.empty("cash", parent=parent); B = Batch("cs"); [B.box((0.02 * ((i * 7) % 3 - 1), 0, 0.03 + 0.05 * i), (1.25, 0.58, 0.045), P("#7fb08a", 0.85) if i % 2 else P("#a9cdb0", 0.9)) for i in range(6)]; B.box((0, 0, 0.155), (0.30, 0.62, 0.34), P("#f6efdc", 0.9)); Q.adopt(fin(B, 0.01), e); return e


def st_last(K):
    a, b = K.a["pay"]; c, d = K.a["chips"]; e = bundle(); K.bake(e, lambda t: dict(loc=bez(t, (0, (0.35, 0.75, TZ)), (a, (0.35, 0.75, TZ)), (b, (0.25, 2.05, TZ)), (c - 0.25, (0.25, 2.05, TZ)), (c + 0.05, (1.5, 3.1, TZ))), rot=(0, 0, bez(t, (a, 10), (b, -8))))); q = pile(); K.bake(q, lambda t: dict(loc=(0.1, bez(t, (c, 3.15), (d, 1.15)), TZ), scale=1.0))


def cards_(K, deal):
    """İki kart Kubo'ya (kâğıt: K ve 6), iki kart kurpiyere (9 ve kapalı)."""
    for i, (pic, to, rz, up) in enumerate((("ck", (0.36, 0.62), 5, 1), ("c9", (0.42, 2.55), -3, 1), ("c6", (-0.14, 0.74), -6, 1), ("c5", (-0.36, 2.55), 3, 0))):
        c = G.card(pic, w=0.74); t0 = deal[i] if deal else -1; Z = TZ + 0.012 + (0.02 if i == 2 else 0)
        K.bake(c, lambda t, t0=t0, to=to, rz=rz, up=up, Z=Z: dict(loc=(lambda u: (-2.4 + (to[0] + 2.4) * u, 3.1 + (to[1] - 3.1) * u, Z + 0.5 * math.sin(math.pi * u)))(bez(t, (t0, 0.0), (t0 + 0.26, 1.0))), rot=(0, 0 if up else 180, rz + 200 * (1 - bez(t, (t0, 0.0), (t0 + 0.26, 1.0)))), scale=1.0 if t >= t0 else 0.001))


def st_table(K): cards_(K, K.a["deal"]); q = pile(None, 2); q.location = (0, 1.72, TZ)


def st_sweat(K):
    cards_(K, None); q = pile(None, 2); q.location = (0, 1.72, TZ); a, b = K.a["hit"]; r, D = K.a["flip"]; c = G.card("c5", w=0.74); cm = K.a.get("lens", (0.30, 4.55, 4.66))
    def fn(t):
        if t < r: u = bez(t, (a, 0.0), (b, 1.0)); return dict(loc=(-2.4 + 1.55 * u, 3.1 - 2.3 * u, TZ + 0.03 + 0.4 * math.sin(math.pi * u)), rot=(0, 180, 200 * (1 - u) - 4))
        v = (t - r) / (D - r); v2 = v ** 1.5; return dict(loc=(-0.85 + (cm[0] + 0.85) * v2, 0.8 + (cm[1] - 0.8) * v2, TZ + 0.03 + (cm[2] - TZ) * min(1, v ** 0.9)), rot=(-82 * min(1, v * 1.6), 180, -4 + 4 * v), scale=1 + 0.9 * v2)
    K.bake(c, fn); M = part(K, "k", "Head"); m = P("#8fd0f0", 0.08, coat=0.9)
    for i, (x, t0) in enumerate(((0.42, 0.05), (-0.36, 0.35), (0.12, 0.65), (-0.50, 0.85))):
        d = Q.lathe("dr", [(0, -0.085), (0.055, -0.065), (0.075, -0.02), (0.055, 0.035), (0.018, 0.10), (0, 0.13)], m, None, 14); glue(K, d, M, (x, 0.60, 0.46), slide=lambda t, t0=t0: (0, 0.02 if t > t0 else -0.6, -0.55 * max(0, t - t0) ** 1.3))


def st_sheet(K, who="p", pic="stmt"):
    H1, H2 = K.hands(who, R_, (0, 0, -1.0)), K.hands(who, L_, (0, 0, -1.0)); F = lambda t: int(round(t * K.fps)) + 1; e = Q.empty("sheet"); w, h = 1.95, 2.35  # noqa: E731
    o = S.box("shb", (0, 0, 0), (w, 0.02, h), P("#dcd3bd", 0.9), bevel=0); o.parent = e; G.img("shf", 0, -0.016, 0, w * 0.985, h * 0.985, pic, e, 0.25, 0.9, -1); G.img("shk", 0, 0.016, 0, 0.9, 0.9 * 0.3, "bank", e, 0.0, 0.9, 1); C = Vector((0.25, 7.1, 4.75)); one = K.a["shot"] == "monday"
    def fn(t): p = (H1[F(t)].translation + H2[F(t)].translation) / 2 + Vector((0, 0.14, -0.30)); u = bez(t, (0.02, 0.0), (0.42, 1.0)) if one else 1.0; return dict(scale=1.0 if one else 0.5, loc=C + (p + Vector((0, 0, 0 if one else 0.36)) - C) * u, rot=(-22 * u + (1.2 * math.sin(t * 30) if (not one and t > 0.6) else 0), 0, 0))
    K.bake(e, fn)


def st_where(K):
    h = K.a["slam"]; e = G.flat("st2", 0, 0, 0, 1.5, 1.85, "stmt", 0, None, 0.2, 0.9); K.bake(e, lambda t: dict(loc=bez(t, (0.10, (0.9, 1.9, 4.4)), (h, (0.75, 2.45, 2.33))), rot=(0, 0, bez(t, (0.1, 50), (h, 16))))); T.puff(K, h, (0.75, 3.1, 2.4), 6, 1.2, 0.12, "#efe7d2", 4, 0.3, 0.35)


def st_vegas2(K):
    """Cebinden bir fiş düşer, masanın kenarında döner."""
    e = Q.empty("ch"); G.chip((0, 0, 0.0), 0, e, 0.24); z = Q.empty("cz", (0, 0, 0), e); z.rotation_euler = (math.pi, 0, 0); G.chip((0, 0, 0.0), 0, z, 0.24); a = K.a["drop"]; x, y = 2.45, 3.0; f = math.sqrt(2 * 0.95 / 26)
    def fn(t):
        u = t - a
        if u < 0: return dict(loc=(x, y, 3.5), scale=0.001)
        if u < f: return dict(loc=(x, y, 3.5 - 13 * u * u), rot=(500 * u, 20, 0), scale=1)
        v = u - f; return dict(loc=(x - 0.5 * v, y + 0.1 * v, 2.57 + abs(math.sin(v * 10)) * 0.8 * math.exp(-3.5 * v)), rot=(90, 400 * v, 15), scale=1)
    K.bake(e, fn)


def st_flying(K):
    e = Q.empty("to"); G.plane((0, 0, 0), 1.0, 180, e)
    def fn(t): return dict(loc=(13 - 15 * t, -24, 5.0 + 6.2 * t + 1.2 * t * t), rot=(0, 15 + 4 * t, 0))
    K.bake(e, fn)


def st_door(K):
    a, b = K.a["swing"]; e = Q.empty("leaf", (1.95, 0.05, 0)); B = Batch("lf"); m = P("#8a2c34", 0.4, coat=0.4); B.box((-1.95, 0, 3.6), (3.86, 0.2, 7.15), m); [B.box((-1.95 + sx * 0.92, 0.11, z), (1.45, 0.06, h), P("#9c3a42", 0.4, coat=0.4)) for sx in (-1, 1) for z, h in ((1.8, 2.4), (5.0, 3.0))]; B.box((-3.5, 0.2, 3.3), (0.22, 0.26, 0.22), P("#c8963a", 0.25, 0.9)); Q.adopt(fin(B, 0.03), e); K.bake(e, lambda t: dict(loc=(1.95, 0.2, 0), rot=(0, 0, -104 * bez(t, (a, 0.12), (b, 1.0)))))
    if K.a.get("box"):
        H1, H2 = K.hands("k", R_, (0, 0, -1.0)), K.hands("k", L_, (0, 0, -1.0)); F = lambda t: int(round(t * K.fps)) + 1; c = Q.empty("gift"); x = G.parcel(0, 0, -0.8, 2.3, 0, c, 0); x.scale = (1.0, 0.72, 1); K.bake(c, lambda t: dict(loc=(H1[F(t)].translation + H2[F(t)].translation) / 2 + Vector((0, 0.62, 0.0)), rot=(4, 0, 2 * math.sin(t * 5))))  # noqa: E731
    else: G.parcel(1.35, -0.75, 0.05, 1.3, 14, None, 0)


def st_fedex(K):
    for x, y, m in ((-3.1, 0.6, 2), (3.2, 0.3, 3), (-4.6, 0.1, 3), (4.8, -0.4, 2)): [G.parcel(x + 0.05 * (j % 2), y, 1.04 * j, 1.15, (-6, 9, 3)[j % 3], None, 1) for j in range(m)]
    e = Q.empty("tch"); G.chip((0, 0, 0.0), 0, e, 0.24); z = Q.empty("cz", (0, 0, 0), e); z.rotation_euler = (math.pi, 0, 0); G.chip((0, 0, 0.0), 0, z, 0.24); a = K.a["toss"]; H = K.hands("k", R_, (0, 0, -1.1)); F = lambda t: int(round(t * K.fps)) + 1; D = K.n / K.fps; p = H[min(K.n, F(a))].translation.copy(); cm = Vector((0.2, 12.9, 5.1))  # noqa: E731
    def fn(t): u = max(0, (t - a) / max(.01, D - a)); return dict(loc=p + (cm - p) * u + Vector((0, 0, 1.6 * math.sin(math.pi * u))), rot=(90 + 560 * u, 0, 20), scale=1 if t >= a else 0.001)
    K.bake(e, fn)


def stage(ctx):
    K = T.Kit(ctx); n = K.a["shot"]
    f = dict(bet=st_bet, planes=st_planes, broke=st_broke, bill=st_bill, five=st_five, ask=st_ask, no=st_no, home=st_home, vegas=st_vegas, last=st_last, table=st_table, sweat=st_sweat, monday=st_sheet, sum=st_sheet, where=st_where, vegas2=st_vegas2, fortune=st_bill, flying=st_flying, package=st_door, fred=st_door, fedex=st_fedex)[n]; f(K)
    if n in ("broke", "bill", "five", "fortune"): K.a.pop("clip", None); st_planes(K)
