"""Gary'nin çağrı merkezi (Burger Planet'in üstü, 3. kat) ve bekleme salonunun ek dekorları."""
import math, os, random
import bpy
import sets as S, snack_kit as Q
import scam_set as W, shots as X
from sets import Batch, emit_mat
from snack_kit import P, fin
rad = math.radians; YB, H, DZ = -13.0, 11.4, W.DZ
WX, WZ, WW, WH = 6.6, 5.95, 8.2, 5.1
WIN = {"day": ("#e6f0ff", 900), "morning": ("#fff2d6", 900), "gold": ("#ffd79a", 900), "sunset": ("#ffa970", 800), "eve": ("#9a90d6", 380), "night": ("#7389d6", 260)}


def walls(tod):
    import scam_view as V
    x0, x1, z0, z1 = WX - WW / 2, WX + WW / 2, WZ - WH / 2, WZ + WH / 2; B = Batch("ow"); u, lo = P("#a7b0a0", 0.92), P("#71827a", 0.85)
    for a, b, c, d, m in ((-18, x0, 3.2, H, u), (x1, 18, 3.2, H, u), (x0, x1, z1, H, u), (x0, x1, 3.2, z0, u), (-18, 18, 0, 3.2, lo)): B.box(((a + b) / 2, YB - 0.2, (c + d) / 2), (b - a, 0.4, d - c), m)
    B.build(); B = Batch("ob"); k = P("#56655c", 0.6); B.box((0, YB + 0.06, 3.22), (36, 0.14, 0.18), k); B.box((0, YB + 0.06, 0.24), (36, 0.14, 0.48), P("#3f4a45", 0.7)); r = random.Random(6)
    for _ in range(16): x = r.uniform(-13, 13); B.box((x, YB + 0.008, r.uniform(0.8, 2.9)), (r.uniform(.2, 1.3), 0.012, r.uniform(.04, .09)), P(("#64746c", "#7d8e85")[r.randrange(2)], 0.9), 0)
    for x, w, h in ((1.2, 0.9, 0.7), (-7.0, 1.2, 0.5), (11.9, 0.8, 1.1)): B.box((x, YB + 0.006, 9.6 - h), (w, 0.012, h), P("#9aa393", 0.95))                                # boyası dökülmüş yama
    fin(B, 0.01, 1); f = P("#c3c8bf", 0.5); B = Batch("owf")
    for s in (-1, 1): B.box((WX + s * (WW / 2 + 0.1), YB + 0.06, WZ), (0.26, 0.34, WH + 0.4), f); B.box((WX, YB + 0.06, WZ + s * (WH / 2 + 0.1)), (WW + 0.5, 0.34, 0.26), f)
    for i in (1, 2): B.box((x0 + WW * i / 3, YB - 0.1, WZ), (0.16, 0.2, WH), f)
    B.box((WX, YB + 0.25, z0 - 0.16), (WW + 0.7, 0.6, 0.12), f); fin(B, 0.03); bl = Batch("blind"); sl = P("#cfcdb8", 0.7)
    for i in range(7): bl.box((WX, YB + 0.20, z1 - 0.22 - 0.30 * i), (WW - 0.1, 0.22, 0.05), sl)                                                                            # bozuk panjur: son çıtalar yana düşmüş
    for i, a in enumerate((5, 9, 14)): o = S.box("slat", (WX + 0.3, YB + 0.22, z1 - 2.45 - 0.42 * i), (WW - 0.6, 0.2, 0.05), sl, bevel=0.01); o.rotation_euler = (0, rad(a), 0)
    for s in (-1, 0, 1): bl.box((WX + s * 3.2, YB + 0.20, z1 - 1.15), (0.03, 0.03, 2.2), P("#8d8b7a", 0.8))
    fin(bl, 0.01, 1); V.card("office", YB, "sc_view_office_%s.png" % tod, emit={"day": .78, "gold": .74, "morning": .78, "sunset": .85}.get(tod, 1.0), dz=8.2)
    sg = Batch("bps"); sg.box((9.1, YB - 1.9, 4.15), (3.2, 0.2, 2.05), P("#7c1519", 0.5)); sg.box((9.1, YB - 2.0, 2.4), (0.2, 0.2, 1.6), P("#2c3036", 0.5)); fin(sg, 0.05); W.img("bp", 9.1, YB - 1.78, 4.15, 3.0, 1.86, "bplanet", emit=0.75)                     # alttaki hamburgercinin tabelası
    for s in (-1, 1): L = Batch("os%d" % s); L.box((s * 14, 1, H / 2), (0.4, 30, H), u); L.box((s * 13.78, 1, 1.6), (0.06, 30, 3.2), lo); S.cutaway(L.build(), (s * 14, 1, 5), (-s, 0, 0))


