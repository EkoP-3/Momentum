"""Market malzemeleri: ürün dizileri, elde tutulan ürünler, araba, sepet, balık. +x ekranın solu, kamera +y tarafında."""
import math, os, random, sys
sys.path[:0] = [os.path.expanduser("~/town-story-engine/bounce/render")]
import bpy
import sets as S
import snack_kit as Q
from sets import Batch, emit_mat
from snack_kit import P, fin
rad = math.radians
# name: (kind, width, depth, height, edge colour)
PROD = dict(cereal=("box", 1.12, 0.42, 1.62, "#1766b0"), flour_gold=("bag", 1.0, 0.62, 1.35, "#f1e3c0"), flour_plain=("bag", 1.0, 0.62, 1.35, "#dedad0"), sprinkles=("jar", 0.62, 0.62, 0.95, "#e8407a"), sugar=("bag", 0.95, 0.6, 1.2, "#f3eef0"),
            can=("can", 0.68, 0.68, 0.86, ""), soup=("can", 0.6, 0.6, 0.8, ""), beans=("can", 0.6, 0.6, 0.8, ""), corn=("can", 0.6, 0.6, 0.8, ""), milk=("carton", 0.72, 0.72, 1.0, "#f4f6fa"), eggs=("box", 1.5, 0.62, 0.42, "#cfd8c0"), butter=("box", 0.95, 0.45, 0.42, "#ffe38a"),
            pasta=("box", 0.8, 0.34, 1.35, "#17406a"), cookies=("box", 0.95, 0.5, 1.2, "#e0c190"), tea=("box", 0.78, 0.5, 0.95, "#bcd8b8"), rice=("bag", 0.95, 0.55, 1.25, "#e8e0cc"), crackers=("box", 1.0, 0.45, 1.3, "#b93a1e"), oats=("jar", 0.8, 0.8, 1.2, "#8a5a2a"), tissue=("box", 1.1, 0.7, 0.8, "#a9c2e8"), mix=("box", 0.9, 0.4, 1.35, "#e8b22e"), bars=("box", 0.95, 0.4, 1.0, "#35562f"), soap=("box", 0.6, 0.4, 1.3, "#1f8797"),
            choc=("box", 0.55, 0.16, 0.30, "#4a2377"), gum=("box", 0.42, 0.14, 0.28, "#e0558a"))
_RUN = {}


def _uvmesh(name, vs, fs, uvs, mats, mi, parent=None, bevel=0.0):
    me = bpy.data.meshes.new(name); me.from_pydata(vs, [], fs); uv = me.uv_layers.new(name="UVMap"); k = 0
    for u in uvs:
        for q in u: uv.data[k].uv = q; k += 1
    for m in mats: me.materials.append(m)
    me.polygons.foreach_set("material_index", mi); me.update(); ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(ob); ob.parent = parent
    if bevel:
        md = ob.modifiers.new("b", "BEVEL"); md.width = bevel; md.segments = 2; md.limit_method = "ANGLE"
    return ob


