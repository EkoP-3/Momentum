"""SHOP MORE! marketi: giriş, reyon, şeftali tezgâhı, süt dolabı, kasa ve dış cephe. build(bölge, lk)."""
import math, os, random, sys
sys.path[:0] = [os.path.dirname(os.path.realpath(__file__)), os.path.expanduser("~/town-story-engine/bounce/render")]
import bpy
import sets as S
import snack_kit as Q
import market_kit as M
from sets import Batch, emit_mat
from snack_kit import P, fin
rad = math.radians
H = 15.0
LV = (0.55, 2.25, 3.95, 5.65, 7.25)                    # shelf heights; the third one is at Kubo's eyes
FY = -3.0                                             # front edge of the shelf Kubo shops from
FILL = ["pasta", "crackers", "tea", "mix", "cookies", "oats", "bars", "rice", "tissue", "soup", "beans", "corn", "soap"]


def floor(x0=-46, x1=40, y0=-16, y1=30):
    T = Batch("tiles"); a, b, c = P("#ece7dc", 0.22, coat=0.25), P("#e2dbcc", 0.24, coat=0.25), P("#c9574b", 0.24, coat=0.25); s = 2.4
    for i in range(int(x0 / s), int(x1 / s) + 1):
        for j in range(int(y0 / s), int(y1 / s) + 1): T.box((i * s, j * s, -0.1), (s - 0.03, s - 0.03, 0.2), c if (i * 7 + j * 3) % 29 == 0 else (a if (i + j) % 2 else b))
    fin(T, 0.02, 1, shadows=False); S.plane("grout", x0 - 3, y0 - 3, x1 + 3, y1 + 3, -0.03, P("#a89f90", 0.9))


def ceiling(x0=-46, x1=40, y0=-16, y1=30, lamps=True):
    C = Batch("ceil"); C.box(((x0 + x1) / 2, (y0 + y1) / 2, H + 0.2), (x1 - x0, y1 - y0, 0.4), P("#cfd3d6", 0.95)); g = P("#aeb4ba", 0.9)
    for i in range(int(x0 / 4), int(x1 / 4) + 1): C.box((i * 4, (y0 + y1) / 2, H - 0.03), (0.12, y1 - y0, 0.08), g)
    for j in range(int(y0 / 4), int(y1 / 4) + 1): C.box(((x0 + x1) / 2, j * 4, H - 0.03), (x1 - x0, 0.12, 0.08), g)
    for i in range(int(x0 / 9), int(x1 / 9) + 1):
        for y in (0.5, 13.0): C.box((i * 9 + 2, y, H - 0.10), (5.6, 1.5, 0.12), emit_mat("panel", "#fffaf0", 2.2))
    C.build(shadows=False)


def lights(key=(4, 9, 13.5), tgt=(0, -2, 3), e=1.0):
    """Soft store light: a big warm key from the camera side, a cool fill, a rim from behind."""
    Q.aim(Q.lamp_light("key", "AREA", key, "#fff1da", 1900 * e, (11, 7)), tgt); Q.aim(Q.lamp_light("fill", "AREA", (-14, 10, 11), "#dfe9ff", 900 * e, (12, 8), shadow=False), tgt); Q.aim(Q.lamp_light("rim", "AREA", (-9, -7, 13.5), "#fff6e6", 620 * e, (12, 3)), (2, 1, 3))


