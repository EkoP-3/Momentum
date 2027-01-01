"""Mekânlar: casino, hangar (gece ve sabah, pist), office (yatırımcı ya da ortak), gate, sky (neon şehir), door (kapı önü). Kamera +y'den bakar; +x ekranın solu. Karakter 5,2 birim."""
import math, os, random, sys
sys.path[:0] = [os.path.dirname(os.path.realpath(__file__)), os.path.expanduser("~/town-story-engine/bounce/render")]
import bpy
import sets as S, snack_kit as Q, snack_rooms as R
from sets import Batch, emit_mat
from snack_kit import P, fin
rad = math.radians; TZ = 2.45                                                              # oyun masasının üstü
SHOT = lambda: os.environ.get("SHOT", "")  # noqa: E731
L_ = lambda n, loc, c, e, sz, at, sh=True: Q.aim(Q.lamp_light(n, "AREA", loc, c, e, sz, shadow=sh), at)  # noqa: E731


def img(name, x, y, z, w, h, pic, parent=None, emit=0.0, rough=0.5, face=1):
    return Q.quad(name, [(x + face * a * w / 2, y, z + b * h / 2) for a, b in ((1, -1), (-1, -1), (-1, 1), (1, 1))], Q.image_mat(name + "_m", "cg_%s.png" % pic, rough, emit), parent)


def flat(name, x, y, z, w, d, pic, yaw=0.0, parent=None, emit=0.0, rough=0.5):
    """Masada yatan resim; kameradan (+y) düz okunur."""
    e = Q.empty(name, (x, y, z), parent); Q.quad(name, [(w / 2, d / 2, 0), (-w / 2, d / 2, 0), (-w / 2, -d / 2, 0), (w / 2, -d / 2, 0)], Q.image_mat(name + "_m", "cg_%s.png" % pic, rough, emit), e); e.rotation_euler = (0, 0, rad(yaw)); return e


def tiled(name, x0, y0, x1, y1, step, pic, z=0.0, rough=0.9):
    me = bpy.data.meshes.new(name); v, f = [], []; nx, ny = int((x1 - x0) / step), int((y1 - y0) / step)
    for i in range(nx):
        for j in range(ny): k = len(v); a, b = x0 + i * step, y0 + j * step; v += [(a, b, z), (a + step, b, z), (a + step, b + step, z), (a, b + step, z)]; f.append((k, k + 1, k + 2, k + 3))
    me.from_pydata(v, [], f); uv = me.uv_layers.new(name="UVMap")
    for i in range(len(v)): uv.data[i].uv = ((0, 0), (1, 0), (1, 1), (0, 1))[i % 4]
    me.materials.append(Q.image_mat(name, "cg_%s.png" % pic, rough)); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); return o


def slab(name, pts, y0, y1, m, parent=None):
    """xz çokgenini y0-y1 arasında kalınlaştırır (kuyruk, kanat ucu)."""
    n = len(pts); me = bpy.data.meshes.new(name); me.from_pydata([(x, y, z) for y in (y0, y1) for x, z in pts], [], [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, n + i, n + (i + 1) % n, (i + 1) % n)[::-1] for i in range(n)]); me.validate(); me.materials.append(m); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); o.parent = parent; return o


def plane(loc=(0, 0, 0), s=1.0, yaw=0.0, parent=None, door=False, gear=True, lit=True):
    """Kargo jeti: burnu +x'e bakar, orijin tekerlek altı (gövde ekseni z=3). Gerçek firma işareti yok."""
    e = Q.empty("plane", loc, parent); e.scale = (s,) * 3; e.rotation_euler = (0, 0, rad(yaw)); w, r, g, k = P("#f1ede2", 0.3, coat=0.4), P("#74283a", 0.35, coat=0.4), P("#c8963a", 0.35), P("#1b1f2a", 0.15, coat=0.6); c = Q.empty("fus", (0, 0, 3), e)
    b = Q.lathe("body", [(0, -10), (0.28, -9.8), (0.75, -8), (1.32, -5), (1.6, -2.6), (1.6, 5.4), (1.5, 6.9), (1.18, 8.3), (0.65, 9.4), (0.25, 9.8), (0, 9.9)], w, c, 36); b.rotation_euler = (0, rad(90), 0)
    B = Batch("pl"); B.box((1.3, 0, 0.02), (8.1, 3.25, 0.30), r); B.box((1.3, 0, -0.30), (8.1, 3.22, 0.12), g); B.box((7.75, 0, 0.72), (0.95, 2.02, 0.46), k); [B.box((-1.9 + 0.95 * i, 0, 0.72), (0.42, 2.94, 0.46), k) for i in range(8) if not (door and i in (5, 6, 7))]
    for q in (-1, 1): B.box((-0.9, q * 4.7, -0.95), (2.7, 7.6, 0.24), w, -q * 17); B.box((-2.05, q * 8.3, -0.95), (1.9, 0.35, 0.34), r, -q * 17); B.box((-5.2, q * 1.55, 0.55), (1.3, 0.9, 0.3), w); B.box((-9.3, q * 1.75, 4.25), (1.5, 3.4, 0.16), w, -q * 14)
    Q.adopt(fin(B, 0.05), c)
    for q in (-1, 1): o = Q.lathe("eng", [(0, -1.9), (0.42, -1.9), (0.62, -1.2), (0.68, 1.1), (0.60, 1.35), (0.50, 1.35), (0.46, 0.9), (0, 0.9)], w, c, 28, (-5.2, q * 2.2, 0.6)); o.rotation_euler = (0, rad(90), 0); o = Q.lathe("eni", [(0, 0), (0.5, 0)], k, c, 24, (-5.2 + 0.95, q * 2.2, 0.6)); o.rotation_euler = (0, rad(90), 0)
    slab("tail", [(-5.9, 1.0), (-8.4, 4.35), (-10.1, 4.35), (-9.1, 0.3)], -0.14, 0.14, r, c); slab("tails", [(-7.35, 2.9), (-7.8, 3.5), (-9.93, 3.5), (-9.78, 2.9)], -0.16, 0.16, g, c)
    if gear:
        B = Batch("gr"); m = P("#8b929e", 0.35, 0.7); [B.box((x, y, 0.95), (0.18, 0.18, 1.5), m) for x, y in ((6.3, 0), (-1.4, 1.9), (-1.4, -1.9))]; Q.adopt(fin(B, 0.03), e)
        for x, y in ((6.3, 0), (-1.4, 1.9), (-1.4, -1.9)):
            for q in (-1, 1): o = Q.lathe("wh", [(0, -0.14), (0.36, -0.14), (0.42, -0.06), (0.42, 0.06), (0.36, 0.14), (0, 0.14)], P("#1c1e23", 0.8), e, 20, (x, y + q * 0.24, 0.42)); o.rotation_euler = (rad(90), 0, 0)
    if door:
        B = Batch("dr"); B.box((3.9, 0.92, 0.28), (2.7, 1.5, 2.2), w); Q.adopt(fin(B, 0.05), c); Q.quad("dri", [(5.1, 1.69, -0.68), (2.7, 1.69, -0.68), (2.7, 1.69, 1.24), (5.1, 1.69, 1.24)], emit_mat("dri", "#e8b878", 0.85), c); o = S.box("lid", (3.9, 2.35, 2.05), (2.6, 1.75, 0.14), w, bevel=0.04); o.parent = c; o.rotation_euler = (rad(28), 0, 0); o = S.box("lid2", (3.9, 2.38, 1.97), (2.2, 1.35, 0.05), r, bevel=0.01); o.parent = c; o.rotation_euler = (rad(28), 0, 0)
    return e


