"""Mekânlar: home (Kubo'nun odası), office (çağrı merkezi), queue (900 kişilik bekleme salonu). Karakter (0,0)'da masanın arkasında, kamera +y'de; +x ekranın solu."""
import math, os, random, sys
sys.path[:0] = [os.path.dirname(os.path.realpath(__file__)), os.path.join(os.path.dirname(os.path.realpath(__file__)), "..", "market-tricks"), os.path.expanduser("~/town-story-engine/bounce/render")]
import bpy
import sets as S, snack_kit as Q, snack_rooms as R, market_kit as M
from sets import Batch, emit_mat
from snack_kit import P, fin
rad = math.radians; H = 13.5


def img(name, x, y, z, w, h, pic, face=1, parent=None, emit=0.0, rough=0.5, rx=0.0):
    c, q = math.cos(rad(rx)), math.sin(rad(rx)); f = face; pts = [(x + f * a * w / 2, y - f * b * h / 2 * q, z + b * h / 2 * c) for a, b in ((1, -1), (-1, -1), (-1, 1), (1, 1))]
    return Q.quad(name, pts, Q.image_mat(name + "_m", "sc_%s.png" % pic, rough, emit), parent)


def flat(name, x, y, z, w, d, pic, yaw=0.0, parent=None, emit=0.0):
    """Picture lying on a table, read from the camera side."""
    e = Q.empty(name, (x, y, z), parent); Q.quad(name, [(w / 2, d / 2, 0), (-w / 2, d / 2, 0), (-w / 2, -d / 2, 0), (w / 2, -d / 2, 0)], Q.image_mat(name + "_m", "sc_%s.png" % pic, 0.6, emit), e); e.rotation_euler = (0, 0, rad(yaw)); return e


def mug(col="#f4efe4", x=0, y=0, z=0, s=1.0, yaw=20, coffee=True, parent=None):
    e = Q.empty("mug", (x, y, z), parent); m = P(col, 0.25, coat=0.5); Q.lathe("mg", [(0, 0), (0.24, 0), (0.28, 0.04), (0.30, 0.62), (0.27, 0.64), (0.25, 0.58), (0.24, 0.08), (0, 0.08)], m, e, 28)
    if coffee: Q.lathe("cf", [(0, 0.50), (0.25, 0.50)], P("#3b2014", 0.15), e, 24)
    for k in range(7): a = math.pi * (k + 0.5) / 7; o = S.box("mh", (0.28 + 0.17 * math.sin(a), 0, 0.33 + 0.19 * math.cos(a)), (0.07, 0.09, 0.11), m, bevel=0.02); o.rotation_euler = (0, a + math.pi / 2, 0); o.parent = e
    e.scale = (s,) * 3; e.rotation_euler = (0, 0, rad(yaw)); return e


def phone(pic, w=1.0, parent=None, emit=0.9):
    """Phone standing upright, screen toward +y, origin at its centre."""
    e = Q.empty("phone", parent=parent); B = Batch("ph"); h = w * 2.0; B.box((0, -0.05 * w, 0), (w * 1.09, 0.13 * w, h * 1.045), P("#1a1c22", 0.25, 0.4, coat=0.5)); Q.adopt(fin(B, 0.05 * w, 3), e); e["scr"] = 1; img("scr", 0, 0.022 * w, 0, w, h, pic, 1, e, emit, 0.2); return e


def plant(x, y, z=0, s=1.0, seed=1):
    r = random.Random(seed); e = Q.empty("plant", (x, y, z)); Q.lathe("pot", [(0, 0), (0.42, 0), (0.56, 0.9), (0.62, 0.9), (0.62, 1.04), (0.52, 1.04), (0.50, 0.9), (0, 0.88)], P("#c9694a", 0.7), e, 26)
    for k in range(13):
        a = 2 * math.pi * k / 13 + r.uniform(-.2, .2); t = r.uniform(18, 52); L = r.uniform(1.1, 1.9); o = S.box("leaf", (0, 0, 0), (0.30, 0.06, L), P(("#3f8f55", "#56a866", "#2f7547")[k % 3], 0.5), bevel=0.03)
        o.location = (0.10 * math.cos(a) + math.sin(rad(t)) * L / 2 * math.cos(a), 0.10 * math.sin(a) + math.sin(rad(t)) * L / 2 * math.sin(a), 0.95 + math.cos(rad(t)) * L / 2); o.rotation_euler = (0, rad(t), a); o.parent = e
    e.scale = (s,) * 3; return e


