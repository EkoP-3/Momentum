"""Aile salonu: kamera +y'den bakar, koltuk y=-1.6'da, arkasında açılır pencere, önünde halı ve pastalı sehpa."""
import math, os, random, sys
import bpy
sys.path[:0] = [os.path.expanduser("~/town-story-engine/bounce/render")]
import sets as S, snack_kit as Q, snack_rooms as R
from sets import Batch, emit_mat
from snack_kit import P, fin
rad = math.radians; YB, H = -5.2, 13.0; WX0, WX1, WZ0, WZ1 = -2.7, 2.7, 3.5, 9.0


def wq(x0, x1, z0, z1, tile=3.4):
    o = Q.quad("wp", [(x1, YB, z0), (x0, YB, z0), (x0, YB, z1), (x1, YB, z1)], R.wallpaper("gp_wall", "#7fa39b", "#88aca3", 0.9)); return o


def flat(name, x, y, z, w, h, m, parent=None): return Q.quad(name, [(x + w / 2, y, z - h / 2), (x - w / 2, y, z - h / 2), (x - w / 2, y, z + h / 2), (x + w / 2, y, z + h / 2)], m, parent)


def wall():
    wq(-13, WX0, 2.5, H); wq(WX1, 13, 2.5, H); wq(WX0, WX1, WZ1, H); wq(WX0, WX1, 2.5, WZ0); c, c2, c3 = P("#e9dfc8", 0.55), P("#ddd0b4", 0.6), P("#f3ead6", 0.5); B = Batch("wn"); B.box((0, YB - 0.1, 1.25), (26, 0.24, 2.5), c)
    for i in range(-7, 8): B.box((i * 1.75, YB + 0.05, 1.42), (1.36, 0.06, 1.55), c2); B.box((i * 1.75, YB + 0.09, 1.42), (1.10, 0.06, 1.26), c3)
    B.box((0, YB + 0.10, 0.28), (26, 0.20, 0.56), c3); B.box((0, YB + 0.12, 2.55), (26, 0.26, 0.16), c3); B.box((0, YB + 0.18, H - 0.18), (26, 0.36, 0.36), c3)
    for s in (-1, 1): B.box((s * (WX1 + 0.2), YB + 0.10, (WZ0 + WZ1) / 2), (0.4, 0.44, WZ1 - WZ0 + 0.8), c3); B.box((s * WX1, YB - 0.35, (WZ0 + WZ1) / 2), (0.12, 0.9, WZ1 - WZ0), c2)
    B.box((0, YB + 0.12, WZ1 + 0.2), (WX1 * 2 + 1.1, 0.5, 0.42), c3); B.box((0, YB + 0.20, WZ0 - 0.1), (WX1 * 2 + 1.1, 0.7, 0.24), c3); B.box((0, YB - 0.35, WZ0), (WX1 * 2, 0.9, 0.12), c2); B.box((0, YB - 0.35, WZ1), (WX1 * 2, 0.9, 0.12), c2)
    fin(B, 0.03)
    for s in (-1, 1): L = Batch("hs%d" % s); L.box((s * 12.3, 7, H / 2), (0.4, 25, H), P("#7fa39b", 0.9)); L.box((s * 12.05, 7, 1.25), (0.1, 25, 2.5), c); L.box((s * 12.0, 7, 2.55), (0.2, 25, 0.16), c3); S.cutaway(L.build(), (s * 12, 5, 5), (-s, 0, 0))
    front()
    ct = Batch("cur"); a, b = P("#d9a441", 0.95), P("#c99433", 0.95)
    for s in (-1, 1):
        for k in range(6): ct.box((s * (WX1 + 1.15 - 0.26 * k), YB + 0.50 + 0.10 * (k % 2), 5.5), (0.30, 0.24, 8.0), a if k % 2 else b)
        ct.box((s * (WX1 + 0.5), YB + 0.6, 4.1), (1.75, 0.46, 0.22), P("#a9772a", 0.9))
    ct.box((0, YB + 0.55, 9.6), (8.6, 0.15, 0.15), P("#5d3a20", 0.4)); fin(ct, 0.06)


