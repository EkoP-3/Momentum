"""Mekânlar. Kumarhane, hangar, ofis, havalimanı, gökyüzü ve kapı card-game setlerinden gelir; yeni olanlar: ramp (gece apronu), hub (paket bandı), invest (çok uzun masa), doors (kapılı koridor), cabin (özel jet). Kamera +y'den bakar, +x ekranın solu."""
import math, os, random, sys
HERE = os.path.dirname(os.path.realpath(__file__)); sys.path[:0] = [os.path.join(HERE, "..", "card-game"), HERE, os.path.expanduser("~/town-story-engine/bounce/render")]
import bpy
import cg_set as G, sets as S, snack_kit as Q, snack_rooms as R
from sets import Batch, emit_mat
from snack_kit import P, fin
rad, L_, TZ = math.radians, G.L_, G.TZ
BY, BZ = 3.1, 2.05                                                                         # hub bandının ekseni ve üstü


def casino(lk): G.casino(lk)


def hangar(lk):
    G.SHOT = lambda: ""; o = G.belt; G.belt = o if os.environ.get("SHOT") == "h_jets" else lambda: None; G.hangar(lk); G.belt = o


def office(lk): G.SHOT = lambda: "monday"; G.office(lk)


def gate(lk):
    G.gate(lk)                                                                             # kapı numaraları: 4 ev, 5 Las Vegas
    for n, x in (("4", 4.55), ("5", -4.55)):
        e = Q.empty("gn", (x, -1.6, 7.6)); B = Batch("gn"); B.box((0, 0, 0), (1.3, 0.24, 1.34), P("#f2b53a", 0.5)); B.box((0, 0, 2.0), (0.08, 0.08, 2.7), P("#c9ced6", 0.35, 0.7)); Q.adopt(fin(B, 0.05), e); Q.text(n, 1.05, emit_mat("gnt", "#26272d", 0.2), e, (0, 0.14, 0.0), 0.01)
def sky(lk): G.sky_(lk)
def door(lk): G.door(lk)


def tower(x, y, yaw=0):
    """Apron aydınlatma direği."""
    B = Batch("tw"); m = P("#59616b", 0.5, 0.5); B.box((x, y, 7), (0.4, 0.4, 14), m); B.box((x, y, 14), (4.2, 0.3, 0.3), m); fin(B, 0.04); E = Batch("twl"); [E.box((x + 1.05 * i - 1.6, y + 0.2, 14.5), (0.85, 0.3, 0.7), emit_mat("twl", "#fff3d2", 4.5)) for i in range(4)]; E.build(shadows=False)


