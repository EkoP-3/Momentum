"""Çekimlerin hareketli eşyaları: para kasası (videonun boydan boya izlenen nesnesi), desteler, çekler, jetler, koliler, kapılar. st_<çekim> işlevleri; zamanlar shots.py'deki kelimelerden."""
import importlib.util, math, os, random, sys
HERE = os.path.dirname(os.path.realpath(__file__)); CG = os.path.join(HERE, "..", "card-game"); sys.path[:0] = [HERE, os.path.expanduser("~/town-story-engine/bounce/render")]
import bpy
_sp = importlib.util.spec_from_file_location("cgstage", os.path.join(CG, "stage.py")); C = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(C)
sys.modules.pop("shots", None); sys.path.insert(0, HERE)
import shots as X  # noqa: E402
import l5_set as L5  # noqa: E402
G, T, Q, S, Batch, P, fin, bez, emit_mat = C.G, C.T, C.Q, C.S, C.Batch, C.P, C.fin, C.bez, C.emit_mat
Vector, Matrix, Euler, rad = T.Vector, T.Matrix, T.Euler, math.radians
TZ, R_, L_ = G.TZ, "Right Arm", "Left Arm"; N = os.environ.get("SHOT", ""); D = X.T.get(N, (0, 1))[1]; HID = dict(loc=(0, 0, -40), scale=0.001)
def w(line, word=None, nth=1, end=False): return max(0.0, X.at(line, word, nth, end) - X.T[N][0])
def F(K, t): return int(round(t * K.fps)) + 1
def mid(K, who, off=(0, 0, 0), z=-1.0): a, b = K.hands(who, R_, (0, 0, z)), K.hands(who, L_, (0, 0, z)); return lambda t: (a[F(K, t)].translation + b[F(K, t)].translation) / 2 + Vector(off)
def grp(name, *obs): e = Q.empty(name); Q.adopt([o for o in obs], e); return e