def front():
    """Tavan ve makinenin arkasındaki duvar: kapı, raf, çerçeveler."""
    Q.quad("ceil", [(-13, YB - 1, H), (13, YB - 1, H), (13, 19, H), (-13, 19, H)], P("#efe7d6", 0.95)); y = 18.6; o = Q.quad("wf", [(-13, y, 2.5), (13, y, 2.5), (13, y, H), (-13, y, H)], R.wallpaper("gp_wall", "#7fa39b", "#88aca3", 0.9))
    B = Batch("fw"); c, c3, w = P("#e9dfc8", 0.55), P("#f3ead6", 0.5), P("#8a5a34", 0.45, coat=0.2); B.box((0, y, 1.25), (26, 0.24, 2.5), c); B.box((0, y - 0.14, 2.55), (26, 0.26, 0.16), c3); B.box((0, y - 0.12, 0.28), (26, 0.2, 0.56), c3)
    for s in (-1, 1): B.box((-3.6 + s * 2.0, y - 0.2, 3.9), (0.42, 0.34, 7.8), c3)
    B.box((-3.6, y - 0.2, 7.9), (4.9, 0.4, 0.46), c3); B.box((-3.6, y - 0.14, 3.8), (3.6, 0.2, 7.6), w); [B.box((-3.6 + a * 0.85, y - 0.27, z), (1.25, 0.08, h), P("#9a683e", 0.42, coat=0.2)) for a in (-1, 1) for z, h in ((2.0, 2.6), (5.4, 3.2))]; B.box((-2.1, y - 0.34, 3.6), (0.2, 0.2, 0.2), P("#c9a24a", 0.3, 0.9))
    for x, z, a, b, col in ((2.6, 7.0, 2.0, 2.5, "#e4b36a"), (5.2, 7.5, 1.9, 1.5, "#8fb0c9"), (5.0, 5.3, 1.5, 1.8, "#c98f7c"), (8.0, 6.6, 2.2, 1.7, "#a3b98a")): B.box((x, y - 0.12, z), (a, 0.16, b), P("#6b4226", 0.4)); B.box((x, y - 0.2, z), (a - 0.3, 0.05, b - 0.3), P("#f6efe0", 0.9)); B.box((x, y - 0.23, z), (a - 0.7, 0.04, b - 0.7), P(col, 0.9))
    B.box((4.4, y - 0.8, 1.5), (5.4, 1.4, 3.0), w); B.box((4.4, y - 0.8, 3.06), (5.7, 1.55, 0.14), P("#9a6a3f", 0.35, coat=0.3)); [B.box((3.1 + 2.6 * i, y - 1.53, 1.5), (2.4, 0.06, 2.5), P("#9a683e", 0.42)) for i in range(2)]; fin(B, 0.03)


def sash(z, h=3.85):
    """Hareketli pencere kanadı: kendi merkezinde, z = alt kenar."""
    e = Q.empty("sash", (0, YB - 0.28, z)); B = Batch("sh"); m = P("#f3ead6", 0.5); w = WX1 * 2 - 0.1
    for s in (-1, 1): B.box((s * (w / 2 - 0.12), 0, h / 2), (0.24, 0.2, h), m)
    for zz in (0.12, h - 0.12): B.box((0, 0, zz), (w, 0.2, 0.24), m)
    Q.adopt(fin(B, 0.03), e); return e


def sofa():
    B = Batch("sofa"); m, m2, k = P("#b5533c", 0.95), P("#c4634a", 0.95), P("#4a2f1c", 0.5); y = -1.6
    B.box((0, y, 0.62), (6.2, 2.4, 0.74), m); B.box((0, y - 1.15, 1.85), (6.2, 0.62, 2.9), m)
    for s in (-1, 1): B.box((s * 3.35, y, 1.15), (0.66, 2.5, 1.85), m); B.box((s * 1.45, y + 0.15, 1.12), (2.8, 2.2, 0.36), m2); B.box((s * 1.45, y - 0.72, 2.2), (2.75, 0.42, 1.9), m2)
    fin(B, 0.16, 4); F = Batch("sf"); [F.box((a * 2.8, y + b * 0.9, 0.13), (0.24, 0.24, 0.26), k) for a in (-1, 1) for b in (-1, 1)]; fin(F, 0.02)


