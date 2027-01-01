"""Pencereden görünen sokak. Önce burada 3D kurulup tek kare çizilir (v_home_*, v_office_*), sonra odalarda pencerenin arkasında derinlikli levha olur.
home: karşıda Burger Planet ve 3. katındaki ofis (Gary). office: karşıda Kubo'nun evi. Sokak zemini z=0; oda zemini EH / EO yükseklikte."""
import math, os, random, sys
import bpy
import sets as S, snack_kit as Q
from sets import Batch, emit_mat
from snack_kit import P, fin
HERE = os.path.dirname(os.path.realpath(__file__)); sys.path.insert(0, HERE); sys.path.append(os.path.join(HERE, "..", "market-tricks"))
from shots import CARD, EH, EO, GAP, PX, plate_cam  # noqa: E402
rad = math.radians
LIT = dict(day=0.0, sunset=0.30, night=0.52)


def patch(tod):
    import street as ST
    if not hasattr(ST, "_w0"): ST._w0 = ST.window
    lit = [emit_mat("vl%d" % i, c, e) for i, (c, e) in enumerate((("#ffd08a", 1.0), ("#ffe2b0", 0.8), ("#ffc078", 0.9), ("#bcd6ff", 0.45)))]
    def win(B, x, y, z, w, h, pal, rng, **k):
        ST._w0(B, x, y, z, w, h, pal, rng, **k); r = random.Random(int(x * 31 + z * 17)); q = r.random()
        if q < LIT[tod]: m = lit[r.randrange(4)]; B.box((x, y + 0.178, z), (w * 0.98, 0.012, h * 0.98), m); B.box((x, y + 0.20, z), (0.09, 0.07, h), pal["trim"]); B.box((x, y + 0.20, z + h * 0.16), (w, 0.07, 0.08), pal["trim"]); c = P("#7d5f48", 0.9); [B.box((x + g * w * 0.40, y + 0.192, z), (w * 0.18, 0.012, h * 0.96), c) for g in (-1, 1)]
    ST.window = win; return ST


def planet_house(y, x, w=14.0):
    """Burger Planet: zemin katta hamburgerci, 2. kat depo, 3. katta çağrı merkezinin geniş penceresi, çatıda tabela."""
    import street as ST
    B = Batch("bpl"); bm = S._brick_mat("bpl_b", "#8a5a50", "#7b4d44", "#b9a79b"); tr, dk, ir = P("#e5d9c6", 0.8), P("#4a322e", 0.9), P("#23272d", 0.5, 0.3); G0, F = 5.4, 4.5; H = G0 + 2 * F + 0.3; yc = y - 4.5
    B.box((x, yc, H / 2), (w, 9, H), bm)
    for z in (G0 - 0.1, G0 + F, H - 0.3): B.box((x, y + 0.12, z), (w + 0.1, 0.36, 0.34), tr)
    B.box((x, y - 0.2, H + 0.5), (w + 0.1, 0.5, 1.0), bm); B.box((x, y - 0.1, H + 1.05), (w + 0.4, 0.8, 0.2), tr)
    B.box((x, y + 0.10, 2.0), (w - 1.2, 0.2, 4.0), P("#8c1f22", 0.5)); shop = emit_mat("bpl_in", "#ffe0a4", 0.85)
    for i in range(4):                                                                        # dükkân camı, içeride masalar
        u = x + (i - 1.5) * 3.0; B.box((u, y + 0.22, 2.1), (2.6, 0.08, 3.0), shop); B.box((u, y + 0.28, 1.2), (1.5, 0.04, 0.16), P("#c0262b", 0.5)); B.box((u, y + 0.28, 0.85), (0.2, 0.04, 0.6), dk); B.box((u + 0.9, y + 0.28, 1.35), (0.5, 0.04, 1.1), P("#c0262b", 0.5))
    for i in range(14): B.box((x - 6.1 + 0.94 * i, y + 1.0, 4.30), (0.94, 2.0, 0.16), P("#c0262b" if i % 2 else "#f6efe0", 0.8)); B.box((x - 6.1 + 0.94 * i, y + 2.0, 4.06), (0.94, 0.06, 0.5), P("#c0262b" if i % 2 else "#f6efe0", 0.8))
    z2 = G0 + F / 2 + 0.1; pal = dict(trim=tr, wall=bm, dark=dk, iron=ir); r = random.Random(4)
    for i in range(4): ST.window(B, x + (i - 1.5) * 3.2, y, z2, 1.6, 2.5, pal, r)
    z3 = G0 + F + F / 2 + 0.1; B.box((x, y + 0.08, z3), (10.6, 0.2, 3.3), tr)                 # ofis penceresi
    B.box((x, y + 0.20, z3), (10.0, 0.06, 2.8), emit_mat("bpl_off", "#e9f6dc", 0.95)); B.box((x, y + 0.235, z3 - 1.0), (10.0, 0.02, 0.8), P("#9fb0a0", 0.8))
    for i in range(1, 4): B.box((x - 5 + 2.5 * i, y + 0.28, z3), (0.14, 0.10, 2.8), tr)
    for i in range(4): B.box((x + 2.6, y + 0.25, z3 + 1.25 - 0.18 * i), (4.6, 0.03, 0.09), P("#c9cdbf", 0.8), 0)       # yarım panjur
    for u, c in ((-3.4, "#c8742f"), (-1.6, "#4d3a33"), (3.2, "#8c2b2b")): B.box((x + u, y + 0.255, z3 - 0.45), (0.9, 0.02, 0.9), P(c, 0.9)); B.box((x + u, y + 0.255, z3 + 0.15), (0.5, 0.02, 0.5), P("#d9a888", 0.9))
    B.box((x - w / 2 + 0.6, y + 0.4, z2 + 0.4), (1.0, 0.8, 0.8), P("#d9dcdc", 0.6)); fin(B, 0.03, 1, shadows=True)
    R_ = Batch("bsg"); R_.box((x, y - 1.2, H + 3.1), (11.4, 0.3, 2.5), P("#a81f25", 0.4)); [R_.box((x + u, y - 1.5, H + 1.6), (0.18, 0.18, 2.2), ir) for u in (-4, 0, 4)]; R_.box((x, y - 1.03, H + 4.25), (11.5, 0.1, 0.14), emit_mat("bsg_l", "#ffe08a", 1.0)); R_.box((x, y - 1.03, H + 1.95), (11.5, 0.1, 0.14), emit_mat("bsg_l", "#ffe08a", 1.0)); fin(R_, 0.03, 1)
    Q.text("BURGER PLANET", 1.22, emit_mat("bsg_t", "#fff1c9", 1.15), None, (x, y - 1.0, H + 3.05), 0.03); return H