def desk(x, y, w, d, top, front, z=2.55, panel=True):
    B = Batch("desk"); B.box((x, y, z - 0.10), (w, d, 0.20), top)
    if panel: B.box((x, y + d / 2 - 0.25, (z - 0.2) / 2 + 0.10), (w - 0.5, 0.12, z - 0.5), front)
    for s in (-1, 1): B.box((x + s * (w / 2 - 0.16), y, (z - 0.2) / 2), (0.18, d - 0.3, z - 0.2), front)
    fin(B, 0.035)


def chair(x, y, yaw, col, tall=4.6):
    e = Q.empty("chair", (x, y, 0)); B = Batch("chr"); m, k = P(col, 0.7), P("#26282e", 0.5, 0.4)
    B.box((0, 0, 0.86), (1.9, 1.7, 0.26), m); B.box((0, -0.92, 1.0 + (tall - 2.0) / 2 + 0.1), (1.8, 0.26, tall - 1.9), m); B.box((0, -0.1, 0.5), (0.20, 0.20, 0.6), k)
    for i in range(5): B.box((0.45 * math.cos(i * 1.257), 0.45 * math.sin(i * 1.257), 0.22), (1.0, 0.16, 0.12), k, i * 72)
    Q.adopt(fin(B, 0.07), e); e.rotation_euler = (0, 0, rad(yaw)); return e


def window(x, z, w, h, pic, y, frame="#f4efe4", emit=1.1, bars=(2, 2)):
    img("win", x, y + 0.03, z, w, h, pic, 1, emit=emit); B = Batch("wf"); m = P(frame, 0.5)
    for s in (-1, 1): B.box((x + s * w / 2, y + 0.14, z), (0.22, 0.30, h + 0.2), m); B.box((x, y + 0.14, z + s * h / 2), (w + 0.2, 0.30, 0.22), m)
    for i in range(1, bars[0]): B.box((x - w / 2 + w * i / bars[0], y + 0.10, z), (0.10, 0.14, h), m)
    for i in range(1, bars[1]): B.box((x, y + 0.10, z - h / 2 + h * i / bars[1]), (w, 0.14, 0.10), m)
    B.box((x, y + 0.34, z - h / 2 - 0.12), (w + 0.7, 0.70, 0.14), m); fin(B, 0.03)


