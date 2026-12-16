"""blox3d — Blender (bpy) ile blok/Roblox tarzı 3D sahne kurup ekran kartıyla render etme kütüphanesi.

Gerçek Blender içinde çalışır:
    blender -b --python sahnem.py -- [argümanlar]
Ya da Python modülü olarak (pip install bpy) — GPU yoksa işlemciye düşer.

Örnek:
    import sys; sys.path.insert(0, "<bu klasör>")
    import blox3d as B
    B.reset(); B.use_gpu()
    B.ground(color="#7cc35a")
    kid = B.blocky_character("kid", shirt="#ff8a1f", pants="#22304f", skin="#f2c79a", face="face.png")
    B.pose(kid, arm_l=-40, arm_r=60, head_turn=15)
    B.three_point_light(target=(0, 0, 2.5))
    B.camera(loc=(0, -9, 3.2), target=(0, 0, 2.6), lens=50)
    B.render_still("out.png", res=(1080, 1920), engine="CYCLES", samples=64)
"""
import math
import os

import bpy
from mathutils import Vector


# ---------------------------------------------------------------- temel
def reset():
    """Boş sahne: tüm nesneleri, malzemeleri ve kameraları siler."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scn = bpy.context.scene
    scn.unit_settings.system = "METRIC"
    world = bpy.data.worlds.new("World")
    scn.world = world
    world.use_nodes = True
    sky("#bfe3ff", strength=0.8)
    return scn


def hex_rgba(h, a=1.0):
    h = h.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    lin = lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4  # sRGB -> lineer
    return (lin(r), lin(g), lin(b), a)


_MATS = {}


def mat(color="#cccccc", rough=0.55, metal=0.0, emit=0.0, image=None, name=None):
    """Principled BSDF malzeme (renk veya doku). Aynı parametreler tek malzemeyi paylaşır."""
    key = (color, rough, metal, emit, image, name)
    if key in _MATS:
        return _MATS[key]
    m = bpy.data.materials.new(name or f"m_{len(_MATS)}")
    m.use_nodes = True
    bsdf = m.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = hex_rgba(color)
    bsdf.inputs["Roughness"].default_value = rough
    bsdf.inputs["Metallic"].default_value = metal
    if emit:
        bsdf.inputs["Emission Color"].default_value = hex_rgba(color)
        bsdf.inputs["Emission Strength"].default_value = emit
    if image:
        tex = m.node_tree.nodes.new("ShaderNodeTexImage")
        tex.image = bpy.data.images.load(os.path.abspath(image), check_existing=True)
        tex.interpolation = "Closest"          # piksel/blok görünüm
        m.node_tree.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
        m.node_tree.links.new(tex.outputs["Alpha"], bsdf.inputs["Alpha"])
        m.blend_method = "BLEND" if hasattr(m, "blend_method") else None
    _MATS[key] = m
    return m


def box(name, loc, size, color="#cccccc", bevel=0.04, parent=None, **mkw):
    """Kenarları hafif yuvarlatılmış kutu. size = (x, y, z) tam boy. parent verilirse loc yereldir."""
    bpy.ops.mesh.primitive_cube_add(location=loc)
    o = bpy.context.active_object
    o.name = name
    o.scale = (size[0] / 2, size[1] / 2, size[2] / 2)
    bpy.ops.object.transform_apply(scale=True)
    if bevel:
        b = o.modifiers.new("bevel", "BEVEL")
        b.width, b.segments = bevel, 3
    o.data.materials.append(mat(color, **mkw))
    bpy.ops.object.shade_smooth()
    if parent:
        o.parent = parent              # loc, ebeveyne göre (yerel) konumdur
    return o


def empty(name, loc=(0, 0, 0), parent=None):
    o = bpy.data.objects.new(name, None)
    bpy.context.scene.collection.objects.link(o)
    o.location = loc
    if parent:
        o.parent = parent
    return o


# ---------------------------------------------------------------- karakter
def blocky_character(name="kid", loc=(0, 0, 0), yaw=0, shirt="#ff8a1f", pants="#22304f",
                     skin="#f2c79a", face=None, scale=1.0):
    """Klasik blok avatar (kafa, gövde, 2 kol, 2 bacak), eklem noktalarından dönebilir.
    Boy ~5 birim. face: kafanın önüne yapıştırılacak şeffaf PNG (isteğe bağlı).
    Dönüş: kök empty; parçalar root["parts"] sözlüğünde."""
    root = empty(name, loc)
    root.rotation_euler.z = math.radians(yaw)
    root.scale = (scale,) * 3
    P = {}
    P["torso"] = box(f"{name}_torso", (0, 0, 3.0), (2.0, 1.0, 2.0), shirt, parent=root)
    for side, x in (("l", -1.5), ("r", 1.5)):
        sh = empty(f"{name}_shoulder_{side}", (x, 0, 3.85), parent=root)
        box(f"{name}_arm_{side}", (0, 0, -0.85), (1.0, 1.0, 2.0), skin, parent=sh)
        P[f"arm_{side}"] = sh
        hip = empty(f"{name}_hip_{side}", (x / 3, 0, 2.0), parent=root)
        box(f"{name}_leg_{side}", (0, 0, -1.0), (1.0, 1.0, 2.0), pants, parent=hip)
        P[f"leg_{side}"] = hip
    neck = empty(f"{name}_neck", (0, 0, 4.0), parent=root)
    head = box(f"{name}_head", (0, 0, 0.6), (1.2, 1.2, 1.2), skin, bevel=0.18, parent=neck)
    P["head"] = neck
    if face:
        bpy.ops.mesh.primitive_plane_add(size=1.0, location=(0, -0.61, 0.6), rotation=(math.radians(90), 0, 0))
        f = bpy.context.active_object
        f.name = f"{name}_face"
        f.data.materials.append(mat(image=face, rough=0.6, name=f"{name}_face_mat"))
        f.parent = neck
    root["parts"] = [p.name for p in P.values()]
    root["_P"] = {k: v.name for k, v in P.items()}
    return root


def _part(ch, key):
    return bpy.data.objects[ch["_P"][key]]


def pose(ch, arm_l=0, arm_r=0, leg_l=0, leg_r=0, head_turn=0, head_nod=0, frame=None):
    """Derece cinsinden eklem açıları (X ekseninde öne/arkaya salınım). frame verilirse anahtar kare koyar."""
    for key, ang, axis in (("arm_l", arm_l, 0), ("arm_r", arm_r, 0), ("leg_l", leg_l, 0),
                           ("leg_r", leg_r, 0)):
        o = _part(ch, key)
        o.rotation_euler[axis] = math.radians(ang)
        if frame is not None:
            o.keyframe_insert("rotation_euler", frame=frame)
    h = _part(ch, "head")
    h.rotation_euler = (math.radians(head_nod), 0, math.radians(head_turn))
    if frame is not None:
        h.keyframe_insert("rotation_euler", frame=frame)


def walk_cycle(ch, start, end, step=12, swing=35):
    """start..end kareleri arasında yürüme salınımı."""
    s = 1
    for f in range(start, end + 1, step):
        pose(ch, arm_l=swing * s, arm_r=-swing * s, leg_l=-swing * s, leg_r=swing * s, frame=f)
        s = -s


def move(obj, frame, loc=None, yaw=None):
    """Nesneyi (ya da karakter kökünü) bir karede konuma/yöne anahtarla."""
    if loc is not None:
        obj.location = loc
        obj.keyframe_insert("location", frame=frame)
    if yaw is not None:
        obj.rotation_euler.z = math.radians(yaw)
        obj.keyframe_insert("rotation_euler", index=2, frame=frame)


# ---------------------------------------------------------------- dünya
def ground(size=200, color="#7cc35a"):
    bpy.ops.mesh.primitive_plane_add(size=size)
    g = bpy.context.active_object
    g.name = "ground"
    g.data.materials.append(mat(color, rough=0.9))
    return g


def sky(color="#bfe3ff", strength=1.0):
    w = bpy.context.scene.world
    bg = w.node_tree.nodes.get("Background")
    bg.inputs["Color"].default_value = hex_rgba(color)
    bg.inputs["Strength"].default_value = strength


def block_house(name, loc, w=8, d=7, h=6, wall="#f4e1c1", roof="#b84a3a", door="#6b4423"):
    root = empty(name, loc)
    box(f"{name}_wall", (0, 0, h / 2), (w, d, h), wall, parent=root)
    box(f"{name}_roof", (0, 0, h + 0.6), (w + 0.8, d + 0.8, 1.2), roof, parent=root)
    box(f"{name}_door", (0, -d / 2 - 0.05, 1.6), (1.6, 0.15, 3.2), door, parent=root)
    for x in (-w / 3, w / 3):
        box(f"{name}_win{x:+.0f}", (x, -d / 2 - 0.05, h * 0.6), (1.6, 0.12, 1.4), "#9fd8ff",
            parent=root, rough=0.1, metal=0.2)
    return root


def block_tree(name, loc, h=5, leaves="#3f9b3a", trunk="#7a4e2a"):
    root = empty(name, loc)
    box(f"{name}_trunk", (0, 0, h * 0.35), (0.8, 0.8, h * 0.7), trunk, parent=root)
    box(f"{name}_leaves", (0, 0, h * 0.85), (3.2, 3.2, 2.8), leaves, bevel=0.3, parent=root)
    return root


# ---------------------------------------------------------------- ışık ve kamera
def sun(angle=(50, 0, 30), strength=3.0, color="#fff4e0"):
    bpy.ops.object.light_add(type="SUN", rotation=tuple(math.radians(a) for a in angle))
    s = bpy.context.active_object
    s.data.energy = strength
    s.data.color = hex_rgba(color)[:3]
    s.data.angle = math.radians(3)        # yumuşak gölge
    return s


def three_point_light(target=(0, 0, 2.5), power=800):
    t = Vector(target)
    out = []
    for off, p in (((-4, -5, 4), power), ((5, -3, 3), power * 0.4), ((0, 6, 5), power * 0.6)):
        bpy.ops.object.light_add(type="AREA", location=t + Vector(off))
        L = bpy.context.active_object
        L.data.energy, L.data.size = p, 4
        L.rotation_euler = (t - L.location).to_track_quat("-Z", "Y").to_euler()
        out.append(L)
    return out


def camera(loc=(0, -10, 3), target=(0, 0, 2.5), lens=50, name="cam"):
    bpy.ops.object.camera_add(location=loc)
    c = bpy.context.active_object
    c.name = name
    c.data.lens = lens
    c.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    bpy.context.scene.camera = c
    return c


def aim(cam, target, frame=None):
    cam.rotation_euler = (Vector(target) - cam.location).to_track_quat("-Z", "Y").to_euler()
    if frame is not None:
        cam.keyframe_insert("rotation_euler", frame=frame)
        cam.keyframe_insert("location", frame=frame)


# ---------------------------------------------------------------- GPU ve render
def use_gpu(prefer=("OPTIX", "CUDA", "HIP", "ONEAPI", "METAL")):
    """Cycles için ekran kartını açar. Döner: kullanılan arka uç adı ya da 'CPU'.
    EEVEE ayarsız olarak zaten ekran kartında çalışır (gerçek Blender'da)."""
    try:
        prefs = bpy.context.preferences.addons["cycles"].preferences
    except KeyError:
        return "CPU"
    for kind in prefer:
        try:
            prefs.compute_device_type = kind
        except TypeError:
            continue
        prefs.get_devices()
        gpus = [d for d in prefs.devices if d.type == kind]
        if gpus:
            for d in prefs.devices:
                d.use = d.type == kind
            bpy.context.scene.cycles.device = "GPU"
            print(f"[blox3d] GPU: {kind} -> {', '.join(d.name for d in gpus)}")
            return kind
    bpy.context.scene.cycles.device = "CPU"
    print("[blox3d] GPU bulunamadı, işlemci kullanılıyor")
    return "CPU"


def _setup(res, engine, samples, fps, transparent):
    s = bpy.context.scene
    s.render.resolution_x, s.render.resolution_y = res
    s.render.resolution_percentage = 100
    s.render.fps = fps
    s.render.film_transparent = transparent
    s.view_settings.view_transform = "AgX" if "AgX" in [v.identifier for v in
        s.view_settings.bl_rna.properties["view_transform"].enum_items] else "Filmic"
    if engine == "CYCLES":
        s.render.engine = "CYCLES"
        s.cycles.samples = samples
        s.cycles.use_denoising = True
    else:
        s.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in [e.identifier for e in
            s.render.bl_rna.properties["engine"].enum_items] else "BLENDER_EEVEE"
        e = s.eevee
        if hasattr(e, "taa_render_samples"):
            e.taa_render_samples = samples
        if hasattr(e, "use_raytracing"):
            e.use_raytracing = True
        if hasattr(e, "use_shadows"):
            e.use_shadows = True


def render_still(path, res=(1080, 1920), engine="EEVEE", samples=64, transparent=False):
    _setup(res, engine, samples, 24, transparent)
    s = bpy.context.scene
    s.render.image_settings.file_format = "PNG"
    s.render.filepath = os.path.abspath(path)
    bpy.ops.render.render(write_still=True)
    return s.render.filepath


def render_frames(folder, start, end, res=(1080, 1920), engine="EEVEE", samples=32, fps=24):
    """Kareleri folder/0001.png ... olarak yazar. Video için:
    ffmpeg -framerate 24 -i folder/%04d.png -c:v libx264 -pix_fmt yuv420p out.mp4"""
    _setup(res, engine, samples, fps, False)
    s = bpy.context.scene
    s.frame_start, s.frame_end = start, end
    s.render.image_settings.file_format = "PNG"
    s.render.filepath = os.path.join(os.path.abspath(folder), "")
    bpy.ops.render.render(animation=True)
    return folder


def save_blend(path):
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(path))