def kubo_house(y, x, w=13.0):
    """Kubo'nun evi: sıcak renkli, turuncu perdeli geniş pencere ikinci katta (ofisten hafif aşağıda)."""
    import street as ST
    B = Batch("kh"); wl, tr, dk, ir = P("#e2c9a0", 0.95), P("#fbf3e2", 0.8), P("#9a7a55", 0.95), P("#23272d", 0.5, 0.3); H = 15.2; pal = dict(trim=tr, wall=wl, dark=dk, iron=ir); r = random.Random(9)
    B.box((x, y - 4.5, H / 2), (w, 9, H), wl); B.box((x, y + 0.12, 3.6), (w + 0.1, 0.36, 0.34), tr); B.box((x, y + 0.12, H - 0.2), (w + 0.5, 0.7, 0.4), tr)
    B.box((x - 3.6, y + 0.14, 1.6), (1.9, 0.2, 3.2), P("#5d2b32", 0.5)); ST.window(B, x + 1.6, y, 1.9, 2.0, 2.0, pal, r); zc = EH + 5.6; B.box((x, y + 0.10, zc), (7.4, 0.24, 5.5), tr)
    B.box((x, y + 0.24, zc), (6.6, 0.05, 4.8), emit_mat("kh_in", "#ffcf8e", 0.95)); [B.box((x + g * 2.75, y + 0.30, zc), (1.1, 0.08, 4.8), P("#d98f3a", 0.9)) for g in (-1, 1)]; [B.box((x + u, y + 0.36, zc), (0.13, 0.08, 4.8), tr) for u in (-1.1, 1.1)]; B.box((x, y + 0.36, zc + 0.8), (6.6, 0.08, 0.11), tr)
    ST.plants(B, x, y + 0.55, zc - 2.75, 6.4, r); [ST.window(B, x + u, y, 13.2, 1.7, 2.3, pal, r) for u in (-4, 0, 4)]; fin(B, 0.03, 1, shadows=True)
    rf = Batch("khr"); rf.box((x, y - 2.6, H + 1.0), (w + 0.6, 5.8, 0.5), P("#8a4f40", 0.9)); rf.box((x + 3, y - 3.4, H + 2.2), (1.4, 1.2, 2.4), P("#a9705c", 0.95)); fin(rf, 0.05, 1)


