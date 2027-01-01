"""Kubo'nun odası. Saat, pencere, mantar pano ve kupalar shots.py'deki saat tablosundan gelir."""
import math, os, random
import bpy
import sets as S, snack_kit as Q, snack_rooms as R, market_kit as M
import scam_set as W, shots as X
from sets import Batch, emit_mat
from snack_kit import P, fin
rad = math.radians; YB, H, DZ = -5.2, 11.0, W.DZ
WX, WZ, WW, WH = 6.1, 5.55, 7.6, 5.3                                                        # pencere ortası ve boyu
LIGHT = {                                                                                    # ana ışık, pencereden gelen, dolgu, masa lambası
    "day": (("#fff1dc", 1080), ("#dcecff", 620), ("#c4d6f2", 420), 0), "morning": (("#fff0d4", 1120), ("#fff0c8", 760), ("#cfdcf2", 420), 0),
    "gold": (("#ffe6c2", 1020), ("#ffd08a", 760), ("#c6cdea", 380), 60), "sunset": (("#ffdcb4", 940), ("#ff9f62", 720), ("#b4b6e2", 360), 150),
    "eve": (("#ffd6a6", 780), ("#8f86cf", 380), ("#96a2dc", 300), 330), "night": (("#ffcf98", 660), ("#6f86d8", 340), ("#8496d8", 260), 430)}


def wallq(name, x0, x1, z0, z1, y=YB, tile=3.4):
    """Duvar kâğıdı parçası: desen dünya ölçüsüne göre, parçalar arasında kesintisiz."""
    o = Q.quad(name, [(x1, y, z0), (x0, y, z0), (x0, y, z1), (x1, y, z1)], Q.image_mat("wallp_m", "sc_wallp.png", 0.9)); uv = o.data.uv_layers[0]
    for i, (x, z) in enumerate(((x1, z0), (x0, z0), (x0, z1), (x1, z1))): uv.data[i].uv = (-x / tile, z / tile)
    return o


def wall():
    wx0, wx1, wz0, wz1 = WX - WW / 2, WX + WW / 2, WZ - WH / 2, WZ + WH / 2; wallq("w1", -15, wx0, 2.6, H); wallq("w2", wx1, 15, 2.6, H); wallq("w3", wx0, wx1, wz1, H)
    B = Batch("wn"); c, c2, c3 = P("#d5c6a6", 0.55), P("#c9b995", 0.6), P("#e0d3b6", 0.5)
    B.box((0, YB - 0.1, 1.35), (30, 0.24, 2.7), c)
    for i in range(-8, 9):
        x = i * 1.75
        if abs(x - WX) < WW / 2 + 0.2: continue
        B.box((x, YB + 0.05, 1.5), (1.36, 0.06, 1.7), c2); B.box((x, YB + 0.09, 1.5), (1.10, 0.06, 1.42), c3)
    B.box((0, YB + 0.10, 0.28), (30, 0.20, 0.56), c3); B.box((0, YB + 0.12, 2.70), (30, 0.26, 0.16), c3); B.box((0, YB + 0.07, 2.56), (30, 0.14, 0.12), c)
    B.box((0, YB + 0.18, H - 0.18), (30, 0.36, 0.36), c3); B.box((0, YB + 0.10, H - 0.48), (30, 0.2, 0.24), c); fin(B, 0.025)
    for s in (-1, 1):
        L = Batch("hs%d" % s); L.box((s * 12.3, 4, H / 2), (0.4, 19, H), P("#3d5f70", 0.9)); L.box((s * 12.06, 4, 1.35), (0.1, 19, 2.7), c); L.box((s * 12.0, 4, 2.7), (0.2, 19, 0.16), c3); L.box((s * 12.0, 4, 0.28), (0.2, 19, 0.56), c3); S.cutaway(L.build(), (s * 12, 4, 5), (-s, 0, 0))


