"""Eklemli kuklalar (Kubo, Mozz), dalgalanan pelerin, efekt ve kamera. Hepsi dünya uzayında kare kare pişirilir.
Birim motorla aynı: Kubo 5 boy, yaw 0 = +y (kamera), +x = ekranın solu, yaw 90 = ekranın sağına bakar."""
import math, os, random, sys
HERE = os.path.dirname(os.path.realpath(__file__)); sys.path[:0] = [HERE, os.path.expanduser("~/town-story-engine/bounce/render")]
import bpy
import snack_stage as T, snack_kit as Q, sets as S
from PIL import Image
from snack_stage import Vector, Matrix, Euler, Quaternion, emit_mat, rad, sm
from snack_kit import P
V = Vector


# ------------------------------------------------------------------ pose tracks
def ease(u, e):
    u = max(0.0, min(1.0, u))
    if e == "o": return 1 - (1 - u) ** 3
    if e == "i": return u ** 3
    if e == "l": return u
    if e == "b": c = 1.9; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2
    if e == "h": return 0.0 if u < 1 else 1.0
    return u * u * (3 - 2 * u)


class Track:
    """keys: [(t, {channel: value}, ease)]. Each channel only moves between the keys that name it."""
    def __init__(self, base, keys):
        self.b, self.c = base, {}
        for k in sorted(keys, key=lambda k: k[0]):
            for n, v in k[1].items(): assert n in base, n; self.c.setdefault(n, []).append((k[0], V(v) if isinstance(v, (tuple, list)) else v, k[2] if len(k) > 2 else "s"))
    def __call__(self, t):
        d = {n: (V(v) if isinstance(v, tuple) else v) for n, v in self.b.items()}
        for n, ks in self.c.items():
            if t <= ks[0][0]: d[n] = ks[0][1]; continue
            d[n] = ks[-1][1]
            for a, b in zip(ks, ks[1:]):
                if t < b[0]: d[n] = a[1] + (b[1] - a[1]) * ease((t - a[0]) / (b[0] - a[0]), b[2]); break
        return d


def val(*K):                                                                # val((t, v[, ease]), ...) -> f(t)
    tr = Track({"v": K[0][1]}, [(k[0], {"v": k[1]}) + tuple(k[2:]) for k in K]); return lambda t: tr(t)["v"]


R3 = lambda x=0, y=0, z=0: Euler((rad(x), rad(y), rad(z))).to_matrix().to_4x4()  # noqa: E731
TR = Matrix.Translation


def frame(a, b, fwd):
    """Bone matrix at a, its -z axis to b, its y axis near fwd."""
    z = (a - b).normalized(); y = fwd - z * fwd.dot(z); y = y.normalized() if y.length > 1e-4 else z.orthogonal(); x = y.cross(z); m = Matrix((x, y, z)).transposed().to_4x4(); m.translation = a; return m


def ik(a, h, l1, l2, pole):
    d = h - a; D = max(0.12, min(l1 + l2 - 0.02, d.length)); n = d.normalized() if d.length > 1e-5 else V((0, 0, -1)); h = a + n * D
    c = (l1 * l1 + D * D - l2 * l2) / (2 * l1 * D); p = pole - n * pole.dot(n); p = p.normalized() if p.length > 1e-4 else n.orthogonal().normalized(); return a + n * (l1 * c) + p * (l1 * math.sqrt(max(0, 1 - c * c))), h


def bakeM(K, ob, ms, sc=1.0):
    def fn(t): l, q, s = ms[int(round(t * K.fps))].decompose(); k = sc if isinstance(sc, (int, float)) else sc(t); return dict(loc=l, quat=q, scale=(s.x * k, s.y * k, s.z * k))
    K.bake(ob, fn)


def rbox(name, loc, size, m, parent, bevel=0.1):
    o = S.box(name, loc, size, m, bevel=0); o.parent = parent; b = min(bevel, min(size) * 0.49); md = o.modifiers.new("bv", "BEVEL"); md.width = b; md.segments = 5 if b > 0.05 else 2; md.limit_method = "NONE"; md.harden_normals = True; [setattr(p, "use_smooth", True) for p in o.data.polygons]; return o


def ball(name, r, m, parent, loc=(0, 0, 0), sc=(1, 1, 1), n=18):
    o = Q.lathe(name, [(math.sin(math.pi * i / 12), -math.cos(math.pi * i / 12)) for i in range(13)], m, parent, n, loc); o.scale = [r * s for s in sc]; return o


def capsule(name, r0, r1, L, m, parent): return Q.lathe(name, [(0, 0.0)] + [(r0 * math.sin(a), r0 * math.cos(a)) for a in (0.5, 1.1, 1.57)] + [(r1 * math.sin(a), -L + r1 * math.cos(a)) for a in (1.57, 2.0, 2.6)] + [(0, -L - r1)], m, parent, 18)


# ------------------------------------------------------------------ Kubo
KB = dict(p=(0, 0, 0), yaw=0.0, pit=0.0, rol=0.0, hip=(0, 0, 0), sq=0.0, tp=0.0, tr=0.0, tw=0.0, hn=0.0, ht=0.0, hl=0.0, hq=0.0, hoff=(0, 0, 0), lh=(-1.72, 0.25, -1.25), rh=(1.72, 0.25, -1.25), lr=(0, 0, 0), rr=(0, 0, 0), lf=(-0.52, 0, 0), rf=(0.52, 0, 0), lfp=0.0, rfp=0.0, fl=0.35, fr=0.35, el=(-0.7, -1.0, -0.6), er=(0.7, -1.0, -0.6), kn=(0, 1, 0.1))
SKIN, CREAM, WINE, PANT = "#f0b98d", "#eadfca", "#8a1f36", "#2a2c3a"