def hills(y, tod, cx):
    """Uzakta şehir, tepeler ve gök: kendi ışığı olan tek levha."""
    W_, H_ = 190.0, 95.0; Q.quad("skyq", [(cx + W_ / 2, y, -14), (cx - W_ / 2, y, -14), (cx - W_ / 2, y, H_ - 14), (cx + W_ / 2, y, H_ - 14)], Q.image_mat("skyq_m", "sc_far_%s.png" % tod, 0.9, 1.0))


def street(lk, side, tod, yw, cars=True):
    """side=home: Burger Planet cephesi; side=office: Kubo'nun evinin cephesi. yw = bizim cephenin y'si."""
    ST = patch(tod); rng = random.Random(21 if side == "home" else 33); y = yw - GAP; B = Batch("st")
    B.box((0, yw - 4, -0.06), (150, 8, 0.12), S.concrete_mat("v_pv", "#cbc4b8")); B.box((0, yw - 21, -0.12), (150, 26, 0.12), S.asphalt_mat()); B.box((0, y + 4.0, 0.03), (150, 8.4, 0.24), S.concrete_mat("v_pv2", "#d2cabc")); [B.box((-70 + 8 * i, yw - 21, -0.05), (3.6, 0.28, 0.02), P("#f0ead9", 0.9)) for i in range(18)]
    w0 = 14.0 if side == "home" else 13.0; x = PX + w0 / 2 + 0.2; i = 2
    for k in range(4): w = (15.0, 17.0, 14.0, 16.0)[k]; ST.house(B, x + w / 2, y, w, (2, 3, 2, 3)[k] if side == "home" else (3, 2, 3, 2)[k], i + k * 3, rng); x += w
    x = PX - w0 / 2 - 0.2
    for k in range(5): w = (16.0, 14.0, 18.0, 15.0, 16.0)[k]; ST.house(B, x - w / 2, y, w, (3, 2, 3, 2, 3)[k] if side == "home" else (2, 3, 2, 3, 2)[k], 5 + k * 2, rng); x -= w
    for q in (-28, -6, 6.5, 28.5, 44): ST.tree(B, q, y + 6.6, rng, 0.62); ST.lamp(B, q + 6.3, y + 7.2)
    B.build(shadows=True); (planet_house if side == "home" else kubo_house)(y, PX)
    if cars:
        before = set(bpy.data.objects); [S._car(0, 0, col, flip=bool(f), name="car_%d" % k) and None for k, (cx, col, f) in enumerate(())]
        for k, (cx, col, f) in enumerate(((-20, "#5b7894", 1), (3, "#c9c6bc", 0), (33, "#5f7a68", 1))): before = set(bpy.data.objects); S._car(0, 0, col, flip=bool(f), name="car_%d" % k); e = Q.empty("carp%d" % k, (cx, y + 10.4, 0.1)); [setattr(o, "parent", e) for o in set(bpy.data.objects) - before if o.parent is None and o is not e]; e.scale = (0.62,) * 3
    hills(y - 62, tod, PX)
    E = dict(day=(("#fff0d6", 27000), ("#cfe2ff", 9000)), sunset=(("#ffb27a", 24000), ("#a9a4e6", 9000)), night=(("#7f98e6", 4200), ("#6d78c4", 2600)))[tod]
    Q.aim(Q.lamp_light("vk", "AREA", (PX + 34, y + 44, 44), E[0][0], E[0][1], (4, 4)), (PX - 4, y, 7)); Q.aim(Q.lamp_light("vf", "AREA", (PX - 42, y + 48, 26), E[1][0], E[1][1], (20, 12), shadow=False), (PX, y, 9))
    if tod != "day": Q.lamp_light("vs", "POINT", (PX, y + 4.5, 5.0), "#ffc46e", 2600 if tod == "night" else 1500, 1.5); Q.lamp_light("vs2", "POINT", (PX - 14, y + 7, 7.0), "#ffd9a0", 1700 if tod == "night" else 900, 1.0)


def view(lk, name): _, side, tod = name.split("_"); street(lk, side, tod, 0.0)


