"""Kubo 3D kit: reusable characters, pets, sets, poses, effects for Blender (bpy).

Conventions: 1 unit = 1 stud. Characters face -Y. Z is up.
Arm pivot: rot X negative = forward, rot Y (right arm negative / left arm positive) = raise sideways.
"""
import bpy, math, os, json, random
from mathutils import Vector

R = math.radians
HERE = os.path.dirname(os.path.abspath(__file__))
FACE_DIR = os.environ.get("FACE_DIR", os.path.join(HERE, "faces"))
FPS = 24

# ------------------------------------------------------------------ scene
def new_scene(samples=None, res=(720, 1280)):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.fps = FPS
    r = sc.render
    r.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = int(os.environ.get("SAMPLES", samples or 10))
    sc.cycles.use_adaptive_sampling = True
    sc.cycles.use_denoising = True
    sc.cycles.max_bounces = 3
    sc.cycles.diffuse_bounces = 2
    sc.cycles.glossy_bounces = 1
    sc.cycles.transmission_bounces = 1
    r.resolution_x, r.resolution_y = res
    r.image_settings.file_format = "PNG"
    sc.view_settings.view_transform = "Standard"
    _MATS.clear()
    return sc

_MATS = {}
def mat(name, color, rough=0.55, emit=0.0, metal=0.0):
    key = (name, tuple(round(c, 3) for c in color), rough, emit, metal)
    if key in _MATS:
        return _MATS[key]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emit:
        b.inputs["Emission Color"].default_value = (*color, 1)
        b.inputs["Emission Strength"].default_value = emit
    _MATS[key] = m
    return m

def _link(o):
    if o.name not in bpy.context.scene.collection.objects:
        bpy.context.scene.collection.objects.link(o)

def parent_keep(o, parent):
    if hasattr(parent, "parts"): parent = parent.obj
    if hasattr(o, "parts"): o = o.obj
    bpy.context.view_layer.update()
    o.parent = parent
    o.matrix_parent_inverse = parent.matrix_world.inverted()

def box(name, size, loc, material, bevel=0.08, parent=None, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    o = bpy.context.object
    o.name = name
    o.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if bevel:
        mod = o.modifiers.new("bevel", "BEVEL")
        mod.width = bevel
        mod.segments = 3
        mod.limit_method = "NONE"
    o.data.materials.append(material)
    for p in o.data.polygons:
        p.use_smooth = True
    if parent:
        parent_keep(o, parent)
    return o

def cyl(name, r, depth, loc, material, rot=(0, 0, 0), parent=None, verts=24):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=depth, location=loc, rotation=rot, vertices=verts)
    o = bpy.context.object; o.name = name
    o.data.materials.append(material)
    if parent:
        parent_keep(o, parent)
    return o

def empty(name, loc=(0, 0, 0), parent=None):
    e = bpy.data.objects.new(name, None)
    e.location = loc
    _link(e)
    if parent:
        parent_keep(e, parent)
    return e

def key(obj, path, frame, value, interp=None):
    setattr(obj, path, value)
    obj.keyframe_insert(path, frame=frame)

def constant_keys(idblock):
    ad = idblock.animation_data
    if not (ad and ad.action):
        return
    fcs = list(getattr(ad.action, "fcurves", []) or [])
    for layer in getattr(ad.action, "layers", []):
        for strip in layer.strips:
            for cb in strip.channelbags:
                fcs += list(cb.fcurves)
    for fc in fcs:
        for kp in fc.keyframe_points:
            kp.interpolation = "CONSTANT"

# ------------------------------------------------------------------ world / lights / set
def lights(mood="day"):
    sc = bpy.context.scene
    sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN")); _link(sun)
    sun.data.angle = R(8)
    sun.rotation_euler = (R(50), R(-12), R(-35))
    fill = bpy.data.objects.new("fill", bpy.data.lights.new("fill", "AREA")); _link(fill)
    fill.data.size = 10; fill.location = (-8, -12, 9); fill.rotation_euler = (R(55), 0, R(-35))
    world = bpy.data.worlds.new("w"); sc.world = world; world.use_nodes = True
    bg = world.node_tree.nodes["Background"]
    if mood == "sunset":
        sun.data.energy = 2.4; sun.data.color = (1.0, 0.62, 0.35)
        sun.rotation_euler = (R(75), R(-10), R(-60))
        fill.data.energy = 700; fill.data.color = (0.7, 0.6, 1.0)
        sky = (0.95, 0.55, 0.35)
    elif mood == "dark":
        sun.data.energy = 0.6; sun.data.color = (0.6, 0.7, 1.0)
        fill.data.energy = 250
        sky = (0.1, 0.12, 0.25)
    else:
        sun.data.energy = 2.6
        fill.data.energy = 900
        sky = (0.45, 0.68, 0.95)
    bg.inputs["Color"].default_value = (*sky, 1)
    bg.inputs["Strength"].default_value = 0.45
    # kameranın gördüğü gökyüzü: backdrop görselinin üst rengiyle eşleşsin (ışığı değiştirmez)
    nt = world.node_tree
    cam_sky = {"day": (0.03, 0.35, 0.92), "sunset": (0.85, 0.42, 0.3), "dark": (0.02, 0.03, 0.09)}.get(mood, (0.03, 0.35, 0.92))
    bg2 = nt.nodes.new("ShaderNodeBackground"); bg2.inputs["Color"].default_value = (*cam_sky, 1)
    lp = nt.nodes.new("ShaderNodeLightPath"); mix = nt.nodes.new("ShaderNodeMixShader")
    out = nt.nodes["World Output"]
    nt.links.new(lp.outputs["Is Camera Ray"], mix.inputs[0])
    nt.links.new(bg.outputs[0], mix.inputs[1]); nt.links.new(bg2.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs["Surface"])
    backdrop(mood)
    return sun, fill