def parcel(x, y, z, a=1.1, yaw=0.0, parent=None, k=0):
    """Koli: bant ve beyaz etiket."""
    e = Q.empty("pc", (x, y, z), parent); c = ("#b98d58", "#a87c48", "#c49a66")[k % 3]; h = a * (0.72, 0.9, 0.6)[k % 3]; B = Batch("pc"); B.box((0, 0, h / 2), (a * 1.15, a, h), P(c, 0.9)); B.box((0, 0, h / 2), (a * 0.2, a + 0.02, h + 0.02), P("#e0c795", 0.5)); B.box((a * 0.33, a / 2 + 0.01, h * 0.55), (a * 0.34, 0.02, h * 0.36), P("#f6f1e4", 0.8)); Q.adopt(fin(B, 0.025), e); e.rotation_euler = (0, 0, rad(yaw)); return e


def sky(pic, y=-60, w=150, h=75, z=26, emit=0.9): img("sky", 0, y, z, w, h, pic, None, emit, 1.0)


# ------------------------------------------------------------------ kumarhane
def casino(lk):
    tiled("carpet", -24, -18, 24, 24, 3, "carpet"); S.plane("gr", -40, -40, 40, 40, -0.05, P("#3a1420", 1)); wa, wb, go = P("#6b2434", 0.85), P("#43202a", 0.7), P("#c8963a", 0.3, 0.6)
    for y, f in ((-13, 1), (15.5, -1)):
        B = Batch("cw"); B.box((0, y - f * 0.2, 7), (48, 0.4, 14), wa); B.box((0, y + f * 0.05, 1.5), (48, 0.2, 3), wb); B.box((0, y + f * 0.12, 3.05), (48, 0.24, 0.16), go); B.box((0, y + f * 0.14, 12.2), (48, 0.3, 0.3), go); [B.box((i * 4.4, y + f * 0.06, 7.6), (0.24, 0.12, 8.6), P("#7d3042", 0.8)) for i in range(-5, 6)]; fin(B, 0.03)
        for i in range(-4, 5): x = i * 4.4 + 2.2; B = Batch("sc"); B.box((x, y + f * 0.2, 8.2), (0.3, 0.3, 0.9), go); fin(B, 0.03); Q.lathe("scl", [(0.18, 0), (0.42, 0.9)], emit_mat("scl", "#ffd9a0", 2.2), None, 18, (x, y + f * 0.5, 8.5))
    for s in (-1, 1): B = Batch("cs%d" % s); B.box((s * 18, 1, 7), (0.4, 40, 14), wa); B.box((s * 17.75, 1, 1.5), (0.2, 40, 3), wb); S.cutaway(B.build(), (s * 18, 1, 5), (-s, 0, 0))
    C = Batch("cc"); C.box((0, 1, 13.9), (40, 32, 0.3), P("#3a2028", 0.95)); [C.box((0, y, 13.6), (40, 0.5, 0.4), go) for y in (-9, -3, 3, 9)]; C.build(shadows=False)
    for x, y, yaw in [(i * 2.55, -11.4, 0) for i in range(-5, 6)] + [(i * 2.55, 13.8, 180) for i in range(-5, 6)]: slotm(x, y, yaw)
    for x, y in ((0, 2.2), (-8, -4), (8, -4)): lamp(x, y)
    table(0, 3.5); table2(-8.2, -4.4, 3); table2(8.4, -5.0, 5)
    L_("key", (-2.5, 8.5, 11), "#ffe2b8", 980, (5, 4), (0, 0.5, 2.6)); L_("tab", (0, 2.6, 9.0), "#ffdca6", 330, (3.5, 2.5), (0, 2.2, 2.4)); L_("fill", (9, 7, 7), "#f6b7a0", 330, (8, 6), (0, 0, 3), False); L_("rim", (3, -6, 10.5), "#ffcf9a", 560, (8, 3), (0, 0, 3.6)); L_("bk", (0, -4, 11.5), "#ffc79a", 900, (20, 4), (0, -12, 4), False); L_("bk2", (0, 7, 11.5), "#ffc79a", 620, (20, 4), (0, 15, 4), False)


def slotm(x, y, yaw):
    e = Q.empty("slot", (x, y, 0)); B = Batch("sl"); k = int(x * 7 + 99) % 3; m = P(("#8a3040", "#35586a", "#7a5a2a")[k], 0.35, coat=0.4); B.box((0, 0, 1.3), (1.9, 1.5, 2.6), m); B.box((0, -0.15, 4.1), (1.9, 1.1, 3.4), m); B.box((0, 0.66, 2.62), (1.9, 0.7, 0.2), P("#c9ced6", 0.3, 0.8)); B.box((1.12, 0.2, 3.6), (0.12, 0.12, 1.5), P("#c9ced6", 0.3, 0.8)); B.box((1.12, 0.2, 4.45), (0.32, 0.32, 0.32), P("#d2302c", 0.3)); Q.adopt(fin(B, 0.06), e); img("sls", 0, 0.42, 4.15, 1.66, 2.5, "slot", e, 1.05); B = Batch("st"); B.box((0, 2.1, 1.5), (0.95, 0.95, 0.26), P("#5a1c2b", 0.6)); B.box((0, 2.1, 0.7), (0.16, 0.16, 1.4), P("#c9ced6", 0.3, 0.8)); B.box((0, 2.1, 0.05), (0.9, 0.9, 0.1), P("#c9ced6", 0.3, 0.8)); Q.adopt(fin(B, 0.05), e); e.rotation_euler = (0, 0, rad(yaw))