def shelf(G, x0, x1, yf, face, rng, plan=None, tags=True, name="sh"):
    """Gondola side: front edge at yf, looks toward face*(+y). plan: {(level, x0, x1): product}."""
    B = Batch(name); W, E, K = P("#f1f1ee", 0.45), P("#d5d8dc", 0.5), P("#2c2f36", 0.6); D = 2.1; c = (x0 + x1) / 2; L = x1 - x0; yb = yf - face * D
    B.box((c, yb - face * 0.06, 4.6), (L, 0.12, 9.0), E); B.box((c, yf - face * D / 2, 0.24), (L, D, 0.48), K); B.box((c, yf - face * D / 2, 9.05), (L, D + 0.1, 0.12), W)
    for z in LV[1:]: B.box((c, yf - face * D / 2, z - 0.06), (L, D, 0.10), W)
    for z in LV: B.box((c, yf + face * 0.05, z - 0.10), (L, 0.10, 0.30), P("#c8302f" if z == LV[0] else "#e9ebee", 0.4))
    n = max(1, round(L / 8.0)); 
    for i in range(n + 1): B.box((x0 + L * i / n, yf - face * D / 2, 4.6), (0.14, D + 0.06, 9.1), W)
    fin(B, 0.02, 1); plan = plan or {}; bag = []
    for li, z in enumerate(LV):
        x = x0 + 0.1; taken = sorted((a, b, p) for (l, a, b), p in plan.items() if l == li)
        for i in range(n):
            a, b = x0 + L * i / n + 0.12, x0 + L * (i + 1) / n - 0.12; q = a
            while q < b - 0.5:
                hit = next((t for t in taken if t[0] <= q + 0.01 < t[1]), None)
                if hit: e, p = min(b, hit[1]), hit[2]
                else:
                    if not bag: bag = FILL[:]; rng.shuffle(bag)
                    p = bag.pop(); e = min([b, q + rng.uniform(2.4, 3.9)] + [t[0] for t in taken if t[0] > q])
                    if b - e < 1.2: e = min([b] + [t[0] for t in taken if t[0] > q])
                if M.PROD[p][3] > (LV + (9.0,))[li + 1] - z - 0.06: p = "soup"
                G.row(p, q, e, yf - face * 0.08, z, face, rng, 0.0 if hit else 0.06, 2 if M.PROD[p][2] < 0.8 else 1)
                if tags and p not in ("",):
                    k = {"flour_gold": "tag_gold", "flour_plain": "tag_plain", "sprinkles": "tag_sprinkles", "cereal": "tag_cereal", "sugar": "tag_sugar"}.get(p, "tag_x%d" % rng.randrange(4)); big = k[4] != "x"
                    M.imgq("tg", (q + e) / 2, yf + face * (0.125 if big else 0.115), z - 0.10 - (0.10 if big else 0), 0.95 if big else 0.5, 0.60 if big else 0.31, k, face)
                q = e + 0.02
    return B


def hang(img, x, y, z, w, h, yaw=0.0):
    """Sign on two chains, both sides printed."""
    e = Q.empty("hang", (x, y, z)); B = Batch("hang"); B.box((0, 0, 0), (w, 0.12, h), P("#1b4f92" if "sign_1" in img or "sign_3" in img or "dairy" in img else "#a8221f", 0.5))
    for s in (-1, 1): B.box((s * w * 0.42, 0, h / 2 + (H - z - h / 2) / 2), (0.05, 0.05, H - z - h / 2), P("#888c92", 0.4, 0.8))
    Q.adopt(fin(B, 0.03), e); M.imgq("hs1", 0, 0.075, 0, w * 0.97, h * 0.94, img, 1, e); M.imgq("hs2", 0, -0.075, 0, w * 0.97, h * 0.94, img, -1, e); e.rotation_euler = (0, 0, rad(yaw)); return e