SET_DIR = os.path.join(HERE, "sets")

def backdrop(mood="day", radius=80.0, tiles=4, stretch=1.25, bottom=-8.0):
    """Uzak manzara: Higgsfield görseli, şehri saran silindire aynalı döşenir. Sadece kamerada görünür."""
    path = os.path.join(SET_DIR, "backdrop_day.jpg")
    if not os.path.exists(path):
        return None
    img = bpy.data.images.load(path, check_existing=True)
    aspect = img.size[0] / img.size[1]
    h = (2 * math.pi * radius / tiles) / aspect * stretch
    bpy.ops.mesh.primitive_cylinder_add(vertices=160, radius=radius, depth=h, location=(0, 2, bottom + h / 2),
                                        end_fill_type="NOTHING")
    o = bpy.context.object; o.name = "backdrop"
    m = bpy.data.materials.new("backdrop"); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    uv = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (tiles, 1, 1)
    tex = nt.nodes.new("ShaderNodeTexImage"); tex.image = img; tex.extension = "MIRROR"
    tint = {"day": ((1, 1, 1), 1.0), "sunset": ((1.0, 0.66, 0.5), 0.85), "dark": ((0.35, 0.4, 0.7), 0.3)}.get(mood, ((1, 1, 1), 1.0))
    mul = nt.nodes.new("ShaderNodeMix"); mul.data_type = "RGBA"; mul.blend_type = "MULTIPLY"
    mul.inputs["Factor"].default_value = 1.0; mul.inputs[7].default_value = (*tint[0], 1)
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs["Strength"].default_value = tint[1]
    outn = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(uv.outputs["UV"], mp.inputs["Vector"]); nt.links.new(mp.outputs["Vector"], tex.inputs["Vector"])
    nt.links.new(tex.outputs["Color"], mul.inputs[6]); nt.links.new(mul.outputs[2], em.inputs["Color"])
    nt.links.new(em.outputs[0], outn.inputs["Surface"])
    o.data.materials.append(m)
    for a in ("visible_diffuse", "visible_glossy", "visible_transmission", "visible_shadow", "visible_volume_scatter"):
        if hasattr(o, a):
            setattr(o, a, False)
    return o

def ground(color=(0.06, 0.36, 0.05), size=180):
    m = bpy.data.materials.new("grass"); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = 0.7
    br = nt.nodes.new("ShaderNodeTexBrick"); br.offset = 0; br.squash = 1
    br.inputs["Scale"].default_value = 2.0
    br.inputs["Mortar Size"].default_value = 0.05; br.inputs["Mortar Smooth"].default_value = 0.6
    br.inputs["Brick Width"].default_value = 2.0; br.inputs["Row Height"].default_value = 2.0
    br.inputs["Color1"].default_value = (*color, 1)
    br.inputs["Color2"].default_value = (color[0] * 0.92, color[1] * 0.94, color[2] * 0.9, 1)
    br.inputs["Mortar"].default_value = (color[0] * 0.35, color[1] * 0.35, color[2] * 0.35, 1)
    tc = nt.nodes.new("ShaderNodeTexCoord"); nt.links.new(tc.outputs["Object"], br.inputs["Vector"])
    bu = nt.nodes.new("ShaderNodeBump"); bu.inputs["Strength"].default_value = 0.5; bu.invert = True
    nt.links.new(br.outputs["Fac"], bu.inputs["Height"])
    nt.links.new(br.outputs["Color"], b.inputs["Base Color"])
    nt.links.new(bu.outputs["Normal"], b.inputs["Normal"])
    bpy.ops.mesh.primitive_plane_add(size=size, location=(0, 0, 0))
    g = bpy.context.object; g.name = "ground"; g.data.materials.append(m)
    return g

def paving(color, scale=1.6):
    """Taş döşeme: hafif renk oynaması + derz çizgileri."""
    m = bpy.data.materials.new("paving"); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = 0.85
    br = nt.nodes.new("ShaderNodeTexBrick"); br.offset = 0.5
    br.inputs["Scale"].default_value = scale
    br.inputs["Mortar Size"].default_value = 0.03; br.inputs["Mortar Smooth"].default_value = 0.4
    br.inputs["Brick Width"].default_value = 1.2; br.inputs["Row Height"].default_value = 0.6
    br.inputs["Bias"].default_value = 0.0
    br.inputs["Color1"].default_value = (*color, 1)
    br.inputs["Color2"].default_value = (color[0] * 0.86, color[1] * 0.85, color[2] * 0.82, 1)
    br.inputs["Mortar"].default_value = (color[0] * 0.55, color[1] * 0.55, color[2] * 0.55, 1)
    tc = nt.nodes.new("ShaderNodeTexCoord"); nt.links.new(tc.outputs["Object"], br.inputs["Vector"])
    bu = nt.nodes.new("ShaderNodeBump"); bu.inputs["Strength"].default_value = 0.35; bu.invert = True
    nt.links.new(br.outputs["Fac"], bu.inputs["Height"])
    nt.links.new(br.outputs["Color"], b.inputs["Base Color"])
    nt.links.new(bu.outputs["Normal"], b.inputs["Normal"])
    return m

def house(loc, rot_z=0, wall=(0.92, 0.86, 0.72), roof=(0.65, 0.18, 0.12), w=6, d=5, h=5):
    root = empty("house", loc)
    box("walls", (w, d, h), (loc[0], loc[1], h / 2), mat("wall", wall, 0.8), 0.1, root)
    rm = mat("roof", roof, 0.7)
    # gable roof from two slabs
    for s in (-1, 1):
        box("roof", (w + 0.6, d * 0.62, 0.35), (loc[0], loc[1] + s * d * 0.24, h + d * 0.2), rm, 0.05, root,
            rot=(R(-35 * s), 0, 0))
    box("door", (1.2, 0.1, 2.2), (loc[0], loc[1] - d / 2 - 0.02, 1.1), mat("door", (0.35, 0.2, 0.1), 0.7), 0.03, root)
    win = mat("window", (0.65, 0.85, 1.0), 0.1, emit=0.3)
    for wx in (-w * 0.3, w * 0.3):
        box("win", (1.0, 0.1, 1.0), (loc[0] + wx, loc[1] - d / 2 - 0.02, h * 0.62), win, 0.02, root)
    root.rotation_euler[2] = R(rot_z)
    return root