def ramp(lk):
    """Gece yarısı apron: aydınlık merkez binası, pist ışıkları, park etmiş jetler. Uçan ve koşan her şey stage.py'de."""
    G.concrete("#565d70", "#50576a", 60, -70, 30); G.sky("night", -110, 300, 150, 40, 1.0); ye, wh = P("#e0a93a", 0.7), P("#d9dbe2", 0.8); M = Batch("nl")
    M.box((0, -34, 0.012), (200, 13, 0.03), P("#3c4254", 0.95)); [M.box((-90 + 9 * i, -34, 0.035), (4.6, 0.5, 0.02), wh) for i in range(21)]; [M.box((x, -8, 0.012), (0.3, 36, 0.02), ye) for x in (-12, 12)]; M.build(shadows=False); E = Batch("nle")
    for i in range(27):
        for y in (-27, -41): E.box((-91 + 7 * i, y, 0.3), (0.34, 0.34, 0.4), emit_mat("rl%d" % (i % 2), ("#8fc7ff", "#ffd27a")[i % 2], 3.4))
    E.build(shadows=False); H = Batch("nh"); r = random.Random(4)
    for i in range(18): h = r.uniform(3, 12); H.box((-110 + 13 * i, -100, h / 2), (r.uniform(8, 14), 3, h), P("#2b3050", 1)); [H.box((-110 + 13 * i + r.uniform(-4, 4), -98.3, r.uniform(1, h - .5)), (0.7, 0.1, 0.5), emit_mat("nhw", "#ffd98a", 1.8)) for _ in range(5)]
    H.build(shadows=False); B = Batch("ht"); c = P("#9aa3b6", 0.8); B.box((30, -62, 9), (4, 4, 18), c); B.box((30, -62, 20), (7, 7, 3.4), emit_mat("twg", "#9fe0d0", 0.9)); B.box((30, -62, 22.1), (7.8, 7.8, 0.7), P("#b8433f", 0.6)); fin(B, 0.1)
    # merkez binası, ekranın sağında, açık kapıdan sıcak ışık
    B = Batch("hb"); w, t = P("#c9b489", 0.85), P("#74283a", 0.5); x = -25; B.box((x, -14, 6), (20, 14, 12), w); B.box((x, -14, 12.3), (21, 15, 0.6), t); B.box((x, -6.8, 9.6), (20.1, 0.3, 1.1), t); B.build(); D = Batch("hbd"); [D.box((x + 6.2 * i, -6.85, 3.6), (5.0, 0.2, 7.2), emit_mat("hbd", "#ffcf86", 1.5)) for i in (-1, 0, 1)]; D.build(shadows=False); Q.text("SORT CENTER", 1.0, P("#f6efdc", 0.5), None, (x, -6.6, 9.55), 0.02)
    for x, y in ((16, -13), (-13, -13)): tower(x, y)
    L_("key", (-5, 12, 12), "#ffe3b6", 1900, (7, 6), (0, 0, 2.8)); L_("fill", (10, 11, 9), "#8fa6ea", 900, (10, 8), (0, 0, 2.8), False); L_("rim", (6, -9, 12), "#ffe2ae", 2300, (10, 4), (0, 0, 3)); L_("rw", (0, -18, 16), "#ffe9c6", 3400, (30, 8), (0, -24, 0), False); L_("rw2", (0, -44, 15), "#a9bcff", 2600, (40, 8), (0, -34, 2), False)


def belt2():
    """Ekran boyunca uzanan bant: kenar rayları, makaralar, ayaklar."""
    B = Batch("b2"); k, ye, st = P("#2b2f38", 0.75), P("#e0a93a", 0.5), P("#5b6470", 0.5, 0.4); B.box((0, BY, BZ - 0.09), (38, 1.75, 0.18), k)
    for s in (-1, 1): B.box((0, BY + s * 0.97, BZ - 0.06), (38, 0.18, 0.42), ye); B.box((0, BY + s * 1.07, BZ - 0.06), (38, 0.03, 0.14), P("#a87a22", 0.5))
    for i in range(-6, 7): [B.box((i * 3.0, BY + s * 0.9, (BZ - 0.2) / 2), (0.22, 0.22, BZ - 0.2), st) for s in (-1, 1)]; B.box((i * 3.0, BY, 0.7), (0.16, 1.8, 0.16), st)
    fin(B, 0.03)


def hub(lk):
    few = not os.environ.get("SHOT", "").endswith("thousand"); G.SHOT = lambda: ""; o, p = G.belt, G.parcel; G.belt = lambda: None; G.parcel = (lambda *a, **k: None) if few else p; G.hangar(lk); G.belt, G.parcel = o, p; belt2()   # paket gelmeden önce paletler boş
    B = Batch("sgn"); B.box((0, -3.4, 10.0), (9.6, 0.3, 1.9), P("#23313f", 0.5)); B.box((0, -3.22, 9.14), (9.6, 0.05, 0.12), P("#f2b53a", 0.5)); [B.box((s * 4.2, -3.4, 12), (0.1, 0.1, 2.4), P("#c9ced6", 0.35, 0.7)) for s in (-1, 1)]; fin(B, 0.04); Q.text("MEMPHIS HUB", 1.06, emit_mat("sgt", "#fff6e2", 1.25), None, (0, -3.2, 10.05), 0.01)
    L_("bt", (0, 8.5, 9.5), "#ffe8c6", 620, (14, 3), (0, BY, 2), False)