def ceil_floor():
    T = Batch("car"); a, b = P("#59656b", 0.95), P("#535f65", 0.95); [T.box((i * 3, j * 3, -0.1), (2.98, 2.98, 0.2), a if (i + j) % 2 else b) for i in range(-6, 7) for j in range(-5, 6)]; T.build(shadows=False); S.plane("gr", -22, -17, 22, 20, -0.03, P("#454f54", 1))
    for i, (x, y, s) in enumerate(((2.6, 5.0, 1.4), (-4.4, -2.0, 1.1), (5.0, -7.0, 1.5))): o = Q.lathe("spill%d" % i, [(0, 0), (s, 0)], P("#4b555a", 0.9), None, 20, (x, y, 0.006)); o.scale = (1, .7, 1)
    C = Batch("oc"); C.box((0, 1, H + 0.2), (36, 32, 0.4), P("#b9beb6", 0.95)); g = P("#8f978e", 0.9); [C.box((i * 3, 1, H - 0.02), (0.08, 32, 0.06), g) for i in range(-6, 7)]; [C.box((0, j * 3, H - 0.02), (36, 0.08, 0.06), g) for j in range(-5, 6)]
    [C.box((x, y, H - 0.1), (4.6, 1.3, 0.12), emit_mat("tube" if (x, y) != (9, -9) else "tube_dead", "#f1ffe9", 1.7 if (x, y) != (9, -9) else 0.25)) for x in (-7, 1, 9) for y in (-9, -1)]; C.box((-4.5, -4.5, H - 0.03), (2.9, 2.9, 0.05), P("#23272a", 1.0)); C.build(shadows=False)          # eksik tavan karosu
    for i, (x, y) in enumerate(((4.5, -7.5), (-10.5, -7.5), (1.5, -10.5))): e = Q.quad("stn%d" % i, [(x + 1.4, y + 1.4, H - 0.05), (x - 1.4, y + 1.4, H - 0.05), (x - 1.4, y - 1.4, H - 0.05), (x + 1.4, y - 1.4, H - 0.05)][::-1], Q.image_mat("stn_m", "sc_stain.png", 0.95))
    k = P("#2b2e33", 0.6); pts = [(-4.2 - 0.6 * math.sin(i / 9 * math.pi), -4.5, H - 2.3 * math.sin(i / 9 * math.pi)) for i in range(10)]; cable(pts, k); pts = [(1.15 + 0.10 * math.sin(i * 1.3), YB + 0.12, H - i * (H - 0.4) / 12) for i in range(13)]; cable(pts, k, 0.07)


def cable(p, m, w=0.09):
    from mathutils import Vector
    for a, b in zip(p, p[1:]): o = S.box("cb", [(u + v) / 2 for u, v in zip(a, b)], (w, w, math.dist(a, b) * 1.1), m, bevel=0.02); o.rotation_mode = "QUATERNION"; o.rotation_quaternion = (Vector(b) - Vector(a)).to_track_quat("Z", "Y")


def station(x, y, i):
    r = random.Random(i + 2); W.desk(x, y + 1.95, 4.0, 1.8, P("#bdbfb8", 0.5), P("#7f8a92", 0.7)); W.chair(x, y + 0.05, 0, "#3d4654", 4.2); B = Batch("st"); k = P("#22252c", 0.4)
    B.box((x + 1.0, y + 2.1, DZ + 0.66), (1.35, 0.12, 0.85), k); B.box((x + 1.0, y + 2.1, DZ + 0.13), (0.14, 0.14, 0.28), k); B.box((x - 1.15, y + 2.1, DZ + 0.10), (0.75, 0.55, 0.20), P(r.choice(("#ddd6c2", "#cfc191")), 0.9), r.uniform(-15, 15)); B.box((x - 1.1, y + 2.1, DZ + 0.24), (0.7, 0.5, 0.08), P("#eeeadd", 0.9), r.uniform(-20, 20)); fin(B, 0.02, 1); W.mug(r.choice(("#a8483f", "#5b7397", "#cf9f4c")), x - 0.15, y + 2.4, DZ, yaw=r.uniform(0, 300)); W.img("sk%d" % i, x + 0.72 + 0.1 * i % .4, y + 2.172, DZ + 0.72, 0.34, 0.34, "sticky%d" % (1 + i % 2), rough=0.9)