def cooler(G, x0, x1, yf, rng, sign=True, door=None):
    """Glass-door fridge wall facing +y. door: index of the leaf returned as a pivot."""
    B = Batch("cooler"); w, k, g = P("#e9ebee", 0.35, coat=0.3), P("#24272e", 0.45), emit_mat("cool_l", "#eaf6ff", 2.6); L = x1 - x0; c = (x0 + x1) / 2; n = round(L / 3.4); D = 2.6; out = None
    B.box((c, yf - D, 4.6), (L, 0.2, 9.2), P("#dfe9f2", 0.5)); B.box((c, yf - D / 2, 0.45), (L, D, 0.9), k); B.box((c, yf - D / 2, 9.3), (L, D, 1.2), w); B.box((c, yf - 0.35, 8.62), (L, 0.2, 0.12), g)
    for i in range(n + 1): B.box((x0 + L * i / n, yf - D / 2, 4.6), (0.22, D, 9.2), w); B.box((x0 + L * i / n + (0.14 if i < n else -0.14), yf - 0.45, 4.7), (0.05, 0.06, 7.4), g)
    for z in (0.95, 2.75, 4.45, 6.1, 7.4): B.box((c, yf - D / 2, z - 0.05), (L, D - 0.6, 0.08), P("#b9c2cb", 0.4, 0.5))
    fin(B, 0.03, 1); gl = bpy.data.materials.new("glass"); gl.use_nodes = True; b = gl.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = S.hexcol("#cfe6f2"); b.inputs["Alpha"].default_value = 0.13; b.inputs["Roughness"].default_value = 0.05; gl.surface_render_method = "BLENDED"
    kinds = [["milk"] * 4 + ["butter"], ["milk", "milk", "eggs", "eggs", "butter"], ["eggs", "butter", "milk", "milk", "eggs"]]
    for i in range(n):
        a, e = x0 + L * i / n + 0.25, x0 + L * (i + 1) / n - 0.25
        for z, p in zip((0.95, 2.75, 4.45, 6.1, 7.4), kinds[i % 3]): G.row(p, a, e, yf - 0.62, z, 1, rng, 0.05, 2)
        piv = Q.empty("cdoor", (x0 + L * i / n + 0.12, yf + 0.08, 0)); F = Batch("cd"); lw = L / n - 0.24
        for s in (0.09, lw - 0.09): F.box((s, 0, 4.75), (0.18, 0.14, 7.7), k)
        for z in (0.98, 8.52): F.box((lw / 2, 0, z), (lw, 0.14, 0.2), k)
        F.box((lw - 0.32, 0.2, 4.6), (0.10, 0.16, 1.9), P("#c9ccd2", 0.24, 1.0)); Q.adopt(fin(F, 0.02, 1), piv); o = S.box("pane", (lw / 2, 0, 4.75), (lw - 0.3, 0.04, 7.4), gl, bevel=0); o.parent = piv; o.visible_shadow = False
        if i == door: out = piv
    if sign: M.imgq("dairy", c, yf - 0.02 + 0.05, 9.32, 6.2, 1.12, "sign_dairy", 1, emit=0.25)
    Q.lamp_light("cool", "AREA", (c, yf - 0.6, 8.4), "#dff1ff", 260, (L, 0.6), (rad(25), 0, 0), shadow=False); return out


def backdrop_store(G, rng, x=-30.0, back=-15.5, right=40.0):
    """Store walls with a red band; each hides itself when the camera is behind it."""
    for n, c, sz, off, p, q in (("we", (x - 0.4, 6, H / 2), (0.6, 50, H), (0.42, 0), (x, 0, 5), (1, 0, 0)), ("wr", (right, 6, H / 2), (0.6, 50, H), (-0.42, 0), (right, 0, 5), (-1, 0, 0)), ("wb", (5, back, H / 2), (92, 0.6, H), (0, 0.42), (0, back, 5), (0, 1, 0))):
        w = Batch(n); w.box(c, sz, P("#e4ddcf", 0.9)); b = (0.2, 50, 1.1) if n != "wb" else (92, 0.2, 1.1); w.box((c[0] + off[0], c[1] + off[1], 11.9), b, P("#c8302f", 0.6)); S.cutaway(w.build(), p, q)


def outside(y, z=-0.2):
    """Street behind the windows (street.py): houses with balconies and flower pots, shops, trees, parked cars."""
    import street
    street.build(y); Q.lamp_light("sunny", "SUN", (0, y - 30, 40), "#fff3dc", 2.6, 0.03, (rad(-38), rad(18), 0), shadow=False)