class Kubo:
    """lh/rh: hand targets in chest space (x: + is his right = screen left). lf/rf: soles in root space. pit/rol turn the whole body about the hips."""
    HIP, LEGS, ARMS = 1.95, (0.92, 0.88), (0.92, 0.86)

    def __init__(self, K, keys, faces, mitts=1e9, helmet=1e9, blink=(), print_=None, scale=None, name="k", cols=None, fw=57, av="kubo_k"):
        self.K = K; self.name, self.fw = name, fw; self.tr = Track(KB, keys); rig = K.c["rigs"][name]; sc = K.c["scene"]; sc.frame_set(1); bpy.context.view_layer.update(); self.o = {}
        keep = {}; col = rig["collection"]; joints = rig["joints"]
        for ob in list(col.objects):
            if ob.type != "MESH": continue
            p = ob; part = None
            while p is not None and part is None: part = next((n for n, q in rig["parts"].items() if q == p), None) or next((n for n, q in joints.items() if q == p), None); p = p.parent
            keep.setdefault(part, []).append((ob, ob.matrix_world.copy()))
        r0 = rig["root"].matrix_world.translation.copy(); self.bones = {}; B = lambda n: self.bones.setdefault(n, Q.empty(name + "_" + n))  # noqa: E731
        for part, obs in keep.items():
            for ob, mw in obs:
                if part in ("Torso", "Head"):
                    o2 = ob.copy(); o2.data = ob.data.copy(); o2.animation_data_clear(); sc.collection.objects.link(o2); o2.parent = B("chest" if part == "Torso" else "head"); o2.matrix_parent_inverse = Matrix(); o2.matrix_basis = TR(-(r0 + V((0, 0, 3 if part == "Torso" else 4)))) @ mw; o2.hide_render = False
                    if ob == rig["parts"].get("Head"): o2.data.materials.clear(); o2.data.materials.append(P(cols[0] if cols else SKIN, 0.55, coat=0.12)); [setattr(p, "material_index", 0) for p in o2.data.polygons]
                col.objects.unlink(ob); ob.hide_render = True
                if not ob.users_collection: sc.collection.objects.link(ob)
                ob.location = (0, 0, -60); ob.animation_data_clear(); ob.hide_render = True
        C = cols or (SKIN, CREAM, WINE, PANT, "#f4efe4"); skin, cream, wine, pant, sock = P(C[0], 0.55, coat=0.12), P(C[1], 0.85), P(C[2], 0.75), P(C[3], 0.85), P(C[4], 0.95); self.mitt, self.bare = {}, {}
        for s, x in (("l", -1), ("r", 1)):
            a = B(s + "ua"); ball("sh", 0.42, cream, a, (0, 0, 0), (1, 1, 1)); rbox("ua", (0, 0, -0.44), (0.75, 0.75, 0.92), cream, a, 0.16); rbox("uas", (x * 0.38, 0, -0.44), (0.03, 0.22, 0.90), wine, a, 0.01)
            f = B(s + "fa"); ball("elb", 0.36, P("#cfc3ad", 0.9) if not cols else cream, f); rbox("fa", (0, 0, -0.44), (0.69, 0.69, 0.74), cream, f, 0.14); rbox("cuf", (0, 0, -0.80), (0.75, 0.75, 0.16), wine, f, 0.06); rbox("cuf2", (0, 0, -0.80), (0.77, 0.77, 0.045), cream, f, 0.01)
            h = B(s + "h"); g = self.bare[s] = Q.empty(name + "bare" + s, parent=h); rbox("palm", (0, 0, -0.24), (0.30, 0.56, 0.44), skin, g, 0.10); fg = []
            for i in range(3): e = Q.empty("fg", (0, -0.185 + i * 0.185, -0.44), g); rbox("f1", (0, 0, -0.11), (0.21, 0.165, 0.24), skin, e, 0.065); e2 = Q.empty("fg2", (0, 0, -0.22), e); rbox("f2", (0, 0, -0.08), (0.195, 0.155, 0.20), skin, e2, 0.065); fg.append((e, e2))
            th = Q.empty("th", (0, 0.27, -0.14), g); rbox("t1", (0, 0.05, -0.13), (0.19, 0.17, 0.32), skin, th, 0.07); self.o[s + "fg"] = (fg, th, x)
            m = self.mitt[s] = Q.empty(name + "mitt" + s, parent=h); red, qu = P("#d8342b", 0.9), P("#b0241f", 0.9); rbox("m0", (0, 0, -0.36), (0.56, 0.84, 0.80), red, m, 0.22); rbox("m1", (0, 0.42, -0.20), (0.42, 0.34, 0.46), red, m, 0.15); rbox("m2", (0, 0, 0.10), (0.66, 0.92, 0.24), P("#fff2d8", 0.95), m, 0.09)
            for i in (-1, 1): rbox("mq", (x * 0.27, 0.20 * i, -0.36), (0.05, 0.035, 0.6), qu, m, 0.01)
            u = B(s + "th"); ball("hp", 0.45, pant, u); rbox("thi", (0, 0, -0.44), (0.86, 0.86, 0.92), pant, u, 0.16)
            n = B(s + "sh"); ball("kne", 0.41, P("#232532", 0.9) if not cols else pant, n); rbox("shi", (0, 0, -0.38), (0.78, 0.78, 0.74), pant, n, 0.14)
            t = B(s + "f"); rbox("ft", (0, 0.17, 0.02), (0.74, 1.14, 0.44), sock, t, 0.17); rbox("ank", (0, -0.10, 0.26), (0.64, 0.64, 0.34), sock, t, 0.12); [rbox("str", (0, -0.10, 0.30 + 0.09 * i), (0.665, 0.665, 0.045), wine, t, 0.01) for i in (0, 1)]
        if cols:                                                            # fluffy robe: lapels and belt over the jumper mesh
            for o in self.bones["chest"].children: o.data.materials.clear(); o.data.materials.append(cream); [setattr(p, "material_index", 0) for p in o.data.polygons]
            for x in (-1, 1): q = rbox("lap", (x * .30, .60, .22), (.26, .10, 1.55), sock, self.bones["chest"], .05); q.rotation_euler = (0, rad(x * 20), 0)
            rbox("vn", (0, .57, .62), (.62, .06, .70), P("#fff6ee", .9), self.bones["chest"], .03); rbox("belt", (0, 0, -.72), (2.2, 1.2, .24), wine, self.bones["chest"], .08); rbox("bow", (.2, .64, -.72), (.42, .12, .3), wine, self.bones["chest"], .06)
        ball("pel", 0.60, pant, B("pelvis"), (0, 0, 0.0), (1.45, 0.80, 0.62)); self._solve(scale)
        for s in "lr":
            fg, th, x = self.o[s + "fg"]
            for i, (e, e2) in enumerate(fg): K.bake(e, lambda t, i=i: dict(rot=(0, -x * self.tr(t)["f" + s] * 88 * (1 if self.tr(t)["f" + s] >= 0 else 0.3), 0) if False else (0, x * self.tr(t)["f" + s] * 88, 0))); K.bake(e2, lambda t: dict(rot=(0, x * max(0, self.tr(t)["f" + s]) * 92, 0)))
            K.bake(th, lambda t: dict(rot=(38 - 30 * self.tr(t)["f" + s], x * self.tr(t)["f" + s] * 58, 0))); K.show(self.bare[s], -1, mitts); K.show(self.mitt[s], mitts)
        self.face_av = av; self._face(faces, blink); self.helmet(helmet); self.print = None
        if print_ is not None: self.handprint(print_)

    def _solve(self, scale):
        K, H = self.K, self.HIP; self.M = {n: [] for n in self.bones}; self.pos = []
        for f, t in K.ts():
            d = self.tr(t); Rt = TR(d["p"]) @ TR((0, 0, H)) @ R3(0, 0, d["yaw"]) @ R3(-d["pit"], d["rol"], 0) @ TR((0, 0, -H)); hz = V((0, 0, H)) + d["hip"] - V((0, 0, max(0, -d["sq"]) * 1.2)); w = 1 / math.sqrt(max(.3, 1 + d["sq"]))
            tor = Rt @ TR(hz) @ R3(-d["tp"], d["tr"], d["tw"]); ch = tor @ TR((0, 0, 1.03 * (1 + d["sq"]))) @ Matrix.Diagonal((w, w, 1 + d["sq"], 1)); un = tor @ TR((0, 0, 1.03 * (1 + d["sq"]))); hw = 1 / math.sqrt(1 + d["hq"])
            m = dict(pelvis=Rt @ TR(hz) @ R3(-d["tp"] * .3, d["tr"] * .3, d["tw"] * .4), chest=ch, head=un @ TR((0, 0, 0.98 * (1 + d["sq"]))) @ TR(d["hoff"]) @ R3(-d["hn"], d["hl"], d["ht"]) @ Matrix.Diagonal((hw, hw, 1 + d["hq"], 1)))
            fw = lambda M: (M.to_3x3() @ V((0, 1, 0)))  # noqa: E731
            for s, x in (("l", -1), ("r", 1)):
                a = un @ V((x * 1.40 * w, 0, 0.55)); h = un @ d[s + "h"]; e, h = ik(a, h, *self.ARMS, un.to_3x3() @ d["e" + s]); m[s + "ua"] = frame(a, e, fw(un)); m[s + "fa"] = frame(e, h, fw(un) + (a - e) * 0.3); m[s + "h"] = frame(h, h + (h - e), fw(un) + (a - e) * 0.3) @ R3(*d[s + "r"])
                g = Rt @ TR(hz) @ V((x * 0.50, 0, -0.10)); q = Rt @ (d[s + "f"] + V((0, 0, 0.45))); e, q = ik(g, q, *self.LEGS, Rt.to_3x3() @ d["kn"]); m[s + "th"] = frame(g, e, fw(Rt)); m[s + "sh"] = frame(e, q, fw(Rt) + (g - e) * 0.2); foot = Rt.to_3x3().to_4x4() @ R3(d[s + "fp"], 0, -x * 7); foot.translation = q - Rt.to_3x3() @ V((0, 0, 0.22)); m[s + "f"] = foot
            if scale: k = scale(t); c = TR(d["p"]) @ Matrix.Scale(k, 4) @ TR(-d["p"]); m = {n: c @ v for n, v in m.items()}
            for n, v in m.items(): self.M[n].append(v)
        for n, b in self.bones.items(): bakeM(K, b, self.M[n])

    def at(self, bone, t, off=(0, 0, 0)): return self.M[bone][max(0, min(self.K.n - 1, int(round(t * self.K.fps))))] @ V(off)
    def mat(self, bone, t): return self.M[bone][max(0, min(self.K.n - 1, int(round(t * self.K.fps))))]

    def _face(self, faces, blink):
        K = self.K; D = os.path.join(os.environ.get("TMPDIR", "/tmp"), "mqface_%s_%s_%d" % (K.a["shot"], self.name, os.getpid())); os.makedirs(D, exist_ok=True)
        A = os.path.join(T.AV if hasattr(T, "AV") else os.path.expanduser("~/town-story-engine/assets/avatars_classic"), self.face_av, "faces"); IM = {}
        for f, t in K.ts():                                                     # classic Roblox faces, swapped as they are: no drawn or blended expressions
            n = [k[1] for k in faces if k[0] <= t + 1e-6][-1]
            if n not in IM: IM[n] = Image.open("%s/%s.png" % (A, n)).convert("RGBA").resize((512, 512), Image.LANCZOS)
            IM[n].save("%s/f%04d.png" % (D, f), compress_level=1)
        r, n, w, z0, z1 = 0.606, 28, rad(self.fw), -0.12, 1.08; vs, fs, uv = [], [], []
        for i in range(n + 1): u = i / n; a = (0.5 - u) * 2 * w; vs += [(r * math.sin(a), r * math.cos(a), z0), (r * math.sin(a), r * math.cos(a), z1)]
        for i in range(n): fs.append((2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2)); uv += [(i / n, 0), (i / n, 1), ((i + 1) / n, 1), ((i + 1) / n, 0)]
        me = bpy.data.meshes.new("kface"); me.from_pydata(vs, [], fs); l = me.uv_layers.new(name="UVMap")
        for k, q in enumerate(uv): l.data[k].uv = q
        m = bpy.data.materials.new("kface"); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = 0.55; tx = nt.nodes.new("ShaderNodeTexImage"); im = bpy.data.images.load("%s/f0001.png" % D); im.source = "SEQUENCE"; tx.image = im; tx.extension = "CLIP"; iu = tx.image_user; iu.frame_duration = K.n; iu.frame_start = 1; iu.frame_offset = 0; iu.use_auto_refresh = True
        nt.links.new(tx.outputs[0], b.inputs["Base Color"]); nt.links.new(tx.outputs[1], b.inputs["Alpha"]); m.surface_render_method = "DITHERED"; me.materials.append(m); o = bpy.data.objects.new("kface", me); bpy.context.scene.collection.objects.link(o); o.parent = self.bones["head"]; o.visible_shadow = False; [setattr(p, "use_smooth", True) for p in me.polygons]; self.face_ob = o

    def helmet(self, t0, drop=None):
        """Colander: steel bowl with real dark holes and two handles."""
        if t0 > self.K.n / self.K.fps: return
        e = self.helm = Q.empty("helm", (0, -0.03, 0.80), self.bones["head"]); st = P("#cfd4da", 0.22, 1.0); Q.lathe("hm", [(0.80, 0.0), (0.84, 0.0), (0.84, 0.05), (0.74, 0.06), (0.735, 0.16), (0.67, 0.36), (0.50, 0.55), (0.26, 0.655), (0, 0.68)], st, e, 48); k = P("#14151a", 0.8)
        for z, r, n in ((0.20, 0.728, 22), (0.34, 0.682, 20), (0.46, 0.598, 16), (0.565, 0.468, 11)):
            for i in range(n): a = 2 * math.pi * (i + (z > 0.3) * 0.5) / n; o = ball("hol", 0.034, k, e, (r * math.cos(a), r * math.sin(a), z), n=8); o.visible_shadow = False
        for s in (-1, 1): [rbox("hh", (s * (0.90 + 0.10 * (i == 0)), (0, -.17, .17)[i], 0.03), ((0.07, 0.40, 0.06) if i == 0 else (0.16, 0.06, 0.06)), st, e, 0.025) for i in range(3)]
        K = self.K; hit = K.a.get("clang", -1)
        K.bake(e, lambda t: dict(loc=(0, -0.03, 0.80 + (6 * (hit - t) if t < hit else 0.10 * math.sin((t - hit) * 34) * math.exp(-9 * (t - hit)) if hit > 0 else 0)), rot=(7, (0 if t < hit else 9 * math.sin((t - hit) * 30) * math.exp(-7 * (t - hit))) if hit > 0 else 0, 0))); K.show(e, t0)

    def handprint(self, t0):
        """Red slap mark on the bald top."""
        m = P("#e0473c", 0.6); e = Q.empty("hp", (0, 0, 0), self.bones["head"])
        def patch(x, y, w, l, a):
            n = 6; vs, fs = [], []
            for i in range(n + 1):
                for j in range(n + 1):
                    u, v = (i / n - .5), (j / n - .5); k = 1.0; r = math.hypot(u, v) * 2; q = max(abs(u), abs(v)) * 2; s = q / r if r > 1e-6 else 1; s = 0.45 + 0.55 * s; X, Y = u * w * s, v * l * s; X, Y = x + X * math.cos(a) - Y * math.sin(a), y + X * math.sin(a) + Y * math.cos(a); rr = math.hypot(X, Y); edge = 0.47; z = 1.108 if rr < edge else 1.108 - (0.13 - math.sqrt(max(0.0, 0.0169 - min(rr - edge, 0.129) ** 2))); vs.append((X, Y, z))
            for i in range(n):
                for j in range(n): q = i * (n + 1) + j; fs.append((q, q + n + 1, q + n + 2, q + 1))
            me = bpy.data.meshes.new("pr"); me.from_pydata(vs, [], fs); me.materials.append(m); o = bpy.data.objects.new("pr", me); bpy.context.scene.collection.objects.link(o); o.parent = e; o.visible_shadow = False
        patch(0.02, 0.02, 0.36, 0.34, 0); [patch(-0.14 + i * 0.10, 0.30 - abs(i - 1.4) * 0.03, 0.085, 0.24, (1.5 - i) * 0.12) for i in range(4)]; patch(0.27, 0.05, 0.085, 0.24, -1.0); self.K.show(e, t0)