def tree(loc, s=1.0):
    root = empty("tree", loc)
    box("trunk", (0.8 * s, 0.8 * s, 3 * s), (loc[0], loc[1], 1.5 * s), mat("trunk", (0.35, 0.22, 0.12), 0.8), 0.05, root)
    lm = mat("leaves", (0.1, 0.45, 0.12), 0.8)
    box("leaf1", (3 * s, 3 * s, 2.4 * s), (loc[0], loc[1], 3.6 * s), lm, 0.15, root)
    box("leaf2", (2 * s, 2 * s, 1.6 * s), (loc[0], loc[1], 5.2 * s), lm, 0.15, root)
    return root

def lamp(loc):
    cyl("post", 0.12, 4, (loc[0], loc[1], 2), mat("post", (0.15, 0.15, 0.17), 0.4))
    box("lampbox", (0.5, 0.5, 0.6), (loc[0], loc[1], 4.2), mat("lamp", (1.0, 0.85, 0.5), 0.3, emit=1.5), 0.05)

def town(mood="day", dress=True):
    """Town square: plaza tiles, ring of houses, trees, lamps."""
    ground()
    box("plaza", (22, 22, 0.1), (0, 2, 0.05), paving((0.62, 0.6, 0.56)), 0.02)
    palette = [((0.92, 0.86, 0.72), (0.65, 0.18, 0.12)), ((0.7, 0.82, 0.95), (0.2, 0.25, 0.45)),
               ((0.95, 0.75, 0.75), (0.45, 0.15, 0.2)), ((0.85, 0.92, 0.7), (0.3, 0.35, 0.15)),
               ((0.95, 0.9, 0.55), (0.5, 0.3, 0.1))]
    spots = [(-16, 16, 20), (-6, 19, 5), (6, 19, -5), (16, 16, -20), (-21, 5, 70), (21, 5, -70), (-21, -8, 85), (21, -8, -85)]
    for i, (x, y, rz) in enumerate(spots):
        wall, roof = palette[i % len(palette)]
        house((x, y, 0), rz, wall, roof, w=6 + (i % 2), h=5 + (i % 3))
    for x, y, s in [(-11, 12, 1.0), (11, 12, 1.1), (-26, 14, 1.3), (26, 14, 1.2), (0, 28, 1.4), (-14, 30, 1.2), (14, 30, 1.3)]:
        tree((x, y, 0), s)
    for x, y in [(-9, -4), (9, -4), (-9, 9), (9, 9)]:
        lamp((x, y))
    if dress:
        dressing()

def bush(loc, s=1.0, color=(0.12, 0.5, 0.1)):
    m = mat("bush", color, 0.85)
    box("bush", (1.6 * s, 1.2 * s, 1.0 * s), (loc[0], loc[1], 0.5 * s), m, 0.3)
    box("bush", (1.0 * s, 0.9 * s, 0.6 * s), (loc[0] + 0.2 * s, loc[1], 1.1 * s), m, 0.25)

def flowers(loc, n=4, rng=None):
    rng = rng or random.Random(int(loc[0] * 7 + loc[1] * 13))
    box("bed", (n * 0.7 + 0.3, 0.8, 0.35), (loc[0], loc[1], 0.17), mat("bed", (0.4, 0.25, 0.12), 0.9), 0.05)
    cols = [(1.0, 0.25, 0.3), (1.0, 0.85, 0.2), (0.95, 0.5, 0.9), (1.0, 1.0, 1.0), (0.3, 0.55, 1.0)]
    for i in range(n):
        x = loc[0] - (n - 1) * 0.35 + i * 0.7
        box("stem", (0.08, 0.08, 0.45), (x, loc[1], 0.55), mat("stem", (0.1, 0.45, 0.1), 0.8), 0)
        box("petal", (0.32, 0.32, 0.22), (x, loc[1], 0.85), mat("petal", rng.choice(cols), 0.6), 0.06)

def fence(p0, p1, h=1.0):
    wm = mat("fence", (0.95, 0.93, 0.88), 0.7)
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    L = math.hypot(dx, dy); ang = math.atan2(dy, dx)
    n = max(2, int(L / 0.7))
    for i in range(n + 1):
        t = i / n
        box("picket", (0.18, 0.18, h), (p0[0] + dx * t, p0[1] + dy * t, h / 2), wm, 0.03)
    cx, cy = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    for z in (h * 0.35, h * 0.75):
        box("rail", (L, 0.1, 0.12), (cx, cy, z), wm, 0.02, rot=(0, 0, ang))

def bunting(p0, p1, z=3.9, sag=0.6):
    cols = [(1.0, 0.25, 0.25), (1.0, 0.8, 0.15), (0.25, 0.6, 1.0), (0.3, 0.85, 0.35), (0.95, 0.45, 0.9)]
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]; L = math.hypot(dx, dy); ang = math.atan2(dy, dx)
    n = int(L / 0.9)
    for i in range(1, n):
        t = i / n
        zz = z - sag * 4 * t * (1 - t)
        box("flag", (0.5, 0.05, 0.5), (p0[0] + dx * t, p0[1] + dy * t, zz - 0.25), mat("flag", cols[i % len(cols)], 0.6), 0.02,
            rot=(0, R(45), ang))
    cyl("string", 0.03, L, ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, z - sag * 0.6), mat("string", (0.2, 0.2, 0.2), 0.8),
        rot=(0, R(90), ang), verts=6)