def window(tod):
    import scam_view as V
    x0, x1, z0, z1 = WX - WW / 2, WX + WW / 2, WZ - WH / 2, WZ + WH / 2; m, m2 = P("#e6dcc4", 0.5), P("#d8cbae", 0.55); B = Batch("wf")
    for s in (-1, 1): B.box((WX + s * (WW / 2 + 0.16), YB + 0.10, WZ), (0.34, 0.44, WH + 0.6), m); B.box((WX + s * WW / 2, YB - 0.35, WZ), (0.12, 0.9, WH), m2)
    B.box((WX, YB + 0.10, z1 + 0.16), (WW + 0.9, 0.44, 0.36), m); B.box((WX, YB + 0.14, z1 + 0.40), (WW + 1.2, 0.56, 0.14), m); B.box((WX, YB - 0.35, z1), (WW, 0.9, 0.12), m2); B.box((WX, YB - 0.35, z0), (WW, 0.9, 0.12), m2)
    for i in (1, 2): B.box((x0 + WW * i / 3, YB - 0.30, WZ), (0.20, 0.22, WH), m)
    B.box((WX, YB - 0.30, z1 - 1.35), (WW, 0.20, 0.16), m)
    for s in (-1, 1): B.box((WX + s * (WW / 2 - 0.10), YB - 0.30, WZ), (0.2, 0.22, WH), m)
    B.box((WX, YB - 0.30, z0 + 0.10), (WW, 0.22, 0.2), m); B.box((WX, YB - 0.30, z1 - 0.10), (WW, 0.22, 0.2), m); fin(B, 0.03)
    bn = Batch("bench"); bn.box((WX, YB + 0.95, 0.85), (WW + 1.0, 1.9, 1.7), P("#d5c6a6", 0.55)); bn.box((WX, YB + 1.0, 1.78), (WW + 1.1, 2.05, 0.16), P("#8a5a34", 0.4, coat=0.3))     # pencere önü oturağı
    for i in range(4): bn.box((WX - 3.15 + 2.1 * i, YB + 1.92, 0.88), (1.8, 0.05, 1.2), P("#e0d3b6", 0.5)); bn.box((WX - 3.15 + 2.1 * i, YB + 1.97, 1.15), (0.34, 0.06, 0.08), P("#8d7440", 0.3, 0.9))
    fin(bn, 0.04); cu = Batch("cush"); cu.box((WX, YB + 1.0, 2.04), (WW + 0.6, 1.85, 0.36), P("#8f4f47", 0.95)); fin(cu, 0.15, 4); pl = Batch("pil"); pl.box((WX + 3.2, YB + 0.62, 2.78), (1.25, 0.42, 1.15), P("#d8a955", 0.95), 8); pl.box((WX + 2.1, YB + 0.72, 2.70), (1.05, 0.40, 1.0), P("#5d8791", 0.95), -6); fin(pl, 0.17, 4)
    ct = Batch("cur"); a, b = P("#ab854c", 0.95), P("#9d7942", 0.95)
    for s in (-1, 1):
        for k in range(6): ct.box((WX + s * (WW / 2 + 0.72 - 0.26 * k), YB + 0.46 + 0.10 * (k % 2), 5.55), (0.30, 0.24, 6.3), a if k % 2 else b)
        ct.box((WX + s * (WW / 2 + 0.10), YB + 0.55, 4.3), (1.72, 0.44, 0.22), P("#8c5d22", 0.9))
    ct.box((WX, YB + 0.5, 8.78), (WW + 2.5, 0.14, 0.14), P("#5d3a20", 0.4)); [ct.box((WX + s * (WW / 2 + 1.3), YB + 0.5, 8.78), (0.28, 0.28, 0.28), P("#5d3a20", 0.4)) for s in (-1, 1)]; fin(ct, 0.06)
    import scam_stage_data as D1
    if not D1.data.get("out"): W.plant(WX - 3.0, YB + 0.85, 2.2, 0.62, 3)
    if os.environ["SHOT"] not in ("h_wait", "h_rule", "h_rule2"): V.card("home", YB, "sc_view_home_%s.png" % (tod if os.environ["SHOT"] != "h_higary" else "night_hi"), emit={"day": .72, "gold": .70, "morning": .74, "sunset": .85}.get(tod, 1.0))