# ------------------------------------------------------------------ Mozz, the mosquito
MZ = dict(p=(0, 0, 0), yaw=0.0, pit=0.0, rol=0.0, size=0.3, buff=0.0, hn=0.0, ht=0.0, hl=0.0, tp=0.0, tw=0.0, lh=(-0.75, 0.25, 0.10), rh=(0.75, 0.25, 0.10), l2=(-0.62, 0.35, -0.35), r2=(0.62, 0.35, -0.35), lf=(-0.28, 0.05, -1.55), rf=(0.28, 0.05, -1.55), lid=0.32, brow=22.0, eye=1.0, nl=1.0, wing=1.0, glow=1.0)


class Mozz:
    """Origin (p) = middle of the thorax. Hands/feet are targets around it, in units of `size`."""
    def __init__(self, K, keys, cape="#6a1fa8", body="#3a2450", eye="#ffd23a", extra=None, name="z", cape_on=True, wind=None):
        self.K = K; self.tr = Track(MZ, keys); self.b = {}; B = lambda n: self.b.setdefault(n, Q.empty(name + n))  # noqa: E731
        bm, bl, st, gl, bt, nm = P(body, 0.45, coat=0.35), P("#24163a", 0.5, coat=0.3), P("#e9dcc6", 0.6), P("#d42a4a", 0.35, coat=0.5), P("#d42a4a", 0.35, coat=0.5), P("#e8edf5", 0.18, 1.0)
        c = B("chest"); ball(name + "tx", 0.40, bm, c, (0, 0, 0), (1, 0.85, 1.05)); self.pecs = []; [(self.pecs.append(Q.empty(name + "pq", (s * 0.17, 0.20, 0.10), c)), ball(name + "pc", 0.20, bm, self.pecs[-1], (0, 0, 0), (1.05, 0.62, 0.85))) for s in (-1, 1)]; rbox(name + "em", (0, 0.375, 0.02), (0.05, 0.05, 0.05), gl, c, 0.01); drop = Q.lathe(name + "dr", [(0, 0.17), (0.03, 0.10), (0.085, 0.0), (0.09, -0.04), (0.05, -0.10), (0, -0.115)], emit_mat(name + "drm", "#ff2a48", 1.6), c, 20, (0, 0.40, 0.08)); drop.scale = (1, 0.35, 1)
        ab = B("abd"); [ball(name + "a%d" % i, r, bl if i % 2 == 0 else st, ab, (0, -0.10 * i, -0.17 * i), (1, 1, 0.62), 24) for i, r in enumerate((0.27, 0.285, 0.27, 0.24, 0.19, 0.12))]; ab.rotation_euler = (0, 0, 0)
        h = B("head"); ball(name + "hd", 0.40, bm, h, (0, 0, 0.30), (1, 0.95, 0.95)); [ball(name + "chk", 0.13, P("#5a3a78", 0.5), h, (s * 0.24, 0.28, 0.14), (1, 0.7, 0.8)) for s in (-1, 1)]; self.lids = []
        for s in (-1, 1):
            ball(name + "ew", 0.285, emit_mat(name + "eyem", eye, 1.15), h, (s * 0.235, 0.20, 0.42), (0.92, 0.82, 1.05), 28); self.lids.append((Q.empty(name + "ld", (s * 0.235, 0.20, 0.42), h), s)); o = Q.lathe(name + "lid", [(0.315 * math.cos(a), 0.315 * math.sin(a)) for a in [math.pi / 2 * i / 8 for i in range(9)]], P("#4a2f66", 0.5, coat=0.3), self.lids[-1][0], 28); o.scale = (0.94, 0.86, 1.05); br = rbox(name + "br", (0, 0.27, 0.05), (0.50, 0.10, 0.10), P("#150c20", 0.6), self.lids[-1][0], 0.04)
            pu = Q.empty(name + "pu", (s * 0.235, 0.20, 0.42), h); ball(name + "pp", 0.095, P("#140a16", 0.25, coat=0.6), pu, (-s * 0.05, 0.225, -0.03), (0.85, 0.35, 1.25)); self.b.setdefault("pup", []).append(pu)
            an = Q.lathe(name + "an", [(0.022, 0), (0.014, 0.42), (0.05, 0.44), (0.05, 0.50), (0, 0.53)], bl, h, 10, (s * 0.14, 0.02, 0.62)); an.rotation_euler = (rad(-14), rad(s * 24), 0)
        nd = B("needle"); nd.parent = h; nd.location = (0, 0.34, 0.20); nd.rotation_euler = (rad(-100), 0, 0); Q.lathe(name + "nd", [(0.075, 0), (0.06, 0.10), (0.042, 0.35), (0.03, 0.85), (0, 1.05)], nm, nd, 16); K.bake(nd, lambda t: dict(scale=(0.4 + 0.6 * min(1, self.tr(t)["nl"]), 0.4 + 0.6 * min(1, self.tr(t)["nl"]), max(0.05, self.tr(t)["nl"]))))
        for n in ("lh", "rh", "l2", "r2"): capsule(name + n + "u", 0.085, 0.07, 0.44, bm, B(n + "u")); capsule(name + n + "f", 0.075, 0.075, 0.40, bm, B(n + "f")); g = B(n + "g"); rbox(name + "gl", (0, 0, -0.10), (0.21, 0.25, 0.22), gl, g, 0.075); rbox(name + "gt", (0, 0.12, -0.05), (0.13, 0.12, 0.15), gl, g, 0.05); rbox(name + "gc", (0, 0, 0.04), (0.24, 0.27, 0.09), st, g, 0.03)
        for n in ("lf", "rf"): capsule(name + n + "u", 0.10, 0.08, 0.52, bm, B(n + "u")); capsule(name + n + "f", 0.085, 0.09, 0.50, bm, B(n + "f")); g = B(n + "g"); rbox(name + "bo", (0, 0.07, 0.02), (0.25, 0.42, 0.18), bt, g, 0.07); rbox(name + "bc", (0, -0.02, 0.15), (0.26, 0.28, 0.14), bt, g, 0.05)
        wm = bpy.data.materials.new(name + "wing"); wm.use_nodes = True; w = wm.node_tree.nodes["Principled BSDF"]; w.inputs["Base Color"].default_value = S.hexcol("#cfe4ff"); w.inputs["Alpha"].default_value = 0.42; w.inputs["Emission Color"].default_value = S.hexcol("#bcd4ff"); w.inputs["Emission Strength"].default_value = 0.35; wm.surface_render_method = "BLENDED"; self.w = []
        for s in (-1, 1):
            for k in (0, 1):
                e = Q.empty(name + "wg", (s * 0.12, -0.30, 0.24 - 0.10 * k), c); n = 16; vs = [(0, 0, 0)] + [(s * (0.62 + 0.62 * math.cos(2 * math.pi * i / n)) * (1 - 0.22 * k), 0, 0.23 * math.sin(2 * math.pi * i / n) * (1 - 0.3 * k)) for i in range(n)]; me = bpy.data.meshes.new("wg"); me.from_pydata(vs, [], [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)]); me.materials.append(wm); o = bpy.data.objects.new("wg", me); bpy.context.scene.collection.objects.link(o); o.parent = e; o.visible_shadow = False
                K.bake(e, lambda t, s=s, k=k: dict(rot=(0, -s * (22 - 34 * k + self.tr(t)["wing"] * 34 * math.sin(int(round(t * K.fps)) * 2.4 + k)), -s * 14), scale=1.0 + 0.25 * self.tr(t)["buff"]))
        self._solve()
        for (e, s) in self.lids: K.bake(e, lambda t, s=s: dict(rot=(62 - 125 * self.tr(t)["lid"], s * self.tr(t)["brow"], 0)))
        for q in self.pecs: K.bake(q, lambda t: dict(scale=max(.05, .35 + 1.0 * self.tr(t)["buff"])))
        for q in self.b["pup"]: K.bake(q, lambda t: dict(scale=self.tr(t)["eye"]))
        self.cape = None
        if cape_on: self.cape = Cape(K, lambda t: self.at_m("chest", t), cape, w=0.62, h=1.75, top=0.36, back=-0.30, size=lambda t: self.tr(t)["size"], wind=wind, widen=lambda t: 1 + 1.35 * self.tr(t)["buff"], name=name + "cape", collar=True)

    def _solve(self):
        K = self.K; self.M = {n: [] for n in self.b if n not in ("needle", "pup")}; self.sc = {n: [] for n in self.M}
        for f, t in K.ts():
            d = self.tr(t); z, b = d["size"], d["buff"]; Rt = TR(d["p"]) @ R3(0, 0, d["yaw"]) @ R3(-d["pit"], d["rol"], 0) @ Matrix.Scale(z, 4); ch = Rt @ R3(-d["tp"], 0, d["tw"]); m = dict(chest=ch @ Matrix.Diagonal((1 + 1.35 * b, 1 + 0.75 * b, 1 + 0.75 * b, 1)), abd=Rt @ TR((0, -0.05 - 0.05 * b, -0.36 - 0.10 * b)) @ R3(14, 0, 0) @ Matrix.Scale(1 + 0.25 * b, 4), head=ch @ TR((0, 0.04, 0.34 + 0.34 * b)) @ R3(-d["hn"], d["hl"], d["ht"]) @ Matrix.Scale(1 + 0.10 * b, 4)); R = Rt.to_3x3()
            for n, x, y, z0, L, pole in (("lh", -1, 0, 0.16, (0.44, 0.44), (-1, -0.7, -0.5)), ("rh", 1, 0, 0.16, (0.44, 0.44), (1, -0.7, -0.5)), ("l2", -1, 0, -0.14, (0.44, 0.44), (-1, -0.7, -0.6)), ("r2", 1, 0, -0.14, (0.44, 0.44), (1, -0.7, -0.6)), ("lf", -1, 0, -0.42, (0.52, 0.52), (-0.6, 1, 0.2)), ("rf", 1, 0, -0.42, (0.52, 0.52), (0.6, 1, 0.2))):
                leg = n[1] == "f"; k = 1 + (0.15 if leg else 0.55) * b; th = 1 + (0.9 if leg else 2.6 if n[1] == "h" else 1.7) * b; a = (Rt if leg else ch) @ V((x * (0.20 + 0.10 * b if leg else 0.36 + 0.66 * b), y, z0 + (0.20 * b if n[1] == "h" else 0))); h = (Rt if leg else ch) @ (d[n] * (1 + (0 if leg else 0.75) * b)); e, h = ik(a, h, L[0] * k * z, L[1] * k * z, R @ V(pole)); fw = (R @ V((0, 1, 0))); X = Matrix.Diagonal((z * th, z * th, z * k, 1))
                m[n + "u"] = frame(a, e, fw) @ X; m[n + "f"] = frame(e, h, fw + (a - e) * 0.3) @ X; g = 1 + (0.5 if leg else 1.5 if n[1] == "h" else 0.9) * b
                if leg: q = Rt.to_quaternion().to_matrix().to_4x4() @ R3(0, 0, -x * 12); q.translation = h; m[n + "g"] = q @ Matrix.Scale(z * g, 4)
                else: m[n + "g"] = frame(h, h + (h - e), fw + (a - e) * 0.3) @ Matrix.Scale(z * g, 4)
            for n, v in m.items(): self.M[n].append(v)
        for n in self.M: bakeM(K, self.b[n], self.M[n])

    def at_m(self, n, t): return self.M[n][max(0, min(self.K.n - 1, int(round(t * self.K.fps))))]
    def at(self, n, t, off=(0, 0, 0)): return self.at_m(n, t) @ V(off)
    def tip(self, t): d = self.tr(t); return self.at_m("head", t) @ TR((0, 0.34, 0.20)) @ R3(-100, 0, 0) @ V((0, 0, 1.05 * d["nl"]))