WALL = 12.7
def library():
    """İki uçtaki duvar: kitaplık, çerçeveli tablo ve duvar lambası."""
    r = random.Random(5); wd, bk = P("#57331f", 0.9), P("#2c1810", 0.95); C = [P(c, 0.9) for c in ("#74283a", "#35586a", "#c8963a", "#4f6a4a", "#8a5a3a", "#d9cba8", "#4a3a5c")]
    for s in (-1, 1):
        X_ = s * (WALL - 0.55); B = Batch("lib"); B.box((X_ + s * 0.3, 0.9, 4.4), (0.1, 7.4, 8.8), bk); [B.box((X_, 0.9 + q * 3.7, 4.4), (0.9, 0.2, 8.8), wd) for q in (-1, 0, 1)]; [B.box((X_, 0.9, z), (0.95, 7.5, 0.18), wd) for z in (0.3, 2.3, 4.1, 5.9, 7.7, 8.8)]
        for z in (2.4, 4.2, 6.0):
            for q in (-1, 0):
                y = 0.9 + q * 3.7 + 0.22
                while y < 0.9 + q * 3.7 + 3.35:
                    t, h = r.uniform(0.16, 0.34), r.uniform(0.95, 1.45)
                    if r.random() < 0.10: y += 0.5; continue
                    B.box((X_ - s * 0.1, y + t / 2, z + h / 2), (0.6, t - 0.02, h), r.choice(C)); y += t
        fin(B, 0.02)


def invest(lk):
    """Yatırımcının ofisi: iki ucunda birer kişi oturan, anlamsızca uzun masa (x boyunca)."""
    G.SHOT = lambda: "ask"; a, b, c = G.desk, G.chair, G.dlamp; G.desk = G.chair = lambda *k, **q: None; G.dlamp = lambda *k, **q: None; bx = Batch.box
    G.office(lk); G.desk, G.chair, G.dlamp = a, b, c; [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.startswith("fr")]; S.box("cei", (0, 4.5, 11.65), (28, 21, 0.3), P("#6a4a34", 0.95), bevel=0)
    for m in bpy.data.materials:                                                           # parlak duvarlarda beyaz ışık noktası kalmasın
        b = m.node_tree.nodes.get("Principled BSDF") if m.use_nodes else None
        if b and not b.inputs["Roughness"].is_linked: b.inputs["Roughness"].default_value = max(0.85, b.inputs["Roughness"].default_value); "Coat Weight" in b.inputs and setattr(b.inputs["Coat Weight"], "default_value", 0)
    for o in bpy.data.objects:                                                             # yan duvarlar kitaplığa yer açar
        if o.name.startswith(("s-1", "s1")): o.location.x += (-1 if o.name.startswith("s-1") else 1) * 2.4
    library()
    w, d = P("#4a2a1c", 0.25, coat=0.6), P("#3a2016", 0.4, coat=0.3); B = Batch("lt"); B.box((0, 0.9, 2.2), (15.4, 2.5, 0.22), w); B.box((0, 0.9, 2.02), (14.8, 2.1, 0.16), d)
    for x in (-6, -2, 2, 6): B.box((x, 0.9, 1.0), (0.7, 1.3, 1.9), d); B.box((x, 0.9, 0.12), (1.1, 1.7, 0.2), d)
    fin(B, 0.05)
    for s in (-1, 1):
        e = Q.empty("ech", (s * 9.1, 0.9, 0)); B = Batch("ec"); m = P("#5a1c2b", 0.5, coat=0.3); B.box((0, 0.05, 0.62), (2.1, 1.8, 0.34), m); B.box((0, -1.02, 2.6), (2.1, 0.32, 3.8), m); [B.box((q * 1.18, -0.1, 1.45), (0.2, 1.5, 0.2), d) for q in (-1, 1)]; B.box((0, 0, 0.25), (1.6, 1.4, 0.5), d); Q.adopt(fin(B, 0.08, 3), e); e.rotation_euler = (0, 0, rad(90 if s < 0 else -90) * -1)
    for x in (-3.4, 3.4): G.dlamp(x, 0.35, 2.31)
    B = Batch("dec"); [(B.box((x, 1.3, 2.34), (0.8, 0.6, 0.06), P("#efe7d2", 0.9), q), B.box((x + 0.1, 1.25, 2.41), (0.8, 0.6, 0.05), P("#fbf8ee", 0.9), q + 12)) for x, q in ((5.4, 8), (1.2, -10))]; fin(B, 0.01)
    L_("lkey", (5, 9, 9.5), "#ffdcae", 620, (6, 4), (7, 0.9, 3), False); L_("rkey", (-6, 9, 9.5), "#ffdcae", 620, (6, 4), (-7, 0.9, 3), False)