def shelf():
    B = Batch("shelf"); wd, bk = P("#7a4a26", 0.45, coat=0.2), P("#5f3a1f", 0.6); x0, w = -9.0, 3.7; zs = [0.14, 1.62, 3.04, 4.40, 5.72, 7.0]
    B.box((x0, YB + 0.10, 3.6), (w, 0.08, 7.0), bk); [B.box((x0, YB + 0.62, z), (w, 1.14, 0.14), wd) for z in zs]; [B.box((x0 + s * w / 2, YB + 0.62, 3.55), (0.15, 1.18, 7.1), wd) for s in (-1, 1)]; B.box((x0, YB + 0.62, 7.12), (w + 0.35, 1.3, 0.12), wd)
    r = random.Random(7); cols = ["#9c5346", "#b4924e", "#4f7a6d", "#5b7397", "#cfc3aa", "#7c5468", "#3f5066"]
    for z, a, b in ((0.21, -10.7, -9.2), (1.69, -10.7, -7.9), (3.11, -9.9, -7.35), (4.47, -10.7, -8.9)):
        x = a
        while x < b: t, h = r.uniform(.13, .25), r.uniform(0.78, 1.10); B.box((x + t / 2, YB + 0.62, z + h / 2), (t - .015, 0.74, h), P(cols[r.randrange(7)], 0.75)); x += t
    for i, (x, z, w_, h, c) in enumerate(((-8.2, 0.21, 1.3, 1.0, "#b08a58"), (-10.25, 3.11, 0.8, 0.7, "#5d8791"), (-7.9, 4.47, 1.0, 0.8, "#b08a58"), (-10.3, 7.18, 0.95, 0.75, "#9a7a4c"), (-9.5, 7.18, 0.7, 0.5, "#b08a58"))): B.box((x, YB + 0.62, z + h / 2), (w_, 0.8, h), P(c, 0.9)); B.box((x, YB + 1.03, z + h * 0.6), (w_ * 0.4, 0.02, h * 0.3), P("#efe6d3", 0.9))
    fin(B, 0.015, 1); W.plant(-7.9, YB + 0.62, 7.18, 0.55, 5)
    for i, x in enumerate((-10.3, -9.8, -9.3)): o = M.item("can", s=0.62); o.location = (x, YB + 0.7, 5.79)
    rb = Batch("toy"); g = P("#a9b2bd", 0.3, 0.7); rb.box((-8.15, YB + 0.75, 6.10), (0.50, 0.34, 0.50), g); rb.box((-8.15, YB + 0.75, 6.52), (0.40, 0.32, 0.30), g); rb.box((-8.15, YB + 0.93, 6.54), (0.28, 0.03, 0.10), P("#d8302f", 0.3)); [rb.box((-8.15 + s * 0.14, YB + 0.75, 5.83), (0.14, 0.24, 0.10), P("#555c66", 0.5)) for s in (-1, 1)]; fin(rb, 0.03)   # oyuncak robot


def board(n):
    ord_ = [o for k in X.ORDER for o in k.split("+")]; i = ord_.index(n); st = 2 if i < ord_.index("h_couch") else 0 if i < ord_.index("h_keyb") else 1 if i < ord_.index("h_histeve") else 2 if i < ord_.index("h_rule") else 3
    B = Batch("ck"); m = P("#6b4226", 0.4, coat=0.2); x, z, w, h = -4.5, 6.15, 3.5, 2.67
    for s in (-1, 1): B.box((x + s * (w / 2 + 0.06), YB + 0.10, z), (0.18, 0.2, h + 0.3), m); B.box((x, YB + 0.10, z + s * (h / 2 + 0.06)), (w + 0.3, 0.2, 0.18), m)
    fin(B, 0.03); W.img("cork", x, YB + 0.07, z, w, h, "cork%d" % st, rough=0.95)
    B = Batch("cl"); B.box((-2.05, YB + 0.05, 6.0), (1.02, 0.07, 1.30), P("#f4efe4", 0.8)); B.box((-2.05, YB + 0.08, 6.66), (0.8, 0.08, 0.07), P("#3a3f4a", 0.4, 0.6)); fin(B, 0.01, 1); W.img("cal", -2.05, YB + 0.095, 6.0, 0.98, 1.24, "cal", rough=0.9)