# ------------------------------------------------------------------ cloth
class Cape:
    """Small verlet cloth pinned to the shoulders; baked as one shape key per frame."""
    def __init__(self, K, M, color, w=0.95, h=2.6, top=0.98, back=-0.56, size=lambda t: 1.0, wind=None, widen=lambda t: 1.0, name="cape", collar=False, t0=-1, nx=9, ny=12, stripe=None, floor=0.04, resets=()):
        self.K = K; sub = 5; dt = 1 / K.fps / sub; wind = wind or (lambda t: V((0, -1.2, 0))); g = V((0, 0, -9.0)); pre = 26; rn = random.Random(5)
        def jumped(f):                                                      # a pose cut: drop the cloth into place instead of whipping it
            if f < 1: return False
            if any(int(math.ceil(q * K.fps - 1e-6)) == f for q in resets): return True
            a, b = M((f - 1) / K.fps), M(f / K.fps); return (a.translation - b.translation).length > 1.9 * size(f / K.fps) or a.to_quaternion().rotation_difference(b.to_quaternion()).angle > rad(75)
        def pins(t):
            fr = max(0, t) * K.fps; a0 = int(fr + 1e-6); u = fr - a0; m = M(a0 / K.fps)
            if u > 1e-3 and a0 + 1 < K.n and not jumped(a0 + 1): m = m.lerp(M((a0 + 1) / K.fps), u)
            q = widen(t); norm = m.to_3x3(); sx = norm.col[0].length; return [m @ V(((i / (nx - 1) - .5) * 2 * w * (1 if q == 1 else q / (sx / max(1e-6, size(t)))), back - 0.05 * (1 - abs(i / (nx - 1) - .5) * 2), top)) for i in range(nx)], (norm @ V((0, -1, 0))).normalized(), m
        P0, bk, m = pins(0); s0 = size(0); X = [[P0[i] + bk * (0.10 * s0 * j) + V((0, 0, -h * s0 * j / (ny - 1) * 0.9)) for i in range(nx)] for j in range(ny)]; Y = [[v.copy() for v in r] for r in X]; out = []
        plan = []
        for f in range(-pre, K.n): plan += ([(f, "reset")] + [(f, "hold")] * pre if jumped(f) else []) + [(f, "go")]
        for f, mode in plan:
            if mode == "reset": P0, bk, m = pins(f / K.fps); s0 = size(f / K.fps); X = [[P0[i] + bk * (0.10 * s0 * j) + V((0, 0, -h * s0 * j / (ny - 1) * 0.9)) for i in range(nx)] for j in range(ny)]; Y = [[v.copy() for v in r] for r in X]; continue
            for s in range(sub):
                t = f / K.fps if mode == "hold" else (f - (sub - 1 - s) / sub * (0 if jumped(f) else 1)) / K.fps; pi, bk, m = pins(t); z = size(max(0, t)); W = wind(t); ux = (pi[-1] - pi[0]).length / (nx - 1); uy = h * z / (ny - 1); mi = m.inverted() if s == 0 else mi
                for j in range(1, ny):
                    for i in range(nx): a = X[j][i]; gust = 0.62 + 0.38 * math.sin(t * 9 + i * 0.7 - j * 0.65) + 0.18 * math.sin(t * 17 + i * 1.7 + j); v = (a - Y[j][i]) * 0.975; Y[j][i] = a; X[j][i] = a + v + (g * z ** 0.5 + W * gust) * (dt * dt)
                for it in range(7):
                    X[0] = [p.copy() for p in pi]
                    for j in range(ny):
                        fl = 1 + 0.45 * j / (ny - 1)
                        for i in range(nx):
                            if j + 1 < ny:
                                a, b = X[j][i], X[j + 1][i]; d = b - a; L = d.length or 1e-6; c = d * ((L - uy) / L); (X[j].__setitem__(i, a + c * .5), X[j + 1].__setitem__(i, b - c * .5)) if j else X[1].__setitem__(i, b - c)
                            if i + 1 < nx and j: a, b = X[j][i], X[j][i + 1]; d = b - a; L = d.length or 1e-6; c = d * ((L - ux * fl) / L * .5); X[j][i] = a + c; X[j][i + 1] = b - c
                for j in range(1, ny):
                    for i in range(nx):
                        d = X[j][i] - X[j - 1][i]
                        if d.length > uy * 1.12: X[j][i] = X[j - 1][i] + d * (uy * 1.12 / d.length)
                for j in range(1, ny):                                      # stay behind the body, above the floor
                    for i in range(nx):
                        q = mi @ X[j][i]; lim = back - 0.02 - 0.10 * min(1, j / 4)
                        if q.y > lim and abs(q.x) < 1.25 * w + .4 and q.z > -3.2: q.y = lim; X[j][i] = m @ q
                        if X[j][i].z < floor: X[j][i].z = floor
            if f >= 0 and mode == "go": out.append([v.copy() for r in X for v in r])
        me = bpy.data.meshes.new(name); me.from_pydata(out[0], [], [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(ny - 1) for i in range(nx - 1)]); me.materials.append(P(color, 0.85)); [setattr(p, "use_smooth", True) for p in me.polygons]
        if stripe:
            me.materials.append(P(stripe, 0.9))
            for p in me.polygons:
                if p.index // (nx - 1) in (ny - 4,): p.material_index = 1
        o = self.ob = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); o.shape_key_add(name="b")
        for f, vs in enumerate(out):
            k = o.shape_key_add(name="f%d" % f); k.data.foreach_set("co", [c for v in vs for c in v]); k.value = 0
            for ff, v in ((f, 0), (f + 1, 1), (f + 2, 0)): k.value = v; k.keyframe_insert("value", frame=ff)
        for a in (o.data.shape_keys.animation_data.action,): [setattr(kp, "interpolation", "LINEAR") for fc in curves(a) for kp in fc.keyframe_points]
        md = o.modifiers.new("s", "SUBSURF"); md.levels = md.render_levels = 2; m2 = o.modifiers.new("t", "SOLIDIFY"); m2.thickness = 0.055 * size(0); m2.offset = 0; K.show(o, t0)