def decor():
    for x, z, w, h, pic in ((5.3, 7.0, 2.2, 1.7, "#e4b36a"), (7.7, 6.2, 1.6, 2.1, "#8fb0c9"), (-5.4, 6.6, 1.7, 2.2, "#c98f7c"), (-7.8, 7.1, 2.1, 1.6, "#a3b98a")):
        B = Batch("fr"); B.box((x, YB + 0.08, z), (w, 0.16, h), P("#6b4226", 0.4, coat=0.2)); B.box((x, YB + 0.15, z), (w - 0.3, 0.06, h - 0.3), P("#f6efe0", 0.9)); B.box((x, YB + 0.18, z), (w - 0.7, 0.04, h - 0.7), P(pic, 0.9)); fin(B, 0.02)
        for i, c in enumerate(("#f2c9a1", "#e0a97c")): o = S.box("fh", (x + (i - 0.5) * w * 0.26, YB + 0.21, z - 0.05), (w * 0.17, 0.03, w * 0.17), P(c, 0.8), bevel=0.02); o = S.box("fb", (x + (i - 0.5) * w * 0.26, YB + 0.21, z - 0.05 - w * 0.17), (w * 0.22, 0.03, w * 0.16), P(("#3d5f70", "#8f4f47")[i], 0.8), bevel=0.02)
    # yan sehpalar, lamba, bitki
    for s in (-1, 1):
        B = Batch("st"); w = P("#8a5a34", 0.4, coat=0.25); B.box((s * 5.7, -2.4, 1.95), (1.7, 1.7, 0.14), w); [B.box((s * 5.7 + a * 0.68, -2.4 + b * 0.68, 0.95), (0.14, 0.14, 1.9), w) for a in (-1, 1) for b in (-1, 1)]; B.box((s * 5.7, -2.4, 0.6), (1.5, 1.5, 0.1), w); fin(B, 0.02)
    Q.lathe("lb", [(0, 0), (0.34, 0), (0.36, 0.08), (0.20, 0.20), (0.32, 0.55), (0.22, 0.90), (0.05, 1.0), (0.05, 1.25), (0, 1.25)], P("#e9dfc8", 0.3, coat=0.5), None, 30, (5.7, -2.4, 2.02)); Q.lathe("ls", [(0.78, 1.1), (0.48, 1.95)], emit_mat("shade", "#ffe0ad", 0.95), None, 30, (5.7, -2.4, 2.02))
    Q.lathe("pt", [(0, 0), (0.34, 0), (0.44, 0.55), (0.36, 0.55), (0, 0.48)], P("#d9cdb4", 0.5), None, 30, (-5.7, -2.4, 2.02)); R_ = random.Random(3); g = [P(c, 0.7) for c in ("#3f8a52", "#57a365", "#347545")]
    for i in range(18): a = i * 2.4; t = R_.uniform(20, 62); L = R_.uniform(0.9, 1.5); e = Q.empty("lf", (-5.7, -2.4, 2.5)); e.rotation_euler = (0, rad(t), a); o = S.box("l", (0, 0, L / 2), (0.05, 0.26, L), g[i % 3], bevel=0.02); o.parent = e
    # doğum günü flamaları
    cs = ["#e0524d", "#f2b53a", "#4f8fd6", "#57a365", "#c76bb0"]; n = 15
    for i in range(n): u = i / (n - 1); x = -6.3 + 12.6 * u; z = 11.2 - 1.3 * math.sin(math.pi * u); me = bpy.data.meshes.new("flag"); me.from_pydata([(x - 0.33, YB + 0.5, z), (x + 0.33, YB + 0.5, z), (x, YB + 0.5, z - 0.78)], [], [(0, 1, 2)]); me.materials.append(P(cs[i % 5], 0.8)); bpy.context.scene.collection.objects.link(bpy.data.objects.new("flag", me))
    for i in range(40): u = i / 40; x = -6.3 + 12.6 * u; z = 11.2 - 1.3 * math.sin(math.pi * u); S.box("str", (x + 0.16, YB + 0.5, z), (0.36, 0.03, 0.04), P("#f6efe0", 0.8), bevel=0)


def rug():
    e = Q.empty("rug"); B = Batch("rg")
    for k, (c, d) in enumerate((("#3d5f70", 0), ("#f0e4c8", 0.5), ("#d98a4b", 0.8), ("#3d5f70", 1.5))): B.box((0, 0, 0.03 + 0.012 * k), (5.2 - d, 4.6 - d, 0.05), P(c, 0.97))
    for i in range(18): [B.box((-2.45 + i * 0.288, s * 2.42, 0.03), (0.10, 0.3, 0.03), P("#f0e4c8", 0.97)) for s in (-1, 1)]
    Q.adopt(B.build(shadows=False) if not isinstance(B.build, list) else [], e) if False else None; o = fin(B, 0.01, 1); Q.adopt(o, e); return e


def table(x=0.0, y=1.75):
    e = Q.empty("ctable", (x, y, 0)); B = Batch("ct"); w = P("#8a5a34", 0.4, coat=0.25); B.box((0, 0, 1.28), (2.9, 1.6, 0.15), w); [B.box((a * 1.25, b * 0.62, 0.62), (0.16, 0.16, 1.24), w) for a in (-1, 1) for b in (-1, 1)]; Q.adopt(fin(B, 0.03), e); return e