# ------------------------------------------------------------------ Kubo'nun odası
def home(lk):
    yb = -5.2; R.floor_planks("hp", -15, 15, -5.4, 15, [("#a87446", "#bc8757"), ("#9c6a3e", "#b27d4e"), ("#b58151", "#c69262")])
    W = Batch("hw"); wm = R.wallpaper("hwp", "#31516a", "#365a75", 1.3); W.box((0, yb - 0.2, H / 2), (30, 0.4, H), wm); B = Batch("ht"); t = P("#efe6d3", 0.5); B.box((0, yb + 0.08, 0.35), (30, 0.16, 0.7), t); B.box((0, yb + 0.08, 9.9), (30, 0.14, 0.24), t); W.build(); fin(B, 0.03)
    for s in (-1, 1): L = Batch("hs%d" % s); L.box((s * 12.2, 4, H / 2), (0.4, 19, H), P("#35566f", 0.9)); S.cutaway(L.build(), (s * 12, 4, 5), (-s, 0, 0))
    window(5.9, 6.4, 4.2, 4.6, "dusk", yb); cu = Batch("cur"); c1 = P("#d9a24a", 0.9)
    for s in (-1, 1):
        for k in range(5): cu.box((5.9 + s * (2.35 + 0.28 * k), yb + 0.42 + 0.10 * (k % 2), 6.2), (0.30, 0.22, 6.0), c1)
    cu.box((5.9, yb + 0.5, 9.25), (7.4, 0.14, 0.14), P("#6b4226", 0.4)); fin(cu, 0.05)
    B = Batch("shelf"); wd = P("#7a4a26", 0.45)                                              # kitaplık
    for z in (0.15, 2.3, 4.4, 6.5, 8.4): B.box((-6.6, yb + 0.85, z), (4.2, 1.5, 0.18), wd)
    for s in (-1, 1): B.box((-6.6 + s * 2.1, yb + 0.85, 4.25), (0.2, 1.5, 8.5), wd)
    r = random.Random(7); cols = ["#c8553d", "#e0b04a", "#3f7f6b", "#4d6fa8", "#efe6d3", "#8c4a6b", "#2c3e5a"]
    for z in (0.24, 2.39, 4.49):
        x = -8.5
        while x < -5.0 - (1.2 if z == 2.39 else 0):
            w, h = r.uniform(.18, .36), r.uniform(1.2, 1.75); B.box((x + w / 2, yb + 0.9, z + h / 2), (w - .02, 1.0, h), P(r.choice(cols), 0.7)); x += w
    fin(B, 0.02, 1); plant(-5.3, yb + 0.9, 2.39, 0.62, 3); plant(-7.5, yb + 0.9, 6.59, 0.75, 5); plant(9.9, yb + 1.4, 0, 2.1, 8)
    for i, c in enumerate(("#f2a33c", "#f2a33c", "#f2a33c")): o = M.item("can", s=1.0); o.location = (-6.1 + 0.8 * i - (0.4 if i == 2 else 0), yb + 0.9, 6.59 + (0.9 if i == 2 else 0) * 1.0) if i < 2 else (-5.7, yb + 0.9, 6.59 + 0.84)
    lamp = Q.empty("lamp", (-3.3, yb + 1.6, 0)); Q.lathe("lb", [(0, 0), (0.75, 0), (0.75, 0.10), (0.08, 0.16), (0.08, 6.1), (0, 6.1)], P("#2b2d33", 0.35, 0.6), lamp, 24); Q.lathe("ls", [(1.0, 5.6), (0.62, 7.1)], emit_mat("shade", "#ffd9a0", 1.5), lamp, 30)
    rg = Batch("rug"); [rg.box((0, 4.6, 0.02 + 0.012 * k), (13 - 1.4 * k, 7.4 - 1.4 * k, 0.03), P(c, 0.95)) for k, c in enumerate(("#8c3b3b", "#efe0c0", "#b5533f"))]; rg.build(shadows=False)
    desk(0, 2.5, 8.2, 2.9, Q.grain("dt", "#c08a55", "#d09c66", "x", 0.35, 0.3), P("#efe6d3", 0.5)); chair(0, -0.45, 0, "#74283a", 4.4); R.ceiling(30, 24, H)
    mon = Q.empty("mon", (-2.9, 2.2, 2.55)); mon.rotation_euler = (0, 0, rad(28)); B = Batch("mn"); k = P("#22252c", 0.35, 0.2); B.box((0, 0, 1.35), (2.3, 0.16, 1.5), k); B.box((0, -0.05, 0.35), (0.2, 0.2, 0.7), k); B.box((0, 0, 0.04), (1.0, 0.7, 0.08), k); B.box((0, 0.10, 1.35), (1.9, 0.03, 1.1), P("#31343d", .5)); Q.adopt(fin(B, 0.04), mon)
    Q.aim(Q.lamp_light("key", "AREA", (5.5, 10.5, 10.5), "#ffe6c4", 1150, (6, 5)), (0, 0, 3.6)); Q.aim(Q.lamp_light("fill", "AREA", (-9, 9, 8), "#b9cdf5", 420, (8, 6), shadow=False), (0, 0, 3.4)); Q.aim(Q.lamp_light("rim", "AREA", (-5.0, -3.6, 9.2), "#ffc98a", 520, (3, 3)), (0, 0.4, 4)); Q.lamp_light("lamp", "POINT", (-3.3, yb + 1.8, 6.2), "#ffbe73", 210, 0.6)


# ------------------------------------------------------------------ çağrı merkezi
SEATS = [(6.3, -4.6, 1), (-6.3, -4.6, 1), (1.9, -8.6, 1), (-2.9, -8.6, 1), (7.4, -9.0, 1), (-7.6, -9.0, 1)]


