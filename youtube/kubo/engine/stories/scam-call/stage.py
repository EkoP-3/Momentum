"""Çekimlerin eşyaları. blender_render stage(ctx) çağırır; ne konacağı story.py'deki stage_data'dan gelir."""
import importlib.util, math, os, random, sys
HERE = os.path.dirname(os.path.realpath(__file__)); MK = os.path.join(HERE, "..", "market-tricks"); sys.path[:0] = [HERE, os.path.expanduser("~/town-story-engine/bounce/render")]
import bpy
_sp = importlib.util.spec_from_file_location("mkstage", os.path.join(MK, "stage.py")); MS = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(MS)
import scam_set as W, snack_stage as T, snack_kit as Q, sets as S
from sets import Batch, emit_mat
from snack_kit import P, fin
rad = math.radians; HID = dict(loc=(0, 0, -40), scale=0.001)
DZ, SHOT = W.DZ, os.environ.get("SHOT", "")
import shots as X  # noqa: E402


def phone_small(pic, w=None):
    """Elde ya da ayaklıkta telefon. Görüşme ekranında sayaç çekimin gerçek saatinden, saniye saniye ilerler."""
    w = w or W.SZ["phone"]; tm = pic == "incall"; on = X.clock(SHOT)[1] is not None
    if not tm: return W.phone(pic, w)
    if not on: return W.phone("call1", w)
    e = W.phone("tm_%s_0" % SHOT, w); n = int(math.ceil(X.SPAN[SHOT][1])) + 1
    for k in range(1, n): q = Q.empty("tk%d" % k, parent=e); W.img("scr%d" % k, 0, 0.022 * w + 0.004 * k, 0, w, w * 2, "tm_%s_%d" % (SHOT, k), 1, q, 0.9, 0.2); LIVE.append((q, float(k)))
    return e


LIVE = []


def button(K, x, y, press, robot=True):
    """Kırmızı robot düğmesi olan klavye."""
    B = Batch("kk"); B.box((x, y, DZ + 0.06), (2.1, 0.95, 0.12), P("#e9ebf0", 0.4)); k = P("#c9cfda", 0.5)
    for i in range(6):
        for j in range(3): B.box((x + 0.82 - 0.24 * i, y - 0.28 + 0.27 * j, DZ + 0.16), (0.20, 0.22, 0.10), k)
    B.box((x - 0.72, y, DZ + 0.15), (0.56, 0.60, 0.08), P("#2a2e38", 0.5)); fin(B, 0.02); b = Q.lathe("rb", [(0, 0), (0.21, 0), (0.21, 0.10), (0.16, 0.17), (0, 0.18)], P("#e5322d", 0.25, coat=0.6), None, 30)
    t0 = press + 0.17 if press is not None else 1e9; K.bake(b, lambda t: dict(loc=(x - 0.72, y, DZ + 0.19 - (0.11 if t0 <= t < t0 + 0.22 else 0))))


def glass(name, c, al, rough=0.05):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = S.hexc(c) if hasattr(S, "hexc") else (*[((int(c[i:i + 2], 16) / 255) ** 2.2) for i in (1, 3, 5)], 1); b.inputs["Roughness"].default_value = rough; b.inputs["Coat Weight"].default_value = 0.6
    mx, tr = nt.nodes.new("ShaderNodeMixShader"), nt.nodes.new("ShaderNodeBsdfTransparent"); mx.inputs[0].default_value = al; nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(b.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], nt.nodes["Material Output"].inputs["Surface"]); return m


def ball(name, loc, scale, m, par, seg=20):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=1, location=(0, 0, 0)); o = bpy.context.object; o.name = name; o.data.materials.append(m); o.location = loc; o.scale = scale; o.parent = par; [setattr(q, "use_smooth", True) for q in o.data.polygons]; return o