def part(x, y, w, d=0.0):
    """Kumaş bölme."""
    B = Batch("prt"); m, f = P("#6c7a83", 0.95), P("#c3c8cc", 0.4, 0.5); s = (0.16, d, 2.9) if d else (w, 0.16, 2.9); B.box((x, y, 1.75), s, m); B.box((x, y, 3.24), (s[0] + 0.06, s[1] + 0.06, 0.10), f); [B.box((x + (0 if d else e * w / 2), y + (e * d / 2 if d else 0), 1.62), (0.14, 0.2, 3.24), f) for e in (-1, 1)]; fin(B, 0.03)


def own_desk(n, name):
    B = Batch("desk"); t, l = P("#c6bfa9", 0.5), P("#7f8a92", 0.5, 0.3); B.box((0, 2.45, DZ - 0.09), (7.7, 2.75, 0.18), t); B.box((0, 3.80, DZ - 0.09), (7.72, 0.06, 0.20), P("#8f8a78", 0.6)); [B.box((sx * 3.65, 2.45 + sy * 1.2, (DZ - 0.18) / 2), (0.16, 0.16, DZ - 0.18), l) for sx in (-1, 1) for sy in (-1, 1)]; B.box((2.75, 2.45, 1.12), (1.5, 2.2, 1.9), P("#98a2a8", 0.45, 0.3)); [B.box((2.75, 3.58, 0.52 + 0.62 * i), (1.34, 0.06, 0.54), P("#a9b2b8", 0.4, 0.3)) for i in range(3)]; [B.box((2.75, 3.63, 0.60 + 0.62 * i), (0.4, 0.06, 0.07), P("#4b525a", 0.4)) for i in range(3)]; B.box((0, 1.35, DZ - 0.5), (4.5, 0.08, 0.6), P("#98a2a8", 0.5)); fin(B, 0.025)
    mon = Q.empty("mon", (-2.95, 2.1, DZ)); mon.rotation_euler = (0, 0, rad(210)); B = Batch("mn"); k = P("#2a2d33", 0.45); B.box((0, 0, 1.10), (2.1, 0.2, 1.38), k); B.box((0, -0.14, 1.05), (1.3, 0.24, 0.9), P("#33373e", 0.5)); B.box((0, -0.05, 0.28), (0.2, 0.2, 0.5), k); B.box((0, 0, 0.03), (0.9, 0.7, 0.06), k); Q.adopt(fin(B, 0.03), mon); W.img("ms", 0, 0.105, 1.10, 1.9, 1.18, "screen", 1, mon, 0.8)
    for i, (u, v, q) in enumerate(((0.62, 1.38, "sticky0" if name == 0 else "sticky3"), (-0.70, 1.30, "sticky1"), (-0.72, 0.84, "sticky2"))): W.img("nt%d" % i, u, -0.115, v, 0.42, 0.42, q, -1, mon, rough=0.9)
    kb = Batch("kb"); kb.box((0.3, 2.62, DZ + 0.05), (1.9, 0.68, 0.09), P("#2a2e38", 0.5)); kb.box((-0.95, 2.62, DZ + 0.05), (0.26, 0.38, 0.10), P("#2a2e38", 0.5)); fin(kb, 0.02); W.flat("kbf", 0.3, 2.62, DZ + 0.10, 1.82, 0.60, "keys")
    ph = Batch("dph"); ph.box((1.75, 2.0, DZ + 0.12), (0.85, 0.75, 0.22), P("#33373e", 0.5), 12); ph.box((1.97, 2.02, DZ + 0.30), (0.24, 0.80, 0.16), P("#1f2227", 0.5), 12); fin(ph, 0.04); p = Batch("ppr"); [p.box((1.1 + 0.05 * i, 1.75 - 0.03 * i, DZ + 0.02 + 0.025 * i), (0.7, 0.9, 0.02), P("#eeeadd", 0.95), 8 * i) for i in range(4)]; p.build()