def _add(acc, kind, w, d, h, M):
    """Append one product (origin bottom centre, label toward +y) through the placement M(x,y,z)."""
    vs, fs, uvs, mi = acc; o = len(vs); Z4 = [(0, 0)] * 4
    if kind in ("box", "bag", "carton"):
        x, y = w / 2, d / 2; tx, ty, tz = (x * 0.96, y * 0.30, h) if kind == "bag" else (x, y, h); mid = h * 0.80 if kind == "bag" else h
        R = [(-x, -y, 0), (x, -y, 0), (x, y, 0), (-x, y, 0), (-x, -y, mid), (x, -y, mid), (x, y, mid), (-x, y, mid)]
        F = [((0, 3, 2, 1), Z4, 1), ((3, 7, 6, 2), None, 0), ((1, 5, 4, 0), None, 0), ((0, 4, 7, 3), Z4, 1), ((2, 6, 5, 1), Z4, 1)]; vt = mid / h
        # the viewer at +y sees +x on the left: u runs from +x to -x
        fr, bk = [(1, 0), (1, vt), (0, vt), (0, 0)], [(1, 0), (1, vt), (0, vt), (0, 0)]; F[1] = (F[1][0], fr, 0); F[2] = (F[2][0], bk, 0)
        if kind == "bag":
            R += [(-tx, -ty, tz), (tx, -ty, tz), (tx, ty, tz), (-tx, ty, tz)]; F += [((7, 11, 10, 6), [(1, vt), (0.98, 1), (0.02, 1), (0, vt)], 0), ((5, 9, 8, 4), [(1, vt), (0.98, 1), (0.02, 1), (0, vt)], 0), ((4, 8, 11, 7), Z4, 1), ((6, 10, 9, 5), Z4, 1), ((8, 9, 10, 11), Z4, 1)]
        elif kind == "carton":
            R += [(-x, 0, h * 1.34), (x, 0, h * 1.34), (-x, 0, h * 1.50), (x, 0, h * 1.50)]; F += [((7, 8, 9, 6), Z4, 1), ((5, 9, 8, 4), Z4, 1), ((4, 8, 7), [(0, 0)] * 3, 1), ((6, 9, 5), [(0, 0)] * 3, 1), ((8, 10, 11, 9), Z4, 2), ((9, 11, 10, 8), Z4, 2)]
        else:
            F += [((4, 5, 6, 7), Z4, 1)]
    else:
        n, r = 18, w / 2; R, F = [], []; jar = kind == "jar"; body = h * (0.80 if jar else 1.0); prof = [(r * 0.95, 0), (r, 0.03), (r, body - 0.03), (r * 0.95, body)] + ([(r * 0.86, body), (r * 0.86, h), (0.02, h)] if jar else [(r * 0.86, body), (r * 0.84, body - 0.05), (0.02, body - 0.05)])
        for pr, pz in prof:
            for k in range(n): a = 2 * math.pi * k / n; R.append((pr * math.sin(a), pr * math.cos(a), pz))
        for i in range(len(prof) - 1):
            lab = i == 1
            for k in range(n):
                q = (k + 1) % n; u = lambda j: 0.5 + (j if j <= n / 2 else j) / n * (1 if not jar else 2.4) - 0.0   # noqa: E731
                if jar: u0, u1 = 0.5 - ((k + n // 2) % n - n // 2) / n * 2.2, 0.5 - ((k + n // 2) % n - n // 2 + 1) / n * 2.2
                else: u0, u1 = 0.25 - k / n, 0.25 - (k + 1) / n
                F.append(((i * n + k, (i + 1) * n + k, (i + 1) * n + q, i * n + q), [(u0, 0), (u0, 1), (u1, 1), (u1, 0)] if lab else Z4, 0 if lab else 1))
        F.append((tuple(reversed(range(n))), [(0, 0)] * n, 1))
    vs += [M(*p) for p in R]
    for f, u, m in F: fs.append(tuple(o + i for i in f)); uvs.append(u); mi.append(m)


def _mats(name):
    kind, *_, edge = PROD[name]; side = Q.STEEL() if kind == "can" else P(edge, 0.55); m = _RUN.setdefault("m_" + name, None)
    try: m and m.name
    except ReferenceError: m = None
    if m is None: m = _RUN["m_" + name] = Q.image_mat("mk_" + name, "mk_%s.png" % name, 0.42)
    return [m, side, P("#2a6fc4", 0.5)]


class Goods:
    """Collects shelf rows, one mesh per product."""
    def __init__(self): self.a = {}
    def put(self, name, x, y, z, yaw=0.0, s=1.0, lie=0.0):
        k, w, d, h, _ = PROD[name]; c, q = math.cos(rad(yaw)), math.sin(rad(yaw)); cl, sl = math.cos(rad(lie)), math.sin(rad(lie))
        def M(a, b, e):
            a, b, e = a * s, b * s, e * s; b, e = b * cl - e * sl, b * sl + e * cl; return (x + a * c - b * q, y + a * q + b * c, z + e)
        _add(self.a.setdefault(name, ([], [], [], [])), k, w, d, h, M)
    def row(self, name, x0, x1, yf, z, face=1, rng=None, holes=0.05, depth=2, gap=0.06):
        """Front row at yf facing +y (face=1) or -y; x0 < x1."""
        k, w, d, h, _ = PROD[name]; n = max(1, int((x1 - x0) / (w + gap))); st = (x1 - x0) / n
        for i in range(n):
            miss = rng and rng.random() < holes
            for r in range(depth):
                if miss and r == 0: continue
                self.put(name, x0 + st * (i + 0.5), yf - face * (d / 2 + 0.05 + r * (d + 0.05)), z, (0 if face > 0 else 180) + (rng.uniform(-4, 4) if rng else 0))
    def build(self):
        out = []
        for n, (v, f, u, m) in self.a.items(): out.append(_uvmesh("g_" + n, v, f, u, _mats(n), m, None, 0.0 if PROD[n][0] in ("can", "jar") else 0.025))
        for o in out:
            if PROD[o.name.split(".")[0][2:]][0] in ("can", "jar"):
                for p in o.data.polygons: p.use_smooth = True
                o.data.set_sharp_from_angle(angle=rad(40))
        self.a = {}; return out


def item(name, thin=False, parent=None, s=1.0, center=True):
    """One hero product on an empty; origin in its middle."""
    k, w, d, h, _ = PROD[name]; e = Q.empty("it_" + name, parent=parent); acc = ([], [], [], []); d = 0.12 if thin else d
    _add(acc, k, w, d, h, lambda a, b, c: (a * s, b * s, (c - (h / 2 if center else 0)) * s)); o = _uvmesh("i_" + name, *acc[:3], _mats(name), acc[3], e, 0.0 if k in ("can", "jar") else 0.03)
    if k in ("can", "jar"):
        for p in o.data.polygons: p.use_smooth = True
        o.data.set_sharp_from_angle(angle=rad(40))
    return e


def imgq(name, x, y, z, w, h, img, face=1, parent=None, emit=0.0, rough=0.5, rx=0.0):
    """Picture card standing at (x, y, z centre) facing +y or -y; rx leans it back."""
    c, q = math.cos(rad(rx)), math.sin(rad(rx)); f = face
    pts = [(x + f * a * w / 2, y - f * b * h / 2 * q, z + b * h / 2 * c) for a, b in ((1, -1), (-1, -1), (-1, 1), (1, 1))]
    return Q.quad(name, pts, Q.image_mat(name + "_m", "mk_%s.png" % img, rough, emit), parent)


def cart(color="#d8302f"):
    """Shopping cart: origin on the floor at the handle, basket toward +y (push along +y)."""
    e = Q.empty("cart"); B = Batch("cart"); m, r, k = P("#c3c8d0", 0.28, 0.9), P(color, 0.35, coat=0.4), P("#24262c", 0.6)
    L, W, z0, z1 = 3.9, 2.5, 1.55, 3.15
    for s in (-1, 1):
        for i in range(12): B.box((s * W / 2, 0.55 + i * (L - 0.6) / 11, (z0 + z1) / 2), (0.05, 0.05, z1 - z0), m)
        for z in (z0, z0 + 0.4, z0 + 0.8, z0 + 1.2, z1): B.box((s * W / 2, 0.45 + L / 2 - 0.2, z), (0.07, L - 0.5, 0.06), m)
        B.box((s * W / 2, 1.9, 0.62), (0.12, 3.0, 0.12), m); B.box((s * W / 2, 0.55, 1.15), (0.12, 0.12, 1.1), m); B.box((s * W / 2, 3.1, 1.1), (0.12, 0.12, 0.95), m); B.box((s * W / 2, 0.30, 3.35), (0.10, 0.7, 0.10), m)
    for y in (0.5, 0.45 + L - 0.45):
        for i in range(8): B.box((-W / 2 + i * W / 7, y, (z0 + z1) / 2), (0.05, 0.05, z1 - z0), m)
        for z in (z0, z0 + 0.8, z1): B.box((0, y, z), (W, 0.07, 0.06), m)
    for i in range(9): B.box((-W / 2 + i * W / 8, 0.45 + L / 2 - 0.2, z0), (0.05, L - 0.5, 0.05), m)
    B.box((0, 0.0, 3.5), (W + 0.25, 0.24, 0.24), r); B.box((0, 0.45 + L - 0.40, z1 - 0.35), (1.5, 0.06, 0.5), r); Q.adopt(fin(B, 0.015, 1), e)
    for s in (-1, 1):
        for y in (0.6, 3.2):
            w = Q.lathe("wheel", [(0, -0.09), (0.26, -0.09), (0.28, -0.05), (0.28, 0.05), (0.26, 0.09), (0, 0.09)], k, e, 20, (s * W / 2, y, 0.28)); w.rotation_euler = (0, math.pi / 2, 0)
    return e


def basket(color="#d8302f"):
    e = Q.empty("basket"); B = Batch("bsk"); m, k = P(color, 0.45, coat=0.3), P("#24262c", 0.5); w, d, h = 1.9, 1.25, 0.95
    B.box((0, 0, 0.05), (w * 0.9, d * 0.9, 0.08), m)
    for z in (0.12, 0.40, 0.68, h):
        for s in (-1, 1): B.box((0, s * d / 2, z), (w, 0.07, 0.13), m); B.box((s * w / 2, 0, z), (0.07, d, 0.13), m)
    for i in range(7):
        for s in (-1, 1): B.box((-w / 2 + i * w / 6, s * d / 2, h / 2), (0.08, 0.06, h), m)
    for i in range(5):
        for s in (-1, 1): B.box((s * w / 2, -d / 2 + i * d / 4, h / 2), (0.06, 0.08, h), m)
    for s in (-1, 1): B.box((s * w * 0.44, 0, h + 0.38), (0.09, 0.09, 0.8), k)
    B.box((0, 0, h + 0.78), (w * 0.92, 0.11, 0.11), k); Q.adopt(fin(B, 0.02, 1), e); return e


def fish():
    """Singing fish on a wooden plaque, faces +y; e['tail'], e['head'], e['jaw'] are pivots."""
    e = Q.empty("fish"); w = Q.grain("fw", "#7a4a26", "#9a6436", "x", 0.35, 0.4); pl = Q.lathe("plaque", [(0, 0), (1.0, 0), (1.06, 0.05), (1.06, 0.16), (0.95, 0.24), (0, 0.24)], w, e, 48); pl.rotation_euler = (-math.pi / 2, 0, 0); pl.scale = (1.45, 0.92, 1); pl.location = (0, -0.24, 0)
    b1, b2, fn, wh = P("#3fa66b", 0.28, coat=0.6), P("#f3d98a", 0.35, coat=0.4), P("#e8642f", 0.4), P("#ffffff", 0.2, coat=0.8)
    def blob(n, loc, sc, m, par):
        o = Q.lathe(n, [(math.sin(math.pi * i / 16), -math.cos(math.pi * i / 16)) for i in range(17)], m, par, 28, loc); o.scale = sc; return o
    blob("body", (0.05, 0.28, 0), (0.62, 0.30, 0.42), b1, e); blob("belly", (0.05, 0.31, -0.10), (0.56, 0.29, 0.34), b2, e)
    h = Q.empty("fhead", (0.50, 0.28, 0), e); blob("fh", (0.26, 0.04, 0.06), (0.46, 0.31, 0.38), b1, h); j = Q.empty("fjaw", (0.32, 0.05, -0.10), h); blob("fj", (0.24, 0.02, -0.05), (0.32, 0.24, 0.14), b2, j); blob("fmouth", (0.42, 0.06, -0.06), (0.22, 0.20, 0.08), P("#7a1f2b", 0.6), h)
    blob("eye", (0.34, 0.30, 0.22), (0.15, 0.10, 0.15), wh, h); blob("pup", (0.38, 0.375, 0.23), (0.075, 0.05, 0.075), P("#14151a", 0.1), h)
    t = Q.empty("ftail", (-0.48, 0.28, 0), e); blob("ft", (-0.22, 0, 0), (0.36, 0.20, 0.24), b1, t)
    for s in (-1, 1): o = S.box("fin", (-0.66, 0, s * 0.20), (0.46, 0.09, 0.24), fn, bevel=0.04); o.rotation_euler = (0, rad(s * 34), 0); o.parent = t
    o = S.box("dors", (0.0, 0.30, 0.44), (0.62, 0.09, 0.26), fn, bevel=0.05); o.rotation_euler = (0, rad(8), 0); o.parent = e
    o = S.box("pect", (0.12, 0.58, -0.10), (0.34, 0.07, 0.18), fn, bevel=0.04); o.rotation_euler = (0, rad(-28), 0); o.parent = e
    bt = Q.lathe("btn", [(0, 0), (0.12, 0), (0.12, 0.05), (0, 0.07)], P("#d8302f", 0.3), e, 20, (0, 0.0, -0.72)); bt.rotation_euler = (-math.pi / 2, 0, 0); return e, h, j, t


def ribbon(name, pts, w, img, x=0.0):
    """Paper strip following (y, z) points, printed side toward +y; the top of the picture is at the first point."""
    vs, fs, uvs = [], [], []; L = [0.0]
    for a, b in zip(pts, pts[1:]): L.append(L[-1] + math.dist(a, b))
    for y, z in pts: vs += [(x + w / 2, y, z), (x - w / 2, y, z)]
    for i in range(len(pts) - 1):
        a, b = 1 - L[i] / L[-1], 1 - L[i + 1] / L[-1]; fs.append((2 * i + 2, 2 * i + 3, 2 * i + 1, 2 * i)); uvs.append([(0, b), (1, b), (1, a), (0, a)])
    m = Q.image_mat(name + "_m", "mk_%s.png" % img, 0.8); o = _uvmesh(name, vs, fs, uvs, [m], [0] * len(fs))
    for p in o.data.polygons: p.use_smooth = True
    return o