def station(x, y, seed):
    r = random.Random(seed); desk(x, y + 1.9, 4.4, 2.0, P("#cfd3d6", 0.5), P("#8d98a3", 0.7)); chair(x, y - 0.4, 0, "#3d4654", 4.0); B = Batch("st"); k = P("#22252c", 0.4)
    B.box((x + 1.0, y + 2.1, 3.25), (1.5, 0.14, 1.0), k); B.box((x + 1.0, y + 2.1, 2.7), (0.16, 0.16, 0.4), k); B.box((x - 1.2, y + 2.1, 2.72), (0.9, 0.7, 0.30), P(r.choice(("#f4efe4", "#e9d9a8")), 0.9), r.uniform(-15, 15)); fin(B, 0.03, 1); mug(r.choice(("#c8553d", "#3f7fd0", "#e0b04a")), x - 0.1, y + 2.4, 2.55, 0.9, r.uniform(0, 300))


def office(lk):
    yb = -13.0; T = Batch("car"); a, b = P("#59656b", 0.95), P("#525e64", 0.95); [T.box((i * 3, j * 3, -0.1), (2.98, 2.98, 0.2), a if (i + j) % 2 else b) for i in range(-6, 7) for j in range(-5, 6)]; T.build(shadows=False); S.plane("gr", -22, -17, 22, 20, -0.03, P("#454f54", 1))
    W = Batch("ow"); W.box((0, yb - 0.2, H / 2), (36, 0.4, H), P("#b9c3b4", 0.9)); W.build(); B = Batch("ob"); B.box((0, yb + 0.06, 1.6), (36, 0.12, 3.2), P("#7f9284", 0.8)); B.box((0, yb + 0.08, 3.25), (36, 0.16, 0.16), P("#5c6c60", 0.6)); fin(B, 0.02, 1)
    for s in (-1, 1): L = Batch("os%d" % s); L.box((s * 14, 1, H / 2), (0.4, 30, H), P("#aab5a6", 0.9)); S.cutaway(L.build(), (s * 14, 1, 5), (-s, 0, 0))
    C = Batch("oc"); C.box((0, 1, H + 0.2), (36, 32, 0.4), P("#c3c8c2", 0.95)); [C.box((i * 3, 1, H - 0.02), (0.08, 32, 0.06), P("#9aa39a", 0.9)) for i in range(-6, 7)]; [C.box((0, j * 3, H - 0.02), (36, 0.08, 0.06), P("#9aa39a", 0.9)) for j in range(-5, 6)]; [C.box((x, y, H - 0.1), (4.6, 1.3, 0.12), emit_mat("tube", "#f1ffe9", 2.0)) for x in (-7, 1, 9) for y in (-9, -1)]; C.build(shadows=False)
    window(5.0, 7.0, 7.0, 4.6, "sky", yb, "#e4e8e2", 0.9, (3, 1)); SG = Batch("bp"); SG.box((5.6, yb + 0.22, 6.6), (3.7, 0.14, 2.34), P("#7c1519", 0.5)); fin(SG, 0.04); img("bp", 5.6, yb + 0.31, 6.6, 3.5, 2.17, "bplanet", emit=0.9)
    for i, (x, y, _) in enumerate(SEATS): station(x, y, i + 2)
    D = Batch("dr"); D.box((-11.0, yb + 0.10, 3.9), (4.0, 0.2, 7.8), P("#5c6c60", 0.6)); D.box((-11.0, yb + 0.22, 3.75), (3.4, 0.16, 7.3), P("#8a6a48", 0.5)); D.box((-9.7, yb + 0.38, 3.7), (0.20, 0.2, 0.34), P("#d9b24a", 0.25, 1.0)); fin(D, 0.03); Q.text("EXIT", 0.62, emit_mat("ex", "#ff5a4a", 1.6), None, (-11.0, yb + 0.35, 8.5))
    wc = Q.empty("cooler", (11.3, yb + 1.4, 0)); Q.lathe("wb", [(0.1, 3.5), (0.35, 3.7), (0.75, 4.0), (0.75, 5.5), (0.6, 5.75), (0, 5.75)], P("#8fc7ea", 0.12, coat=0.6), wc, 30); B = Batch("wc"); B.box((0, 0, 1.75), (1.5, 1.4, 3.5), P("#eef1f3", 0.4)); B.box((0, 0.75, 2.5), (0.5, 0.2, 0.3), P("#3f7fd0", .5)); Q.adopt(fin(B, 0.05), wc)
    desk(0, 2.5, 8.2, 2.9, P("#d6d2c4", 0.5), P("#8d98a3", 0.7)); chair(0, -0.45, 0, "#3d4654", 4.4); mon = Q.empty("mon", (-2.95, 2.1, 2.55)); mon.rotation_euler = (0, 0, rad(150)); B = Batch("mn"); k = P("#22252c", 0.35, 0.2); B.box((0, 0, 1.45), (2.5, 0.16, 1.65), k); B.box((0, -0.05, 0.35), (0.2, 0.2, 0.7), k); B.box((0, 0, 0.04), (1.0, 0.7, 0.08), k); Q.adopt(fin(B, 0.04), mon); img("ms", 0, 0.09, 1.45, 2.3, 1.43, "screen", 1, mon, 0.8)
    kb = Batch("kb"); kb.box((0.3, 2.9, 2.61), (2.3, 0.8, 0.10), P("#2a2e38", 0.5)); fin(kb, 0.03); flat("kbf", 0.3, 2.9, 2.665, 2.2, 0.72, "keys")
    Q.aim(Q.lamp_light("key", "AREA", (5, 10, 11.5), "#f6ffe9", 1250, (8, 5)), (0, 0, 3.6)); Q.aim(Q.lamp_light("fill", "AREA", (-10, 8, 9), "#cfe3e6", 500, (8, 6), shadow=False), (0, 0, 3.4)); Q.aim(Q.lamp_light("rim", "AREA", (4, -5, 12.5), "#eaffdf", 620, (9, 3)), (0, 0.5, 3.5)); Q.aim(Q.lamp_light("back", "AREA", (0, -5, 12.8), "#eef8e8", 800, (16, 6), shadow=False), (0, -10, 2))