def clock_(n, x=-0.25, z=7.85, r=0.60, y=YB, back="#8a5a34"):
    m = X.clock(n)[0]; e = Q.empty("clk", (x, y + 0.04, z)); o = Q.lathe("cb", [(0, 0), (r, 0), (r * 1.02, 0.10), (r * 0.90, 0.15), (r * 0.88, 0.08), (0, 0.08)], P(back, 0.35, coat=0.3), e, 48); o.rotation_euler = (-math.pi / 2, 0, 0); W.img("cd", 0, 0.085, 0, r * 1.62, r * 1.62, "dial", 1, e)
    for nm, a, L, t in (("clkh", m / 60 * 30, r * 0.42, 0.075), ("clkm", m % 60 * 6, r * 0.64, 0.05)): v = Q.empty(nm, (0, 0.11, 0), e); o = S.box("hnd", (0, 0, L / 2), (t, 0.03, L), P("#2b2f38", 0.4), bevel=0.01); o.parent = v; v.rotation_euler = (0, -rad(a), 0)
    o = S.box("hc", (0, 0.13, 0), (0.09, 0.03, 0.09), P("#b0322c", 0.4), bevel=0.01); o.parent = e


def furniture(n, lamp_on):
    B = Batch("side"); wd, fr = P("#8a5a34", 0.4, coat=0.25), P("#7b4f2d", 0.45)                # mantar panonun altındaki dolap
    B.box((-4.6, YB + 0.85, 1.25), (3.9, 1.5, 2.2), wd); B.box((-4.6, YB + 0.87, 2.42), (4.1, 1.62, 0.14), P("#9a6a3f", 0.35, coat=0.3)); [B.box((-4.6 + s * 0.95, YB + 1.62, 1.25), (1.72, 0.05, 1.9), fr) for s in (-1, 1)]; [B.box((-4.6 + s * 0.22, YB + 1.68, 1.35), (0.08, 0.08, 0.34), P("#c9a24a", 0.3, 0.9)) for s in (-1, 1)]
    for s in (-1, 1): B.box((-4.6 + s * 1.7, YB + 0.85, 0.09), (0.2, 1.2, 0.18), fr)
    fin(B, 0.03); z = 2.49; lp = Q.empty("tl", (-3.25, YB + 0.95, z)); Q.lathe("lb", [(0, 0), (0.34, 0), (0.36, 0.08), (0.20, 0.20), (0.30, 0.52), (0.22, 0.86), (0.05, 0.96), (0.05, 1.18), (0, 1.18)], P("#5d8791", 0.3, coat=0.5), lp, 30); Q.lathe("ls", [(0.72, 1.06), (0.46, 1.86)], emit_mat("shade_on", "#ffd59a", 1.25) if lamp_on else P("#eadfc6", 0.9), lp, 32)
    pf = Q.empty("pf", (-4.75, YB + 0.9, z + 0.47)); o = S.box("pfb", (0, 0, 0), (1.10, 0.10, 0.92), P("#6b4226", 0.4), bevel=0.03); o.parent = pf; W.img("pfi", 0, 0.06, 0, 0.92, 0.736, "photo", 1, pf); pf.rotation_euler = (rad(-9), 0, rad(-8)); W.plant(-5.9, YB + 0.85, z, 0.50, 11)
    import scam_stage_data as D
    f = M.fish()[0]; f.scale = (0.66,) * 3; f.location = (-4.5, YB + 0.20, 9.15)                                                       # şarkı söyleyen balığın yeri
    if D.data.get("fishhold"): f.location = (0, 0, -40); W.img("fsp", -4.5, YB + 0.012, 9.15, 1.75, 1.10, "moon") if False else None; nl = Batch("nail"); nl.box((-4.5, YB + 0.10, 9.4), (0.09, 0.22, 0.09), P("#9aa0a8", 0.3, 0.9)); fin(nl, 0.01, 1)
    fr_ = Batch("fr"); [fr_.box((1.42, YB + 0.07, zz), (0.10, 0.1, 0.10), P("#9aa0a8", 0.3, 0.9)) for zz in ()]
    rg = Batch("rug"); [rg.box((0, 3.4, 0.02 + 0.012 * k), (12 - 1.1 * k, 7.2 - 1.1 * k, 0.03), P(c, 0.97)) for k, c in enumerate(("#654043", "#b3a586", "#75504c"))]; rg.build(shadows=False)
    b = Batch("bin"); b.box((-5.2, 1.6, 0.03), (1.0, 1.0, 0.06), P("#4b515c", 0.5)); fin(b, 0.02); Q.lathe("bn", [(0.42, 0.02), (0.56, 1.25), (0.60, 1.25), (0.60, 1.32), (0.52, 1.32), (0.38, 0.06)], P("#59616d", 0.45, 0.4), None, 24, (-5.2, 1.6, 0)); r = random.Random(4); pb = Batch("pbl"); [pb.box((-5.2 + r.uniform(-.25, .25), 1.6 + r.uniform(-.25, .25), 1.28 + r.uniform(0, .18)), (0.34, 0.3, 0.3), P("#ece5d2", 0.95), r.uniform(0, 90)) for _ in range(5)]; pb.box((-4.25, 2.5, 0.17), (0.32, 0.3, 0.28), P("#ece5d2", 0.95), 30); fin(pb, 0.08, 2)
    dr = R.panel_door("rdoor", 3.4, 7.2, "#a77a4c"); dr.location = (-12.02, 6.4, 0); dr.rotation_euler = (0, 0, rad(-90)); c_ = Batch("rcs"); k = P("#e0d3b6", 0.5); [c_.box((-12.02, 4.7 + s * 1.95, 3.8), (0.34, 0.42, 7.6), k) for s in (-1, 1)]; c_.box((-12.02, 4.7, 7.55), (0.4, 4.6, 0.46), k); c_.box((-12.0, -0.6, 6.3), (0.14, 1.9, 0.34), P("#8a5a34", 0.4)); [c_.box((-11.85, -1.2 + 0.6 * i, 6.2), (0.28, 0.1, 0.1), P("#c9a24a", 0.3, 0.9)) for i in range(3)]; fin(c_, 0.03)
    jk = Batch("jkt"); w_, cr = P("#7c2436", 0.9), P("#e7dcc4", 0.9); jk.box((-11.7, -0.6, 4.7), (0.42, 1.55, 2.6), w_); [jk.box((-11.68, -0.6 + s * 0.98, 4.75), (0.44, 0.44, 2.4), cr) for s in (-1, 1)]; jk.box((-11.66, -0.6, 3.48), (0.46, 1.6, 0.22), cr); fin(jk, 0.14, 3)