def tip_off(**k):
    """Needle tip relative to p for a given pose, so the needle can be planted exactly."""
    d = dict(MZ); d.update(k); z, b = d["size"], d["buff"]; return R3(0, 0, d["yaw"]) @ Matrix.Scale(z, 4) @ R3(-d["tp"], 0, d["tw"]) @ TR((0, .04, .34 + .34 * b)) @ R3(-d["hn"], d["hl"], d["ht"]) @ Matrix.Scale(1 + .1 * b, 4) @ TR((0, .34, .2)) @ R3(-100, 0, 0) @ V((0, 0, 1.05 * d["nl"]))


def curves(a):
    if hasattr(a, "fcurves"): return list(a.fcurves)
    return [fc for l in a.layers for s in l.strips for cb in s.channelbags for fc in cb.fcurves]


# ------------------------------------------------------------------ camera, light, effects
def camera(K, cuts, shakes=(), hand=0.02, fstop=2.8):
    """cuts: [(t0, [(t, x, y, z, tx, ty, tz, fov, roll[, ease])...]) ...]; shakes [(t, amp[, dur])]."""
    cam = K.c["cam"]; cam.animation_data_clear(); cam.data.animation_data_clear(); cam.rotation_mode = "QUATERNION"; cam.data.shift_x = cam.data.shift_y = 0; B = dict(x=0., y=0., z=0., a=0., b=0., c=0., f=40., r=0.); TK = [(t0, Track(B, [(k[0], dict(zip("xyzabcfr", [float(v) for v in k[1:9]])), k[9] if len(k) > 9 else "s") for k in ks])) for t0, ks in cuts]; last = None
    for f, t in K.ts():
        i = [i for i, c in enumerate(TK) if c[0] <= t + 1e-6][-1]; d = TK[i][1](t); p, g = V((d["x"], d["y"], d["z"])), V((d["a"], d["b"], d["c"])); D = (g - p).length; a = hand * D * 0.1
        j = V((math.sin(t * 2.1 + 1) + .5 * math.sin(t * 5.3), math.sin(t * 1.7), math.sin(t * 2.7 + 2) + .4 * math.sin(t * 6.1))) * a; ro = d["r"]
        for s in shakes:
            u = t - s[0]; du = s[2] if len(s) > 2 else 0.35
            if 0 <= u < du: e = s[1] * (1 - u / du) ** 1.6; n = int(round(u * K.fps)); j += V((math.cos(n * 2.4), 0, math.sin(n * 2.9 + .8))) * e; ro += e * 5 * math.sin(n * 2.2)
        p = p + j; g = g + j * 0.35; q = (g - p).to_track_quat("-Z", "Y") @ Quaternion((0, 0, 1), rad(ro))
        if last and last.dot(q) < 0: q.negate()
        last = q; cam.location = p; cam.rotation_quaternion = q; cam.data.angle = rad(d["f"]); cam.data.dof.use_dof = True; cam.data.dof.focus_object = None; cam.data.dof.focus_distance = D; cam.data.dof.aperture_fstop = fstop if isinstance(fstop, (int, float)) else fstop(t)
        for ob, pr in ((cam, "location"), (cam, "rotation_quaternion"), (cam.data, "lens"), (cam.data.dof, "focus_distance"), (cam.data.dof, "aperture_fstop")): ob.keyframe_insert(pr, frame=f)
    for f, t in K.ts(): K.c["frames"][f - 1]["cut"] = [i for i, c in enumerate(cuts) if c[0] <= t + 1e-6][-1]   # the engine stops the blur at these cuts