def bowl(K, x, y, z, sc=1.0):
    """Gary'nin akvaryumu: saydam cam, çakıl, bitki ve içinde yüzen gerçek biçimli balık; gittiği yöne döner."""
    g = Q.empty("gf", (x, y, z)); g.scale = (sc,) * 3; prof = [(0.34, 0.0), (0.46, 0.02), (0.64, 0.24), (0.69, 0.46), (0.62, 0.70), (0.47, 0.86), (0.50, 0.92)]
    Q.lathe("gr", [(0, 0.03), (0.44, 0.03), (0.55, 0.15), (0.30, 0.20), (0, 0.18)], P("#d9b98a", 0.9), g, 30); R_ = random.Random(2)
    for i in range(16): a, r = i * 2.4, 0.12 + 0.022 * i; ball("pb", (r * math.cos(a), r * math.sin(a), 0.19), (0.05, 0.05, 0.035), P(("#e8d3ac", "#b98f62", "#8fb3c4")[i % 3], 0.7), g, 10)
    for i, (px, h) in enumerate(((-0.34, 0.42), (-0.27, 0.54), (-0.20, 0.36))): o = S.box("pl", (px, -0.18, 0.17 + h / 2), (0.055, 0.03, h), P("#3f9a5a", 0.6), bevel=0.012); o.parent = g; o.rotation_euler[1] = rad(-8 + 8 * i)
    Q.lathe("wt", [(0, 0.74), (0.585, 0.74)], glass("wtr", "#bfe6f5", 0.35), g, 34); Q.lathe("bw", prof, glass("gls", "#a8dcf0", 0.20), g, 40); Q.lathe("rim", [(0.47, 0.90), (0.52, 0.90), (0.52, 0.94), (0.47, 0.94)], P("#d9f1fa", 0.1, coat=0.8), g, 40)
    f = Q.empty("gfs", (0, 0.10, 0.47), g); O_, O2, Wh = P("#f5821f", 0.45), P("#ffab4d", 0.5), P("#fff3e2", 0.5)
    ball("fb", (0, 0, 0), (0.215, 0.105, 0.145), O_, f); ball("fbl", (-0.02, 0, -0.045), (0.17, 0.095, 0.10), O2, f); tl = Q.empty("gft", (0.19, 0, 0), f)
    for g_ in (-1, 1): ball("tl%d" % g_, (0.085, 0, 0.065 * g_), (0.105, 0.016, 0.05), O2, tl, 14).rotation_euler = (0, rad(-g_ * 34), 0); ball("ey%d" % g_, (-0.115, 0.078 * g_, 0.035), (0.040, 0.026, 0.040), P("#ffffff", 0.3), f, 14); ball("pu%d" % g_, (-0.124, 0.098 * g_, 0.035), (0.021, 0.014, 0.021), P("#141414", 0.3), f, 12)
    ball("fd", (0.02, 0, 0.14), (0.10, 0.014, 0.06), O2, f, 14)
    w = 0.9; K.bake(f, lambda t: dict(loc=(0.17 * math.sin(t * w), 0.10, 0.47 + 0.035 * math.sin(t * 1.7)), rot=(0, 0, 90 + 90 * math.tanh(3.0 * math.cos(t * w)) + 5 * math.sin(t * 7)))); K.bake(tl, lambda t: dict(rot=(0, 0, 20 * math.sin(t * 7))))


def mugs(n):
    """Masada biriken boş kupalar: sayı saat tablosundan; kenarlarda, konuşan yüzün önünde değil."""
    R = random.Random(5); cols = ["#efe6d3", "#a8483f", "#4f7a6d", "#d8a955", "#5b7397"]; spots = [(-1.55, 3.25), (-2.10, 3.45), (1.95, 2.0), (-1.70, 1.75), (2.25, 1.60), (-2.30, 2.85), (-3.45, 3.35), (1.60, 1.55), (-2.90, 3.50)]
    for i in range(min(n, len(spots))): x, y = spots[i]; W.mug(cols[i % 5], x, y, DZ, None or W.SZ["mug"], R.uniform(0, 300), coffee=i % 3 == 0)