def aisle(lk, kind="1", door=None):
    rng = random.Random(11 if kind == "1" else 23); G = M.Goods(); floor(); ceiling(); backdrop_store(G, rng)
    if kind == "1": plan = {(2, -4.0, 0.0): "flour_gold", (2, 0.0, 4.0): "flour_gold", (0, -4.0, -0.2): "flour_plain", (2, 4.2, 7.9): "sprinkles", (1, 4.2, 7.9): "mix", (3, 4.2, 7.9): "sprinkles", (0, 0.2, 3.9): "sugar", (1, -4.0, 0.0): "sugar", (3, -4.0, 0.0): "rice", (1, 0.2, 3.9): "oats"}
    else: plan = {(2, -4.0, 0.0): "cereal", (2, 0.0, 4.0): "cereal", (1, -4.0, 0.0): "cereal", (1, 0.2, 3.9): "oats", (3, 0.0, 4.0): "bars", (3, -4.0, 0.0): "tea", (2, 4.2, 7.9): "oats", (0, 0.2, 3.9): "mix", (0, -4.0, -0.2): "mix"}
    shelf(G, -28, 20, FY, 1, rng, plan)
    G.build(); o0 = set(bpy.data.objects); shelf(G, -28, 20, 9.5, -1, rng, name="shB"); far = [o for o in bpy.data.objects if o not in o0] + G.build(); S.cutaway(far, (0, 7.2, 5), (0, -1, 0))
    hang("sign_" + kind, -7.5, 3.2, 11.3, 5.2, 2.2, 74); hang("sign_" + kind, 15, 3.2, 11.3, 5.2, 2.2, 74);
    clutter(); lights()


def clutter():
    """Things a working shop has: stock cart, step stool, floor arrows, a dust bunny."""
    B = Batch("stock"); b, m = P("#c39a63", 0.9), P("#4a6fa5", 0.5, 0.3); x, y = -15.5, 0.4
    B.box((x, y, 0.62), (3.2, 2.0, 0.18), m)
    for s in (-1, 1): B.box((x - 1.5, y + s * 0.8, 2.3), (0.12, 0.12, 3.4), m)
    B.box((x - 1.5, y, 3.95), (0.12, 1.8, 0.12), m)
    for dx, dy, z, w, h, yw in ((0.5, -0.3, 0.71, 1.4, 1.1, 5), (-0.7, 0.2, 0.71, 1.2, 1.3, -8), (0.4, -0.2, 1.81, 1.2, 0.9, -12), (-0.7, 0.2, 2.01, 1.0, 0.8, 10)): B.box((x + dx, y + dy, z + h / 2), (w, 1.2, h), b, yw); B.box((x + dx, y + dy, z + h - 0.02), (w * 0.99, 0.22, 0.05), P("#e6d2a6", 0.7), yw)
    fin(B, 0.03, 1)
    for s in (-1, 1):
        for t in (-1, 1): w = Q.lathe("cw", [(0, -0.1), (0.25, -0.1), (0.25, 0.1), (0, 0.1)], P("#24262c", 0.6), None, 18, (x + s * 1.2, y + t * 0.8, 0.26)); w.rotation_euler = (math.pi / 2, 0, 0)
    A = Batch("arrow"); r = P("#d8302f", 0.7)
    for x in (9.0, -9.5): A.box((x, 3.4, 0.012), (1.8, 0.4, 0.02), r); A.box((x - 0.9, 3.62, 0.012), (1.0, 0.36, 0.02), r, 35); A.box((x - 0.9, 3.18, 0.012), (1.0, 0.36, 0.02), r, -35)
    A.build(shadows=False)


def peaches(lk):
    rng = random.Random(5); G = M.Goods(); floor(); ceiling(); backdrop_store(G, rng)
    for y in (-9.5,): shelf(G, -26, 26, y, 1, rng)
    B = Batch("podium"); r, w = P("#d8302f", 0.45, coat=0.2), P("#f1f1ee", 0.5); B.box((0, -2.6, 0.45), (8.4, 4.6, 0.9), r); B.box((0, -2.6, 0.98), (8.0, 4.2, 0.16), w); fin(B, 0.05)
    for l in range(6):
        n, m, z = 10 - l, 5 - min(4, l), 1.06 + l * 0.88
        for i in range(n):
            for j in range(m):
                if j in (0,) or i in (0, n - 1) or l >= 4: G.put("can", (i - (n - 1) / 2) * 0.72, -2.6 + ((m - 1) / 2 - j) * 0.74, z, rng.uniform(-14, 14))
    G.build(); hang("sign_big", 0, -8.0, 11.8, 9, 2.25)
    p = Batch("pole"); p.box((0, -4.55, 5.0), (0.16, 0.16, 8.2), P("#c9ccd2", 0.3, 0.9)); p.box((0, -4.5, 8.35), (4.3, 0.12, 3.1), P("#a8221f", 0.5)); fin(p, 0.02, 1); M.imgq("limit", 0, -4.42, 8.35, 4.15, 2.95, "sign_limit"); lights()