def light(K, name, loc, color, energy, kind="POINT", size=0.4, aim=None, shadow=True):
    """loc / energy may be functions of t."""
    L = lambda v, t: v(t) if callable(v) else v  # noqa: E731
    o = Q.lamp_light(name, kind, L(loc, 0), color, L(energy, 0), size if kind != "AREA" else (size, size), (0, 0, 0), shadow=shadow) if kind != "POINT" else None
    if kind == "AREA": o.data.shape = "DISK"; o.data.spread = rad(115)
    if o is None: d = bpy.data.lights.new(name, "POINT"); d.color = S.hexcol(color)[:3]; d.shadow_soft_size = size; d.use_shadow = shadow; o = bpy.data.objects.new(name, d); bpy.context.scene.collection.objects.link(o); o.location = L(loc, 0)
    if aim is not None: Q.aim(o, aim)
    if callable(loc): K.bake(o, lambda t: dict(loc=loc(t)))
    if callable(energy): K.val(o.data, "energy", energy)
    else: o.data.energy = energy
    return o


def rod(K, name, A, B_, r, m, show=lambda t: True):
    """Unit cylinder stretched between two moving points; r may be a function."""
    o = Q.lathe(name, [(1, 0), (1, 1)], m, None, 20); o.visible_shadow = False
    def fn(t):
        if not show(t): return dict(loc=(0, 0, -50), scale=(.001, .001, .001))
        a, b = V(A(t)), V(B_(t)); d = b - a; k = r(t) if callable(r) else r; return dict(loc=a, quat=V((0, 0, 1)).rotation_difference(d.normalized()), scale=(k, k, max(.01, d.length)))
    K.bake(o, fn); return o