def shake_ring(t, t0): return 4.0 * math.sin(t * 70) if t >= t0 and (t - t0) % 0.9 < 0.5 else 0.0


def stand_phone(K, pic, x=2.75, y=3.10, yaw=-18, ring=None, w=0.56):
    """Küçük ayaklıkta hoparlörde duran telefon."""
    B = Batch("sd"); B.box((x, y - 0.05, DZ + 0.04), (0.62, 0.50, 0.08), P("#22252c", 0.4)); B.box((x, y - 0.20, DZ + 0.32), (0.16, 0.08, 0.5), P("#22252c", 0.4)); fin(B, 0.02); e = phone_small(pic, w); K.bake(e, lambda t: dict(loc=(x, y, DZ + 0.10 + w * 1.02), rot=(10, shake_ring(t, ring) if ring is not None else 0, yaw)))


def fishhold(K, sing):
    e, h, j, t_ = MS.M.fish(); f = Q.empty("fs"); e.parent = f; e.scale = (0.74,) * 3; MS.mid(K, "k", f, (0, 0.50, -0.12)); MS.flap(K, h, j, t_, sing if sing and sing < 50 else None)


def st_home(K):
    a = K.a; rg = a.get("ring"); import scam_view as V; tod = X.sky(SHOT); YB = -5.2
    if not a.get("out"): V.life(K, SHOT, YB, a.get("ev"), tod)
    if SHOT == "h_wait":                                                                     # bekleyiş: gün batar, yelkovan döner
        for i in range(24): LIVE.append((V.card("home", YB + 0.02 * i, "sc_lapse_home_%02d.png" % i, name="lp%d" % i, emit=0.78, wide=False), i / K.fps))
        K.bake(bpy.data.objects["clkm"], lambda t: dict(rot=(0, -336 * min(1, t / 1.8), 0))); K.bake(bpy.data.objects["clkh"], lambda t: dict(rot=(0, -180 - 28 * min(1, t / 1.8), 0)))
    if SHOT in ("h_rule", "h_rule2"): V.cycle(K, [V.card("home", YB, "sc_police_%d.png" % i, name="pl%d" % i) for i in range(8)])
    if SHOT == "h_police":                                                                   # camdan içeri vuran yumuşak mavi-kırmızı ışık
        for i, c in enumerate(("#4f7dff", "#ff5a50")):
            L = Q.aim(Q.lamp_light("pol%d" % i, "AREA", (10 - 9 * i, -13, 2.5), c, 900, (3, 3), shadow=False), (5.4, -3, 4.6))
            for f, t in K.ts(): L.data.energy = 900 * (0.5 + 0.5 * math.cos(2 * math.pi * (t / 1.33 + 0.5 * i))); L.data.keyframe_insert("energy", frame=f)
    if rg:
        pic = {"bank": "bank", "unknown": "unknown", "jail": "unknown"}[rg]; stand_phone(K, pic, ring=a.get("ringat", 0.0) if rg != "jail" else 99)
    elif a.get("stand"): stand_phone(K, "incall")
    if a.get("ear") is not None:
        t0 = a["ear"]; e = phone_small("incall"); H = K.hands("k", "Right Arm", (0, 0, -1.0)); Y = MS.facing(K, "k"); rest = dict(loc=(-1.2, 2.9, DZ + 0.06), rot=(-90, 0, 12), scale=1.0)
        def fn(t):
            f = int(round(t * K.fps)) + 1
            if t < t0: return dict(loc=rest["loc"], quat=MS.Euler([rad(v) for v in rest["rot"]]).to_quaternion(), scale=1.0)
            return dict(loc=H[f].to_translation() + MS.Vector((-0.10, 0.10, 0.28)), quat=MS.Euler((rad(-8), rad(-14), Y[f] + rad(74))).to_quaternion(), scale=1.0)
        K.bake(e, fn)
    if a.get("keyb"): button(K, 0.15, 2.60, a.get("press", a.get("robot") or None))
    if not a.get("pic"): mugs(X.mugs(SHOT) - int(bool(a.get("mug"))))
    if a.get("mug"): m = W.mug("#a8483f", s=0.78); MS.onehand(K, m, "k", "Right Arm", (-0.05, 0.38, -0.16), yaw=150)
    h = a.get("hold")
    if h == "gift":
        for i in range(5): c = MS.Q.empty("fan%d" % i); W.img("fc%d" % i, 0, 0, 0, 1.15, 0.72, "gift", 1, c, 0.0, 0.4); o = S.box("fb", (0, -0.02, 0), (1.17, 0.02, 0.74), P("#a31d22", 0.5), bevel=0); o.parent = c; MS.mid(K, "k", c, (0.46 * (i - 2), 0.42 + 0.03 * i, 0.42 - 0.07 * abs(i - 2)), tilt=-6); c.rotation_euler = (0, 0, 0)
    if h == "code": e = phone_small("code", 0.66); MS.mid(K, "k", e, (0, 0.20, 0.16), yaw=174, tilt=16)
    if a.get("pile"):
        R = random.Random(2)
        for i in range(4): W.flat("gp%d" % i, 1.5 + 0.25 * R.uniform(-1, 1) + 0.5 * (i % 2), 3.0 + 0.2 * R.uniform(-1, 1), DZ + 0.02 + 0.02 * i, 0.95, 0.6, "gift", 160 + R.uniform(-25, 25))
    if a.get("fishhold"): fishhold(K, a.get("sing"))
    if a.get("pic"): closeup(K)