def lamp(x, y):
    Q.lathe("lmp", [(0.16, 0.95), (0.5, 0.9), (1.75, 0.05), (1.75, 0), (1.66, 0.02)], P("#2f5a44", 0.4, coat=0.4), None, 32, (x, y, 9.6)); Q.lathe("lmi", [(0, 0.08), (1.62, 0.08)], emit_mat("lmi", "#ffe9c0", 2.4), None, 32, (x, y, 9.58)); o = S.box("lmc", (x, y, 12), (0.08, 0.08, 3), P("#2b1a1e", 0.6), bevel=0)


def half(name, r, z0, z1, m, cy, cx=0.0, n=26, ext=0.0):
    """Yarım daire levha: düz kenarı kurpiyerde (y=cy), yayı oyuncularda (-y)."""
    p = [(cx + r * math.cos(math.pi + math.pi * i / n), cy + r * math.sin(math.pi + math.pi * i / n)) for i in range(n + 1)]; p = [(p[0][0], cy + ext)] + p + [(p[-1][0], cy + ext)]; k = len(p); me = bpy.data.meshes.new(name); me.from_pydata([(x, y, z) for z in (z0, z1) for x, y in p], [], [tuple(range(k))[::-1], tuple(range(k, 2 * k))] + [(i, (i + 1) % k, k + (i + 1) % k, k + i) for i in range(k)]); me.validate(); me.materials.append(m); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); return o


def table(cx, cy):
    half("rail", 3.75, TZ - 0.30, TZ - 0.02, P("#4a2a1c", 0.35, coat=0.5), cy, cx, ext=0.3); half("felt", 3.38, TZ - 0.1, TZ, P("#2f7a56", 0.95), cy, cx); half("apr", 3.3, 1.5, TZ - 0.3, P("#5a1c2b", 0.6), cy, cx); g = P("#e0c795", 0.9)
    B = Batch("fl"); [B.box((cx + 2.05 * math.cos(a), cy + 2.05 * math.sin(a), TZ + 0.006), (0.16, 0.035, 0.012), g, math.degrees(a) + 90) for a in [math.pi + math.pi * (i + .5) / 40 for i in range(40)]]
    for a in (210, 240, 300, 330): x, y = cx + 2.75 * math.cos(rad(a)), cy + 2.75 * math.sin(rad(a)); [B.box((x + 0.42 * q * math.cos(rad(a + 90)), y + 0.42 * q * math.sin(rad(a + 90)), TZ + 0.006), (0.035, 0.9, 0.012), g, a + 90) for q in (-1, 1)]
    fin(B, 0.002, 1); B = Batch("lg"); B.box((cx, cy - 1.2, 0.75), (1.2, 1.2, 1.5), P("#3a2016", 0.5)); B.box((cx, cy - 1.2, 0.08), (2.4, 2.4, 0.16), P("#c8963a", 0.3, 0.7)); fin(B, 0.06)
    B = Batch("tray"); B.box((cx, cy + 0.05, TZ + 0.05), (2.6, 0.5, 0.1), P("#2b2e38", 0.5)); fin(B, 0.02)
    for i in range(8): [chip((cx - 1.1 + 0.315 * i, cy + 0.05, TZ + 0.10 + 0.075 * j), i % 4) for j in range(3 + i % 3)]
    B = Batch("shoe"); B.box((cx - 2.6, cy - 0.15, TZ + 0.28), (0.8, 1.1, 0.56), P("#23252e", 0.3, coat=0.5)); B.box((cx - 2.6, cy - 0.74, TZ + 0.16), (0.56, 0.1, 0.28), P("#fffdf6", 0.6)); fin(B, 0.05)


CH = ("#c8322f", "#2f5fa8", "#2c2f38", "#2f8a4e")


def chip(loc, k=0, parent=None, r=0.155):
    """Fiş: renkli disk ve krem göbek."""
    o = Q.lathe("chip", [(0, 0), (r, 0), (r, 0.068), (r * 0.72, 0.070)], P(CH[k % 4], 0.45), parent, 18, loc); Q.lathe("chc", [(r * 0.72, 0.070), (0, 0.071)], P("#f6ecd6", 0.5), parent, 18, loc); B = Batch("che"); [B.box((loc[0] + (r - 0.008) * math.cos(a), loc[1] + (r - 0.008) * math.sin(a), loc[2] + 0.034), (0.03, 0.055, 0.056), P("#f6ecd6", 0.5), math.degrees(a)) for a in [i * math.pi / 3 for i in range(6)]]; Q.adopt(B.build(), parent) if parent else B.build(); return o


def card(pic, parent=None, back=True, w=0.62):
    """Kart: yüzü yukarı bakar (+z), arkası altta."""
    e = Q.empty("card", parent=parent); h = w * 1.4; B = Batch("cd"); B.box((0, 0, 0), (w, h, 0.014), P("#fffdf6", 0.5)); Q.adopt(B.build(), e); flat("cdf_" + pic, 0, 0, 0.009, w * 0.96, h * 0.97, pic, 0, e); o = Q.quad("cdb", [(-w * .48, h * .485, -0.009), (w * .48, h * .485, -0.009), (w * .48, -h * .485, -0.009), (-w * .48, -h * .485, -0.009)], Q.image_mat("cdb_m", "cg_back.png", 0.4), e); return e


def table2(x, y, seed):
    """Arkadaki rulet masası ve iki oyuncu silueti yerine boş tabureler."""
    w = P("#4a2a1c", 0.35, coat=0.5); B = Batch("t2"); B.box((x, y, 2.3), (5.2, 2.7, 0.3), w); B.box((x, y, 2.46), (4.8, 2.3, 0.04), P("#2f7a56", 0.95)); [B.box((x + a * 2.1, y + b * 0.9, 1.1), (0.4, 0.4, 2.2), w) for a in (-1, 1) for b in (-1, 1)]; fin(B, 0.05); r = random.Random(seed)
    for _ in range(5): a, b = x + r.uniform(-1.9, 0.6), y + r.uniform(-0.8, 0.8); [chip((a, b, 2.48 + 0.07 * j), r.randrange(4)) for j in range(r.randint(1, 4))]
    Q.lathe("rul", [(0, 0.10), (0.25, 0.25), (0.35, 0.10), (0.85, 0.16), (0.95, 0.24), (0.95, 0)], P("#7a4a26", 0.3, coat=0.6), None, 30, (x + 1.55, y, 2.48))