def front():
    """Kameranın arkasındaki duvar: yalnız ters açılarda kurulur (koltuk, çerçeveler, ayaklı lamba)."""
    y = 14.0; o = Q.quad("wf", [(-12.3, y, 2.6), (12.3, y, 2.6), (12.3, y, H), (-12.3, y, H)], Q.image_mat("wallp_m", "sc_wallp.png", 0.9)); uv = o.data.uv_layers[0]
    for i, (x, z) in enumerate(((-12.3, 2.6), (12.3, 2.6), (12.3, H), (-12.3, H))): uv.data[i].uv = (x / 3.4, z / 3.4)
    B = Batch("fw"); c, c3 = P("#d5c6a6", 0.55), P("#e0d3b6", 0.5); B.box((0, y + 0.1, 1.35), (24.6, 0.24, 2.7), c); B.box((0, y - 0.1, 2.70), (24.6, 0.26, 0.16), c3); B.box((0, y - 0.08, 0.28), (24.6, 0.2, 0.56), c3); B.box((0, y - 0.18, H - 0.2), (24.6, 0.36, 0.4), c3)
    for x, z, w, h, col in ((1.4, 6.2, 1.9, 2.4, "#5d8791"), (4.0, 6.5, 2.1, 1.6, "#b58a4a"), (6.4, 6.1, 1.6, 2.0, "#8f4f47"), (-6.5, 6.3, 2.6, 1.9, "#7d8b6a")): B.box((x, y - 0.08, z), (w, 0.14, h), P("#6b4226", 0.4)); B.box((x, y - 0.16, z), (w - 0.3, 0.04, h - 0.3), P("#efe6d3", 0.9)); B.box((x, y - 0.19, z), (w - 0.8, 0.03, h - 0.8), P(col, 0.9))
    fin(B, 0.02); sf = Batch("sofa"); m, m2 = P("#4f6f74", 0.95), P("#5b7d82", 0.95); sf.box((4.0, y - 1.5, 0.95), (6.4, 2.4, 1.2), m); sf.box((4.0, y - 0.6, 2.2), (6.4, 0.8, 2.2), m); [sf.box((4.0 + s * 3.2, y - 1.5, 1.5), (0.7, 2.4, 1.9), m) for s in (-1, 1)]; [sf.box((4.0 + s * 1.4, y - 1.7, 1.72), (2.7, 2.0, 0.44), m2) for s in (-1, 1)]; sf.box((2.0, y - 1.3, 2.5), (1.1, 0.4, 1.0), P("#d8a955", 0.95), 12); fin(sf, 0.14, 3)
    lp = Q.empty("fl", (-3.2, y - 1.2, 0)); Q.lathe("flb", [(0, 0), (0.6, 0), (0.6, 0.08), (0.06, 0.14), (0.06, 5.0), (0, 5.0)], P("#3a3f4a", 0.35, 0.6), lp, 24); Q.lathe("fls", [(0.85, 4.7), (0.55, 5.9)], emit_mat("fshade", "#ffd59a", 0.9), lp, 30); W.plant(-9.6, y - 1.3, 0, 1.3, 9)
    Q.aim(Q.lamp_light("fwl", "AREA", (1, 5.5, 9.8), "#ffe2bd", 480, (8, 4), shadow=False), (1, y, 4.5))