def closeup(K):
    a = K.a; x, y = 0.45, 2.9; kind = a["kind"]
    if kind == "phone":
        B = Batch("sd"); B.box((x, y - 0.06, DZ + 0.06), (1.5, 0.8, 0.12), P("#22252c", 0.4)); B.box((x, y - 0.28, DZ + 0.5), (0.5, 0.12, 0.9), P("#22252c", 0.4)); fin(B, 0.03); e = W.phone(a["pic"], 1.30, emit=1.0); K.bake(e, lambda t: dict(loc=(x, y + 0.02, DZ + 1.50), rot=(8, shake_ring(t, 0) * 0.5 if a.get("buzz") else 0, -3)))
    elif kind == "paper":
        e = Q.empty("pp"); W.img("pg", 0, 0.03, 0, 2.05, 2.58, a["pic"], 1, e, 0.0, 0.8); o = S.box("cb", (0, -0.05, 0.05), (2.3, 0.10, 2.9), P("#7a4a26", 0.5), bevel=0.04); o.parent = e; o = S.box("cl", (0, 0.06, 1.33), (0.8, 0.14, 0.22), P("#c9ccd2", 0.25, 1.0), bevel=0.03); o.parent = e; e.location = (x, y, DZ + 1.42); e.rotation_euler = (rad(7), 0, rad(-3))
    else:
        u = a.get("turn"); e = Q.empty("cd"); f1 = "bcardf" if a.get("front") else a["pic"]
        if a.get("front"): front_card(e)
        else: W.img("cf", 0, 0.035, 0, 2.7, 1.69, f1, 1, e, 0.0, 0.35)
        W.img("ck", 0, -0.035, 0, 2.7, 1.69, a["back"], -1, e, 0.0, 0.35); o = S.box("ce", (0, 0, 0), (2.72, 0.05, 1.71), P("#d7dbe2", 0.4), bevel=0.02); o.parent = e
        def fn(t):
            q = 0 if u is None or t < u else min(1, (t - u) / 0.34); q = q * q * (3 - 2 * q); return dict(loc=(x, y, DZ + 0.98 + 0.55 * math.sin(math.pi * q)), rot=(8, 0, -3 + 180 * q))
        K.bake(e, fn); B = Batch("cs"); B.box((x, y, DZ + 0.06), (1.5, 0.5, 0.12), P("#6b4226", 0.4)); fin(B, 0.03)