def cake():
    """Üç katlı krema pasta, tabanı z=0."""
    e = Q.empty("cake"); cr, pk = P("#fff4e2", 0.55), P("#f08fa6", 0.5); Q.lathe("plate", [(0, 0), (0.98, 0), (1.05, 0.07), (0, 0.06)], P("#e8eef2", 0.2, coat=0.6), e, 40)
    for r, z, h, m in ((0.84, 0.07, 0.46, pk), (0.60, 0.53, 0.42, cr), (0.38, 0.95, 0.36, pk)):
        Q.lathe("lay", [(0, z), (r, z), (r + 0.02, z + 0.05), (r, z + h - 0.06), (r - 0.06, z + h), (0, z + h)], m, e, 40); t = cr if m is pk else pk; n = int(r * 17)
        for i in range(n): a = 2 * math.pi * i / n; blob("dr", (r * math.cos(a), r * math.sin(a), z + h - 0.07), (0.085, 0.085, 0.12 + 0.05 * (i % 2)), t, e)
    for i in range(3): a = 2.1 * i; x, y = 0.18 * math.cos(a), 0.18 * math.sin(a); o = S.box("cd", (x, y, 1.47), (0.07, 0.07, 0.34), P(("#4f8fd6", "#f2b53a", "#57a365")[i], 0.5), bevel=0.01); o.parent = e; blob("fl", (x, y, 1.72), (0.05, 0.05, 0.10), emit_mat("flame", "#ffb52e", 2.2), e)
    return e


def blob(name, loc, sc, m, par=None, seg=14):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=1, location=(0, 0, 0)); o = bpy.context.object; o.name = name; o.data.materials.append(m); o.location = loc; o.scale = sc
    for f in o.data.polygons: f.use_smooth = True
    if par: o.parent = par
    return o


def tripod(x=0.0, y=11.0):
    """Üç ayaklı fotoğraf makinesi. Mercek -y'ye (aileye) bakar; üstünde kırmızı düğme, arkada ekran."""
    e = Q.empty("tripod", (x, y, 0)); k, g = P("#23252c", 0.4, 0.2), P("#8b929e", 0.3, 0.8)
    for i in range(3):
        a = rad(90 + 120 * i); v = Q.empty("lg", (0, 0, 3.15), e); v.rotation_euler = (0, rad(18), a + math.pi); o = S.box("leg", (0, 0, -1.62), (0.14, 0.14, 3.3), k, bevel=0.02); o.parent = v; o = S.box("lj", (0, 0, -1.5), (0.20, 0.20, 0.3), g, bevel=0.02); o.parent = v
    c = Q.empty("cambody", (0, 0, 3.62), e); B = Batch("cb"); B.box((0, 0, -0.42), (0.28, 0.28, 0.5), g); B.box((0, 0, 0.18), (1.55, 0.62, 1.0), k); B.box((0, 0, 0.78), (0.62, 0.55, 0.30), k); B.box((0.02, 0, 0.18), (1.57, 0.64, 0.42), P("#8f3a33", 0.8)); B.box((-0.55, 0.0, 0.72), (0.36, 0.36, 0.12), g); Q.adopt(fin(B, 0.05, 3), c)
    L = Q.lathe("lens", [(0, 0), (0.44, 0), (0.44, 0.34), (0.38, 0.36), (0.38, 0.62), (0.31, 0.62), (0.28, 0.44), (0, 0.44)], P("#15171c", 0.25, 0.3, coat=0.6), c, 40); L.location = (0, -0.3, 0.18); L.rotation_euler = (rad(90), 0, 0); G = Q.lathe("gl", [(0, 0), (0.28, 0)], P("#3b5f9a", 0.05, 0.2, coat=1.0), c, 30); G.location = (0, -0.76, 0.18); G.rotation_euler = (rad(90), 0, 0)
    e.scale = (0.78,) * 3; bt = Q.lathe("btn", [(0, 0), (0.14, 0), (0.14, 0.09), (0.10, 0.13), (0, 0.14)], P("#e5322d", 0.25, coat=0.6), c, 24); bt.location = (-0.55, 0, 0.78); return e, c, bt


def build(rng, lk):
    R.floor_planks("fp", -13, 13, -5.4, 19, [("#a87b4e", "#b88a5b"), ("#9f7246", "#b08253"), ("#ae8153", "#bd9061")]); wall(); sofa(); decor()
    m = Q.image_mat("view", "sc_view_home_day.png", 0.9, 0.85); flat("vw", 1.5, -18, 7.0, 44, 22, m); flat("vs", 0, -19, 20, 90, 60, emit_mat("sky", "#a9cfe6", 0.9))
    Q.aim(Q.lamp_light("key", "AREA", (5.5, 12.5, 10.5), "#fff0dc", 1500, (6, 5)), (0, 0, 2.6)); Q.aim(Q.lamp_light("fill", "AREA", (-9, 10, 8), "#cfdcf2", 640, (8, 6), shadow=False), (0, 0, 2.6)); Q.aim(Q.lamp_light("rim", "AREA", (0, -4.6, 9.5), "#e4f0ff", 420, (5, 2), shadow=False), (0, 2, 2.6)); Q.aim(Q.lamp_light("back", "AREA", (2, 2, 10.5), "#ffe9cb", 560, (7, 5), shadow=False), (0, 11, 3))