def promo(lk):
    """Closing gag: a stand that sells one like and one subscription, for nothing."""
    rng = random.Random(9); G = M.Goods(); floor(); ceiling(); backdrop_store(G, rng); shelf(G, -26, 26, -9.5, 1, rng); G.build(); hang("sign_big", -9.5, -8.0, 11.8, 7, 1.75)
    B = Batch("stand"); r, w = P("#d8302f", 0.45, coat=0.2), P("#f1f1ee", 0.5); B.box((2.9, -1.5, 1.2), (6.4, 2.2, 2.4), r); B.box((2.9, -1.5, 0.12), (6.6, 2.4, 0.24), P("#8f1f1e", 0.6)); B.box((2.9, -1.5, 2.48), (6.7, 2.5, 0.18), w); fin(B, 0.05)
    p = Batch("pole"); [p.box((3.1 + g * 2.2, -2.5, 4.9), (0.14, 0.14, 5.0), P("#c9ccd2", 0.3, 0.9)) for g in (-1, 1)]; p.box((3.1, -2.5, 8.1), (5.5, 0.14, 3.5), P("#a8221f", 0.5)); fin(p, 0.02, 1); M.imgq("sub", 3.1, -2.41, 8.1, 5.3, 3.31, "sign_sub"); [M.imgq("tz%d" % i, x, -0.38, 1.35, 1.9, 1.19, "tag_zero") for i, x in enumerate((1.75, 4.8))]; lights()


def dairy(lk, door=2):
    rng = random.Random(8); G = M.Goods(); floor(); ceiling(); d = cooler(G, -15.3, 15.1, -4.0, rng, True, door); B = Batch("dw"); B.box((0, -6.9, H / 2), (92, 0.5, H), P("#e4ddcf", 0.9)); B.box((0, -6.6, 11.6), (92, 0.2, 1.0), P("#2a6fc4", 0.6)); B.build(); side_walls(); shelf(G, 16.5, 36, -4.4, 1, rng); shelf(G, -40, -17.0, -4.4, 1, rng)
    G.build(); lights(e=0.85); return d


def side_walls():
    for s_ in (-1, 1):
        w = Batch("sw"); w.box((s_ * 42, 4, H / 2), (0.6, 56, H), P("#e4ddcf", 0.9)); w.box((s_ * 41.6, 4, 11.9), (0.2, 56, 1.1), P("#c8302f", 0.6)); S.cutaway(w.build(), (s_ * 41, 0, 5), (-s_, 0, 0))


def candy(G, x, y, yaw_face, rng):
    B = Batch("candy"); w, r = P("#f1f1ee", 0.45), P("#d8302f", 0.45)
    B.box((x, y - 0.55, 2.6), (4.4, 0.14, 5.2), r); B.box((x, y, 0.3), (4.4, 1.3, 0.6), r)
    for i in range(5): B.box((x, y - 0.05 + 0.10 * (2 - i), 0.95 + i * 0.86), (4.3, 0.95, 0.08), w); B.box((x, y + 0.44 + 0.10 * (2 - i), 1.05 + i * 0.86), (4.3, 0.06, 0.24), w)
    fin(B, 0.02, 1)
    for i in range(5):
        for j in range(2): G.row("choc" if i % 2 else "gum", x - 2.1, x + 2.1, y + 0.36 + 0.10 * (2 - i) - j * 0.26, 1.0 + i * 0.86, 1, rng, 0.04, 2)