def card(side, yb, pic, k=0, name="view", emit=1.0, dz=0.0, wide=True):
    """Pencerenin arkasına levha koyar; yb = odanın arka duvarı."""
    E = EH if side == "home" else EO; z = 4.3 + dz; y = yb - GAP + k; w, h = CARD; tod = "night" if "police" in pic else "sunset" if "lapse" in pic else pic.split("_")[-1][:-4].replace("hi", "night"); c = dict(day="#a9cfe6", gold="#d9cdb4", sunset="#8d76a0", eve="#3a3560", night="#1b2145", morning="#c3d9e0").get(tod, "#a9cfe6"); Q.quad(name + "b", [(PX + 130, y - 1, z - 60), (PX - 130, y - 1, z - 60), (PX - 130, y - 1, z + 70), (PX + 130, y - 1, z + 70)], emit_mat("vb_" + tod, c, emit * 0.9))
    m = Q.image_mat(name + "_m", pic, 0.9, emit)
    if wide: [Q.quad(name + "_%d" % q, [(PX + q * w + w / 2, y - 0.02, z - h / 2), (PX + q * w - w / 2, y - 0.02, z - h / 2), (PX + q * w - w / 2, y - 0.02, z + h / 2), (PX + q * w + w / 2, y - 0.02, z + h / 2)], m) for q in (-1, 1)]
    return Q.quad(name, [(PX + w / 2, y, z - h / 2), (PX - w / 2, y, z - h / 2), (PX - w / 2, y, z + h / 2), (PX + w / 2, y, z + h / 2)], m)


# ------------------------------------------------------------------ pencerede hayat: aynı anda tek yavaş olay
def figure(name, col, skin="#e2b594", hair="#8a4a2a", dim=0.8, s=1.0, tie=None, headset=True):
    """Uzaktaki Roblox insanı: gerçek oranlar, yumuşak kenar, kollar gövdeye bitişik, yüzü var. Kollar omuzdan döner."""
    e = Q.empty(name); m = lambda c, k=1.0: emit_mat("fg_" + c.strip("#") + "%.3f" % (dim * k), c, dim * k); hd = Q.empty(name + "_h", (0, 0, 0), e); fc = Q.empty(name + "_f", (0, 0, 0), hd)  # noqa: E731
    def bx(u, v, w, h, c, d, par, bv=0.04, k=1.0): o = S.box("fgp", (u * s, d, v * s), (w * s, 0.04, h * s), m(c, k), bevel=bv * s); o.parent = par; return o
    bx(0, -0.52, 0.92, 1.00, col, 0.02, e)
    if tie: bx(0, -0.34, 0.15, 0.58, tie, 0.05, e, 0.01)
    bx(0, 0.28, 0.60, 0.58, skin, 0.06, hd, 0.10); [bx(g * 0.31, 0.32, 0.09, 0.34, hair, 0.05, hd, 0.02) for g in (-1, 1)]
    if headset: bx(0, 0.60, 0.66, 0.06, "#23262d", 0.05, hd, 0.02); [bx(g * 0.37, 0.30, 0.09, 0.20, "#23262d", 0.08, hd, 0.02) for g in (-1, 1)]
    [bx(g * 0.12, 0.32, 0.07, 0.11, "#1b1b1f", 0.10, fc, 0.02) for g in (-1, 1)]; bx(0, 0.13, 0.17, 0.05, "#1b1b1f", 0.10, fc, 0.01)
    for g in (-1, 1): a = Q.empty(name + "_a%d" % g, (g * 0.68 * s, 0, -0.06 * s), e); bx(0, -0.24, 0.40, 0.52, col, 0.03, a, 0.04, 0.90); bx(0, -0.70, 0.38, 0.44, skin, 0.03, a, 0.05)
    return e