def front():
    y = 15.5; B = Batch("fow"); B.box((0, y + 0.2, 7.3), (28, 0.4, 8.2), P("#a7b0a0", 0.92)); B.box((0, y + 0.2, 1.6), (28, 0.4, 3.2), P("#71827a", 0.85)); B.box((0, y - 0.05, 3.22), (28, 0.14, 0.18), P("#56655c", 0.6)); B.box((-8.4, y - 1.0, 3.2), (3.4, 1.8, 6.4), P("#8c3f3c", 0.5)); B.box((-8.2, y - 1.95, 3.9), (2.4, 0.1, 3.8), P("#23282f", 0.3)); r = random.Random(5)
    for i in range(3):
        for j in range(4): B.box((-9.0 + 0.55 * j, y - 2.02, 2.9 + 1.1 * i), (0.36, 0.06, 0.6), P(("#d8a955", "#5d8791", "#b8433f", "#7fae7a")[r.randrange(4)], 0.6))
    B.box((-3.0, y - 0.06, 6.4), (4.4, 0.1, 2.9), P("#b08a58", 0.95)); [B.box((-4.6 + 0.85 * (k % 4), y - 0.13, 7.0 - 1.15 * (k // 4)), (0.62, 0.03, 0.8), P(("#eeeadd", "#fff3a8", "#dcecf5")[k % 3], 0.95)) for k in range(8)]; fin(B, 0.03); Q.aim(Q.lamp_light("fwl", "AREA", (-2, 7, 10.2), "#eef8e8", 620, (10, 4), shadow=False), (-3, y, 4.5))


def build(lk):
    n = os.environ["SHOT"]; tod = X.sky(n); first = X.clock(n)[2]; walls(tod); ceil_floor()
    for i, (x, y, _) in enumerate(W.SEATS): station(x, y, i)
    part(6.2, -6.75, 4.6); part(-6.2, -6.75, 4.6); part(4.0, -4.9, 0, 3.6); part(-4.0, -4.9, 0, 3.6)
    D = Batch("dr"); D.box((-11.0, YB + 0.10, 3.85), (4.0, 0.2, 7.7), P("#56655c", 0.6)); D.box((-11.0, YB + 0.22, 3.7), (3.4, 0.16, 7.2), P("#80654a", 0.55)); D.box((-9.7, YB + 0.38, 3.6), (0.20, 0.2, 0.34), P("#b99a4c", 0.35, 0.9)); D.box((-11.0, YB + 0.32, 0.5), (3.2, 0.03, 0.8), P("#8f989e", 0.4, 0.7)); fin(D, 0.03); Q.text("EXIT", 0.55, emit_mat("ex", "#ff6a5a", 1.0), None, (-11.0, YB + 0.35, 8.3))
    wc = Q.empty("cooler", (12.2, YB + 1.4, 0)); Q.lathe("wb", [(0.1, 3.0), (0.3, 3.15), (0.62, 3.4), (0.62, 4.6), (0.5, 4.8), (0, 4.8)], P("#86b2cc", 0.15, coat=0.5), wc, 30); B = Batch("wc"); B.box((0, 0, 1.5), (1.3, 1.25, 3.0), P("#d9dcd8", 0.45)); B.box((0, 0.68, 2.2), (0.45, 0.2, 0.25), P("#5b7397", .5)); Q.adopt(fin(B, 0.05), wc)
    W.img("smile", -7.75, YB + 0.05, 6.5, 1.75, 2.25, "smile", rough=0.9); import scam_home as SH; SH.clock_(n, 0.25, 9.35, 0.66, YB, "#3a3f45"); bx = Batch("bxs"); [bx.box((x, y, z), (1.5, 1.3, 1.1), P(c, 0.95), a) for x, y, z, a, c in ((-12.4, -7.6, 0.55, 8, "#a8865a"), (-12.3, -7.5, 1.66, -10, "#b8946a"), (-12.5, -5.8, 0.55, 20, "#b8946a"))]
    [bx.box((x, y, 0.16), (0.42, 0.36, 0.28), P(c, 0.9), a) for x, y, a, c in ((3.2, 4.6, 20, "#b8433f"), (-3.0, 3.6, 50, "#eeeadd"), (-3.6, 4.5, 10, "#eeeadd"), (5.0, -1.4, 70, "#d8b65a"))]; fin(bx, 0.05)
    import scam_stage_data as D2
    if D2.data.get("rev"): front()
    own_desk(n, 0 if first else 1); W.chair(*(D2.data.get("chair") or (0, 0.05, 0))[:3], "#2f3944", (D2.data.get("chair") or (0, 0, 0, 4.55))[3]); wc_, we = WIN[tod]
    Q.aim(Q.lamp_light("key", "AREA", (4.6, 9.8, 10.0), "#f6ffe9", 1080, (8, 5)), (0, 0, 2.6)); Q.aim(Q.lamp_light("fill", "AREA", (-10, 8, 8), "#cfe3e6", 430, (8, 6), shadow=False), (0, 0, 2.5)); Q.aim(Q.lamp_light("rim", "AREA", (4.5, -5, 10.6), "#eaffdf" if we > 700 else "#dfe6ff", 560, (9, 3)), (0, 0.5, 2.6)); Q.aim(Q.lamp_light("back", "AREA", (0, -4, 10.8), "#eef8e8", 620, (16, 6), shadow=False), (0, -11, 2)); Q.aim(Q.lamp_light("win", "AREA", (WX, YB + 0.9, 6.4), wc_, we, (7, 4)), (2.0, -3, 1.5))


# ------------------------------------------------------------------ bekleme salonu
def wear(e, h, k):
    """Koyunları birbirinden ayıran küçük şeyler: gazete, kravat, gözlük, bere, uyku, kahve, bavul."""
    k %= 9; B = Batch("acc"); t = None
    if k == 1: g = P("#2b2f38", 0.3); [B.box((s * 0.24, 0.72, 0.12), (0.34, 0.03, 0.34), g) for s in (-1, 1)]; B.box((0, 0.73, 0.16), (0.2, 0.03, 0.05), g); [B.box((s * 0.24, 0.74, 0.12), (0.24, 0.02, 0.24), P("#bcdcec", 0.1)) for s in (-1, 1)]; t = h
    if k == 2: c = P("#7c5468", 0.95); B.box((0, 0.10, 0.74), (1.06, 0.92, 0.34), c); B.box((0, 0.10, 0.98), (0.8, 0.7, 0.24), P("#8f6a7c", 0.95)); B.box((0, 0.1, 1.18), (0.3, 0.3, 0.28), P("#efe6d3", 0.95)); t = h
    if k == 4: m = P("#3a3434", 0.7); [B.box((s * 0.24, 0.70, 0.12), (0.26, 0.05, 0.28), m) for s in (-1, 1)]; [B.box((s * 0.24, 0.735, 0.05), (0.22, 0.02, 0.05), P("#cfc8b8", 0.6)) for s in (-1, 1)]; t = h                     # uyuyan
    if k == 5: c = P("#8f3f3a", 0.6); B.box((0, 1.24, 1.52), (0.24, 0.08, 0.20), c); B.box((0, 1.28, 1.14), (0.30, 0.08, 0.62), c); t = e
    if k == 7: B.box((1.35, -0.1, 0.62), (0.45, 1.2, 1.0), P("#80654a", 0.6)); B.box((1.35, -0.1, 1.2), (0.12, 0.5, 0.16), P("#4a3a2a", 0.6)); B.box((1.35, 0.25, 0.62), (0.48, 0.10, 1.02), P("#b99a4c", 0.4)); t = e
    if t is not None: Q.adopt(fin(B, 0.03), t)
    if k == 3:
        g = Q.empty("nw", (0, 1.55, 1.45), e); [W.img("nwp%d" % s, s * 0.52, 0, 0, 1.05, 1.2, "news", f, g, rough=0.95) for s in (-1, 1) for f in (1, -1)]; g.rotation_euler = (rad(-14), 0, 0)


def hall_extra():
    """Salonun hikâye anlatan tabelaları ve boşlukları dolduran eşyalar."""
    for x, a, b in ((-25.5, "h3", -4.2), (-4.0, "h2", -4.2)):
        B = Batch("hs"); B.box((x, b, 8.9), (5.9, 0.24, 2.3), P("#2f5f66", 0.95)); [B.box((x + s * 2.4, b, 14.0), (0.09, 0.09, 8.0), P("#6d7a7a", 0.4, 0.7)) for s in (-1, 1)]; fin(B, 0.06); W.img("hsi%s" % a, x, b + 0.14, 8.9, 5.5, 1.91, a, emit=0.15, rough=0.95)
    W.flat("nine", -20.0, 3.55, 0.012, 5.6, 1.68, "nine"); W.flat("nine2", -33.0, 3.55, 0.012, 5.6, 1.68, "nine"); import scam_home as SH; SH.clock_(os.environ["SHOT"], -10.0, 7.4, 1.05, -24.0, "#f3efe2")
    for x in (-30.0, -10.0, 10.0): W.plant(x, -22.3, 0, 1.5, int(abs(x)))
    for x in (-25.0, -5.0):
        B = Batch("bn"); B.box((x + 2.5, -22.4, 1.15), (5.0, 1.4, 0.2), P("#a8764a", 0.5)); [B.box((x + 2.5 + s * 2.0, -22.4, 0.5), (0.2, 1.2, 1.1), P("#59656b", 0.4, 0.6)) for s in (-1, 1)]; fin(B, 0.04)