def beam(K, A, B_, t0, t1, col, core="#ffffff", r=0.22, seed=1):
    on = lambda t: t0 <= t < t1; g = lambda t: min(1, (t - t0) / 0.10) * (0.86 + 0.14 * math.sin(int(t * K.fps) * 2.3 + seed))  # noqa: E731
    rod(K, "bc", A, B_, lambda t: r * 0.42 * g(t), emit_mat("bcore" + core, core, 6.0), on); rod(K, "b1", A, B_, lambda t: r * 0.85 * g(t), emit_mat("b1" + col, col, 3.2, 0.55), on); rod(K, "b2", A, B_, lambda t: r * 1.6 * g(t), emit_mat("b2" + col, col, 1.5, 0.22), on); m = emit_mat("bl" + col, col, 5.0)
    for i in range(16):                                                     # sparks spiralling along it
        def fn(t, i=i):
            if not on(t): return dict(loc=(0, 0, -50))
            a, b = V(A(t)), V(B_(t)); d = b - a; u = (i / 16 + (t - t0) * 2.2) % 1; x = d.orthogonal().normalized(); y = d.normalized().cross(x); w = u * 14 + t * 20 + i; q = r * 2.0; return dict(loc=a + d * u + (x * math.cos(w) + y * math.sin(w)) * q, scale=.055)
        K.bake(ball("bs", 0.055, m, None, n=8), fn)


def burst(K, t0, at, n=24, col="#ffd86b", speed=9, size=0.07, dur=0.5, grav=8, seed=2, stretch=3.0, dirn=None, spread=1.0):
    r = random.Random(seed); m = emit_mat("bu" + col, col, 4.0); at = V(at)
    for i in range(n):
        v = V((r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, 1))).normalized() * spread + (V(dirn) if dirn else V((0, 0, .3))); v = v.normalized() * speed * r.uniform(.35, 1); L = dur * r.uniform(.6, 1); o = ball("sp", size * r.uniform(.6, 1.3), m, None, n=6); s0 = o.scale[0]; o.visible_shadow = False
        def fn(t, v=v, L=L, s0=s0):
            u = t - t0
            if u < 0 or u > L: return dict(loc=(0, 0, -50), scale=.001)
            w = v * math.exp(-2.2 * u); k = 1 - u / L; return dict(loc=at + v * ((1 - math.exp(-2.2 * u)) / 2.2) - V((0, 0, grav * u * u / 2)), quat=V((0, 0, 1)).rotation_difference(w.normalized()), scale=(s0 * k, s0 * k, s0 * k * stretch))
        K.bake(o, fn)


def ring(K, t0, at, col="#fff0c0", r=4.0, dur=0.35, n=None, flat=False, w=0.07):
    """Shock ring facing the camera side (or flat on the floor)."""
    N = 56; vs, fs = [], []
    for k in range(N): a = 2 * math.pi * k / N; vs += [(math.cos(a), 0, math.sin(a)), ((1 - w) * math.cos(a), 0, (1 - w) * math.sin(a))]
    for k in range(N): q = (k + 1) % N; fs.append((2 * k, 2 * q, 2 * q + 1, 2 * k + 1))
    me = bpy.data.meshes.new("rg"); me.from_pydata(vs, [], fs); me.materials.append(emit_mat("rg" + col, col, 2.0, 0.5)); o = bpy.data.objects.new("rg", me); bpy.context.scene.collection.objects.link(o); o.visible_shadow = False; o.rotation_euler = (math.pi / 2, 0, 0) if flat else (n or (0, 0, 0)); o.location = at
    K.bake(o, lambda t: dict(scale=.02 + r * ease((t - t0) / dur, "o"))); K.show(o, t0, t0 + dur)


def trail(K, path, t0, t1, col, r=0.16, n=14, gap=0.014):
    """Comet tail behind a fast thing."""
    m = emit_mat("tr" + col, col, 3.6)
    for i in range(n):
        o = ball("tl", 1, m, None, n=10); o.visible_shadow = False
        def fn(t, i=i):
            s = t - i * gap
            if not (t0 <= s and t < t1 + n * gap and s < t1): return dict(loc=(0, 0, -50), scale=.001)
            a, b = V(path(s)), V(path(s - gap)); d = a - b; k = r * (1 - i / n); L = max(k, d.length * .75); return dict(loc=a - d / 2, quat=V((0, 0, 1)).rotation_difference(d.normalized()) if d.length > 1e-4 else Quaternion(), scale=(k, k, L))
        K.bake(o, fn)