def front_card(e):
    o = S.box("cfr", (0, 0.03, 0), (2.7, 0.02, 1.69), P("#1f5fb8", 0.35, coat=0.5), e, bevel=0) if False else S.box("cfr", (0, 0.03, 0), (2.7, 0.02, 1.69), P("#1f5fb8", 0.35, coat=0.5), bevel=0); o.parent = e
    c = S.box("chip", (0.85, 0.05, 0.12), (0.42, 0.03, 0.32), P("#e0b84a", 0.25, 1.0), bevel=0.02); c.parent = e; Q.text("KUBO", 0.26, P("#ffffff", 0.4), e, (0.72, 0.05, -0.56), 0.005); Q.text("REAL BANK", 0.24, P("#ffffff", 0.4), e, (-0.55, 0.05, 0.56), 0.005)


# ------------------------------------------------------------------ ofis
def st_office(K):
    a = K.a; n = a.get("board", 1); B = Batch("wb"); B.box((-3.4, -12.8, 6.9), (5.3, 0.16, 3.5), P("#c3c8cf", 0.4, 0.6)); fin(B, 0.04); W.img("wbi", -3.4, -12.70, 6.9, 5.0, 3.2, "board%d" % n)
    o = S.box("np", (1.95, 3.50, DZ + 0.20), (1.45, 0.12, 0.40), P("#3b2a20", 0.35, coat=0.4), bevel=0.03); o.rotation_euler = (rad(-10), 0, 0); Q.text("STEVE" if n == 0 else "KEVIN", 0.28, P("#f2d27a", 0.3, 0.8), None, (1.95, 3.59, DZ + 0.205), 0.008, rot=(math.pi / 2 - rad(10), 0, math.pi))
    if n == 1: t = S.box("tp", (1.95, 3.585, DZ + 0.205), (1.25, 0.012, 0.31), P("#f4efe4", 0.9), bevel=0); t.rotation_euler = (rad(-10), 0, 0); Q.text("KEVIN", 0.25, P("#1f4fa8", 0.7), None, (1.95, 3.61, DZ + 0.21), 0.004, rot=(math.pi / 2 - rad(10), 0, math.pi))
    W.mug("#d9d2bf", 0.95, 2.05, DZ, None or W.SZ["mug"], 60)
    if a.get("mic") == 0: e = phone_small("incall"); H = K.hands("g", "Right Arm", (0, 0, -1.0)); Y = MS.facing(K, "g"); K.bake(e, lambda t: dict(loc=H[int(round(t * K.fps)) + 1].to_translation() + MS.Vector((-0.10, 0.10, 0.28)), quat=MS.Euler((rad(-8), rad(-14), Y[int(round(t * K.fps)) + 1] + rad(74))).to_quaternion()))
    if a.get("cards"):
        for i in range(3): W.flat("gp%d" % i, 1.0 + 0.35 * i, 3.05 - 0.1 * i, DZ + 0.13 + 0.02 * i, 0.95, 0.6, "gift", 165 + 14 * i)
    if a.get("pad"): W.flat("pad", -0.95, 3.25, DZ + 0.02, 0.95, 1.2, "pad", 8)
    if a.get("burger"): burger(K, a["burger"])
    gx, gy = (-1.55, 3.0) if a.get("goldfish") else (3.1, 1.75)                              # akvaryum hep masada; karısını ve balığını anlatırken önüne çeker
    bowl(K, gx, gy, DZ, 1.0 if a.get("goldfish") else 0.85)
    if a.get("sweat"):
        for i in range(5): W.mug("#e9e4d8", -1.9 + 0.5 * i + (1.9 if i > 2 else 0), 3.45 - 0.1 * (i % 2), DZ, 0.66, 50 * i, coffee=False)
    if a.get("hole"):                                                                        # zemin açılır: bekleme salonuna düşer
        t0 = a["hole"]; d = Q.lathe("hl", [(0, 0), (1.9, 0)], emit_mat("hk", "#0b0d12", 0.2), None, 40); K.bake(d, lambda t: dict(loc=(0, -0.2, 0.03), scale=max(0.001, min(1, (t - t0) / 0.14))))