def stall(loc, rot_z=0, color=(0.95, 0.3, 0.3)):
    x, y = loc[0], loc[1]
    root = empty("stall", (x, y, 0))
    wood = mat("wood", (0.55, 0.36, 0.2), 0.8)
    box("counter", (3.2, 1.2, 1.1), (x, y, 0.55), wood, 0.06, root)
    for sx in (-1.5, 1.5):
        for sy in (-0.5, 0.5):
            box("post", (0.18, 0.18, 2.8), (x + sx, y + sy, 1.4), wood, 0.03, root)
    for i in range(6):
        c = color if i % 2 == 0 else (1, 1, 1)
        box("awning", (0.56, 1.8, 0.14), (x - 1.4 + i * 0.56, y - 0.2, 2.85), mat("awn", c, 0.6), 0.02, root, rot=(R(-12), 0, 0))
    fruit = [(1.0, 0.85, 0.1), (0.9, 0.15, 0.15), (0.3, 0.75, 0.2), (1.0, 0.55, 0.1)]
    for i in range(5):
        box("fruit", (0.35, 0.35, 0.35), (x - 1.1 + i * 0.55, y - 0.2, 1.28), mat("fruit", fruit[i % 4], 0.5), 0.1, root)
    root.rotation_euler[2] = R(rot_z)
    return root

def dressing():
    """Arka plan doluluğu: ikinci halka evler, ağaçlar, çalılar, çit, bayraklar, tezgâhlar, uzak figüranlar."""
    rng = random.Random(7)
    palette = [((0.92, 0.86, 0.72), (0.65, 0.18, 0.12)), ((0.7, 0.82, 0.95), (0.2, 0.25, 0.45)),
               ((0.95, 0.75, 0.75), (0.45, 0.15, 0.2)), ((0.85, 0.92, 0.7), (0.3, 0.35, 0.15)),
               ((0.95, 0.9, 0.55), (0.5, 0.3, 0.1)), ((0.8, 0.7, 0.95), (0.35, 0.2, 0.55))]
    for i, a in enumerate(range(-30, 215, 20)):
        r = 33 + (i % 3) * 5
        x, y = r * math.cos(R(a)), 2 + r * math.sin(R(a))
        wall, roof = palette[(i + 2) % len(palette)]
        house((x, y, 0), a - 90 + rng.uniform(-8, 8), wall, roof, w=6 + i % 3, d=5, h=5 + (i % 4))
    for i in range(26):
        a = R(rng.uniform(-40, 220)); r = rng.uniform(26, 52)
        tree((r * math.cos(a), 2 + r * math.sin(a), 0), rng.uniform(0.9, 1.6))
    for x in (-8, -4, 4, 8):
        bush((x, 14.2), rng.uniform(0.8, 1.1))
    for y in (-6, 0, 6):
        bush((-12.4, y), 0.9); bush((12.4, y), 0.9)
    for x, y in ((-16, 12.5), (-6, 15.5), (6, 15.5), (16, 12.5), (-18, 1.0), (18, 1.0)):
        flowers((x, y), 4, rng)
    fence((-19.5, 11.5), (-12.5, 13.5)); fence((12.5, 13.5), (19.5, 11.5))
    bunting((-9, 9), (9, 9))
    bunting((-9, 9), (-9, -4), z=3.9, sag=0.5); bunting((9, 9), (9, -4), z=3.9, sag=0.5)
    stall((-15.5, 5.5), 70, (0.95, 0.3, 0.3)); stall((15.5, 5.5), -70, (0.25, 0.55, 1.0))
    for i, (x, y, rz) in enumerate(((-14.2, 4.0, -110), (14.4, 3.6, 110), (-7.5, 16.0, 180), (8.5, 16.4, 160), (-17, -4, -80))):
        k = random_kid(60 + i, (x, y, 0), rot=rz, face=["joy", "grin", "cute", "smug", "joy"][i])
        k.preset(1, "idle")

# ------------------------------------------------------------------ faces
_ATLAS = None
def _atlas():
    global _ATLAS
    if _ATLAS is None:
        meta = json.load(open(os.path.join(FACE_DIR, "atlas.json")))
        img = bpy.data.images.load(os.path.join(FACE_DIR, "atlas.png"))
        _ATLAS = (meta, img)
    return _ATLAS