def doors(lk):
    """Yatırımcı kapıları: uzun koridorda yan yana beş kapı (x = 16, 8, 0, -8, -16). Kanatlar stage.py'de."""
    R.floor_planks("fp", -30, 30, -3, 14, [("#5d3f2a", "#694833"), ("#553925", "#62432f")]); w, d, tr, go = P("#8fa38f", 0.9), P("#5c6f60", 0.7), P("#f1e6cc", 0.5), P("#c8963a", 0.3, 0.7); B = Batch("dw"); y = -2.0; X = (16, 8, 0, -8, -16); H = 11.5
    e = [-30] + [v for x in sorted(X) for v in (x - 1.9, x + 1.9)] + [30]
    for a, b in zip(e[::2], e[1::2]): B.box(((a + b) / 2, y, H / 2), (b - a, 0.5, H), w); B.box(((a + b) / 2, y + 0.28, 1.4), (b - a, 0.1, 2.8), d); B.box(((a + b) / 2, y + 0.32, 2.85), (b - a, 0.18, 0.14), tr); B.box(((a + b) / 2, y + 0.32, 0.22), (b - a, 0.18, 0.44), tr)
    for x in X: B.box((x, y, (H + 7.2) / 2), (3.8, 0.5, H - 7.2), w); [B.box((x + s * 2.0, y + 0.1, 3.7), (0.34, 0.7, 7.5), tr) for s in (-1, 1)]; B.box((x, y + 0.1, 7.4), (4.5, 0.7, 0.4), tr); B.box((x, y + 0.36, 8.5), (2.0, 0.1, 0.62), go)
    fin(B, 0.03); B = Batch("rm"); [(B.box((x, y - 5, 5.5), (7.6, 0.3, 11), P("#d9b98a", 0.95)), B.box((x, y - 4.7, 5.6), (1.9, 0.1, 1.4), P("#8a5f3c", 0.6)), B.box((x, y - 4.62, 5.6), (1.6, 0.06, 1.1), P("#a3b98a", 0.9)), B.box((x, y - 2.6, -0.03), (7.6, 5, 0.06), P("#7a5a3a", 0.9))) for x in X]; B.build(shadows=False)
    for i, x in enumerate((20, 12, 4, -4, -12, -20)): Q.lathe("dsc", [(0.16, 0), (0.46, 0.55)], emit_mat("dsc", "#ffe2ae", 2.0), None, 18, (x, y + 0.75, 6.6)); B = Batch("dsb"); B.box((x, y + 0.45, 6.6), (0.2, 0.6, 0.2), go); fin(B, 0.03); B = Batch("pl"); B.box((x, y + 1.0, 0.5), (0.9, 0.9, 1.0), P("#8a4a32", 0.8)) if i % 2 else None; [B.box((x + 0.25 * math.cos(q), y + 1.0 + 0.25 * math.sin(q), 1.7 + 0.25 * (q % 2)), (0.5, 0.16, 1.5), P("#4f8a4a", 0.9), q * 57) for q in range(6)] if i % 2 else None; fin(B, 0.04) if i % 2 else None
    F = Batch("cl"); F.box((0, 5, H + 0.15), (60, 18, 0.3), P("#e4dac4", 0.95)); F.box((0, 1.6, 0.02), (60, 3.2, 0.04), P("#7a2c3c", 0.98)); [F.box((0, 1.6 + s * 1.45, 0.045), (60, 0.14, 0.01), P("#c8963a", 0.8)) for s in (-1, 1)]; F.build(shadows=False)
    L_("key", (4, 9.5, 10), "#ffe6c0", 1500, (22, 4), (0, 0.5, 3)); L_("key2", (-14, 9.5, 10), "#ffe6c0", 900, (12, 4), (-14, 0.5, 3), False); L_("key3", (16, 9.5, 10), "#ffe6c0", 900, (12, 4), (16, 0.5, 3), False); L_("fill", (0, 9, 6), "#c9d6f2", 500, (30, 4), (0, 0, 3), False); L_("rooms", (0, -4, 10), "#ffd9a0", 1300, (40, 2), (0, -5, 2), False)