def burger(K, k):
    e = Q.empty("bg"); bun = P("#d98a35", 0.45, coat=0.2); Q.lathe("b1", [(0, 0), (0.50, 0), (0.54, 0.10), (0.50, 0.20), (0, 0.20)], bun, e, 30); Q.lathe("b2", [(0, 0.20), (0.58, 0.20), (0.58, 0.34), (0, 0.34)], P("#5f3320", 0.8), e, 30); Q.lathe("b3", [(0, 0.34), (0.64, 0.34), (0.60, 0.42), (0, 0.42)], P("#63b04a", 0.6), e, 9); Q.lathe("b4", [(0, 0.42), (0.55, 0.42), (0.52, 0.64), (0.34, 0.80), (0, 0.86)], bun, e, 30)
    if k == 2: MS.onehand(K, e, "g", "Right Arm", (0.0, 0.45, -0.25))
    else: e.location = (-1.2, 2.9, DZ + 0.06); W.flat("gft", -1.9, 3.35, DZ + 0.03, 0.95, 0.6, "gift", 165)
    if k == 2:
        for i in range(5): f = Q.empty("br%d" % i, (-2.3 + 0.55 * i if i < 2 else 0.9 + 0.55 * (i - 2), 3.35, DZ)); o = S.box("wr", (0, 0, 0.16), (0.5, 0.42, 0.30), P(("#c0262b", "#ffe08a")[i % 2], 0.8), bevel=0.06); o.parent = f; f.rotation_euler = (0, 0, i)


# ------------------------------------------------------------------ bekleme salonu
def sign(K, pic, who="b", arm="Right Arm", t0=-1.0, w=2.5):
    e = Q.empty("sg"); W.img("si", 0, 0.05, 1.75, w, w * 0.622, pic, 1, e, 0.15); B = Batch("sgb"); B.box((0, 0, 1.75), (w + 0.12, 0.08, w * 0.622 + 0.12), P("#f4efe4", 0.6)); B.box((0, -0.06, 0.35), (0.14, 0.08, 1.6), P("#a67d48", 0.7)); Q.adopt(fin(B, 0.02), e); MS.onehand(K, e, who, arm, (0.0, 0.25, 0.15), t0=t0, rest=lambda t: HID)