def checkout(lk):
    rng = random.Random(3); G = M.Goods(); floor(y0=-20); ceiling(y0=-20)
    def lane(x, y, n):
        B = Batch("lane"); w, k, r, st = P("#ece8df", 0.4, coat=0.2), P("#202228", 0.55), P("#d8302f", 0.4, coat=0.3), Q.STEEL()
        B.box((x, y, 1.45), (10.5, 2.6, 2.9), w); B.box((x, y + 1.31, 0.35), (10.5, 0.06, 0.7), k); B.box((x, y + 1.32, 2.35), (10.5, 0.06, 0.5), r); B.box((x, y, 2.98), (10.7, 2.8, 0.16), st); B.box((x + 1.6, y, 3.09), (6.6, 2.0, 0.10), k); B.box((x - 3.2, y, 3.09), (1.6, 1.5, 0.08), P("#0f1116", 0.1, coat=1.0))
        B.box((x - 3.4, y - 1.6, 3.9), (1.2, 0.9, 1.0), k); B.box((x - 3.4, y - 1.4, 5.0), (1.7, 0.18, 1.25), k); B.box((x - 3.4, y - 1.29, 5.0), (1.5, 0.05, 1.05), emit_mat("scr", "#2f6bd0", 0.9)); B.box((x - 5.4, y - 1.0, 6.2), (0.14, 0.14, 6.6), st); B.box((x - 5.4, y - 1.0, 9.8), (1.5, 0.5, 1.5), r); fin(B, 0.04); Q.text(str(n), 1.1, emit_mat("ln", "#ffffff", 1.6), loc=(x - 5.4, y - 0.72, 9.8))
    lane(0, -2.0, 3); lane(-3, -12.0, 2); candy(G, 7.6, -2.2, 1, rng); candy(G, -11.4, -5.0, 1, rng)
    W = Batch("front"); br = P("#d9cfbd", 0.9); y = -20.0
    W.box((0, y, 12.6), (92, 0.6, 5.0), br); W.box((0, y, 0.6), (92, 0.6, 1.2), br)
    for i in range(-5, 6): W.box((i * 8.0, y, 5.66), (0.7, 0.62, 8.92), P("#5b6068", 0.4, 0.5))
    W.build(shadows=False); outside(y); side_walls(); hang("sign_big", 2, -9.5, 12.0, 8.4, 2.1); G.build(); lights()


def crate(B, x, y, z, w=2.6, d=1.8):
    m = P("#b98a5a", 0.8)
    for k in range(3):
        for s in (-1, 1): B.box((x, y + s * d / 2, z + 0.16 + 0.3 * k), (w, 0.09, 0.22), m); B.box((x + s * w / 2, y, z + 0.16 + 0.3 * k), (0.09, d, 0.22), m)


def entrance(lk):
    rng = random.Random(6); G = M.Goods(); floor(); ceiling(); W = Batch("ew"); br, st = P("#d9cfbd", 0.9), P("#5b6068", 0.35, 0.6); y = -8.0
    W.box((-27, y, 7.5), (42, 0.6, 15), br); W.box((27, y, 7.5), (42, 0.6, 15), br); W.box((0, y, 13), (12.4, 0.6, 4), br)
    for x in (-6.0, -3.0, 0, 3.0, 6.0): W.box((x, y + 0.1, 5.5), (0.28, 0.5, 11), st)
    W.box((0, y + 0.1, 10.9), (12.3, 0.6, 0.4), st); W.box((0, y + 2.4, 0.03), (10, 4.0, 0.06), P("#3a3d45", 0.95)); fin(W, 0.03, 1); M.imgq("big", 0, y + 0.40, 13.0, 9.6, 2.4, "sign_big", emit=0.15); outside(y); side_walls()
    B = Batch("prod")
    for i, x in enumerate((-10.5, -13.6, -16.7)):
        for r in range(2): B.box((x, -4.4 + r * 1.9, 1.0 - 0.45 * r), (2.9, 1.9, 2.0 - 0.9 * r), P("#5a7a4a", 0.7)); crate(B, x, -4.4 + r * 1.9, 2.0 - 0.9 * r)
    fin(B, 0.03, 1)
    for i, x in enumerate((-10.5, -13.6, -16.7)):
        for r in range(2):
            col = [["#d8302f", "#7fb546"], ["#f08a24", "#f2c12e"], ["#8a3fa0", "#e8642f"]][i][r]; m = P(col, 0.35, coat=0.4); T = None
            for k in range(22): Q.lathe("fr", [(0.36 * math.sin(math.pi * q / 10), 0.36 - 0.36 * math.cos(math.pi * q / 10)) for q in range(11)], m, None, 16, (x + rng.uniform(-1.0, 1.0), -4.4 + r * 1.9 + rng.uniform(-0.6, 0.6), 2.15 - 0.9 * r + (0.0 if k < 13 else 0.42)))
    for i in range(5): c = M.cart(); c.location = (11.5 + i * 0.9, -5.0, 0); c.rotation_euler = (0, 0, rad(90))
    shelf(G, 20, 38, -4.0, 1, rng); G.build(); lights()