# ------------------------------------------------------------------ bekleme salonu
def sheep(x, y, yaw, s=1.0, seed=1, num=None):
    """Blocky sheep facing +y; returns (root, head pivot)."""
    r = random.Random(seed); e = Q.empty("sheep", (x, y, 0)); w, w2, k, n = P("#f6f2e8", 0.95), P("#e9e3d3", 0.95), P("#3a3434", 0.7), P("#f2b8a8", 0.7); B = Batch("shp")
    B.box((0, 0, 1.55), (1.5, 2.3, 1.35), w)
    for i in range(3):
        for j in range(4):
            for z, t in ((2.25, 0.34),): B.box((-0.5 + 0.5 * i, -0.84 + 0.56 * j, z), (0.56, 0.60, t), w2 if (i + j) % 2 else w)
    for s_ in (-1, 1):
        for j in range(4):
            for q in range(2): B.box((s_ * 0.80, -0.84 + 0.56 * j, 1.28 + 0.52 * q), (0.24, 0.58, 0.50), w if (q + j) % 2 else w2)
        for t in (-1, 1): B.box((s_ * 0.48, t * 0.78, 0.45), (0.36, 0.38, 0.92), k)
    B.box((0, -1.22, 1.85), (0.4, 0.3, 0.44), w2); Q.adopt(fin(B, 0.09, 3), e); h = Q.empty("shead", (0, 1.22, 2.15), e); B = Batch("shh"); B.box((0, 0.20, 0), (0.86, 0.90, 0.92), k); B.box((0, 0.10, 0.50), (1.0, 0.8, 0.36), w); B.box((0, 0.67, -0.18), (0.46, 0.06, 0.26), n)
    for s_ in (-1, 1): B.box((s_ * 0.60, 0.02, 0.16), (0.42, 0.18, 0.20), k); B.box((s_ * 0.24, 0.66, 0.12), (0.22, 0.05, 0.24), P("#ffffff", 0.3)); B.box((s_ * 0.22, 0.69, 0.11), (0.10, 0.04, 0.13), P("#14151a", 0.2))
    Q.adopt(fin(B, 0.05, 2), h); e.scale = (s,) * 3; e.rotation_euler = (0, 0, rad(yaw)); return e, h