def facade(tod):
    """Evin dışı: kamera pencerenin önünden içeri baktığında görünen tuğla cephe ve saksılık."""
    yo = YB - 0.82; x0, x1, z0, z1 = WX - WW / 2, WX + WW / 2, WZ - WH / 2, WZ + WH / 2; bm = S._brick_mat("fc_b", "#c9a877", "#bb9a6b", "#e2d2b0"); B = Batch("fcd")
    for a, b, c, d in ((-60, x0, -16, 24), (x1, 40, -16, 24), (x0, x1, z1, 24), (x0, x1, -16, z0)): B.box(((a + b) / 2, yo + 0.1, (c + d) / 2), (b - a, 0.5, d - c), bm)
    t = P("#efe6d3", 0.6); [B.box((WX + s * (WW / 2 + 0.25), yo - 0.2, WZ), (0.5, 0.24, WH + 1.0), t) for s in (-1, 1)]; B.box((WX, yo - 0.22, z1 + 0.3), (WW + 1.3, 0.34, 0.6), t); B.box((WX, yo - 0.45, z0 - 0.18), (WW + 1.2, 0.9, 0.24), t); B.box((WX, yo - 0.75, z0 + 0.16), (WW - 0.4, 0.6, 0.56), P("#8a5a34", 0.7)); fin(B, 0.03)
    dt = Batch("fcx"); gl, dk = P("#5f7f95", 0.15, coat=0.6), P("#4a4f55", 0.5, 0.5)                                          # komşu pencere, yağmur borusu, lamba
    for x, z, w, h in ((15.6, 6.0, 2.6, 4.0), (15.6, 13.2, 2.6, 3.6), (6.1, 13.2, 3.0, 3.6), (-2.6, 13.2, 3.0, 3.6)): dt.box((x, yo - 0.16, z), (w + 0.6, 0.14, h + 0.6), t); dt.box((x, yo - 0.24, z), (w, 0.06, h), gl); dt.box((x, yo - 0.28, z), (0.12, 0.08, h), t); dt.box((x, yo - 0.28, z + h * 0.15), (w, 0.08, 0.10), t); dt.box((x, yo - 0.42, z - h / 2 - 0.36), (w + 0.9, 0.6, 0.18), t)
    dt.box((12.3, yo - 0.32, 6.0), (0.30, 0.30, 22), dk); [dt.box((12.3, yo - 0.30, z), (0.46, 0.34, 0.14), dk) for z in (1, 5.5, 10)]; dt.box((0, yo - 0.25, 10.2), (42, 0.4, 0.36), t); fin(dt, 0.03)
    import scam_view as V; V.patch("day").plants(B2 := Batch("fpl"), WX, yo - 0.75, z0 + 0.42, WW - 0.8, random.Random(3)); B2.build()
    k = dict(day=("#fff0d6", 1250), night=("#7f98e6", 900)).get(tod, ("#fff0d6", 1500)); Q.aim(Q.lamp_light("fcl", "AREA", (16, -24, 15), k[0], k[1], (6, 5)), (WX, yo, 5))