def head_material(skin):
    """Skin material with the expression atlas projected on the -Y face. Returns (mat, set_face)."""
    meta, img = _atlas()
    COLS, ROWS, FACES = meta["cols"], meta["rows"], meta["faces"]
    m = bpy.data.materials.new("head"); m.use_nodes = True
    nt = m.node_tree; N = nt.nodes.new; L = nt.links.new
    bsdf = nt.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (*skin, 1); bsdf.inputs["Roughness"].default_value = 0.45
    tco = N("ShaderNodeTexCoord"); sep = N("ShaderNodeSeparateXYZ"); L(tco.outputs["Object"], sep.inputs[0])
    nsep = N("ShaderNodeSeparateXYZ"); L(tco.outputs["Normal"], nsep.inputs[0])
    def mn(op, a, b=None, c=None):
        n = N("ShaderNodeMath"); n.operation = op
        for i, v in enumerate((a, b, c)):
            if v is None: continue
            if isinstance(v, (int, float)): n.inputs[i].default_value = v
            else: L(v, n.inputs[i])
        return n.outputs[0]
    FW = 1.18
    u = mn("MULTIPLY_ADD", sep.outputs["X"], 1 / FW, 0.5)
    v = mn("MULTIPLY_ADD", sep.outputs["Z"], 1 / FW, 0.5)
    offU = N("ShaderNodeValue"); offV = N("ShaderNodeValue")
    au = mn("ADD", mn("DIVIDE", u, float(COLS)), offU.outputs[0])
    av = mn("ADD", mn("DIVIDE", v, float(ROWS)), offV.outputs[0])
    vec = N("ShaderNodeCombineXYZ"); L(au, vec.inputs[0]); L(av, vec.inputs[1])
    tex = N("ShaderNodeTexImage"); tex.image = img; tex.extension = "CLIP"; tex.interpolation = "Cubic"
    L(vec.outputs[0], tex.inputs[0])
    inside = mn("MULTIPLY", mn("MULTIPLY", mn("GREATER_THAN", u, 0.0), mn("LESS_THAN", u, 1.0)),
                mn("MULTIPLY", mn("GREATER_THAN", v, 0.0), mn("LESS_THAN", v, 1.0)))
    front = mn("LESS_THAN", nsep.outputs["Y"], -0.25)
    fac = mn("MULTIPLY", mn("MULTIPLY", inside, front), tex.outputs["Alpha"])
    mix = N("ShaderNodeMix"); mix.data_type = "RGBA"
    L(fac, mix.inputs[0]); mix.inputs[6].default_value = (*skin, 1)
    L(tex.outputs["Color"], mix.inputs[7]); L(mix.outputs[2], bsdf.inputs["Base Color"])

    def set_face(name, frame=None):
        i = FACES.index(name)
        offU.outputs[0].default_value = (i % COLS) / COLS
        offV.outputs[0].default_value = (ROWS - 1 - i // COLS) / ROWS
        if frame is not None:
            offU.outputs[0].keyframe_insert("default_value", frame=frame)
            offV.outputs[0].keyframe_insert("default_value", frame=frame)
            constant_keys(nt)
    return m, set_face

# ------------------------------------------------------------------ characters
SKINS = [(0.85, 0.52, 0.32), (0.95, 0.72, 0.55), (0.55, 0.33, 0.2), (0.98, 0.82, 0.62), (0.7, 0.45, 0.28)]
SHIRTS = [(0.85, 0.12, 0.12), (0.12, 0.35, 0.85), (0.15, 0.6, 0.25), (0.6, 0.2, 0.7), (0.95, 0.75, 0.1),
          (0.1, 0.6, 0.65), (0.9, 0.45, 0.6), (0.3, 0.3, 0.32), (0.95, 0.95, 0.95)]
PANTS = [(0.1, 0.1, 0.12), (0.15, 0.2, 0.4), (0.3, 0.22, 0.15), (0.25, 0.25, 0.28), (0.05, 0.08, 0.16)]

class Char:
    def __init__(self, name, skin, shirt, pants, face="smug", acc=(), loc=(0, 0, 0), rot=0, hoodie=False):
        self.name = name
        self.root = root = empty(f"{name}_root")
        shirt_m = mat("shirt", shirt, 0.6); pants_m = mat("pants", pants, 0.6); skin_m = mat("skin", skin, 0.45)
        self.torso = torso = box(f"{name}_torso", (2, 1, 2), (0, 0, 3), shirt_m, parent=root)
        if hoodie:
            box("pocket", (1.2, 0.05, 0.5), (0, -0.52, 2.45), shirt_m, 0.03, torso)
            wm = mat("string", (0.95, 0.95, 0.95), 0.3)
            for sx in (-0.25, 0.25):
                box("str", (0.06, 0.04, 0.5), (sx, -0.52, 3.55), wm, 0.01, torso)
        self.neck = neck = empty(f"{name}_neck", (0, 0, 4.0), torso)
        hm, self._set_face = head_material(skin)
        self.head = head = box(f"{name}_head", (1.25, 1.2, 1.2), (0, 0, 4.62), hm, 0.32, neck)
        self.shL = empty(f"{name}_shL", (-1.5, 0, 3.8), torso); self.shR = empty(f"{name}_shR", (1.5, 0, 3.8), torso)
        aL = box("armL", (1, 1, 2), (-1.5, 0, 3), shirt_m, parent=self.shL)
        aR = box("armR", (1, 1, 2), (1.5, 0, 3), shirt_m, parent=self.shR)
        if hoodie:
            box("handL", (0.98, 0.98, 0.35), (-1.5, 0, 2.15), skin_m, 0.06, aL)
            box("handR", (0.98, 0.98, 0.35), (1.5, 0, 2.15), skin_m, 0.06, aR)
        else:
            aL.data.materials[0] = skin_m if shirt == skin else shirt_m
        self.hipL = empty(f"{name}_hipL", (-0.5, 0, 2.0), torso); self.hipR = empty(f"{name}_hipR", (0.5, 0, 2.0), torso)
        box("legL", (0.98, 1, 2), (-0.5, 0, 1), pants_m, parent=self.hipL)
        box("legR", (0.98, 1, 2), (0.5, 0, 1), pants_m, parent=self.hipR)
        for a in acc:
            ACCESSORIES[a](self)
        self.set_face(face)
        root.location = loc
        root.rotation_euler[2] = R(rot)

    def set_face(self, name, frame=None):
        self._set_face(name, frame)

    def pose(self, frame, **p):
        """p: armL/armR=(rx,ry,rz) deg, legL/legR=(rx,..), head=(rx,ry,rz), z=root height, rz=root yaw,
        x/y = root position."""
        m = {"armL": self.shL, "armR": self.shR, "legL": self.hipL, "legR": self.hipR, "head": self.neck}
        for k, obj in m.items():
            if k in p:
                v = p[k]
                obj.rotation_euler = (R(v[0]), R(v[1] if len(v) > 1 else 0), R(v[2] if len(v) > 2 else 0))
                obj.keyframe_insert("rotation_euler", frame=frame)
        if any(k in p for k in ("x", "y", "z")):
            l = list(self.root.location)
            for i, k in enumerate("xyz"):
                if k in p: l[i] = p[k]
            self.root.location = l
            self.root.keyframe_insert("location", frame=frame)
        if "rz" in p:
            self.root.rotation_euler[2] = R(p["rz"])
            self.root.keyframe_insert("rotation_euler", frame=frame)

    def preset(self, frame, name, **extra):
        P = POSES[name].copy(); P.update(extra)
        self.pose(frame, **P)

POSES = {
    "idle":    dict(armL=(0, 5), armR=(0, -5), legL=(0,), legR=(0,), head=(0, 0, 0)),
    "hold":    dict(armL=(-55, 0, -8), armR=(-55, 0, 8), legL=(0,), legR=(0,), head=(12, 0, 0)),
    "kneel":   dict(armL=(-20, 5), armR=(-20, -5), legL=(90,), legR=(90,), head=(25, 0, 0), z=-1.5),
    "point":   dict(armR=(-85, 0, 0), armL=(0, 5), head=(0, 0, 0)),
    "arms_up": dict(armL=(0, 150), armR=(0, -150), head=(-10, 0, 0)),
    "shock":   dict(armL=(0, 55), armR=(0, -55), head=(-8, 0, 0)),
    "cross":   dict(armL=(-80, 0, 40), armR=(-80, 0, -40), head=(0, 0, 0)),
    "whisperL": dict(armR=(-60, 0, 30), armL=(0, 5), head=(5, 18, 15)),
    "whisperR": dict(armL=(-60, 0, -30), armR=(0, -5), head=(5, -18, -15)),
    "cower":   dict(armL=(-100, 0, -30), armR=(-100, 0, 30), head=(20, 0, 0), legL=(-15,), legR=(15,)),
}

def walk_cycle(ch, f0, f1, amp=30, period=12):
    for f in range(f0, f1 + 1, period // 2):
        s = 1 if ((f - f0) // (period // 2)) % 2 == 0 else -1
        ch.pose(f, legL=(amp * s,), legR=(-amp * s,), armL=(-amp * s * 0.8, 5), armR=(amp * s * 0.8, -5))

# accessories ---------------------------------------------------------
def acc_headphones(ch):
    pm = mat("phones", (0.2, 0.9, 0.05), 0.35, emit=0.05); pb = mat("phonesdark", (0.04, 0.04, 0.05), 0.4)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.78, minor_radius=0.07, location=(0, 0, 4.72), rotation=(R(90), 0, 0))
    b = bpy.context.object; b.data.materials.append(pm); parent_keep(b, ch.head)
    for sx in (-1, 1):
        c = cyl("cup", 0.33, 0.22, (sx * 0.72, 0, 4.6), pm, rot=(0, R(90), 0), parent=ch.head, verts=32)
        bv = c.modifiers.new("b", "BEVEL"); bv.width = 0.05; bv.segments = 3
        cyl("pad", 0.2, 0.05, (sx * 0.84, 0, 4.6), pb, rot=(0, R(90), 0), parent=ch.head, verts=32)

def acc_crown(ch):
    gm = mat("gold", (1.0, 0.72, 0.15), 0.25, emit=0.2, metal=0.8)
    box("crownband", (1.15, 1.1, 0.3), (0, 0, 5.3), gm, 0.03, ch.head)
    for x in (-0.45, 0, 0.45):
        box("spike", (0.22, 0.22, 0.4), (x, -0.45, 5.6), gm, 0.03, ch.head)
        box("spike", (0.22, 0.22, 0.4), (x, 0.45, 5.6), gm, 0.03, ch.head)

def acc_cap(ch, color=(0.85, 0.12, 0.12)):
    cm = mat("cap", color, 0.6)
    box("cap", (1.3, 1.25, 0.4), (0, 0, 5.25), cm, 0.12, ch.head)
    box("brim", (1.1, 0.7, 0.1), (0, -0.85, 5.1), cm, 0.04, ch.head)

def acc_hair(ch, color=(0.15, 0.1, 0.06)):
    hm = mat("hair", color, 0.7)
    box("hair", (1.35, 1.3, 0.45), (0, 0.05, 5.2), hm, 0.15, ch.head)
    box("hairback", (1.35, 0.3, 0.9), (0, 0.55, 4.8), hm, 0.1, ch.head)

def acc_glasses(ch):
    gm = mat("glass", (0.05, 0.05, 0.05), 0.3)
    for sx in (-0.27, 0.27):
        box("lens", (0.4, 0.05, 0.28), (sx, -0.64, 4.78), gm, 0.03, ch.head)

ACCESSORIES = {"headphones": acc_headphones, "crown": acc_crown, "cap": acc_cap, "hair": acc_hair, "glasses": acc_glasses}

def kubo(**kw):
    return Char("kubo", (0.85, 0.52, 0.32), (0.95, 0.25, 0.02), (0.03, 0.05, 0.16), acc=("headphones",), hoodie=True, **kw)

def random_kid(i, loc, rot=0, face=None, rng=None):
    rng = rng or random.Random(i)
    acc = rng.choice([(), ("hair",), ("cap",), ("hair", "glasses"), ("hair",)])
    return Char(f"kid{i}", rng.choice(SKINS), rng.choice(SHIRTS), rng.choice(PANTS),
                face=face or rng.choice(["smug", "cute", "joy", "grin", "sparkle"]), acc=acc, loc=loc, rot=rot)

# ------------------------------------------------------------------ pets
def _group(name, loc, rot_z=0, scale=1.0):
    g = empty(name, (0, 0, 0))
    return g

class Rig:
    """Wraps a group empty; extra named parts as attributes, everything else delegates to the object."""
    def __init__(self, obj, **parts):
        object.__setattr__(self, "obj", obj); object.__setattr__(self, "parts", parts)
    def __getattr__(self, k):
        parts = object.__getattribute__(self, "parts")
        return parts[k] if k in parts else getattr(object.__getattribute__(self, "obj"), k)
    def __setattr__(self, k, v):
        setattr(object.__getattribute__(self, "obj"), k, v)

def _finish(g, loc, rot_z, scale, **parts):
    g.location = loc; g.rotation_euler[2] = R(rot_z); g.scale = (scale,) * 3
    return Rig(g, **parts)

def wolf(loc, rot_z=0, scale=1.0, color=(0.55, 0.57, 0.62)):
    g = empty("wolf")
    fm = mat("fur", color, 0.8); dm = mat("furdark", tuple(c * 0.6 for c in color), 0.8)
    em = mat("eyeY", (1.0, 0.85, 0.1), 0.3, emit=1.0)
    box("body", (1.0, 2.2, 1.0), (0, 0.2, 1.3), fm, 0.15, g)
    hd = empty("wolf_head", (0, -1.0, 1.7), g)
    box("head", (0.9, 0.9, 0.85), (0, -1.2, 1.9), fm, 0.15, hd)
    box("snout", (0.5, 0.6, 0.4), (0, -1.85, 1.75), dm, 0.08, hd)
    box("nose", (0.2, 0.1, 0.15), (0, -2.16, 1.88), mat("nose", (0.03, 0.03, 0.03)), 0.03, hd)
    for sx in (-0.28, 0.28):
        box("ear", (0.25, 0.15, 0.4), (sx, -1.05, 2.45), fm, 0.04, hd)
        box("eye", (0.14, 0.05, 0.1), (sx * 0.8, -1.66, 2.05), em, 0.02, hd)
    for x in (-0.32, 0.32):
        for y in (-0.6, 1.0):
            box("leg", (0.3, 0.3, 0.9), (x, y, 0.45), dm, 0.05, g)
    box("tail", (0.25, 1.0, 0.25), (0, 1.6, 1.7), fm, 0.06, g, rot=(R(-35), 0, 0))
    return _finish(g, loc, rot_z, scale, head=hd)

def owl(loc, rot_z=0, scale=1.0):
    g = empty("owl")
    bm = mat("owlbody", (0.55, 0.38, 0.22), 0.8); lm = mat("owlbelly", (0.9, 0.8, 0.6), 0.8)
    wm = mat("white", (0.97, 0.97, 0.97), 0.3); km = mat("black", (0.02, 0.02, 0.02), 0.3)
    box("body", (1.0, 0.9, 1.3), (0, 0, 0.75), bm, 0.2, g)
    box("belly", (0.6, 0.05, 0.6), (0, -0.46, 0.6), lm, 0.08, g)
    for sx in (-0.24, 0.24):
        cyl("eye", 0.2, 0.05, (sx, -0.47, 1.1), wm, rot=(R(90), 0, 0), parent=g)
        cyl("pupil", 0.09, 0.06, (sx, -0.5, 1.1), km, rot=(R(90), 0, 0), parent=g)
        box("tuft", (0.18, 0.15, 0.3), (sx * 1.5, 0, 1.5), bm, 0.03, g)
        box("wing", (0.15, 0.7, 0.9), (sx * 2.3, 0.05, 0.75), bm, 0.06, g)
    box("beak", (0.16, 0.12, 0.16), (0, -0.5, 0.92), mat("beak", (1.0, 0.6, 0.1)), 0.03, g)
    return _finish(g, loc, rot_z, scale)

def dragon(loc, rot_z=0, scale=1.0):
    """Golden blocky dragon facing -Y. Parts: neck (pivot: whole neck+head), head, glow, wingL/wingR, tail."""
    g = empty("dragon")
    gm = mat("dgold", (1.0, 0.68, 0.1), 0.3, emit=0.1, metal=0.6)
    dm = mat("dgold2", (0.75, 0.38, 0.05), 0.35, metal=0.5)
    wm = mat("dwing", (0.9, 0.3, 0.06), 0.5)
    km = mat("black", (0.02, 0.02, 0.02), 0.3)
    box("body", (2.8, 4.6, 2.4), (0, 0.6, 3.2), gm, 0.35, g)
    box("belly", (2.0, 3.8, 0.2), (0, 0.4, 2.0), dm, 0.08, g)
    for i, y in enumerate((-1.0, 0.2, 1.4, 2.6)):
        box("spike", (0.35, 0.6, 0.7 - i * 0.08), (0, y, 4.55), dm, 0.05, g, rot=(R(-20), 0, 0))
    neck = empty("dneck", (0, -1.5, 3.9), g)
    box("neck", (1.5, 1.5, 2.6), (0, -2.4, 4.8), gm, 0.25, neck, rot=(R(42), 0, 0))
    hd = empty("dhead", (0, -3.4, 5.6), neck)
    box("head", (2.1, 2.3, 1.6), (0, -4.0, 5.9), gm, 0.3, hd)
    box("snout", (1.6, 1.6, 0.9), (0, -5.5, 5.6), gm, 0.2, hd)
    box("jaw", (1.5, 1.9, 0.45), (0, -5.2, 4.95), dm, 0.1, hd)
    em = mat("deye", (1.0, 0.25, 0.05), 0.3, emit=8.0)
    for sx in (-0.5, 0.5):
        box("eye", (0.42, 0.1, 0.3), (sx, -6.33, 5.82), em, 0.03, hd)
        box("brow", (0.6, 0.14, 0.14), (sx, -6.36, 6.08), dm, 0.03, hd, rot=(0, R(-18 if sx < 0 else 18), 0))
        box("nostril", (0.14, 0.06, 0.1), (sx * 0.4, -6.33, 5.42), km, 0.02, hd)
        box("horn", (0.32, 1.5, 0.32), (sx * 0.95, -2.9, 7.0), dm, 0.06, hd, rot=(R(-35), 0, 0))
    for x in (-0.5, 0.0, 0.5):
        box("tooth", (0.14, 0.12, 0.22), (x, -6.25, 5.08), mat("white", (0.97, 0.97, 0.97), 0.3), 0.02, hd)
    glow = box("mouthglow", (1.1, 0.4, 0.4), (0, -6.4, 5.2), mat("fire", (1.0, 0.45, 0.05), 0.5, emit=0.0), 0.12, hd)
    wings = []
    for s in (-1, 1):
        pv = empty("wingpivot", (s * 1.35, -0.4, 4.2), g)
        box("wingbone", (4.6, 0.35, 0.35), (s * 3.6, -0.6, 5.6), dm, 0.08, pv, rot=(0, R(-28 * s), 0))
        box("wing", (4.4, 2.8, 0.14), (s * 3.5, 0.9, 5.3), wm, 0.05, pv, rot=(0, R(-28 * s), 0))
        wings.append(pv)
    for x in (-0.95, 0.95):
        for y in (-1.0, 2.2):
            box("dleg", (0.95, 0.95, 2.2), (x, y, 1.1), dm, 0.12, g)
            box("claw", (1.0, 0.5, 0.25), (x, y - 0.6, 0.13), km, 0.05, g)
    tail = empty("dtail", (0, 2.8, 3.0), g)
    box("tail1", (1.2, 2.6, 1.0), (0, 4.0, 2.6), gm, 0.2, tail, rot=(R(18), 0, 0))
    box("tail2", (0.8, 2.2, 0.7), (0, 6.2, 2.0), gm, 0.15, tail, rot=(R(10), 0, 0))
    box("tailtip", (0.9, 0.9, 0.9), (0, 7.5, 2.0), dm, 0.1, tail, rot=(R(45), 0, 0))
    return _finish(g, loc, rot_z, scale, neck=neck, head=hd, glow=glow, wingL=wings[0], wingR=wings[1], tail=tail)

def flap(dr, f0, f1, period=10, amp=35):
    for i, f in enumerate(range(f0, f1 + 1, period // 2)):
        a = amp if i % 2 == 0 else -amp * 0.4
        dr.wingL.rotation_euler = (0, R(-a), 0); dr.wingL.keyframe_insert("rotation_euler", frame=f)
        dr.wingR.rotation_euler = (0, R(a), 0); dr.wingR.keyframe_insert("rotation_euler", frame=f)

def fire_glow(dr, frame, strength):
    b = dr.glow.data.materials[0].node_tree.nodes["Principled BSDF"]
    b.inputs["Emission Strength"].default_value = strength
    b.inputs["Emission Strength"].keyframe_insert("default_value", frame=frame)

def rock(loc, scale=1.0, cracks=False):
    g = empty("rock")
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=0.5, location=(0, 0, 0.42))
    r = bpy.context.object; r.name = "rockmesh"; r.scale = (1.1, 1.0, 0.85)
    r.data.materials.append(mat("rockm", (0.42, 0.42, 0.44), 0.9))
    bv = r.modifiers.new("b", "BEVEL"); bv.width = 0.04; bv.segments = 2
    parent_keep(r, g)
    crack_m = None
    if cracks:
        cm = bpy.data.materials.new("crack"); cm.use_nodes = True
        b = cm.node_tree.nodes["Principled BSDF"]
        b.inputs["Base Color"].default_value = (0.3, 0.9, 1.0, 1)
        b.inputs["Emission Color"].default_value = (0.3, 0.9, 1.0, 1)
        b.inputs["Emission Strength"].default_value = 0.0
        for (x, z, rot) in [(-0.15, 0.5, 30), (0.12, 0.42, -50), (0.0, 0.62, 80), (0.22, 0.58, 10)]:
            box("crack", (0.32, 0.04, 0.04), (x, -0.47, z), cm, 0, g, rot=(0, R(rot), 0))
        crack_m = cm
    return _finish(g, loc, 0, scale, crack_mat=crack_m)

def crack_glow(rk, frame, strength):
    b = rk.crack_mat.node_tree.nodes["Principled BSDF"]
    b.inputs["Emission Strength"].default_value = strength
    b.inputs["Emission Strength"].keyframe_insert("default_value", frame=frame)

def creature(loc, rot_z=0, scale=1.0):
    g = empty("creature")
    bm = mat("crbody", (0.12, 0.12, 0.16), 0.5)
    em = mat("creye", (0.3, 0.95, 1.0), 0.2, emit=6.0)
    box("body", (0.55, 0.5, 0.5), (0, 0, 0.3), bm, 0.12, g)
    for sx in (-0.13, 0.13):
        box("eye", (0.1, 0.04, 0.14), (sx, -0.26, 0.36), em, 0.02, g)
        box("ear", (0.1, 0.1, 0.2), (sx * 1.6, 0, 0.62), bm, 0.03, g, rot=(0, R(-20 if sx < 0 else 20), 0))
    for sx in (-0.15, 0.15):
        box("foot", (0.14, 0.18, 0.1), (sx, -0.05, 0.05), bm, 0.03, g)
    return _finish(g, loc, rot_z, scale)

# ------------------------------------------------------------------ camera
def camera(keys, target_keys, lens=40):
    """keys: [(frame, (x,y,z))], target_keys: [(frame, (x,y,z))]"""
    sc = bpy.context.scene
    cd = bpy.data.cameras.new("cam"); cd.lens = lens
    cam = bpy.data.objects.new("cam", cd); _link(cam); sc.camera = cam
    tgt = empty("camtarget", target_keys[0][1])
    c = cam.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
    for f, l in keys:
        cam.location = l; cam.keyframe_insert("location", frame=f)
    for f, l in target_keys:
        tgt.location = l; tgt.keyframe_insert("location", frame=f)
    return cam, tgt

def shake(cam, f0, f1, amp=0.15):
    rng = random.Random(f0)
    base = cam.location.copy()
    for f in range(f0, f1 + 1, 2):
        cam.location = base + Vector((rng.uniform(-amp, amp), 0, rng.uniform(-amp, amp)))
        cam.keyframe_insert("location", frame=f)
    cam.location = base; cam.keyframe_insert("location", frame=f1 + 2)