# ------------------------------------------------------------------ hangar ve apron
def concrete(a="#8f9298", b="#868a91", x=40, y0=-40, y1=24):
    T = Batch("cf"); m, n = P(a, 0.9), P(b, 0.92); [T.box((i * 5, j * 5, -0.1), (4.96, 4.96, 0.2), m if (i + j) % 2 else n) for i in range(-x // 5, x // 5 + 1) for j in range(y0 // 5, y1 // 5 + 1)]; T.build(shadows=False); S.plane("gr", -90, -90, 90, 40, -0.06, P("#6f737a", 1))


def hangar(lk):
    n = SHOT()
    if n in ("fedex", "flying"): return apron(n)
    concrete("#7f848d", "#787d86"); st, wl, ye = P("#5b6470", 0.6, 0.4), P("#7d8791", 0.85), P("#e0a93a", 0.7); B = Batch("hw")
    for i in range(-10, 11): B.box((i * 1.9, 21.9, 7), (0.25, 0.3, 14), st)
    B.box((0, 22.2, 7), (40, 0.4, 14), wl); [B.box((s * 15.5, -21, 7), (9, 0.6, 14), wl) for s in (-1, 1)]; B.box((0, -21, 13.2), (40, 0.6, 1.8), wl); [B.box((s * (11.3 + 1.1 * i), -20.6, 7), (0.16, 0.3, 14), st) for s in (-1, 1) for i in range(8)]; B.build()
    for s in (-1, 1): L = Batch("hs%d" % s); L.box((s * 19, 0, 7), (0.5, 44, 14), wl); [L.box((s * 18.6, y, 7), (0.4, 0.4, 14), st) for y in range(-18, 20, 6)]; L.box((s * 18.7, 0, 1.2), (0.12, 44, 2.4), P("#4a515c", 0.8)); S.cutaway(L.build(), (s * 19, 0, 5), (-s, 0, 0))
    T = Batch("tr")
    for y in (-16, -9, -2, 5, 12):
        T.box((0, y, 13.6), (38, 0.35, 0.3), st); T.box((0, y, 11.9), (38, 0.3, 0.25), st); [T.box((-18 + 3 * i, y, 12.75), (0.18, 0.18, 1.6), st) for i in range(13)]
    T.box((0, 0, 14.2), (40, 46, 0.3), P("#59616b", 0.95)); T.build(shadows=False)
    for x, y in ((-7, -6), (7, -6), (0, -13), (-7, 5), (7, 5)): Q.lathe("hl", [(0.2, 0.7), (0.3, 0.65), (0.95, 0), (0.9, 0)], P("#3a4048", 0.5), None, 24, (x, y, 10.9)); Q.lathe("hlb", [(0, 0), (0.86, 0)], emit_mat("hlb", "#ffe6b8", 2.8), None, 24, (x, y, 10.93))
    M = Batch("ln"); [M.box((x, -5, 0.012), (0.28, 52, 0.02), ye) for x in (-5.4, 6.9)]; [M.box((-6.4 - 1.2 * i, 3.5, 0.012), (0.5, 4, 0.02), ye, 30) for i in range(7)]; M.build(shadows=False)
    sky("night", -75, 190, 95, 26, 0.95); E = Batch("rl"); [E.box((s * 5, -26 - 6 * i, 0.3), (0.3, 0.3, 0.3), emit_mat("rl%d" % (i % 2), ("#8fc7ff", "#ffd27a")[i % 2], 3)) for s in (-1, 1) for i in range(7)]; E.build(shadows=False)
    plane((-0.9, -14.0, 0), 1.3, 0, None, True); belt(); r = random.Random(4)
    for x, y, m in ((-9.5, -1.5, 3), (-11.5, -2.5, 4), (-8.3, -3.6, 2), (9.8, -2.0, 4), (11.7, -0.6, 3), (9.2, 4.5, 2), (-10.5, 7.0, 3)):
        B = Batch("plt"); B.box((x, y, 0.16), (2.6, 2.2, 0.12), P("#9a754a", 0.9)); [B.box((x, y + q * 0.9, 0.06), (2.6, 0.2, 0.12), P("#876339", 0.9)) for q in (-1, 0, 1)]; B.build()
        for j in range(m): [parcel(x + q * 0.66 + r.uniform(-.05, .05), y + r.uniform(-.2, .2), 0.24 + 0.99 * j, 1.08, r.uniform(-8, 8), None, 1) for q in (-1, 1) if not (j == m - 1 and q > 0)]
    B = Batch("ext"); B.box((10.9, -19.9, 2.2), (0.9, 0.2, 1.6), P("#b8322f", 0.5)); B.box((-8.8, 20.9, 2.1), (4, 1.6, 4.2), P("#4a5a68", 0.5)); fin(B, 0.05)
    L_("key", (-4.5, 9.5, 10.8), "#ffe8c6", 1050, (6, 5), (0, 0, 2.8)); L_("fill", (9, 9, 7), "#a9bce8", 520, (8, 6), (0, 0, 2.8), False); L_("rim", (4, -4.6, 10.6), "#ffdba8", 900, (8, 3), (0, 0.5, 3)); L_("pl", (-3, 0, 11.4), "#fff0d8", 620, (14, 5), (-1, -12, 4), False); L_("pl2", (0, -12, 11.4), "#ffe2ba", 420, (16, 4), (0, -16, 0), False)


BX, B0, B1 = 4.17, (3.0, 1.45), (-11.6, 3.55)                                                   # yürüyen bant: x, (y, z) başı ve sonu


def belt():
    L = math.dist(B0, B1); a = math.atan2(B1[1] - B0[1], B0[0] - B1[0]); e = Q.empty("belt", (BX, (B0[0] + B1[0]) / 2, (B0[1] + B1[1]) / 2)); e.rotation_euler = (-a, 0, 0); B = Batch("bl"); B.box((0, 0, -0.10), (1.5, L, 0.16), P("#23262d", 0.8)); [B.box((s * 0.84, 0, -0.08), (0.18, L, 0.34), P("#e0a93a", 0.5)) for s in (-1, 1)]; Q.adopt(fin(B, 0.03), e); B = Batch("bll"); k = P("#4a515c", 0.5, 0.4)
    for u in (0.12, 0.85): y, z = B0[0] + (B1[0] - B0[0]) * u, B0[1] + (B1[1] - B0[1]) * u; [B.box((BX + s * 0.8, y, z / 2 - 0.15), (0.18, 0.18, z - 0.3), k) for s in (-1, 1)]
    fin(B, 0.02)


def apron(n):
    concrete("#a9a196", "#a1998f", 90, -90, 30); sky("dawn", -110, 300, 150, 40, 0.92); M = Batch("ml"); w = P("#efe7d2", 0.8); ye = P("#e0a93a", 0.7)
    if n == "flying": M.box((0, -24, 0.01), (180, 12, 0.03), P("#5d5c60", 0.95)); [M.box((-80 + 9 * i, -24, 0.03), (4.6, 0.5, 0.02), w) for i in range(19)]; [M.box((0, -24 + s * 5.5, 0.03), (180, 0.3, 0.02), w) for s in (-1, 1)]
    else: [M.box((x, -20, 0.012), (0.3, 60, 0.02), ye) for x in (-15, 15)]
    M.build(shadows=False); H = Batch("hl"); [H.box((-90 + 14 * i, -98, 2.5 + (i * 37 % 5)), (15, 4, 6 + 2 * (i * 37 % 5)), P("#8f86a0", 1)) for i in range(14)]; H.build(shadows=False)
    B = Batch("twr"); c = P("#d9d2c4", 0.8); B.box((19, -62, 8), (4, 4, 16), c); B.box((19, -62, 18), (7, 7, 3.6), P("#3b5568", 0.2, coat=0.5)); B.box((19, -62, 20.2), (7.8, 7.8, 0.7), P("#b8433f", 0.6)); B.box((-26, -60, 4.5), (26, 12, 9), P("#8fa0ab", 0.8)); B.box((-26, -53.8, 3.6), (18, 0.4, 7.2), P("#4a5866", 0.7)); B.box((-26, -60, 9.3), (27, 13, 0.6), P("#b8433f", 0.6)); fin(B, 0.1)
    if n == "fedex": [plane((x, y, 0), 1.25, yaw) for x, y, yaw in ((-9.5, -12, 62), (9.5, -12, 118), (-11.5, -27, 62), (11.5, -27, 118), (-13.5, -42, 62), (13.5, -42, 118))]
    L_("key", (-9, 12, 12), "#ffdcb0", 2300, (8, 7), (0, 0, 2.8)); L_("fill", (10, 11, 9), "#c3d6f2", 900, (10, 8), (0, 0, 2.8), False); L_("rim", (6, -8, 11), "#ffc07a", 2000, (12, 5), (0, 0, 3)); s = Q.lamp_light("sun", "SUN", (0, 0, 30), "#ffd2a0", 2.0, 0.1); Q.aim(s, (9, -22, 0))


# ------------------------------------------------------------------ ofisler
def desk(top, front, w=5.6, d=2.5, y=2.15, z=2.3):
    B = Batch("dk"); B.box((0, y, z - 0.1), (w, d, 0.2), top); B.box((0, y + d / 2 - 0.3, z / 2 - 0.05), (w - 0.5, 0.14, z - 0.4), front); [B.box((s * (w / 2 - 0.75), y, z / 2 - 0.1), (1.2, d - 0.4, z - 0.25), front) for s in (-1, 1)]; [B.box((s * (w / 2 - 0.75), y - d / 2 + 0.14, 0.55 + 0.62 * i), (1.0, 0.06, 0.52), top) for s in (-1, 1) for i in range(3)]; fin(B, 0.04)


def chair(col, tall=4.4):
    B = Batch("oc"); m, k = P(col, 0.5, coat=0.3), P("#3a2a20", 0.5); B.box((0, 0.05, 0.62), (2.1, 1.8, 0.34), m); B.box((0, -1.02, 2.4), (2.1, 0.32, 3.4), m); [B.box((s * 1.18, -0.1, 1.45), (0.2, 1.5, 0.2), k) for s in (-1, 1)]; [B.box((-0.55 + 0.55 * i, -0.84, 2.6), (0.08, 0.06, 2.6), k) for i in range(3)]; B.box((0, 0, 0.3), (0.3, 0.3, 0.5), k); B.box((0, 0, 0.08), (1.8, 0.3, 0.12), k); B.box((0, 0, 0.08), (0.3, 1.8, 0.12), k); fin(B, 0.08, 3)


def rphone(x, y, z, yaw=0):
    """Çevirmeli telefon."""
    e = Q.empty("tel", (x, y, z)); k = P("#8a2c34", 0.3, coat=0.5); B = Batch("tl"); B.box((0, 0, 0.17), (0.85, 0.75, 0.34), k); B.box((0, -0.12, 0.42), (0.5, 0.3, 0.2), k); B.box((0, -0.12, 0.60), (1.15, 0.22, 0.16), k); [B.box((s * 0.48, -0.12, 0.52), (0.24, 0.28, 0.22), k) for s in (-1, 1)]; Q.adopt(fin(B, 0.05), e); o = Q.lathe("dial", [(0, 0), (0.26, 0), (0.26, 0.04), (0.1, 0.05), (0, 0.05)], P("#f1ede2", 0.4), e, 24, (0, 0.2, 0.345)); e.rotation_euler = (0, 0, rad(yaw))


def dlamp(x, y, z, c="#2f6a4c"):
    Q.lathe("dls", [(0, 0), (0.42, 0), (0.42, 0.06), (0.07, 0.12), (0.06, 1.25), (0, 1.25)], P("#c8963a", 0.3, 0.8), None, 24, (x, y, z)); o = S.box("dlh", (x, y, z + 1.36), (1.25, 0.46, 0.34), P(c, 0.3, coat=0.5), bevel=0.14); o = S.box("dlb", (x, y, z + 1.18), (1.05, 0.34, 0.03), emit_mat("dlb", "#ffe9b8", 2.2), bevel=0); return o


def office(lk):
    inv = SHOT() in ("ask", "no"); y = -5.6; H = 11.5
    w1, w2 = (P("#5a3d2a", 0.5, coat=0.2), P("#3f2a1d", 0.5)) if inv else (P("#c9b489", 0.9), P("#80613f", 0.6)); tr = P("#3a2618", 0.45) if inv else P("#f1e6cc", 0.5)
    R.floor_planks("fp", -14, 14, -6, 15, [("#5d3f2a", "#694833"), ("#553925", "#62432f")] if inv else [("#96794f", "#a2855a"), ("#8c7049", "#9a7d53")]); WX, WZ, WW, WH = (2.9, 6.0, 5.2, 4.8) if inv else (-2.7, 6.1, 6.4, 4.6); x0, x1, z0, z1 = WX - WW / 2, WX + WW / 2, WZ - WH / 2, WZ + WH / 2; B = Batch("ow")
    for a, b, c, d in ((-14, x0, 0, H), (x1, 14, 0, H), (x0, x1, 0, z0), (x0, x1, z1, H)): B.box(((a + b) / 2, y - 0.2, (c + d) / 2), (b - a, 0.4, d - c), w1)
    B.box((0, y + 0.04, 1.45), (28, 0.12, 2.9), w2); [B.box((-13 + 1.9 * i, y + 0.12, 1.5), (1.5, 0.06, 2.2), P("#4a3222" if inv else "#8f6e48", 0.5)) for i in range(15)]; B.box((0, y + 0.10, 2.95), (28, 0.24, 0.16), tr); B.box((0, y + 0.10, 0.25), (28, 0.22, 0.5), tr); B.box((0, y + 0.14, H - 0.2), (28, 0.3, 0.4), tr)
    if inv: [B.box((-13 + 2.2 * i, y + 0.04, 7), (0.12, 0.1, 8), w2) for i in range(13) if not x0 - .2 < -13 + 2.2 * i < x1 + .2]
    for s in (-1, 1): B.box((WX + s * (WW / 2 + 0.12), y + 0.10, WZ), (0.3, 0.4, WH + 0.5), tr); B.box((WX, y + 0.10, WZ + s * (WH / 2 + 0.12)), (WW + 0.5, 0.4, 0.3), tr)
    B.box((WX, y - 0.1, WZ), (0.14, 0.2, WH), tr); B.box((WX, y - 0.1, WZ + 0.5), (WW, 0.2, 0.14), tr); fin(B, 0.03)
    for s in (-1, 1): L = Batch("s%d" % s); L.box((s * 10.5, 4, H / 2), (0.4, 20, H), w1); L.box((s * 10.28, 4, 1.45), (0.08, 20, 2.9), w2); S.cutaway(L.build(), (s * 10.5, 4, 5), (-s, 0, 0))
    F = Batch("fr"); F.box((0, 14.5, H / 2), (28, 0.4, H), w1); F.box((0, 4.5, H + 0.15), (28, 21, 0.3), P("#d9cdb4" if not inv else "#6a4a34", 0.95)); F.build(shadows=False)
    if inv:
        sky("night", -60, 150, 75, 22, 0.9); skyline(-34, 17, 3, 6)
        for i, (x, z, w, h, c) in enumerate(((-3.4, 6.6, 2.6, 3.2, "#a3b98a"), (-6.6, 6.9, 2.0, 2.4, "#c98f7c"))): B = Batch("pf"); B.box((x, y + 0.12, z), (w, 0.2, h), P("#c8963a", 0.3, 0.7)); B.box((x, y + 0.2, z), (w - 0.3, 0.1, h - 0.3), P(c, 0.9)); B.box((x, y + 0.26, z - 0.45), (w * 0.5, 0.03, h * 0.35), P("#4a3a34", 0.9)); B.box((x, y + 0.26, z + 0.35), (w * 0.26, 0.03, w * 0.30), P("#e0b48c", 0.9)); fin(B, 0.02)
        desk(P("#4a2a1c", 0.3, coat=0.5), P("#3a2016", 0.45, coat=0.3)); chair("#5a1c2b", 4.6); dlamp(-2.25, 1.45, 2.3); B = Batch("bks"); r = random.Random(3); B.box((-7.2, y + 0.9, 2.2), (4.6, 1.5, 4.4), P("#3a2016", 0.5)); fin(B, 0.04); B = Batch("bk"); B.box((-1.1, 1.5, 2.42), (1.0, 0.8, 0.2), P("#5a1c2b", 0.6)); B.box((-1.1, 1.5, 2.60), (0.9, 0.7, 0.16), P("#35586a", 0.6), 7); fin(B, 0.02)
        g = Q.lathe("globe", [(0.62 * math.sin(math.pi * i / 16), -0.62 * math.cos(math.pi * i / 16)) for i in range(17)], P("#4f7f9a", 0.3, coat=0.5), None, 28, (-7.2, y + 1.0, 5.35)); Q.lathe("gst", [(0, 0), (0.5, 0), (0.4, 0.12), (0.08, 0.2), (0.08, 0.4)], P("#c8963a", 0.3, 0.8), None, 20, (-7.2, y + 1.0, 4.4))
        L_("key", (-4.5, 9.5, 9.8), "#ffdcae", 820, (5, 4), (0, 0.6, 2.9)); L_("fill", (8, 8, 7), "#9db0e6", 330, (7, 6), (0, 1, 3), False); L_("rim", (4.5, -4.4, 9.8), "#b9c6ff", 520, (6, 3), (0, 0.5, 3.2)); L_("bk", (-3, 1, 10.9), "#ffd6a4", 480, (12, 3), (-2, -6, 4), False)
    else:
        sky("dawn", -95, 240, 120, 36, 0.95); S.plane("ap", -80, -90, 80, -6.4, -3.2, P("#a9a196", 1)); plane((-8, -30, -3.2), 1.15, 20); plane((-24, -46, -3.2), 1.15, 20)
        desk(P("#a87c48", 0.4, coat=0.3), P("#8a6236", 0.5, coat=0.2)); chair("#6a4a2a"); rphone(-1.95, 2.45, 2.3, -14); dlamp(-2.35, 1.3, 2.3, "#c8963a")
        B = Batch("fc"); [(B.box((x, y + 0.95, 2.1), (1.9, 1.6, 4.2), P("#6b7357", 0.5)), [B.box((x, y + 1.78, 0.75 + 1.02 * i), (1.7, 0.07, 0.9), P("#78805f", 0.5)) for i in range(4)], [B.box((x, y + 1.85, 0.9 + 1.02 * i), (0.6, 0.08, 0.12), P("#c9ced6", 0.3, 0.8)) for i in range(4)]) for x in (3.4, 5.5)]; fin(B, 0.03); [parcel(3.4 + 1.0 * i, y + 1.0, 4.2, 1.0, 10 * i, None, i) for i in range(3)]
        img("mapb", 4.4, y + 0.06, 7.6, 4.6, 2.6, "map", None, 0.0, 0.9) if os.path.exists(os.path.join(Q.GEN, "cg_map.png")) else None; B = Batch("tray"); B.box((-0.9, 1.45, 2.35), (1.0, 0.8, 0.1), P("#3a2a20", 0.6)); [B.box((-0.9, 1.45, 2.42 + 0.03 * i), (0.85, 0.66, 0.02), P("#f6efdc", 0.9), 4 * i - 6) for i in range(4)]; fin(B, 0.01)
        L_("key", (-4.5, 9.5, 9.8), "#fff0d6", 860, (6, 5), (0, 0.6, 2.9)); L_("fill", (8, 8, 7), "#cfe0f6", 460, (7, 6), (0, 1, 3), False); L_("rim", (-3, -4.4, 9.2), "#ffd29a", 820, (6, 3), (0, 0.5, 3.2)); L_("bk", (2, 1, 10.9), "#fff0d6", 520, (14, 3), (1, -6, 4), False)


def skyline(y, x1, seed, step=5.5):
    r = random.Random(seed); x = -x1 * 2
    k = 0
    while x < x1 * 2: w = r.uniform(4, 6.5); h = r.uniform(7, 21); img("bd%d" % k, x, y - r.uniform(0, 4), h / 2 - 4, w, h, "win%d" % (k % 3), None, 0.75); x += step; k += 1


# ------------------------------------------------------------------ havalimanı
def gate(lk):
    T = Batch("gf"); a, b = P("#b9b3a4", 0.35, coat=0.3), P("#aea898", 0.38, coat=0.3); [T.box((i * 2.5, j * 2.5, -0.1), (2.47, 2.47, 0.2), a if (i + j) % 2 else b) for i in range(-9, 10) for j in range(-3, 8)]; fin(T, 0.02, 1, shadows=False); y = -6.5; st = P("#c9ced6", 0.35, 0.7); wl = P("#d8c7a6", 0.9); B = Batch("gw"); B.box((0, y, 0.6), (48, 0.5, 1.2), wl); B.box((0, y, 11.2), (48, 0.5, 2.6), wl); [B.box((i * 4.2, y, 5.6), (0.3, 0.4, 9), st) for i in range(-5, 6)]; B.box((0, y + 0.2, 1.25), (48, 0.5, 0.14), P("#8a5f3c", 0.5)); B.box((0, 3, 12.6), (48, 24, 0.3), P("#e4dac4", 0.95)); [B.box((i * 6, 3, 12.4), (1.1, 20, 0.1), emit_mat("gl", "#fff2d6", 1.8)) for i in range(-3, 4)]; fin(B, 0.03)
    sky("night", -75, 190, 95, 26, 0.95); S.plane("ap", -80, -90, 80, -6.8, -0.1, P("#3a4052", 1)); plane((3.5, -22, -0.4), 1.35, 168); E = Batch("rl"); [E.box((-30 + 6 * i, -34, 0.2), (0.3, 0.3, 0.3), emit_mat("rlb", "#8fc7ff", 3)) for i in range(11)]; E.build(shadows=False)
    for k, (t, c, x) in enumerate((("HOME", "#35586a", 1.95), ("LAS VEGAS", "#8a2c44", -1.95))):
        e = Q.empty("sg", (x, -1.6, 7.6)); e.scale = (0.76,) * 3; B = Batch("sg"); B.box((0, 0, 0), (4.9, 0.3, 1.75), P(c, 0.5)); [B.box((s * 2.2, 0, 2.3), (0.1, 0.1, 3), st) for s in (-1, 1)]; B.box((0, 0.16, 0.80), (4.9, 0.05, 0.1), P("#f2b53a", 0.5)); Q.adopt(fin(B, 0.05), e); w = emit_mat("sgt", "#fff6e2", 1.3); Q.text(t, 0.66 if k else 0.92, w, e, (0 if k else -0.55, 0.19, -0.05), 0.01)
        if not k: slab("arr", [(1.95, -0.05), (1.45, 0.35), (1.45, 0.08), (0.95, 0.08), (0.95, -0.18), (1.45, -0.18), (1.45, -0.45)], 0.17, 0.20, w, e)
        else: slab("arr", [(-1.0, -0.62), (-0.55, -0.40), (-0.55, -0.56), (0.9, -0.56), (0.9, -0.68), (-0.55, -0.68), (-0.55, -0.84)], 0.17, 0.20, w, e)
    for x in (-7.5, 7.5):
        B = Batch("seat"); k = P("#3a3f4b", 0.5, 0.4); c = P("#c8743a", 0.6); B.box((x, -4.9, 1.0), (6.6, 0.2, 0.16), k); [B.box((x + q * 2.6, -4.9, 0.5), (0.2, 1.2, 1.0), k) for q in (-1, 1)]; [(B.box((x - 2.4 + 1.6 * i, -4.7, 1.22), (1.4, 1.35, 0.26), c), B.box((x - 2.4 + 1.6 * i, -5.35, 2.2), (1.4, 0.24, 1.8), c)) for i in range(4)]; fin(B, 0.07, 3)
    L_("key", (-5, 10, 10.5), "#fff0d6", 1250, (7, 5), (0, 0, 2.9)); L_("fill", (8, 9, 7), "#c3d0f2", 520, (8, 6), (0, 0, 2.8), False); L_("rim", (3, -5.2, 10.8), "#dfe6ff", 800, (10, 3), (0, 0, 3)); L_("cl", (0, 3, 12), "#fff0d6", 800, (20, 8), (0, 1, 0), False)


# ------------------------------------------------------------------ neon şehrin üstünde uçak
def sky_(lk):
    sky("night", -150, 420, 210, 30, 0.95); S.plane("gr", -260, -160, 260, 60, -46, P("#171a33", 1)); r = random.Random(11); E = {c: emit_mat("nl" + c, c, 2.4) for c in ("#ffd27a", "#ff8a5c", "#8fd0ff", "#ff6fa8")}; B = Batch("lt")
    for i in range(520): x, y = r.uniform(-150, 150), -r.uniform(18, 150); B.box((x, y, -45.6), (0.7, 0.7, 0.3), E[r.choice(list(E))])
    for j in range(7): [B.box((-140 + 4 * i, -30 - 16 * j, -45.7), (1.3, 0.35, 0.2), E["#ffd27a"]) for i in range(70)]
    B.build(shadows=False); k = 0
    for i in range(34):
        x = -118 + 7.2 * i + r.uniform(-1, 1); y = -62 - 14 * (i % 3); w, h = r.uniform(6, 10), r.uniform(12, 34) * (1.25 if i % 5 == 0 else 1); img("ht%d" % i, x, y, -46 + h / 2, w, h, "win%d" % (i % 3), None, 1.15); B = Batch("hc"); c = list(E)[i % 4]; B.box((x, y - 2, -46 + h / 2), (w - 0.1, 3.6, h - 0.1), P("#1c1f3c", 0.9)); B.box((x, y + 0.2, -46 + h + 0.3), (w + 0.5, 0.5, 0.6), E[c]); [B.box((x + s * (w / 2 + 0.1), y + 0.2, -46 + h / 2), (0.35, 0.35, h), E[c]) for s in (-1, 1) if i % 2]; B.build(shadows=False)
        if i in (13, 17, 21): e = Q.empty("ns", (x, y + 1.5, -46 + h + 4)); t = ("CASINO", "JACKPOT", "HOTEL")[k]; k += 1; B = Batch("nsb"); B.box((0, -0.4, 0), (len(t) * 2.35 + 1.5, 0.5, 5), P("#2a1630", 0.6)); Q.adopt(B.build(shadows=False), e); Q.text(t, 3.1, emit_mat("nst%d" % k, ("#ffd27a", "#ff8fb8", "#8fe0ff")[k - 1], 2.6), e, (0, 0.1, 0), 0.05)
    L_("key", (-10, 16, 14), "#cfd8ff", 2600, (10, 8), (0, 0, 3)); L_("under", (2, 6, -12), "#ff9a7a", 3200, (20, 10), (0, 0, 2), False); L_("rim", (8, -14, 12), "#b9a4ff", 2400, (14, 6), (0, 0, 3))


# ------------------------------------------------------------------ izleyicinin kapısı
def door(lk):
    y = 0; w = P("#d8c9a8", 0.9); tr = P("#f4eedd", 0.5); B = Batch("dw"); [B.box((s * 7.1, y, 5.5), (10.2, 0.5, 11), w) for s in (-1, 1)]; B.box((0, y, 9.1), (4, 0.5, 3.8), w); [B.box((s * 2.12, y, 3.65), (0.36, 0.66, 7.4), tr) for s in (-1, 1)]; B.box((0, y, 7.4), (4.6, 0.66, 0.4), tr); B.box((0, y, 0.03), (4, 0.8, 0.08), P("#8a5f3c", 0.5)); fin(B, 0.03)
    R.floor_planks("fp", -8, 8, 0.2, 14, [("#8c6a44", "#98764f"), ("#846340", "#8f6e49")]); Q.quad("ce", [(-8, 0, 10.4), (8, 0, 10.4), (8, 14, 10.4), (-8, 14, 10.4)], P("#efe7d6", 0.95)); m = Batch("out"); m.box((0, -2.6, -0.12), (9, 4.8, 0.24), P("#b7b0a2", 0.9)); m.box((0, -10, -0.36), (3.0, 11, 0.2), P("#c4bcae", 0.95)); m.box((0, -5.4, -0.26), (3.6, 1.0, 0.24), P("#aaa294", 0.9)); [m.box((s * 4.2, -4.7, 4.2), (0.5, 0.5, 8.4), tr) for s in (-1, 1)]; m.box((0, -2.6, 8.7), (10, 5.4, 0.4), tr); fin(m, 0.03); S.plane("lawn", -60, -17, 60, -0.3, -0.42, P("#6f9a55", 1)); S.plane("walk", -60, -19.5, 60, -17, -0.38, P("#c4bcae", 0.95)); S.plane("road", -60, -30, 60, -19.5, -0.40, P("#6a6d75", 0.95)); S.plane("lawn2", -60, -60, 60, -30, -0.41, P("#759f5b", 1))
    img("hv", 0, -31, 11.2, 62, 22.8, "street", None, 0.85, 0.9); [img("hv%d" % q, 62 * q, -31, 11.2, 62, 22.8, "street", None, 0.85, 0.9) for q in (-1, 1)]; sky("dawn", -80, 200, 100, 34, 0.95); van(-5.4, -23.5); G = Batch("bsh"); r = random.Random(5); g = [P(c, 0.95) for c in ("#4f8a4a", "#5c9955", "#437a42")]
    [G.box((s * (3.1 + 0.7 * i), -5.9 + r.uniform(-.2, .2), 0.25 + r.uniform(0, .25)), (0.95, 0.95, 1.1), g[r.randrange(3)], r.uniform(0, 40)) for s in (-1, 1) for i in range(5)]; fin(G, 0.14, 2); F = Batch("flw"); [F.box((s * (3.0 + 0.45 * i), -5.35, 0.9 + 0.12 * (i % 3)), (0.2, 0.2, 0.2), P(("#e0524d", "#f2b53a", "#f6efe0")[i % 3], 0.8)) for s in (-1, 1) for i in range(8)]; fin(F, 0.05)
    B = Batch("mat"); B.box((0, -1.5, 0.03), (3.2, 1.7, 0.06), P("#7a5a38", 0.98)); fin(B, 0.02); B = Batch("ft"); B.box((3.4, 0.5, 5.4), (1.5, 0.14, 1.9), P("#8a5f3c", 0.5)); B.box((3.4, 0.58, 5.4), (1.2, 0.05, 1.6), P("#a3b98a", 0.9)); fin(B, 0.03)
    L_("key", (-4, 5.5, 8.5), "#ffe8c8", 620, (5, 4), (0, -1.6, 3)); L_("out", (-6, -9, 12), "#ffe2b4", 1500, (9, 6), (0, -2, 3)); L_("fl", (5, -6, 7.5), "#cfe0ff", 600, (8, 5), (0, -1.6, 3), False); L_("in", (0, 9, 9.5), "#ffe2bc", 300, (8, 5), (0, 0, 4), False); s = Q.lamp_light("sun", "SUN", (0, 0, 30), "#ffe0b0", 2.4, 0.1); Q.aim(s, (10, -16, 0))


def van(x, y):
    """Beyaz teslimat kamyoneti, bordo şeritli."""
    w, r, k = P("#f1ede2", 0.35, coat=0.4), P("#74283a", 0.4), P("#1b1f2a", 0.2, coat=0.5); B = Batch("van"); B.box((x + 1, y, 3.1), (8, 3.6, 4.6), w); B.box((x - 4.1, y, 2.3), (2.4, 3.5, 3.0), w); B.box((x - 4.5, y, 3.3), (1.7, 3.54, 1.1), k); B.box((x + 1, y, 2.9), (8.04, 3.64, 0.55), r); B.box((x + 1, y, 2.35), (8.04, 3.64, 0.18), P("#c8963a", 0.4)); B.box((x - 0.6, y, 0.75), (9.6, 3.4, 0.3), k); fin(B, 0.08)
    for a in (-3.9, 3.0):
        for s in (-1, 1): o = Q.lathe("vw", [(0, -0.2), (0.75, -0.2), (0.85, 0), (0.75, 0.2), (0, 0.2)], P("#1c1e23", 0.8), None, 24, (x + a, y + s * 1.75, 0.45)); o.rotation_euler = (rad(90), 0, 0); o = Q.lathe("vh", [(0, 0), (0.4, 0)], P("#c9ced6", 0.3, 0.7), None, 20, (x + a, y + s * 1.96, 0.45)); o.rotation_euler = (rad(-90 * s), 0, 0)


def build(zone, lk): globals()["sky_" if zone == "sky" else zone](lk)