def post(x, y):
    e = Q.empty("post", (x, y, 0)); Q.lathe("pp", [(0, 0), (0.55, 0), (0.55, 0.08), (0.10, 0.16), (0.09, 3.1), (0.18, 3.16), (0.18, 3.36), (0, 3.42)], P("#d9b24a", 0.25, 1.0), e, 24)


def rope(x0, y0, x1, y1, z=2.95, sag=0.55):
    n = 9; m = P("#b0262c", 0.7); B = Batch("rope")
    p = [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n, z - sag * 4 * (i / n) * (1 - i / n)) for i in range(n + 1)]
    for a, b in zip(p, p[1:]):
        L = math.dist(a, b); o = S.box("rp", [(u + v) / 2 for u, v in zip(a, b)], (0.13, 0.13, L * 1.12), m, bevel=0.04); o.rotation_mode = "QUATERNION"
        from mathutils import Vector
        o.rotation_quaternion = (Vector(b) - Vector(a)).to_track_quat("Z", "Y")


def queue(lk):
    """Line runs along x at y=0 toward the booth at x=+17 (screen left); more lanes behind."""
    T = Batch("qt"); a, b = P("#dfe9e6", 0.25, coat=0.3), P("#c5d8d6", 0.27, coat=0.3); [T.box((i * 2.6, j * 2.6, -0.1), (2.57, 2.57, 0.2), a if (i + j) % 2 else b) for i in range(-27, 13) for j in range(-10, 7)]; fin(T, 0.02, 1, shadows=False); S.plane("gr", -80, -30, 34, 20, -0.03, P("#93a9a8", 1))
    yb = -24; W = Batch("qw"); W.box((-25, yb - 0.2, 9), (122, 0.4, 18), P("#8fc0c0", 0.9)); W.box((30, -4, 9), (0.4, 44, 18), P("#9ac9c8", 0.9)); W.build(); B = Batch("qb"); B.box((-25, yb + 0.08, 0.6), (122, 0.16, 1.2), P("#f3efe2", 0.5)); B.box((-25, yb + 0.10, 11.0), (122, 0.12, 0.5), P("#e8825a", 0.6)); B.box((-25, yb + 0.10, 11.7), (122, 0.12, 0.3), P("#f2c14a", 0.6)); B.box((-25, -4, 18.2), (122, 46, 0.4), P("#dbe7e4", 0.95)); fin(B, 0.02, 1, shadows=False)
    L = Batch("ql"); [L.box((x, y, 17.9), (7, 1.0, 0.14), emit_mat("qe", "#fff6e2", 1.9)) for x in range(-36, 30, 11) for y in (-16, -5)]; L.build(shadows=False)
    for i, n in enumerate(("peach", "patience") * 4): x = 15 - 10 * i; F = Batch("pf"); F.box((x, yb + 0.16, 6.0), (4.7, 0.2, 6.4), P("#f7f3e8", 0.5)); fin(F, 0.05); img("po%d" % i, x, yb + 0.28, 6.0, 4.3, 5.97, n)
    for y in (-2.1, 2.1, -6.5, -10.9, -15.3):
        xs = list(range(9, -57, -6)); [post(x, y) for x in xs]; [rope(x, y, x - 6, y) for x in xs[:-1]]
    k = 0
    for ly, n0, n1 in ((-4.3, -56, 8), (-8.7, -56, 8), (-13.1, -56, 8)):
        x = n0 + 1.7 * (abs(ly) % 2)
        while x < n1: k += 1; sheep(x, ly, -90 if int(-ly) % 2 == 0 else 90, 0.92 + 0.14 * ((k * 7) % 5) / 5, k); x += 3.3
    B = Batch("booth"); r, w = P("#e8825a", 0.45, coat=0.3), P("#f7f3e8", 0.5); B.box((17, 1.2, 1.5), (7.4, 2.4, 3.0), r); B.box((17, 1.2, 3.08), (7.9, 2.9, 0.22), w); B.box((17, 2.44, 1.6), (6.6, 0.08, 1.9), w)
    for s in (-1, 1): B.box((17 + s * 3.5, -2.0, 5.0), (0.3, 0.3, 10), w)
    B.box((17, -2.0, 9.9), (7.9, 0.5, 4.3), P("#2a2e38", 0.5)); fin(B, 0.05); Q.text("PLEASE HOLD", 0.86, r, None, (17, 2.5, 1.6), 0.03)
    Q.aim(Q.lamp_light("key", "AREA", (3, 15, 15), "#fff2dc", 3000, (14, 8)), (0, 0, 3)); Q.aim(Q.lamp_light("key2", "AREA", (17, 13, 13), "#fff2dc", 1500, (8, 6)), (17, 0, 4)); Q.aim(Q.lamp_light("fill", "AREA", (-16, 10, 11), "#d5ecff", 1200, (12, 8), shadow=False), (-4, 0, 3)); Q.aim(Q.lamp_light("rim", "AREA", (2, -9, 16), "#ffe3c2", 1900, (20, 4)), (0, 0, 3)); Q.aim(Q.lamp_light("bk", "AREA", (-4, -9, 16), "#eafffb", 3000, (40, 8), shadow=False), (-4, -20, 4))