# ------------------------------------------------------------------ ortak eşyalar
def cbox(n=0, parent=None, lid=105):
    """Yeşil para kasası: önü +y, kapağı arkadan açılır; n = içindeki deste sayısı."""
    e = Q.empty("cbox", parent=parent); g, g2, d, st, go = P("#3f6a58", 0.4, 0.3), P("#34594a", 0.5, 0.3), P("#1d2422", 0.8), P("#c9ced6", 0.3, 0.8), P("#c8963a", 0.3, 0.8); B = Batch("cbx"); B.box((0, 0, 0.06), (2.1, 1.3, 0.12), g); [B.box((s * 1.0, 0, 0.46), (0.1, 1.3, 0.9), g) for s in (-1, 1)]; [B.box((0, s * 0.6, 0.46), (2.1, 0.1, 0.9), g) for s in (-1, 1)]; B.box((0, 0, 0.14), (1.9, 1.1, 0.06), d)
    B.box((0, 0.665, 0.46), (1.7, 0.03, 0.56), g2); B.box((0, 0.69, 0.72), (0.30, 0.08, 0.34), go); B.box((0, 0.74, 0.70), (0.07, 0.03, 0.14), d); Q.adopt(fin(B, 0.03), e)
    l = Q.empty("lid", (0, -0.62, 0.92), e); B = Batch("ld"); B.box((0, 0.63, 0.06), (2.12, 1.32, 0.13), g); B.box((0, 0.63, 0.19), (0.9, 0.12, 0.08), st); [B.box((s * 0.42, 0.63, 0.15), (0.08, 0.12, 0.12), st) for s in (-1, 1)]; Q.adopt(fin(B, 0.03), l); l.rotation_euler = (rad(lid), 0, 0)
    for i in range(n): b = C.bundle(e); b.location = (-0.33 + 0.66 * (i % 2), 0.04, 0.17 + 0.33 * (i // 2)); b.rotation_euler = (0, 0, rad(90)); b.scale = (0.82, 0.95, 1)
    return e, l


def toy(parent=None, s=0.115, yaw=90): return G.plane((0, 0, 0), s, yaw, parent)


def check(name, parent=None, w_=1.15):
    """Maaş çeki."""
    e = Q.empty(name, parent=parent); o = S.box(name + "b", (0, 0, 0), (w_, 0.02, w_ * 0.48), P("#dfe9dc", 0.9), bevel=0); o.parent = e; G.img(name + "f", 0, 0.014, 0, w_ * 0.98, w_ * 0.47, "check", e, 0.12, 0.9, 1); G.img(name + "g", 0, -0.014, 0, w_ * 0.98, w_ * 0.47, "check", e, 0.12, 0.9, -1); return e


def checks(K, who, part=R_, off=(0.0, 0.0, -1.42)):
    for a in who: K.carry(check("ck_" + a), a, part, off, (0, 0, 0), True)


def on_belt(K, n, sp=2.6, v=2.4, x0=-9.0, a=1.25, seed=1, z=None, y=None, big=0.0, t0=0.0):
    """Banttan ekranın sağından soluna akan n koli."""
    r = random.Random(seed)
    for i in range(n):
        o = G.parcel(0, 0, 0, a * (1 + r.uniform(0, big)), 0, None, i); yw, dy = r.uniform(-9, 9), r.uniform(-.18, .18)
        K.bake(o, lambda t, i=i, yw=yw, dy=dy: dict(loc=(x0 - sp * i + v * max(0, t - t0), (L5.BY if y is None else y) + dy, L5.BZ if z is None else z), rot=(0, 0, yw)))


def jet_lights(e):
    for y, z, c in ((8.4, 2.05, "#ff4a3d"), (-8.4, 2.05, "#5dff8a")): o = S.box("nv", (-2.1, y, z), (0.35, 0.35, 0.35), emit_mat("nv" + c, c, 5), bevel=0.08); o.parent = e
    o = S.box("ll", (9.4, 0, 2.6), (0.5, 0.9, 0.5), emit_mat("ldl", "#fff6da", 9), bevel=0.1); o.parent = e


def landing(K, n=2, gap=3.0, x0=46, v=34, y=-34, s=1.0, td=0.5, seed=0):
    """Jetler soldan gelir, piste değer, duman çıkar."""
    for i in range(n):
        e = Q.empty("ld%d" % i); G.plane((0, 0, 0), s * 1.15, 180, e); q = Q.empty("lq", (0, 0, 0), e); q.rotation_euler = (0, 0, math.pi); q.scale = (s * 1.15,) * 3; jet_lights(q); a = td + gap * i
        def fn(t, a=a, i=i): u = t - a; z = max(0, -u * 7.5) + (0.35 * abs(math.sin(u * 9)) * math.exp(-5 * u) if u > 0 else 0); return dict(loc=(8 - v * u if u < 0 else 8 - v * u + 5.5 * u * u, y - 9 * i, z), rot=(0, 7 * (1 if u < 0 else math.exp(-3 * u)), 0))
        K.bake(e, fn)
        if 0 <= a < D: T.puff(K, a, (10, y - 9 * i + 1, 0.5), 9, 3.0, 0.5, "#cfd5e6", 3 + i, 0.6, 0.7)


# ------------------------------------------------------------------ 1 açılış ve 7 masa
def st_c_cash(K):
    e, l = cbox(0); e.location = (1.75, 0.55, TZ); e.rotation_euler = (0, 0, rad(-14)); K.bake(l, lambda t: dict(rot=(bez(t, (0.10, 0), (0.48, 112), (0.62, 105)), 0, 0))); b = C.bundle(); H = K.hands("k", R_, (0, 0, -1.12)); a, r = 0.80, w(104, "five") + 0.05
    K.bake(b, lambda t: dict(loc=(1.75, 0.55, TZ + 0.2) if t < a else H[F(K, t)].translation + Vector((0, 0.12, -0.10)) if t < r else H[F(K, r)].translation.lerp(Vector((-0.55, 1.45, TZ)), min(1, (t - r) / 0.16)), rot=(0, 0, 90 if t < a else -6)))
def st_c_five(K):
    e, l = cbox(0); e.location = (2.85, 0.45, TZ); e.rotation_euler = (0, 0, rad(-22)); b = C.bundle(); a = w(1, "thousand"); K.bake(b, lambda t: dict(loc=(-0.25, bez(t, (a - .1, 1.15), (a + 0.3, 2.0)), TZ), rot=(0, 0, -6)))
def st_c_deal(K): b = C.bundle(); b.location = (-0.25, 2.0, TZ); b.rotation_euler = (0, 0, rad(-6)); e, l = cbox(0); e.location = (2.85, 0.45, TZ); e.rotation_euler = (0, 0, rad(-22))
def st_c_jets(K): st_c_deal(K); e = Q.empty("ty"); toy(e, 0.15, 0); K.carry(e, "k", L_, (0.0, 0.0, -1.25), (0, 0, 200), True)
def st_c_so(K): st_c_deal(K); e = toy(None, 0.13, 70); e.location = (0.75, 1.9, TZ)
def st_c_card(K):
    st_c_so(K); a = D - 0.52; c = G.card("ck", w=0.74); K.bake(c, lambda t: HID if t < a else dict(loc=Vector((-2.3, 3.0, TZ + 0.2)).lerp(Vector((0.35, 6.35, 4.62)), min(1, ((t - a) / 0.44)) ** 1.3), rot=(-88 * min(1, (t - a) / 0.3), 180, 400 * (1 - min(1, (t - a) / 0.44))), scale=1.25))
def chips_(K, y=1.15): q = C.pile(None, 2); q.location = (0, y, TZ); return q
def st_t_bet(K): chips_(K)
def st_t_lose(K): chips_(K); sweat(K, ((0.42, 0.3), (-0.36, 1.1), (0.10, 1.9)))
def st_t_home(K): chips_(K); e, l = cbox(0); e.location = (2.85, 0.45, TZ); e.rotation_euler = (0, 0, rad(-22))
def st_t_push(K): q = C.pile(None, 2); a = w(54, "push"); K.bake(q, lambda t: dict(loc=(0, bez(t, (a - .05, 1.0), (a + 0.42, 2.05)), TZ)))
def st_t_card(K): C.cards_(K, None); q = chips_(K, 1.72)
def st_t_k(K): K.a.update(hit=(0.06, 0.38), flip=(D - 0.55, D), pile=1, lens=(0.35, 4.75, 4.68)); C.st_sweat(K)
def sweat(K, L):
    M = C.part(K, "k", "Head"); m = P("#8fd0f0", 0.08, coat=0.9)
    for x, t0 in L: d = Q.lathe("dr", [(0, -0.085), (0.055, -0.065), (0.075, -0.02), (0.055, 0.035), (0.018, 0.10), (0, 0.13)], m, None, 14); C.glue(K, d, M, (x, 0.60, 0.46), slide=lambda t, t0=t0: (0, 0.02 if t > t0 else -0.6, -0.55 * max(0, t - t0) ** 1.3))
def st_c_vegas(K):
    e = Q.empty("ch"); [setattr(z, "rotation_euler", (math.pi * i, 0, 0)) or G.chip((0, 0, 0), 0, z, 0.24) for i, z in enumerate((Q.empty("z0", parent=e), Q.empty("z1", parent=e)))]; H = K.hands("k", R_, (0, 0, -1.2)); a, b = 0.55, 1.45
    K.bake(e, lambda t: dict(loc=H[F(K, t)].translation + Vector((0, 0.1, 0.22 + (5.6 * (t - a) * (b - t) if a < t < b else 0))), rot=(90 + (1080 * (t - a) / (b - a) if a < t < b else 0), 0, 0)))


# ------------------------------------------------------------------ 2 fikir ve 8 ofis
def essay(parent=None, h=1.5):
    e = Q.empty("ess", parent=parent); o = S.box("esb", (0, 0, 0), (h * 0.78, 0.02, h), P("#fbf8ee", 0.9), bevel=0); o.parent = e; G.img("esf", 0, 0.014, 0, h * 0.77, h * 0.985, "essay", e, 0.12, 0.9, 1); return e
def boards(K): e = Q.empty("pt"); toy(e, 0.14, 0); e.location = (1.9, 1.75, 2.31); return e
def st_o_next(K): boards(K)
def st_o_even(K): boards(K)
def st_o_usual(K): K.carry(essay(), "k", R_, (0.0, 0.05, -1.55), (0, 0, -8), True)
st_o_insane = st_o_huh = lambda K: None
def sheet_flat(K, x=0.15, y=2.2, yaw=8): G.flat("stf", x, y, 2.33, 1.5, 1.85, "stmt", yaw, None, 0.15, 0.9)
def st_m_sell(K): sheet_flat(K); [K.carry(cbox(0, None, 0)[0], "k", L_, (0, 0, -2.25), (0, 0, 90), True)]
def st_m_sheet(K): K.a["shot"] = "sum"; C.st_sheet(K)
st_m_no = st_m_y1 = st_m_y2 = st_m_he = lambda K: None
def st_m_fri(K): sheet_flat(K, 0.35, 2.35, 5)
def st_m_inv(K): sheet_flat(K)
def st_m_where(K): sheet_flat(K)
def st_m_vegas(K): K.a["drop"] = w(66, "Vegas") + 0.25; C.st_vegas2(K)
def st_m_took(K):
    a = w(67, "took") + 0.05; r = random.Random(3); sheet_flat(K, 0.6, 2.5, 18)
    for i in range(9):
        o = S.box("pp", (0, 0, 0), (0.95, 1.2, 0.015), P(("#fbf8ee", "#efe7d2")[i % 2], 0.9), bevel=0); x, y, vx, vz, sp = r.uniform(-1.6, 1.6), r.uniform(1.6, 2.6), r.uniform(-2.2, 2.2), r.uniform(3.2, 6.5), r.uniform(-260, 260)
        K.bake(o, lambda t, i=i, x=x, y=y, vx=vx, vz=vz, sp=sp: dict(loc=(x, y, 2.33 + .01 * i), rot=(0, 0, 9 * i)) if t < a else (lambda u: dict(loc=(x + vx * u + .3 * math.sin(5 * u + i), y + .4 * u, max(0.03, 2.33 + vz * u - 5.2 * u * u if vz * u - 5.2 * u * u > -2.3 else 0.03)), rot=(sp * u * .6 if u < 1.5 else 0, sp * u * .4 if u < 1.5 else 0, sp * u if u < 1.5 else sp * 1.5)))(t - a))
def st_m_what(K): sheet_flat(K); e = Q.empty("cp"); G.chip((0, 0, 0), 0, e, 0.2); e.location = (1.3, 2.6, 2.33)
def st_m_us(K): sheet_flat(K)
def st_m_rude(K):
    e = Q.empty("mag"); B = Batch("mg"); B.box((0, 0, 0), (1.7, 0.05, 2.1), P("#f1ede2", 0.7)); Q.adopt(fin(B, 0.01), e); G.img("mgf", 0, 0.034, 0, 1.68, 2.08, "mag", e, 0.15, 0.6, 1); p = mid(K, "k", (0, 0.24, -0.35)); K.bake(e, lambda t: dict(loc=p(t), rot=(-20, 0, 0)))


# ------------------------------------------------------------------ hangar
def crowd_checks(K): checks(K, [a for a in ("wa", "wb", "wc", "pl") if a in K.c["rigs"]])
st_h_paid = crowd_checks
def st_f_bill(K): K.a["unroll"] = 0.45; C.st_bill(K)
def st_h_money(K):
    """Kasadaki aile parası; sonra yatırımcı desteleri üst üste yağar."""
    e, l = cbox(4); e.location = (2.2, 2.0, 0); e.scale = (1.15,) * 3; a = w(20, "Investors") - 0.1; n = 0
    for j in range(5):
        for i in range(6 - j):
            b = C.bundle(); b.scale = (1.15, 1.25, 1.15); x, z = -3.5 + 1.5 * (i - (5 - j) / 2) * 0.98, 0.37 * 1.15 * j; t0 = a + 0.075 * n; n += 1
            K.bake(b, lambda t, x=x, z=z, t0=t0: HID if t < t0 else dict(loc=(x, 1.9, z + 11 * max(0, 1 - (t - t0) / 0.26) ** 1.4 + 0.18 * abs(math.sin(14 * (t - t0))) * math.exp(-9 * max(0, t - t0 - .26)) * (t > t0 + .26)), rot=(0, 0, 0), scale=1.15))
def st_h_jets(K): C.st_planes(K)
def st_h_flew(K):
    e, l = cbox(1); e.location = (0, 1.9, 0.9); S.box("cr", (0, 1.9, 0.45), (2.6, 1.9, 0.9), P("#9a754a", 0.9), bevel=0.03); r = random.Random(5); a = w(30, "money") - 0.1
    for i in range(13):
        b = Q.empty("fb"); C.bundle(b); W_ = [S.box("wg", (0, s * 0.62, 0.2), (0.5, 0.7, 0.03), P("#fdfaf0", 0.8), bevel=0.01) for s in (-1, 1)]; [setattr(q, "parent", b) for q in W_]; t0, sx, sy, vz = a + 0.17 * i, r.uniform(-7.5, 7.5), r.uniform(-3, 2.0), r.uniform(4.5, 7.5)
        K.bake(b, lambda t, i=i, t0=t0, sx=sx, sy=sy, vz=vz: HID if t < t0 else (lambda u: dict(loc=(sx * u ** 1.2, 1.9 + sy * u, 1.4 + vz * u + .15 * math.sin(22 * u)), rot=(0, -20 * (1 if sx > 0 else -1), 30 * math.sin(3 * u + i)), scale=1))(t - t0)); [K.bake(q, lambda t, s=s, i=i: dict(rot=(s * (35 * math.sin(t * 30 + i)), 0, 0))) for q, s in zip(W_, (-1, 1))]
    b = C.bundle(); t1 = w(30, "flew", 2); K.bake(b, lambda t: HID if t < t1 else dict(loc=Vector((-7, 1.9, 5)).lerp(Vector((0, 1.9, 1.3)), min(1, (t - t1) / .5)), rot=(0, 0, 60), scale=0.5))
def st_h_ask(K): crowd_checks(K); stool()
st_h_long = st_h_many = crowd_checks; st_h_few = st_h_afew = lambda K: None
def stool(): e, l = cbox(0); e.location = (4.9, 1.3, 1.0); S.box("crt", (4.9, 1.3, 0.5), (2.4, 1.8, 1.0), P("#9a754a", 0.9), bevel=0.03)
def st_h_stay(K):
    stool()
    for a, k in (("wa", 0), ("wc", 1)): p = mid(K, a, (0, 0.0, 0.25)); o = G.parcel(0, 0, 0, 1.5, 0, None, k); t1 = w(36, "stayed") if a == "wa" else w(36, "still"); A = C.part(K, a, "Torso"); x0 = A[F(K, t1)].translation; K.bake(o, lambda t, p=p, t1=t1, x0=x0: dict(loc=(x0.x - 1.2, x0.y + 0.9, 0.0) if t < t1 else Vector((x0.x - 1.2, x0.y + 0.9, 0.0)).lerp(p(t) + Vector((0, 0, -0.5)), min(1, (t - t1) / .25))))
def hose(pts, r=0.15, c="#2b2f38"):
    cu = bpy.data.curves.new("hs", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = r; cu.bevel_resolution = 4; sp = cu.splines.new("BEZIER"); sp.bezier_points.add(len(pts) - 1)
    for b, p in zip(sp.bezier_points, pts): b.co = p; b.handle_left_type = b.handle_right_type = "AUTO"
    cu.materials.append(P(c, 0.5)); o = bpy.data.objects.new("hs", cu); bpy.context.scene.collection.objects.link(o); return o
def nozzle(K, who="f"): e = Q.empty("nz"); B = Batch("nz"); B.box((0, 0, 0), (0.26, 0.26, 0.9), P("#c8322f", 0.4)); B.box((0, 0.2, 0.12), (0.12, 0.3, 0.5), P("#2b2f38", 0.5)); B.box((0, 0, 0.7), (0.13, 0.13, 0.6), P("#c9ced6", 0.3, 0.8)); Q.adopt(fin(B, 0.04), e); K.carry(e, who, R_, (0, 0, -1.15), (0, 0, 0), True)
def st_f_no(K): nozzle(K)
def ccard(parent=None, s=1.0): e = Q.empty("cc", parent=parent); B = Batch("cc"); B.box((0, 0, 0), (0.95 * s, 0.03, 0.6 * s), P("#35586a", 0.3, coat=0.5)); B.box((0, 0.018, 0.13 * s), (0.95 * s, 0.01, 0.12 * s), P("#c8963a", 0.3, 0.5)); B.box((0.25 * s, 0.018, -0.12 * s), (0.2 * s, 0.012, 0.15 * s), P("#f2b53a", 0.3, 0.6)); Q.adopt(fin(B, 0.008), e); return e
def st_f_card(K): nozzle(K); K.carry(ccard(None, 1.15), "pl", R_, (0, 0, -1.5), (0, 0, 0), True)
def st_f_pilot(K): nozzle(K); K.carry(ccard(None, 1.1), "pl", R_, (0, 0, -1.5), (0, 0, 0), True)
def st_h_happy(K): K.a.update(unroll=-1, paid=0.01); C.st_bill(K)
def st_h_made(K): e, l = cbox(8); [setattr(o, "scale", (.001,) * 3) for o in [l]]; p = mid(K, "k", (0, 0.35, -0.75)); K.bake(e, lambda t: dict(loc=p(t), rot=(0, 0, 0)))
def st_h_cash(K):
    for i, a in enumerate(("wa", "wb", "wc", "pl")):
        if a not in K.c["rigs"]: continue
        K.carry(check("ck_" + a), a, R_, (0, 0, -1.42), (0, 0, 0), True)
def st_h_people(K):
    for a, k in (("wa", 0), ("wc", 1), ("wb", 2)): p = mid(K, a, (0, 0.35, -0.35)); K.bake(G.parcel(0, 0, 0, 1.45, 0, None, k), lambda t, p=p: dict(loc=p(t)))


# ------------------------------------------------------------------ gece apronu
def park(L, s=1.15):
    for x, y, yaw in L: G.plane((x, y, 0), s, yaw)
def st_a_night(K):
    park([(17, -17, 120)]); r = random.Random(2)
    for i in range(6): o = S.box("in", (0, 0, 0), (0.55, 0.55, 0.55), emit_mat("in", "#fff3cf", 8), bevel=0.15); x, z = -9 + 5.2 * i, 13 + 2.2 * (i % 3); K.bake(o, lambda t, x=x, z=z, i=i: dict(loc=(x + (1.6 * t if i % 2 else -1.2 * t), -60, z - 0.9 * t), scale=(0.3 + 0.9 * min(1, max(0, (t - 0.18 * i) / 0.8)))))
def st_a_land(K): park([(17, -17, 120)]); landing(K, 2, 0.85, td=0.45)
def cart(n=4, seed=1):
    e = Q.empty("cart"); B = Batch("ct"); B.box((0, 0, 0.75), (3.4, 2.1, 0.18), P("#c8963a", 0.5)); B.box((1.75, 0, 1.6), (0.12, 2.1, 1.7), P("#5b6470", 0.4, 0.5)); [B.box((x, y, 0.32), (0.62, 0.22, 0.62), P("#1c1e23", 0.8)) for x in (-1.2, 1.2) for y in (-.95, .95)]; Q.adopt(fin(B, 0.04), e); r = random.Random(seed)
    for i in range(n): G.parcel(-1.05 + 1.05 * (i % 3), r.uniform(-.2, .2), 0.84 + 0.80 * (i // 3), 1.0, r.uniform(-6, 6), e, i)
    return e
def st_a_run(K):
    park([(-16, -19, 62), (15, -19, 118)]); c = cart(0); M = C.part(K, "wc", "Torso"); K.bake(c, lambda t: dict(loc=(M[F(K, t)].translation.x - 3.1, M[F(K, t)].translation.y, 0)))
def st_a_doors(K):
    e = G.plane((3.0, -3.0, 0), 1.25, 0, None, True); o = S.box("cov", (3.0 + 1.25 * 3.9, -3.0 + 1.25 * 1.74, 1.25 * 3.28), (1.25 * 2.66, 0.14, 1.25 * 2.1), P("#f1ede2", 0.3, coat=0.4), bevel=0.05); a = 0.25; K.bake(o, lambda t: dict(loc=(6.66 + 1.0 * 1.21, -3.0 + 2.175 + .02, 4.1 + 2.9 * bez(t, (a, 0), (a + 0.35, 1))), scale=1.0 if t < a + .36 else 0.001)); G.parcel(7.9, -1.6, 2.75, 0.85, 12, None, 0)
def st_a_open(K):
    park([(s * (10 + 1.0 * j) , -9 - 11.5 * j, 62 if s < 0 else 118) for j in range(7) for s in (-1, 1)], 0.82); c = cart(9, 4); a = w(28, "hundred") - 0.5; K.bake(c, lambda t: dict(loc=(bez(t, (a, 13.0), (a + 1.3, 3.1)), 4.2, 0), rot=(0, 0, 0)))
def st_a_drink(K):
    """Jet yakıtı hortumdan içer: hortumda ilerleyen yumrular, yutkunan gövde."""
    e = Q.empty("pd"); G.plane((0, 0, 0), 1.2, 168, e); K.bake(e, lambda t: dict(loc=(-2.6, -6.5, 0), scale=(1 + .012 * math.sin(t * 13), 1 + .03 * max(0, math.sin(t * 13)), 1 + .035 * max(0, math.sin(t * 13))))); B = Batch("tk"); x, y = 9.5, -5.0; r, g, k = P("#b8433f", 0.4, coat=0.4), P("#c9ced6", 0.3, 0.7), P("#1c1e23", 0.8); B.box((x + 1.2, y, 2.6), (7, 3.0, 2.6), g); B.box((x + 1.2, y, 2.6), (7.05, 3.05, 0.5), r); B.box((x - 3.7, y, 2.3), (2.4, 3.0, 3.2), r); B.box((x - 4.4, y, 2.9), (1.2, 3.04, 1.1), P("#28346e", 0.2, coat=0.5)); B.box((x, y, 0.95), (10, 2.7, 0.3), k); fin(B, 0.12, 3)
    for a in (-3.6, 1.2, 3.4): o = Q.lathe("vw", [(0, -0.25), (0.7, -0.25), (0.8, 0), (0.7, 0.25), (0, 0.25)], k, None, 24, (x + a, y + 1.4, 0.8)); o.rotation_euler = (rad(90), 0, 0)
    pts = [Vector(p) for p in ((8.6, -3.45, 2.0), (7.0, -2.2, 0.5), (4.2, -1.6, 0.22), (1.6, -2.4, 0.6), (0.4, -4.6, 2.55))]; h = hose(pts, 0.17); L = [pts[0]]
    def along(u): u *= len(pts) - 1; i = min(len(pts) - 2, int(u)); v = u - i; p = [pts[max(0, i - 1)], pts[i], pts[i + 1], pts[min(len(pts) - 1, i + 2)]]; return 0.5 * ((2 * p[1]) + (p[2] - p[0]) * v + (2 * p[0] - 5 * p[1] + 4 * p[2] - p[3]) * v * v + (3 * p[1] - p[0] - 3 * p[2] + p[3]) * v ** 3)
    for i in range(7): o = Q.lathe("bm", [(0, -0.34), (0.2, -0.26), (0.34, 0), (0.2, 0.26), (0, 0.34)], P("#2b2f38", 0.5), None, 18); K.bake(o, lambda t, i=i: dict(loc=along((i / 7 + 0.42 * t) % 1.0), scale=1.0))
def st_a_keep(K): park([(17, -17, 120), (-19, -20, 62)]); landing(K, 3, 0.95, td=0.3)
def st_a_end(K):
    """Gökyüzünde çoğalan uçak ışıkları; önde altı koli. Etikette konuşmasız abone isteği."""
    park([(20, -20, 118), (-22, -24, 62)]); r = random.Random(7)
    for i, (x, y, z, a) in enumerate(((5.0, 2.6, 0, 1.6), (6.9, 2.4, 0, 1.5), (3.2, 2.8, 0, 1.45), (5.9, 2.5, 1.15, 1.45), (4.1, 2.7, 1.1, 1.4), (5.0, 2.6, 2.15, 1.35))): G.parcel(x, y, z, a, r.uniform(-7, 7), None, i)
    e = Q.empty("lab"); B = Batch("lb"); B.box((0, 0, 0), (2.5, 0.05, 1.25), P("#fbf8ee", 0.8)); Q.adopt(fin(B, 0.01), e); G.img("lbf", 0, 0.034, 0, 2.46, 1.22, "label", e, 0.25, 0.8, 1); a = 3.6; K.bake(e, lambda t: HID if t < a else dict(loc=(5.05, bez(t, (a, 7.5), (a + .22, 3.62)), 1.0), rot=(0, 0, 3), scale=1.0))
    for i in range(70):
        o = S.box("sk", (0, 0, 0), (1.3, 1.3, 1.3), emit_mat("sk%d" % (i % 3), ("#fff3cf", "#ffd98a", "#cfe2ff")[i % 3], 7), bevel=0.15); x, z, v, t0 = r.uniform(-75, 75), r.uniform(12, 50), r.uniform(1.0, 3.2) * r.choice((-1, 1)), 0.5 + 0.055 * i; y = -r.uniform(70, 100); K.bake(o, lambda t, x=x, z=z, v=v, t0=t0, y=y: dict(loc=(x + v * t, y, z + .10 * v * t), scale=max(0.001, min(1, (t - t0) / .5)) * (0.75 + .25 * math.sin(t * 2 + x))))


# ------------------------------------------------------------------ paket merkezi ve jet kabini
def st_b_how(K): pass
def st_b_six(K): pass
st_b_thou = st_b_twelve = st_b_what = st_b_how2 = st_b_six
def st_b_six2(K): on_belt(K, 6, 2.25, 1.6, 6.6, 0.95)
def st_b_thousand(K):
    for q, (dy, z) in enumerate(((0, 0), (-.1, .92), (.1, 1.75))): on_belt(K, 22, 1.62, 7.5, 17 - .7 * q, 1.35, 3 + q, L5.BZ + z, L5.BY + dy, 0.12)
    r = random.Random(9)
    for i in range(60): o = G.parcel(0, 0, 0, r.uniform(1.1, 1.7), 0, None, i); x, y, z1, t0, yw = r.uniform(-12, 12), r.uniform(-7, -3.0), 1.0 * (i // 16), 0.02 * i, r.uniform(-30, 30); K.bake(o, lambda t, x=x, y=y, z1=z1, t0=t0, yw=yw: HID if t < t0 else dict(loc=(x, y, z1 + max(0, 12 - 34 * (t - t0))), rot=(0, 0, yw), scale=1))
def st_j_jet(K):
    o = Q.empty("vip"); G.parcel(0, 0, 0, 1.75, 0, o, 0); B = Batch("bt"); B.box((0, 0.90, 0.62), (2.2, 0.06, 0.2), P("#2b2f38", 0.6)); B.box((0, 0.95, 0.62), (0.34, 0.08, 0.3), P("#c9ced6", 0.2, 0.9)); Q.adopt(fin(B, 0.02), o); K.bake(o, lambda t: dict(loc=(0, -0.45, 1.56 + .025 * math.sin(t * 5)), rot=(0, 1.2 * math.sin(t * 2.3), 0)))
    g = Q.empty("gl", (-3.0, 0.3, 2.36)); Q.lathe("gl", [(0, 0), (0.20, 0), (0.26, 0.75), (0.22, 0.75), (0.18, 0.05), (0, 0.05)], P("#dff1f7", 0.05, coat=0.9), g, 28); Q.lathe("ju", [(0, 0.06), (0.19, 0.06), (0.225, 0.58), (0, 0.58)], P("#f2933a", 0.2, coat=0.6), g, 28); o = S.box("sw", (0.06, 0, 0.72), (0.05, 0.05, 0.9), P("#d8302f", 0.5), bevel=0.01); o.parent = g; o.rotation_euler = (0, rad(14), 0); Q.lathe("um", [(0, 1.10), (0.36, 0.90), (0.34, 0.90), (0, 1.07)], P("#ffd23f", 0.6), g, 10, (-0.12, 0, 0)); o = S.box("us", (-0.12, 0, 0.75), (0.03, 0.03, 0.7), P("#c8963a", 0.6), bevel=0); o.parent = g


# ------------------------------------------------------------------ yatırımcılar
def loan(K, x0, x1, a, b): e = G.flat("loan", 0, 0, 0, 1.3, 1.65, "loan", 0, None, 0.1, 0.9); K.bake(e, lambda t: dict(loc=(bez(t, (a, x0), (b, x1)), 1.05, 2.325), rot=(0, 0, bez(t, (a, 8), (b, 200)))))
def st_i_fly(K): loan(K, 6.6, -6.4, 0.9, 3.9)
def st_i_how(K): G.flat("loan", -6.4, 1.05, 2.325, 1.3, 1.65, "loan", 20, None, 0.1, 0.9)
def st_i_five(K): pass
st_i_total = st_i_five; st_i_day = st_i_no = st_i_how
LEAF = (16, 8, 0, -8, -16)
def leaves(K, op):
    """op = {kapı no: t -> açıklık 0..1}"""
    for i, x in enumerate(LEAF):
        e = Q.empty("lf%d" % i, (x + 1.85, -1.95, 0)); B = Batch("lf"); m = P(("#8a2c34", "#35586a", "#7a5a2a", "#4a6a4c", "#6a3f6a")[i], 0.4, coat=0.4); B.box((-1.85, 0, 3.6), (3.66, 0.2, 7.15), m); [B.box((-1.85 + sx * 0.85, 0.13, z), (1.35, 0.06, h), P(("#9c3a42", "#416a7f", "#8c6a36", "#587b5a", "#7c4f7c")[i], 0.4, coat=0.4)) for sx in (-1, 1) for z, h in ((1.8, 2.4), (5.0, 3.0))]; B.box((-3.35, 0.24, 3.3), (0.24, 0.26, 0.24), P("#c8963a", 0.25, 0.9)); Q.adopt(fin(B, 0.03), e); f = op.get(i)
        if f: K.bake(e, lambda t, f=f: dict(rot=(0, 0, 100 * f(t))))                            # içeri açılır
def st_d_boring(K): leaves(K, {})
def st_d_some(K): leaves(K, {i: (lambda t, a=.08 + .17 * i: slam(t, a)) for i in range(5)})
def st_d_eleven(K):
    leaves(K, {3: lambda t: bez(t, (0, 0.75), (0.3, 1.0))}); p = mid(K, "k", (0, 0.30, 0.10)); tr = Q.empty("tray"); B = Batch("ty"); B.box((0, 0, 0), (2.9, 1.5, 0.1), P("#8a5f3c", 0.4, coat=0.4)); Q.adopt(fin(B, 0.03), tr); K.bake(tr, lambda t: dict(loc=p(t))); g, k = w(77, "eleven") - .1, w(77, "took") + .2; H = K.hands("v", R_, (0, 0, -1.2))
    for i in range(3): b = C.bundle(tr); q = (-0.75, 0, 0.06 + 0.33 * i); K.bake(b, lambda t, i=i, q=q: dict(loc=q if t > g + .12 * i + .3 else (q[0], q[1], q[2] + 5 * max(0, 1 - (t - g - .12 * i) / .3)), scale=1 if t > g + .12 * i else .001))
    for i, x in enumerate((0.15, 0.65, 1.15)): e = Q.empty("ty%d" % i); toy(e, 0.075, 90); K.bake(e, lambda t, i=i, x=x: dict(loc=p(t) + Vector((x, 0, 0.06)), scale=1) if (i == 2 or t < k) else dict(loc=H[F(K, t)].translation + Vector((0.3 * i - .1, 0.25, 0.1 + .3 * i)), scale=1))


# ------------------------------------------------------------------ havalimanı, gökyüzü, kapı
def st_g_home(K): K.carry(cbox(1, None, 0)[0], "k", L_, (0, 0, -2.25), (0, 0, 90), True)
def st_g_monday(K): pass
st_g_five = st_g_strat = st_g_home
def st_v_fly(K): C.st_vegas(K)
st_v_wing = st_v_fly


# ------------------------------------------------------------------ yeni açılış
st_c_open = st_c_quick = st_c_how = st_c_deal
def st_a_air(K): park([(-15, -15, 62)]); landing(K, 2, 0.75, td=0.25)
def st_j_seats(K):
    """Her koltukta emniyet kemerli bir koli."""
    for i, (x, k) in enumerate(((-6.6, 2), (0, 0), (6.6, 1))):
        o = Q.empty("vip"); G.parcel(0, 0, 0, (1.5, 1.75, 1.35)[i], 0, o, k); B = Batch("bt"); B.box((0, 0.90, 0.62), (2.2, 0.06, 0.2), P("#2b2f38", 0.6)); B.box((0, 0.95, 0.62), (0.34, 0.08, 0.3), P("#c9ced6", 0.2, 0.9)); Q.adopt(fin(B, 0.02), o); K.bake(o, lambda t, x=x, i=i: dict(loc=(x, -0.45, 1.56 + .03 * math.sin(t * 5 + i)), rot=(0, 1.6 * math.sin(t * 2.3 + i), 0)))
def st_a_fly(K):
    """Jet pistten kalkar, kameranın üstünden geçer."""
    park([(-19, -20, 62)]); e = Q.empty("tk"); G.plane((0, 0, 0), 1.15, 90, e); K.bake(e, lambda t: (lambda u: dict(loc=(3.5 - 5 * u, -46 + 54 * u, .4 + 15 * max(0, u - .18) ** 1.3), rot=(14 * min(1, 4 * max(0, u - .14)), 0, 4)))(t / max(D, .5)))
def st_f_drip(K):
    """Hortumdan tek damla düşer."""
    nozzle(K); H = K.hands("f", R_, (0, 0, -2.05)); t0 = .62; d = Q.lathe("dr", [(0, -0.13), (0.085, -0.10), (0.115, -0.03), (0.085, 0.055), (0.03, 0.16), (0, 0.21)], P("#f2b53a", 0.08, coat=0.9), None, 18); p = H[F(K, t0)].translation
    K.bake(d, lambda t: dict(loc=H[F(K, t)].translation, scale=max(.001, min(1, (t - .15) / .4))) if t < t0 else dict(loc=(p.x, p.y, p.z - 11 * (t - t0) ** 2), scale=1))
def st_a_dark(K):
    """Boş apron: yerde duran jetler, önlerinden yuvarlanan kuru çalı."""
    park([(7, -13, 118), (-8, -19, 62), (17, -25, 120)]); e = Q.empty("tw"); B = Batch("tb"); r = random.Random(3); m = P("#a98a55", 1.0)
    for i in range(84):
        a, b, R_0 = r.uniform(0, 6.28), math.acos(r.uniform(-1, 1)), r.uniform(.7, 1.05); B.box((R_0 * math.sin(b) * math.cos(a), R_0 * math.sin(b) * math.sin(a), R_0 * math.cos(b)), [(0.95, 0.06, 0.06), (0.06, 0.06, 0.95), (0.06, 0.95, 0.06)][i % 3], m, r.uniform(0, 180))
    Q.adopt(fin(B, 0.0), e); K.bake(e, lambda t: dict(loc=(6.5 - 5.2 * t, 1.2, 1.0 + .55 * abs(math.sin(t * 5))), rot=(0, -260 * t, 20)))
st_i_nope = lambda K: None
def wrench(h=1.5):
    e = Q.empty("wr"); B = Batch("wr"); m = P("#c9ced6", 0.25, 0.9); B.box((0, 0, 0), (0.16, 0.1, h), m); [B.box((s * 0.17, 0, h / 2 + 0.12), (0.13, 0.12, 0.34), m) for s in (-1, 1)]; B.box((0, 0, h / 2 - 0.04), (0.46, 0.12, 0.16), m); Q.adopt(fin(B, 0.02), e); return e
def st_h_shop(K): K.carry(wrench(), "k", R_, (0, 0.1, -1.35), (0, 0, 0), True)
def st_c_all(K): b = C.bundle(); a = w(110, "All"); K.bake(b, lambda t: dict(loc=(0, bez(t, (a - .05, 1.0), (a + 0.42, 2.05)), TZ), rot=(0, 0, 0), scale=1.15)); e, l = cbox(0); e.location = (2.85, 0.45, TZ); e.rotation_euler = (0, 0, rad(-22))
def st_c_what(K): b = C.bundle(); b.location = (0, 2.6, TZ)

def st_e_door(K): K.a.update(swing=(0.05, 0.50), box=1); C.st_door(K)
def st_e_fred(K): K.a.update(swing=(-1, -0.5)); C.st_door(K)


# ------------------------------------------------------------------ 2. sürüm: tamirhane
def ball(r, m, loc=(0, 0, 0), parent=None, sc=(1, 1, 1), n=20): o = Q.lathe("bll", [(r * math.sin(math.pi * i / 12), -r * math.cos(math.pi * i / 12)) for i in range(13)], m, parent, n, loc); o.scale = sc; return o
def pigeon(s=1.0):
    e = Q.empty("pg"); q = Q.empty("pgq", (0, 0, 0), e); q.scale = (s,) * 3; g, g2, b = P("#7f8799", 0.8), P("#5b6378", 0.8), P("#1b1f2a", 0.4); ball(0.34, g, (0, 0, 0.36), q, (1.0, 1.35, 0.9)); ball(0.2, g2, (0, 0.36, 0.78), q); B = Batch("pgb"); B.box((0, 0.58, 0.76), (0.08, 0.16, 0.07), P("#e0a93a", 0.5)); B.box((0, -0.55, 0.40), (0.26, 0.5, 0.07), g2); [B.box((x * 0.3, -0.05, 0.40), (0.07, 0.6, 0.3), g2) for x in (-1, 1)]; [B.box((x * 0.1, 0.05, 0.05), (0.05, 0.05, 0.14), P("#d8745a", 0.6)) for x in (-1, 1)]; Q.adopt(fin(B, 0.02), q); [ball(0.045, b, (x * 0.165, 0.45, 0.83), q, n=10) for x in (-1, 1)]; return e
def bob(t, k=0): return 9 * max(0, math.sin(t * 5.2 + k)) ** 6
def cog(parent=None, r=0.3, c="#e0a93a"): e = Q.empty("cog", parent=parent); o = Q.lathe("cg", [(r * .36, -r * .16), (r * .8, -r * .16), (r * .8, r * .16), (r * .36, r * .16), (r * .36, -r * .16)], P(c, 0.25, 0.8), e, 28); o.rotation_euler = (rad(90), 0, 0); B = Batch("cgt"); [B.box((r * .92 * math.cos(a), 0, r * .92 * math.sin(a)), (r * .3, r * .32, r * .3), P(c, 0.25, 0.8)) for a in [i * math.pi / 4 for i in range(8)]]; Q.adopt(fin(B, 0.01), e); return e
def handset(): e = Q.empty("hs"); k = P("#8a2c34", 0.3, coat=0.5); B = Batch("hsb"); B.box((0, 0, 0), (0.22, 0.24, 1.25), k); [B.box((0, 0.16, z), (0.34, 0.34, 0.34), k) for z in (-0.5, 0.5)]; Q.adopt(fin(B, 0.06, 3), e); return e
def st_h_part(K): H = K.hands("k", R_, (0, 0.05, -1.55)); c = cog(None, 0.3); K.bake(c, lambda t: dict(loc=H[F(K, t)].translation, rot=(0, 90 * t, 0)))
def st_h_mail(K): K.carry(handset(), "p", R_, (0, 0.1, -1.1), (0, 0, 0), False)
def st_h_mail2(K): st_h_mail(K); M = C.part(K, "p", "Torso"); g = pigeon(1.0); K.bake(g, lambda t: dict(loc=M[F(K, t)].translation + Vector((-1.45, 0.0, 1.02)), rot=(-bob(t), 0, 30)))
def st_h_w1(K):
    """Jet bekler: burnundan bir örümcek iner."""
    w_ = P("#e9ecf2", 0.8); a = (12.0, -13.9); e = Q.empty("sp"); ball(0.34, P("#2b2038", 0.5), (0, 0, 0), e); ball(0.2, P("#2b2038", 0.5), (0, 0.3, 0.05), e); B = Batch("spl"); [B.box((s * (0.42 + .05 * i), -0.15 + 0.14 * i, 0.10), (0.5, 0.05, 0.05), P("#2b2038", 0.5), s * (20 - 18 * i)) for s in (-1, 1) for i in range(4)]; Q.adopt(fin(B, 0.01), e); [ball(0.07, P("#fdfaf0", 0.3), (x * .1, .46, .12), e, n=10) for x in (-1, 1)]; z = lambda t: 2.9 - 0.9 * min(1, t / max(.5, D)) - .08 * math.sin(7 * t)  # noqa: E731
    X0 = (9.2, -12.0); K.bake(e, lambda t: dict(loc=(X0[0], X0[1], z(t)), rot=(0, 0, 14 * math.sin(3 * t)), scale=1.35)); l = S.box("th", (0, 0, 0), (0.035, 0.035, 1), w_, bevel=0); K.bake(l, lambda t: dict(loc=(X0[0], X0[1], (4.05 + z(t)) / 2), scale=(1, 1, max(.05, 4.05 - z(t)))))
def st_h_w2(K): B = Batch("sc"); m = P("#8a5f3c", 0.5, coat=0.3); B.box((0, 0.0, 0.40), (2.2, 1.1, 0.78), m); [B.box((x, 0, 0.40), (0.18, 1.14, 0.8), P("#5a3a24", 0.5)) for x in (-.6, .6)]; B.box((0, 0.6, 0.42), (0.5, 0.1, 0.12), P("#c8963a", 0.3, 0.8)); fin(B, 0.06)
def st_h_w3(K):
    B = Batch("tb"); B.box((0, 0, 0.40), (2.4, 1.3, 0.78), P("#b8433f", 0.35, coat=0.4)); B.box((0, 0.68, 0.46), (0.5, 0.1, 0.16), P("#c9ced6", 0.3, 0.8)); fin(B, 0.05); K.carry(wrench(), "k", R_, (0, 0.1, -1.3), (0, 0, 0), True); g = pigeon(1.1); C.glue(K, g, {f: m for f, m in C.part(K, "k", "Head").items()}, (0, 0, 0.66), (0, 0, 14)); M = g; return M
def mailbox():
    e = Q.empty("mb"); n, g = P("#2f5fa8", 0.35, coat=0.4), P("#c9ced6", 0.3, 0.8); B = Batch("mbx"); B.box((0, 0, 1.9), (1.9, 1.6, 2.5), n); B.box((0, 0, 3.2), (1.7, 1.4, 0.5), n); [B.box((x, y, 0.4), (0.2, 0.2, 0.9), n) for x in (-.8, .8) for y in (-.6, .6)]; B.box((0, 0.84, 2.75), (1.3, 0.08, 0.16), P("#16233f", 0.5)); B.box((0, 0.86, 2.95), (1.4, 0.1, 0.1), g); B.box((0, 0.83, 1.7), (1.35, 0.06, 0.9), P("#f4f1e6", 0.7)); Q.adopt(fin(B, 0.1, 3), e); Q.text("MAIL", 0.48, P("#b8433f", 0.5), e, (0, 0.87, 1.7), 0.01); return e
def st_h_fix(K):
    K.carry(wrench(), "k", R_, (0, 0.1, -1.3), (0, 0, 0), True); m = mailbox(); a = w(118, "fix", 2) + .12; K.bake(m, lambda t: dict(loc=(-2.1, 1.2, 0), rot=(0, 0 if t < a else 11 * math.exp(-3.2 * (t - a)) * math.sin(17 * (t - a)), 14), scale=(1, 1, 1 if t < a else 1 - .12 * math.exp(-6 * (t - a)) * math.cos(20 * (t - a))))); r = random.Random(4)
    for i in range(7): o = S.box("lt", (0, 0, 0), (0.7, 0.02, 0.45), P(("#fbf8ee", "#efe7d2")[i % 2], 0.9), bevel=0); vx, vz, vy = r.uniform(-2.6, 1.6), r.uniform(4, 7), r.uniform(.3, 1.6); K.bake(o, lambda t, i=i, vx=vx, vz=vz, vy=vy: HID if t < a else (lambda u: dict(loc=(-2.1 + vx * u, 2.1 + vy * u, max(.05, 2.8 + vz * u - 7 * u * u)), rot=(200 * u + 40 * i, 90 * u, 260 * u) if 2.8 + vz * u - 7 * u * u > .05 else (90, 0, 50 * i), scale=1))(t - a))


# ------------------------------------------------------------------ deneme gecesi
def st_b_switch(K):
    """Büyük şalter: bant çalışır, ışık yeşile döner."""
    B = Batch("lv"); B.box((-0.2, 1.3, 1.5), (0.5, 0.5, 3.0), P("#5b6470", 0.5, 0.4)); B.box((-0.2, 1.3, 3.3), (1.3, 0.8, 1.5), P("#e0a93a", 0.5)); B.box((-0.2, 1.72, 3.3), (0.22, 0.06, 1.2), P("#23262d", 0.7)); fin(B, 0.05); a = w(121, "tested"); l = Q.empty("lvr", (-0.2, 1.65, 3.3)); B = Batch("lvb"); B.box((0, 0.5, 0), (0.14, 1.0, 0.14), P("#c9ced6", 0.3, 0.8)); B.box((0, 1.05, 0), (0.7, 0.26, 0.26), P("#c8322f", 0.4)); Q.adopt(fin(B, 0.04), l); K.bake(l, lambda t: dict(rot=(bez(t, (a - .05, 40), (a + .12, -44), (a + .22, -36)), 0, 0)))
    for c, x0, x1 in (("#ff4a3d", -9, a), ("#5dff8a", a, 1e9)): o = ball(0.26, emit_mat("bb" + c, c, 4), (-0.2, 1.3, 4.3)); K.bake(o, lambda t, x0=x0, x1=x1: dict(loc=(-0.2, 1.3, 4.3), scale=1.0 if x0 <= t < x1 else .001))
def st_b_ask(K): pass
def st_b_sales(K):
    B = Batch("es"); wd = P("#8a5f3c", 0.6); B.box((-1.7, 0.5, 3.5), (3.9, 0.16, 2.7), P("#fbf8ee", 0.7)); [B.box((-1.7, 0.5, 3.5 + s * 1.38), (4.1, 0.24, 0.16), wd) for s in (-1, 1)]; [B.box((-1.7 + s * 2.0, 0.5, 3.5), (0.16, 0.24, 2.8), wd) for s in (-1, 1)]; [B.box((-1.7 + s * 1.5, 0.3, 1.2), (0.18, 0.18, 2.4), wd) for s in (-1, 1)]; fin(B, 0.03); Q.text("300", 1.3, P("#74283a", 0.6), None, (-1.45, 0.6, 3.5), 0.01); p = Q.empty("pl", (-3.1, 0.6, 3.6)); Q.text("+", 1.5, P("#c8322f", 0.6), p, (0, 0, 0), 0.01); a = w(123, "Maybe"); K.bake(p, lambda t: dict(scale=.001 if t < a else bez(t, (a, .001), (a + .12, 1.35), (a + .22, 1.0))))
def st_b_ready(K): pass


# ------------------------------------------------------------------ sokak: kurye
def van(K, fn):
    old = set(bpy.data.objects); G.van(0, 0); e = Q.empty("vn"); Q.adopt([o for o in bpy.data.objects if o not in old and o is not e and o.parent is None], e); K.bake(e, fn); return e
def st_s_gas(K):
    a = min(1.5, D * .5); van(K, lambda t: dict(loc=(13.5 - 12.3 * (1 - (1 - min(1, t / a)) ** 2), 3.0, 0), rot=(0, (2.4 * math.sin(t * 34) if a * .5 < t < a else 3.5 * math.exp(-5 * (t - a)) * math.sin(16 * (t - a)) if t >= a else 0), 0))); T.puff(K, a * .62, (8.0, 2.4, 0.9), 7, 1.7, 0.34, "#6a6d7a", 5, 0.8, 0.8); T.puff(K, a + .05, (1.0 - 5.0, 3.4, 2.6), 6, 1.2, 0.3, "#8d90a0", 6, 1.2, 0.9)
def st_s_pock(K):
    van(K, lambda t: dict(loc=(4.6, 0.6 - 1.6, 0) if 0 else (6.4, -0.2 + 2.2 - 4.0, 0), scale=.001)); M = C.part(K, "dr", "Torso"); a = w(128, "money") - .1
    for s in (-1, 1): o = Q.empty("pk"); B = Batch("pkb"); B.box((0, 0.18, -0.25), (0.5, 0.12, 0.62), P("#fbf8ee", 0.9)); B.box((0, 0.18, -0.58), (0.36, 0.12, 0.2), P("#fbf8ee", 0.9)); Q.adopt(fin(B, 0.06), o); C.glue(K, o, M, (s * 1.02, 0.42, -1.12), (14, s * 14, 0)); o.scale = (1,) * 3
def watch_(): e = Q.empty("wt"); g = P("#e0a93a", 0.25, 0.8); o = Q.lathe("wtf", [(0, 0), (0.27, 0), (0.27, 0.1), (0.2, 0.11), (0, 0.11)], g, e, 26, (0, 0.02, 0)); o.rotation_euler = (rad(-90), 0, 0); q = Q.lathe("wtd", [(0, 0), (0.2, 0)], P("#fffdf2", 0.4), e, 24, (0, 0.14, 0)); q.rotation_euler = (rad(-90), 0, 0); B = Batch("wtb"); [B.box((0, 0.03, s * 0.46), (0.26, 0.06, 0.5), P("#5a3a24", 0.6)) for s in (-1, 1)]; B.box((0, 0.16, 0.06), (0.03, 0.02, 0.13), P("#23262e", 0.6)); B.box((0.05, 0.16, 0), (0.1, 0.02, 0.03), P("#23262e", 0.6)); Q.adopt(fin(B, 0.012), e); return e
def st_s_pawn(K):
    o = watch_(); A_, B_ = K.hands("dr", R_, (0, 0.1, -1.35)), K.hands("kp", R_, (0, 0.1, -1.35)); a = w(128, "watch") - .30; K.bake(o, lambda t: dict(loc=A_[F(K, t)].translation.lerp(B_[F(K, t)].translation, bez(t, (a, 0.0), (a + .28, 1.0))) + Vector((0, 0.15, 0.1)), rot=(0, 0, 10), scale=1.3))
    b = C.bundle(); K.bake(b, lambda t: HID if t < a + .3 else dict(loc=(-1.9, -4.1, 2.37 + 1.6 * max(0, 1 - (t - a - .3) / .16)), rot=(0, 0, 20), scale=.8))
def st_s_go(K):
    a = .1; v = 17.0; van(K, lambda t: dict(loc=(13 - v * t, 3.6, 0), rot=(0, -1.5 + 1.2 * math.sin(t * 30), 0))); r = random.Random(2)
    for i, x in enumerate((9.6, 6.6, 1.0, -3.3, -9.0)):
        t0 = (13 - x) / v + .05; o = G.parcel(0, 0, 0, r.uniform(1.15, 1.6), 0, None, i); K.bake(o, lambda t, x=x, t0=t0, i=i: HID if t < t0 else (lambda u: dict(loc=(x - 1.0 * (1 - u), 2.4 - 5.4 * u, 2.6 * (1 - u) + 2.4 * 4 * u * (1 - u) * .6 + .2), rot=(0, 360 * u * (u < 1), 20 * i * u), scale=1))(min(1, (t - t0) / .42))); T.puff(K, t0 + .42, (x, -2.4, 0.3), 5, 1.0, 0.16, "#cfd5e6", i, 0.3, 0.4) if t0 + .42 < D else None
def st_s_time(K):
    M = K.hands("dr", L_, (0, 0, -1.05)); hh, mm = Q.empty("hh", (9.0, -0.78, 6.5)), Q.empty("mm", (9.0, -0.76, 6.5)); k = P("#23262e", 0.6)
    for e, l, q in ((hh, 0.62, 0.13), (mm, 0.95, 0.08)): o = S.box("hnd", (0, 0, l / 2), (q, 0.03, l), k, bevel=0); o.parent = e
    K.bake(hh, lambda t: dict(rot=(0, 130 + 30 * t, 0))); K.bake(mm, lambda t: dict(rot=(0, 360 * t, 0)))


def st_f_mon(K):
    """Yakıt vanası: 'kapatırım' derken çevirir."""
    B = Batch("vp"); st, r = P("#8d949e", 0.35, 0.6), P("#b8433f", 0.4, coat=0.3); B.box((1.7, 1.0, 1.35), (0.5, 0.5, 2.7), st); B.box((1.7, 1.0, 0.1), (1.2, 1.2, 0.2), st); B.box((1.7, 1.0, 2.9), (0.8, 0.8, 0.8), P("#e0a93a", 0.5)); B.box((3.2, 1.0, 2.9), (2.6, 0.42, 0.42), st); B.box((4.5, 1.0, 1.6), (0.42, 0.42, 3.0), st); fin(B, 0.05); e = Q.empty("wh", (1.7, 1.62, 2.9)); o = Q.lathe("whl", [(0.62, -0.09), (0.84, -0.09), (0.84, 0.09), (0.62, 0.09), (0.62, -0.09)], r, e, 32); o.rotation_euler = (rad(90), 0, 0); B = Batch("whs"); [B.box((0, 0, 0), (1.4, 0.12, 0.14), r) for _ in (0,)]; B.box((0, 0, 0), (0.14, 0.12, 1.4), r); B.box((0, 0, 0), (0.34, 0.26, 0.34), st); Q.adopt(fin(B, 0.03), e); a = w(130, "close"); K.bake(e, lambda t: dict(rot=(0, bez(t, (a - .05, 0), (a + .3, 100), (a + .5, 190)), 0)))


# ------------------------------------------------------------------ yatırımcı, kapı, kabin
st_i_carry = st_i_from = st_i_how; st_i_grow = st_i_six = lambda K: None
def podium(x, y):
    B = Batch("pod"); B.box((x, y, 1.45), (2.6, 1.1, 2.9), P("#35586a", 0.5)); B.box((x, y, 2.95), (2.9, 1.4, 0.16), P("#a87c48", 0.4, coat=0.4)); B.box((x, y + 0.57, 1.9), (2.0, 0.05, 0.8), P("#f2b53a", 0.5)); B.box((x + 0.75, y + 0.1, 3.5), (0.07, 0.07, 1.0), P("#23262e", 0.5)); B.box((x + 0.75, y - 0.05, 4.0), (0.2, 0.34, 0.2), P("#23262e", 0.5)); fin(B, 0.05); Q.text("GATE 5", 0.46, P("#26272d", 0.5), None, (x, y + 0.61, 1.9), 0.01)
def st_g_call(K): podium(-5.0, .8)
def st_g_hold(K): podium(-5.6, .8); K.carry(cbox(1, None, 0)[0], "k", L_, (0, 0, -2.25), (0, 0, 90), True)
def st_j_strat(K):
    e, l = cbox(0, None, 0); K.bake(e, lambda t: dict(loc=(-3.0, 0.3, 2.37 + .015 * math.sin(5 * t)), rot=(0, .8 * math.sin(2.3 * t), 6))); B = Batch("bl2"); B.box((0, 0.62, 1.9), (2.2, 0.06, 0.2), P("#2b2f38", 0.6)); B.box((0, 0.66, 1.9), (0.34, 0.08, 0.3), P("#c9ced6", 0.2, 0.9)); fin(B, 0.02)


# ------------------------------------------------------------------ masa: gelgit
TY = ((2.05, 1.75), (-0.05, 2.35), (-2.05, 1.75))
def toys(K, fn=None, s=0.082):
    for i, (x, y) in enumerate(TY): e = Q.empty("tt%d" % i); toy(e, s, 155); K.bake(e, lambda t, i=i, x=x, y=y: dict(dict(loc=(x, y, TZ), rot=(0, 0, 0)), **((fn(i, t, x, y) or {}) if fn else {})))
def hand(K, pics, t0s, y=0.80):
    n = len(pics)
    for i, (p, t0) in enumerate(zip(pics, t0s)):
        c = G.card(p, w=0.74); x = 0.66 * ((n - 1) / 2 - i); rz = (5, -4, 3)[i]; K.bake(c, lambda t, t0=t0, x=x, rz=rz, i=i: (lambda u: dict(loc=(-2.4 + (x + 2.4) * u, 3.1 + (y - 3.1) * u, TZ + 0.012 + 0.016 * i + 0.6 * math.sin(math.pi * u)), rot=(0, 180 * (1 - u), rz + 200 * (1 - u)), scale=1.0 if t >= t0 else .001))(bez(t, (t0, 0.0), (t0 + .24, 1.0))))
def st_t_know(K): toys(K)
def st_t_19(K): toys(K); hand(K, ("ck", "c9"), (.02, .24))
def st_t_up(K):
    hand(K, ("ck", "c9"), (-1, -1)); a = .12
    toys(K, lambda i, t, x, y: None if i or t < a else (lambda u: dict(loc=(x - 1.9 * bez(u, (0, 0.0), (1.1, 1.0)), y + .5 * math.sin(2.2 * u), TZ + 2.5 * bez(u, (0, 0.0), (.9, 1.0)) + .06 * math.sin(6 * u)), rot=(10 * math.sin(3 * u), -16 * math.exp(-1.5 * u), 30 * u)))(t - a))
def st_t_24(K): hand(K, ("ck", "c9", "c5"), (-1, -1, .1), 1.6)
def st_t_down(K):
    hand(K, ("ck", "c9", "c5"), (-1, -1, -1)); a = .42; T.puff(K, a, (0.5, 1.75, TZ + .15), 6, 0.9, 0.12, "#cfd5e6", 3, 0.3, 0.4)
    toys(K, lambda i, t, x, y: None if i else (lambda u: dict(loc=(.5, 1.75, TZ + 2.4 * (1 - u * u) + (.22 * abs(math.sin(13 * (t - a))) * math.exp(-6 * (t - a)) if t > a else 0) + .30), rot=(0, 62, -60 + 160 * u if t < a else 100)))(min(1, t / a)))
def st_t_20(K): toys(K); hand(K, ("c9", "c6", "c5"), (.02, .2, .42))
def st_t_yay(K):
    hand(K, ("c9", "c6", "c5"), (-1, -1, -1)); toys(K, lambda i, t, x, y: (lambda u: dict(loc=(x * (1 + .12 * u), y + .3 * math.sin(3 * u + i), TZ + (1.9 + .75 * (i == 1)) * bez(u, (0, 0.0), (.55, 1.0)) + .06 * math.sin(7 * u + i)), rot=(9 * math.sin(4 * u + i), -18 * math.exp(-2 * u), 10 * math.sin(2 * u))))(max(0, t - .05 - .08 * i)))
def st_t_sweat(K):
    H = K.hands("d", R_, (0, 0.05, -1.65)); c = G.card("c6", w=1.0); K.bake(c, lambda t: dict(loc=H[F(K, t)].translation, rot=(78, 0, 180 + 8 * math.sin(3 * t)))); m = P("#8fd0f0", 0.08, coat=0.9)
    for i in range(6):
        d = Q.lathe("dr", [(0, -0.085), (0.055, -0.065), (0.075, -0.02), (0.055, 0.035), (0.018, 0.10), (0, 0.13)], m, None, 14); t0 = .05 + .24 * i; x = (-.3, .25, 0, .36, -.15, .1)[i]; K.bake(d, lambda t, t0=t0, x=x: HID if t < t0 else dict(loc=H[F(K, t0)].translation + Vector((x, -.06, -.72 - 7 * (t - t0) ** 2)), scale=1.3))


# ------------------------------------------------------------------ kapı kapı
def slam(t, a): return .62 if t < a else bez(t, (a, .62), (a + .14, 0.0))
def st_d_no1(K): a = D - .22; leaves(K, {1: lambda t: slam(t, a)})
def st_d_no2(K): a = D - .42; leaves(K, {2: lambda t: .62 if t < a else bez(t, (a, .62), (a + .38, 0.05))})
def st_d_no3(K):
    leaves(K, {3: lambda t: .9}); w_ = P("#f6f8fb", 0.25, coat=0.6); B = Batch("tub"); x, y = -8.2, -4.3; B.box((x, y + 0.75, 1.25), (3.3, 0.22, 2.1), w_); B.box((x, y - 0.75, 1.25), (3.3, 0.22, 2.1), w_); [B.box((x + s * 1.6, y, 1.25), (0.22, 1.7, 2.1), w_) for s in (-1, 1)]; [B.box((x + s * 1.2, y + .5, 0.15), (0.3, 0.3, 0.3), P("#c8963a", 0.3, 0.8)) for s in (-1, 1)]; fin(B, 0.1, 3); r = random.Random(8)
    for i in range(34): o = ball(r.uniform(.22, .46), P("#ffffff", 0.5, coat=0.3), (0, 0, 0), None, n=14); px, py, pz, ph = x + r.uniform(-1.4, 1.4), y + r.uniform(-.6, .75), 2.3 + r.uniform(0, .45), r.uniform(0, 6); K.bake(o, lambda t, px=px, py=py, pz=pz, ph=ph: dict(loc=(px, py, pz + .04 * math.sin(4 * t + ph))))
    for i in range(6): o = ball(.13 + .03 * (i % 3), P("#dff3ff", 0.05, coat=0.9), (0, 0, 0), None, n=14); K.bake(o, lambda t, i=i: dict(loc=(x - 1.3 + .5 * i + .15 * math.sin(3 * t + i), y + .9, 2.9 + ((t * .9 + i * .37) % 1.6))))
def st_d_all(K): pass


def taxi(K):
    """Ofis penceresinden ağır ağır geçen jet."""
    e = Q.empty("tx"); G.plane((0, 0, 0), 1.15, 0 if N[0] == "o" else 180, e); v = 2.4 if N[0] == "o" else -2.4; x0 = (X.T[N][0] * 2.4) % 46 - 26; K.bake(e, lambda t: dict(loc=((x0 if v > 0 else -x0 - 6) + v * t, -49.5, -3.2)))
def walker(K):
    if "e9" in K.c["rigs"]: p = mid(K, "e9", (0, 0.0, -0.1)); o = G.parcel(0, 0, 0, 1.35, 0, None, 1); K.bake(o, lambda t: dict(loc=p(t) + Vector((-.45, 0, -.3)), rot=(0, 0, 90)))


def st_zz_cut(K): pass


def stage(ctx):
    K = T.Kit(ctx); globals()["st_" + N](K); walker(K)
    if N[0] in "om": taxi(K)