def life(K, n, yb, ev=None, tod="day", until_police=False):
    """ev: bird | water | light | rent. Karşı 3. katta biri hep ayakta dolaşır (Gary): sonradan anlam kazanan ipucu."""
    y = yb - GAP; z3 = 12.25 - EH; ph = sum(map(ord, n)) % 7; dim = {"day": .74, "gold": .72, "sunset": .80, "eve": .85, "night": .9}.get(tod, .7)
    if tod == "morning":
        B = Batch("rent"); B.box((PX, y + 0.12, z3), (10.0, 0.05, 2.8), emit_mat("rn0", "#39424c", 0.8)); [B.box((PX - 5 + 2.5 * i, y + 0.18, z3), (0.14, 0.05, 2.8), emit_mat("rn1", "#d8ccb8", 0.7)) for i in range(1, 4)]; B.build(shadows=False); Q.quad("rentq", [(PX + 2.9, y + 0.3, z3 - 0.95), (PX - 2.9, y + 0.3, z3 - 0.95), (PX - 2.9, y + 0.3, z3 + 0.95), (PX + 2.9, y + 0.3, z3 + 0.95)], Q.image_mat("rentm", "sc_rent.png", 0.9, 0.8))
    else:
        t0 = X_t0(n); g = figure("garyfar", "#e3b84a", dim=dim, tie="#3c6e8f"); hi = n == "h_higary"; wv = 0.5
        K.bake(g, lambda t: dict(loc=(PX + 0.8 + (0 if hi else 1.35 * math.sin((t + t0) * wv + ph)), y + 0.27, z3 - 0.05 + 0.04 * abs(math.sin((t + t0) * 3.0))), rot=(0, 0 if hi else 1.5 * math.sin((t + t0) * 3.0), 0)))
        if not hi: K.bake(bpy.data.objects["garyfar_f"], lambda t: dict(loc=(0.09 * math.tanh(4 * math.cos((t + t0) * wv + ph)), 0, 0)))                # yürüdüğü yöne bakar
        for g_ in (-1, 1): a = bpy.data.objects["garyfar_a%d" % g_]; K.bake(a, lambda t, g_=g_: dict(rot=(0, g_ * -(6 + 148 * min(1, max(0, (t - 0.9) / 0.25))) if hi else g_ * -4 + 3 * math.sin((t + t0) * 3.0), 0)))
        for i, (u, c, hr) in enumerate(((-3.4, "#c8742f", "#3a2a22"), (-1.6, "#5b6b86", "#6b3a22"), (3.2, "#8c2b2b", "#2a2320"))): o = figure("crew%d" % i, c, hair=hr, dim=dim * 0.92); o.location = (PX + u, y + 0.24, z3 - 0.16)       # masadaki ekip
        B = Batch("front3"); tr = emit_mat("fr_t%.2f" % dim, "#dccfbb", dim * 0.86); [B.box((PX - 5 + 2.5 * i, y + 0.42, z3), (0.14, 0.05, 2.8), tr) for i in range(1, 4)]; B.box((PX, y + 0.40, z3 - 1.10), (10.0, 0.05, 0.62), emit_mat("fr_d%.2f" % dim, "#93a396", dim * 0.86)); B.build(shadows=False)     # doğrama ve masalar figürlerin önünde
    if ev == "bird":
        for i in range(2):
            b = Q.empty("bird%d" % i); m = emit_mat("brd", "#4a5568", 0.8); ws = []
            o = S.box("bb", (0, 0, 0), (0.75, 0.05, 0.22), m, bevel=0); o.parent = b
            for g_ in (-1, 1): w = Q.empty("bw%d%d" % (i, g_), (0, 0, 0.05), b); o = S.box("bwq", (0, g_ * 0.30, 0.30), (0.34, 0.05, 0.62), m, bevel=0); o.parent = w; ws.append((w, g_))
            K.bake(b, lambda t, i=i: dict(loc=(PX + 26 - 9.5 * (t + 0.3 * i) - 1.5 * i, y + 14, 15.0 + 0.9 * i + 0.8 * math.sin(t * 1.3 + i)), rot=(0, 6, 0))); [K.bake(w, lambda t, g_=g_, i=i: dict(rot=(g_ * 30 * math.sin(t * 9 + i), 0, 0))) for w, g_ in ws]
    if ev == "water":
        g = figure("nb", "#7d8fb0", hair="#d8d4cc", dim=dim, headset=False); x0, zb = 2.1, 13.0 - 0.0; K.bake(g, lambda t: dict(loc=(x0 + 0.9 * math.sin(t * 0.5), y + 1.0, zb), rot=(0, 3 * math.sin(t * 1.1), 0)))
        a = bpy.data.objects["nb_a-1"]; K.bake(a, lambda t: dict(rot=(0, 62 + 6 * math.sin(t * 1.4), 0))); c = S.box("canw", (0, 0.08, -0.98), (0.5, 0.05, 0.36), emit_mat("cnw", "#4f8f7a", dim), bevel=0); c.parent = a
    if ev == "light":
        for i, (x, z, w, h) in enumerate(LAMPS): o = S.box("wl%d" % i, (x, y + 0.25, z), (w, 0.03, h), emit_mat("wlm", "#ffd48e", 0.95), bevel=0); K.show(o, 0.5 + 0.9 * i)


def X_t0(n):
    import shots; return shots.SPAN[n][0]


LAMPS = [(32.1, 9.2, 1.0, 1.9), (24.2, 9.2, 1.0, 1.9), (45.4, 9.0, 1.05, 1.9)]                 # karşı evlerde akşamla yanan pencereler


def cycle(K, obs, per=8, hold=2):
    """Levhaları sırayla gösterir (yavaş yanıp sönen polis ışığı)."""
    for i, o in enumerate(obs):
        for f, t in K.ts(): o.hide_render = ((f - 1) // hold) % per != i; o.keyframe_insert("hide_render", frame=f)