def desk_(n):
    """Çalışma masası: iki yanda çekmeceli ayak, ortası açık (bacaklar ve sandalye görünür)."""
    tp = Q.grain("dt", "#a8733f", "#bb8850", "x", 0.62, 0.04); B = Batch("desk"); a, b, g = P("#8a5a34", 0.45, coat=0.2), P("#9a683e", 0.42, coat=0.2), P("#c9a24a", 0.3, 0.9); B.box((0, 2.45, DZ - 0.09), (7.7, 2.75, 0.18), tp)
    for s in (-1, 1):
        x = s * 2.85; B.box((x, 2.45, (DZ - 0.18) / 2 + 0.06), (1.72, 2.4, DZ - 0.30), a); B.box((x, 2.45, 0.08), (1.6, 2.2, 0.16), P("#5f3a1f", 0.6))
        for i in range(3): z = 0.50 + 0.62 * i; B.box((x, 3.67, z), (1.50, 0.07, 0.54), b); B.box((x, 3.73, z + 0.04), (0.46, 0.08, 0.07), g)
    B.box((0, 1.35, DZ - 0.42), (4.0, 0.12, 0.44), a); fin(B, 0.03)
    mon = Q.empty("mon", (-2.95, 2.1, DZ)); mon.rotation_euler = (0, 0, rad(30)); B = Batch("mn"); k = P("#22252c", 0.35, 0.2); B.box((0, 0, 1.02), (1.95, 0.13, 1.20), k); B.box((0, -0.05, 0.28), (0.16, 0.16, 0.5), k); B.box((0, 0, 0.03), (0.85, 0.6, 0.06), k); B.box((0, 0.085, 1.02), (1.6, 0.03, 0.86), P("#31343d", .5)); B.box((0, 0.10, 1.12), (0.3, 0.02, 0.3), P("#4a4f5b", .4)); Q.adopt(fin(B, 0.03), mon)
    c = Batch("cbl"); k2 = P("#1c1f26", 0.6); c.box((-2.95, 2.0, DZ + 0.02), (0.06, 1.2, 0.05), k2, 12); c.box((-3.72, 2.9, 1.2), (0.05, 0.05, 2.1), k2); fin(c, 0.01, 1)
    Q.lathe("pcup", [(0, 0), (0.17, 0), (0.19, 0.44), (0.16, 0.44), (0.15, 0.06), (0, 0.06)], P("#5d8791", 0.35, coat=0.4), None, 24, (3.35, 1.75, DZ)); pn = Batch("pn"); [pn.box((3.35 + 0.05 * math.cos(i * 2), 1.75 + 0.05 * math.sin(i * 2), DZ + 0.42), (0.045, 0.045, 0.72), P(q, 0.5), 0) for i, q in enumerate(("#d8a955", "#a8483f", "#3f5066"))]; fin(pn, 0.008, 1)


def build(lk):
    n = os.environ["SHOT"]; tod = X.sky(n); (kc, ke), (wc, we), (fc, fe), le = LIGHT[tod]
    R.floor_planks("hp", -15, 15, -5.4, 15, [("#8f6239", "#9f7047"), ("#87592f", "#986840"), ("#996b41", "#a8794c")]); wall(); window(tod); shelf(); board(n); clock_(n); furniture(n, le > 0); desk_(n); import scam_stage_data as D0; cx, cy, cw, ct = D0.data.get("chair") or (0, 0.05, 0, 4.55); W.chair(cx, cy, cw, "#4a2f26", ct); R.ceiling(30, 24, H)
    Q.aim(Q.lamp_light("key", "AREA", (5.0, 10.2, 9.6), kc, ke, (6, 5)), (0, 0, 2.6)); Q.aim(Q.lamp_light("fill", "AREA", (-9, 9, 7.4), fc, fe, (8, 6), shadow=False), (0, 0, 2.6)); Q.aim(Q.lamp_light("rim", "AREA", (5.2, -3.9, 7.4), wc, we * (0.10 if D0.data.get("out") else 1), (4, 3)), (-0.4, 0.6, 2.6)); Q.aim(Q.lamp_light("wash", "AREA", (-1, 3.5, 10.2), kc, 300 if le < 100 else 190, (12, 3), shadow=False), (-1, YB, 4.6))
    import scam_stage_data as D
    if D.data.get("rev") or D.data.get("out"): front()
    if D.data.get("out"): facade(tod)
    if le: Q.lamp_light("lamp", "POINT", (-3.25, YB + 1.5, 4.1), "#ffbe73", le, 0.5)