# ------------------------------------------------------------------ hapishane koğuşu
def jail(lk):
    yb = -4.6; T = Batch("jf"); [T.box((i * 2.4, j * 2.4, -0.1), (2.37, 2.37, 0.2), P("#7d8286" if (i + j) % 2 else "#757a7e", 0.9)) for i in range(-6, 7) for j in range(-3, 6)]; fin(T, 0.02, 1, shadows=False); W = Batch("jw"); r = random.Random(3)
    for k in range(14):
        for i in range(-7, 8): W.box((i * 2.2 + (1.1 if k % 2 else 0), yb, 0.48 + k * 0.95), (2.14, 0.5, 0.89), P(("#a3a79f", "#9a9e97", "#aaaea5")[r.randrange(3)], 0.9))
    fin(W, 0.03, 1); S.plane("jg", -16, yb - 0.3, 16, yb - 0.29, 0, P("#555", 1)) if False else None; B = Batch("jb"); k = P("#4a4f57", 0.35, 0.8); B.box((3.8, yb + 0.3, 7.8), (3.2, 0.2, 2.2), emit_mat("jsky", "#9fd0f2", 0.9))
    for i in range(6): B.box((2.4 + 0.56 * i, yb + 0.48, 7.8), (0.14, 0.14, 2.4), k)
    for s in (-1, 1): B.box((3.8, yb + 0.45, 7.8 + s * 1.15), (3.5, 0.3, 0.2), k)
    fin(B, 0.03); b = Batch("bunk"); m = P("#6b7078", 0.4, 0.6)                                # ranza
    for z in (1.7, 5.2): b.box((-5.2, yb + 2.0, z), (4.6, 3.0, 0.2), m); b.box((-5.2, yb + 2.0, z + 0.35), (4.4, 2.8, 0.5), P("#d9d4c4", 0.95)); b.box((-4.6, yb + 2.0, z + 0.64), (3.0, 2.9, 0.12), P("#e8742a", 0.95)); b.box((-6.8, yb + 2.0, z + 0.78), (1.0, 1.9, 0.4), P("#f4f1ea", 0.95))
    for sx in (-1, 1):
        for sy in (-1, 1): b.box((-5.2 + sx * 2.3, yb + 2.0 + sy * 1.5, 3.3), (0.18, 0.18, 6.6), m)
    fin(b, 0.05); c = Batch("tally"); w = P("#f4f1ea", 0.9)
    for g in range(4):
        for i in range(4): c.box((0.9 - 0.9 * g + 0.17 * i, yb + 0.28, 6.3), (0.05, 0.03, 0.6), w)
        c.box((1.15 - 0.9 * g, yb + 0.285, 6.3), (0.75, 0.03, 0.05), w, 0) if g < 3 else None
    c.build(); img("jp", 1.0, yb + 0.30, 4.0, 1.9, 2.64, "peach"); Q.aim(Q.lamp_light("key", "AREA", (4, 9, 9), "#fff0d8", 1000, (5, 4)), (0, -1, 3.5)); Q.aim(Q.lamp_light("fill", "AREA", (-8, 8, 7), "#c9d8f0", 420, (7, 6), shadow=False), (0, -1, 3)); Q.aim(Q.lamp_light("rim", "AREA", (4, -3.4, 9.5), "#cfe6ff", 420, (3, 2)), (-0.5, 0, 4))


def build(zone, lk): globals()[zone](lk)