def cabin(lk):
    """Özel jetin içi: tek koltuk, oval pencereler, servis tepsisi. Yolcu bir koli."""
    w, t, b = P("#efe6d2", 0.6), P("#c9b489", 0.6), P("#74283a", 0.7); B = Batch("cb"); B.box((0, -3.0, 3.5), (26, 0.3, 9), w); B.box((0, -2.82, 1.1), (26, 0.1, 2.2), t); B.box((0, -2.78, 2.25), (26, 0.12, 0.12), P("#c8963a", 0.3, 0.7)); B.box((0, 2, -0.1), (26, 12, 0.2), P("#8a3a4a", 0.98)); B.box((0, 1, 8.0), (26, 9, 0.3), w); B.box((0, -2.2, 7.2), (26, 1.7, 1.1), t); [B.box((x, -1.32, 7.2), (0.08, 0.06, 0.9), P("#a8946a", 0.6)) for x in range(-12, 13, 3)]; fin(B, 0.06)
    for x in (-9.9, -6.6, -3.3, 0, 3.3, 6.6, 9.9):
        for k, (r, c) in enumerate(((1.0, "#d9cdb4"), (0.84, "#28346e"))):
            o = Q.lathe("win", [(0, 0), (r, 0), (r, 0.10 + 0.04 * k), (0, 0.10 + 0.04 * k)], P(c, 0.4) if k == 0 else emit_mat("wg", "#3a4a92", 0.9), None, 36, (x, -2.86, 4.55)); o.rotation_euler = (rad(-90), 0, 0); o.scale = (0.78, 1.15, 1)
        E = Batch("st"); r = random.Random(int(x * 10)); [E.box((x + r.uniform(-.45, .45), -2.70, 4.55 + r.uniform(-.7, .7)), (0.06, 0.02, 0.06), emit_mat("ws", "#ffffff", 3)) for _ in range(5)]; E.build(shadows=False)
    for x, far in ((0, 0), (6.6, 1), (-6.6, 1)):
        B = Batch("seat"); B.box((x, -0.55, 1.15), (2.9, 2.5, 0.8), b); B.box((x, -1.75, 2.9), (2.9, 0.7, 3.6), b); B.box((x, -1.38, 4.35), (1.9, 0.25, 0.8), P("#f1ede2", 0.8)); [B.box((x + s * 1.62, -0.5, 1.9), (0.5, 2.3, 0.5), b) for s in (-1, 1)]; [B.box((x + s * 1.62, -0.5, 2.18), (0.52, 2.1, 0.1), P("#8a5f3c", 0.4, coat=0.4)) for s in (-1, 1)]; B.box((x, -0.5, 0.4), (1.5, 1.5, 0.8), P("#c9ced6", 0.3, 0.7)); fin(B, 0.14, 3)
    B = Batch("tb"); B.box((-3.0, 0.3, 2.3), (1.7, 1.5, 0.12), P("#8a5f3c", 0.3, coat=0.5)); B.box((-3.0, 0.3, 1.15), (0.2, 0.2, 2.3), P("#c9ced6", 0.3, 0.7)); fin(B, 0.04)
    L_("key", (-4, 8, 7.2), "#ffe8c8", 700, (5, 4), (0, -0.6, 2.4)); L_("fill", (6, 8, 5), "#b9c6ff", 300, (6, 5), (0, -0.6, 2.4), False); L_("cl", (0, 0.5, 7.7), "#ffe2b0", 380, (20, 2), (0, -1.5, 2), False)


def key(lk):
    """Kesme figürler için düz yeşil fon."""
    B = Batch("gk"); B.box((0, -8, 0), (80, 0.2, 80), emit_mat("gk", "#00ff00", 1.0)); B.build(shadows=False); L_("key", (-4, 11, 9), "#fff2dc", 1500, (7, 6), (0, 0, 2.8)); L_("fill", (8, 10, 5), "#dfe8ff", 800, (8, 6), (0, 0, 2.6), False)


def build(zone, lk): globals()[zone](lk)