def curb(lk):
    """Outside, late afternoon: brick front, doors, curb, bin, parking lines."""
    B = Batch("cu"); br = S._brick_mat(); st, gl = P("#5b6068", 0.35, 0.6), emit_mat("in", "#c9b48a", 0.55); y = -6.0
    for a, b in ((-40, -6.2), (6.2, 40)): B.box(((a + b) / 2, y, 7), (b - a, 0.8, 14), br)
    B.box((0, y, 12), (12.6, 0.8, 4), br); B.box((0, y - 0.3, 5), (12.4, 0.1, 10), gl)
    for x in (-6.1, -3.0, 0, 3.0, 6.1): B.box((x, y + 0.2, 5), (0.26, 0.4, 10), st)
    B.box((0, y + 0.8, 10.2), (14.5, 3.0, 0.4), P("#c8302f", 0.5)); fin(B, 0.03, 1); M.imgq("big", 0, y + 0.55, 12.4, 10.4, 2.6, "sign_big", emit=0.2)
    G2 = Batch("gnd"); G2.box((0, -2.6, 0.25), (90, 7.4, 0.5), S.concrete_mat()); G2.box((0, 1.2, 0.25), (90, 0.5, 0.52), P("#d9d4c8", 0.8)); G2.box((0, 26, -0.1), (90, 50, 0.2), S.asphalt_mat())
    for i in range(-5, 6): G2.box((i * 8.5 + 3, 9, 0.012), (0.3, 12, 0.02), P("#f1ede2", 0.8))
    G2.build()
    Q.lathe("bin", [(0, 0), (0.85, 0), (0.95, 2.7), (1.02, 2.72), (1.02, 2.95), (0.8, 3.1), (0.62, 3.1), (0.62, 2.9), (0, 2.9)], P("#3f6b58", 0.5, 0.2), None, 32, (3.9, -0.6, 0.5)); c = M.cart(); c.location = (-9.5, -1.6, 0.5); c.rotation_euler = (0, 0, rad(-62))
    for x in (-13.5, 11.0):
        Q.lathe("pot", [(0, 0), (0.9, 0), (1.15, 1.5), (1.25, 1.5), (1.25, 1.7), (1.0, 1.7), (0.95, 1.5), (0, 1.5)], P("#b8574a", 0.8), None, 28, (x, -3.6, 0.5)); r = random.Random(int(x))
        for k in range(16): Q.lathe("lf", [(0.55 * math.sin(math.pi * q / 8), 0.55 - 0.55 * math.cos(math.pi * q / 8)) for q in range(9)], P("#5f8f4a" if k % 3 else "#77a85a", 0.8), None, 9, (x + r.uniform(-0.8, 0.8), -3.6 + r.uniform(-0.7, 0.7), 2.0 + r.uniform(0, 1.6)))


def void(lk): lights(e=0.8)


def build(zone, lk):
    return dict(void=lambda: void(lk), aisle1=lambda: aisle(lk, "1"), aisle3=lambda: aisle(lk, "3"), peaches=lambda: peaches(lk), dairy=lambda: dairy(lk), promo=lambda: promo(lk), checkout=lambda: checkout(lk), entrance=lambda: entrance(lk), curb=lambda: curb(lk))[zone]()