def st_queue(K):
    a = K.a; gx = a.get("gx", 999); ln = a.get("lane"); sw = a.get("sway"); blow = a.get("blow"); bump = a.get("bump"); sv = a.get("served")
    if ln:
        x, i = ln[1], 0
        while x > ln[0]:
            if abs(x - gx) > 2.2 or a.get("nogap"):
                e, h = W.sheep(x, 0, -90, 0.96 + 0.05 * (i % 3), i + 3); z0 = 0.0; yw = -90 + 5 * ((i * 7) % 3 - 1); ph = i * 1.3; near = abs(x - gx) < 5
                def body(t, ph=ph, x=x, yw=yw, near=near):
                    r = 9 * math.sin(t * 6.8) if sw else 0; q = dict(loc=(x, 0, 0), rot=(0, 0, yw))
                    if sw: q = dict(loc=(x, 0, 0.12 * abs(math.sin(t * 6.8))), rot=(0, r, yw + 12 * math.sin(t * 3.4)))
                    if blow: q["rot"] = (16 * min(1, t / 0.15), 0, yw)
                    if bump is not None and t >= bump: u = t - bump; q["loc"] = (x, 0, max(0, 0.55 * math.sin(min(1, u / 0.3) * math.pi)) if near else 0)
                    return q
                K.bake(e, body); K.bake(h, lambda t, ph=ph, near=near, s_=(1 if x > gx else -1): dict(rot=(5 * math.sin(t * 1.7 + ph), 0, (58 * -s_ if near and (bump is None or t > bump + 0.2) and not sw and gx < 900 else 14 * math.sin(t * 0.8 + ph)))))
            x -= 3.15; i += 1
    if sv is not None:                                                                       # sırası gelen koyun gişede zıplar
        e, h = W.sheep(11.2, 1.9, -62, 1.05, 2); K.bake(e, lambda t: dict(loc=(11.2, 1.9, 0.5 * abs(math.sin((t - sv) * 9)) * max(0, 1 - (t - sv) / 1.1) if t > sv else 0))); K.bake(h, lambda t: dict(rot=(8 * math.sin(t * 5), 0, 24 if t > sv + 0.6 else 0)))
    if a.get("booth") or gx > 2 or ln and ln[1] > 5:
        n = 4 if sv is not None else 3; W.img("sv", 17, -1.72, 9.9, 7.4, 3.77, "serving3", emit=1.0)
        if n == 4: e = Q.empty("s4"); W.img("sv4", 17, -1.66, 9.9, 7.4, 3.77, "serving4", 1, e, 1.0); K.show(e, sv)
    if a.get("sign") and a["sign"] != "loud": sign(K, "sign_" + a["sign"], t0=a.get("signat", -1.0) if a["sign"] != "loud" else -1.0, arm="Left Arm" if a["sign"] == "loud" else "Right Arm")
    if a.get("horn") is not None:
        e = Q.empty("hn"); o = Q.lathe("hc", [(0.10, 0), (0.16, 0.3), (0.26, 0.9), (0.62, 1.5), (0.58, 1.5), (0.22, 0.9), (0.08, 0.3)], P("#e5322d", 0.35, coat=0.4), e, 34); o.rotation_euler = (-math.pi / 2, 0, 0); q = Q.lathe("hr", [(0.60, 1.46), (0.68, 1.46), (0.68, 1.56), (0.60, 1.56)], P("#ffffff", 0.4), e, 34); q.rotation_euler = (-math.pi / 2, 0, 0); MS.onehand(K, e, "b", "Right Arm", (0.05, 0.10, 0.30), t0=a["horn"] - 0.15, rest=lambda t: HID)
    if a.get("ticket"): e = Q.empty("tk"); W.img("tki", 0, 0.01, 0, 1.0, 1.33, "ticket", 1, e, 0.45, 0.8); W.img("tkb", 0, -0.01, 0, 1.0, 1.33, "ticket", -1, e, 0.0, 0.8); MS.onehand(K, e, "g", "Right Arm", (-0.10, 0.30, 0.72), yaw=-8, tilt=-8)
    if a.get("pen"):
        B = Batch("cb"); B.box((16.1, 1.7, 3.30), (1.4, 1.7, 0.08), P("#7a4a26", 0.5)); B.box((16.1, 1.7, 3.36), (1.2, 1.5, 0.03), P("#fffdf2", 0.9)); fin(B, 0.02)


def st_jail(K):
    bowl(K, 3.3, -1.7, 1.63, 1.0)                                                            # balık da yanında
    e = phone_small("incall"); H = K.hands("g", "Right Arm", (0, 0, -1.0)); Y = MS.facing(K, "g"); K.bake(e, lambda t: dict(loc=H[int(round(t * K.fps)) + 1].to_translation() + MS.Vector((-0.10, 0.10, 0.28)), quat=MS.Euler((rad(-8), rad(-14), Y[int(round(t * K.fps)) + 1] + rad(74))).to_quaternion()))


def st_view(K): pass


def stage(ctx):
    K = T.Kit(ctx); LIVE.clear(); globals()["st_" + ctx["args"]["zone"]](K); [K.show(q, t) for q, t in LIVE]