def feathers(K, t0, at, n=46, seed=3, r=5.0, dur=3.0, col="#fbf8f0"):
    rn = random.Random(seed); m = P(col, .95); at = V(at)
    for i in range(n):
        me = bpy.data.meshes.new("fe"); L = rn.uniform(.16, .34); me.from_pydata([(0, 0, -L), (L * .34, .03, -L * .2), (L * .26, .05, L * .5), (0, .02, L), (-L * .26, .05, L * .5), (-L * .34, .03, -L * .2)], [], [(0, 1, 2, 3, 4, 5)]); me.materials.append(m); o = bpy.data.objects.new("fe", me); bpy.context.scene.collection.objects.link(o); v = V((rn.gauss(0, 1), rn.gauss(0, .8), rn.uniform(-.2, 1.3))).normalized() * r * rn.uniform(.35, 1.1); ph = rn.uniform(0, 6); w = rn.uniform(200, 500) * rn.choice((-1, 1))
        def fn(t, v=v, ph=ph, w=w):
            u = t - t0
            if u < 0: return dict(loc=(0, 0, -50), rot=(0, 0, 0))
            q = 1 - math.exp(-3.4 * u); p = at + v * q * .62 + V((.45 * math.sin(u * 2.2 + ph) * u, .2 * math.cos(u * 2 + ph) * u, -.85 * u - 0.10 * u * u)); p.z = max(.06, p.z); return dict(loc=p, rot=(w * q * .6 + 60 * math.sin(u * 2 + ph), w * q * .4 + 40 * math.cos(u * 2.4 + ph), ph * 57))
        K.bake(o, fn)


def dirhold(K, ob, k, hand, dirn, off=.42):
    """Prop gripped in a hand but pointing where dirn(t) says (world)."""
    M = lambda t: (lambda a, d: frame(a, a + d, V((0, 1, .2))))(k.at(hand, t, (0, 0, -off)), V(dirn(t)).normalized())  # noqa: E731
    hold(K, ob, M); return M


def swatter(K, name="sw"):
    """Long-handled fly swatter; grip at the origin, blade along -z."""
    e = Q.empty(name); y, d = P("#ffd400", 0.35, coat=.4), P("#23252e", .5); Q.lathe(name + "h", [(0.075, .55), (.075, -.45), (.05, -.5), (.035, -.55), (.03, -2.2)], d, e, 14); B = S.Batch(name); W, L, z0 = .95, 1.15, -2.2
    for s in (-1, 1): B.box((s * W / 2, 0, z0 - L / 2), (.09, .07, L + .09), y); B.box((0, 0, z0 - (L if s > 0 else 0)), (W + .09, .07, .09), y)
    for i in range(1, 8): B.box((-W / 2 + W * i / 8, 0, z0 - L / 2), (.035, .035, L), y)
    for i in range(1, 9): B.box((0, 0, z0 - L * i / 9), (W, .035, .035), y)
    Q.adopt(Q.fin(B, .012, 1), e); return e


def hold(K, ob, M, off=(0, 0, 0), rot=(0, 0, 0), t0=-1, t1=1e9, rest=None):
    X = TR(off) @ R3(*rot)
    def fn(t):
        if t0 <= t < t1: l, q, _ = (M(t) @ X).decompose(); return dict(loc=l, quat=q)
        return rest(t) if rest else dict(loc=(0, 0, -50), quat=Quaternion())
    K.bake(ob, fn)


def vacuum(K, k, chest, nozzle, t0=-1, plug=True):
    """Canister on the back, ribbed hose, chrome nozzle. chest(t), nozzle(t): matrices (nozzle fires along -z)."""
    e = Q.empty("vac"); red, dk, ch = P("#e23b2e", .3, coat=.6), P("#202228", .5), P("#d5dae0", .2, 1.0); rbox("vb", (0, 0, 0), (1.25, .85, 1.65), red, e, .3); rbox("vs", (0, 0, .15), (1.29, .89, .16), P("#fff2d8", .5), e, .05); rbox("vt", (0, 0, .86), (.7, .5, .2), dk, e, .08); [ball("vw", .24, dk, e, (s * .62, 0, -.72), (.45, 1, 1)) for s in (-1, 1)]; g = Q.lathe("vg", [(0, 0), (.16, 0), (.16, .03), (0, .035)], emit_mat("vgl", "#5ad8ff", 3.5), e, 24, (0, -.44, .45)); g.rotation_euler = (math.pi / 2, 0, 0)
    for s in (-1, 1): rbox("vst", (s * .5, .95, .3), (.16, 1.25, .12), dk, e, .04)
    X = TR((0, -1.02, 0.05)); hold(K, e, lambda t: chest(t) @ X); n = Q.empty("noz"); Q.lathe("nz", [(.0, .5), (.17, .5), (.17, .1), (.15, .08), (.15, -.35), (.30, -.62), (.34, -.95), (.28, -.95), (.24, -.62), (0, -.5)], ch, n, 28); Q.lathe("nz2", [(.19, .3), (.21, .3), (.21, .12), (.19, .12)], P("#e23b2e", .3, coat=.5), n, 24); rbox("ng", (0, -.20, .15), (.12, .3, .14), dk, n, .04); hold(K, n, nozzle)
    A = lambda t: chest(t) @ V((.75, -1.2, -.55)); D = lambda t: nozzle(t) @ V((0, 0, .5)); N = 22; m = P("#3a3d47", .55)  # noqa: E731
    def pt(t, u): a, d = A(t), D(t); b = chest(t) @ V((2.1, -.7, -1.5)); c = nozzle(t) @ V((0, -.2, 1.5)); return a * (1 - u) ** 3 + b * 3 * u * (1 - u) ** 2 + c * 3 * u * u * (1 - u) + d * u ** 3
    for i in range(N): o = Q.lathe("ho", [(.0, 0), (.125, 0), (.15, .35), (.15, .65), (.125, 1), (0, 1)], m, None, 14); K.bake(o, lambda t, i=i: (lambda a, b: dict(loc=a, quat=V((0, 0, 1)).rotation_difference((b - a).normalized()), scale=(1, 1, max(.02, (b - a).length * 1.06))))(pt(t, i / N), pt(t, (i + 1) / N)))
    return e, n


def door(K, x=-7.4, y=-5.78, glow=None):
    """Open doorway in the back wall with a bright hall behind it."""
    w, h = 3.3, 7.0; m = P("#efe7d6", .5); [S.box("dj", (x + s * (w / 2 + .15), y + .1, h / 2), (.3, .45, h + .3), m, bevel=.04) for s in (-1, 1)]; S.box("dt", (x, y + .1, h + .15), (w + .6, .45, .3), m, bevel=.04); S.box("dg", (x, y, h / 2), (w, .08, h), emit_mat("dglow", "#ffe2a8", 2.0), bevel=0)
    if glow: q = light(K, "doorl", (x, y + 1.0, 4.2), "#ffd9a0", glow, "AREA", 3.0, aim=(x + 5, 3, 1.5))


def lamp(K, at, on):
    """Bedside lamp; on(t) 0..1"""
    x, y, z = at; Q.lathe("lb", [(0, 0), (.32, 0), (.34, .08), (.12, .16), (.07, .3), (.07, .95), (0, .95)], P("#d9a53c", .3, .8), None, 28, at); sh = bpy.data.materials.new("lsh"); sh.use_nodes = True; b = sh.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = S.hexcol("#ffe0a8"); b.inputs["Emission Color"].default_value = S.hexcol("#ffb95a"); Q.lathe("ls", [(.62, 0), (.40, .85), (.38, .85), (.60, 0)], sh, None, 36, (x, y, z + .8)); e = b.inputs["Emission Strength"]
    for f, t in K.ts(): e.default_value = .05 + 2.6 * on(t); e.keyframe_insert("default_value", frame=f)
    light(K, "lampl", (x, y + .2, z + 1.2), "#ffb56a", lambda t: 520 * on(t), size=.5)
