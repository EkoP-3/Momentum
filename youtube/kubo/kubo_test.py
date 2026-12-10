"""Kubo test: blocky 3D mascot, soft-lit render, short animation."""
import bpy, math, sys, os
from mathutils import Vector

OUT = sys.argv[sys.argv.index("--") + 1] if "--" in sys.argv else "/tmp/kubo"
FRAMES = sys.argv[sys.argv.index("--") + 2] if "--" in sys.argv and len(sys.argv) > sys.argv.index("--") + 2 else "all"
FPS = 24

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene

# ---------- helpers ----------
def mat(name, color, rough=0.55, emit=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    if emit:
        b.inputs["Emission Color"].default_value = (*color, 1)
        b.inputs["Emission Strength"].default_value = emit
    return m

def box(name, size, loc, material, bevel=0.08, parent=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.object
    o.name = name
    o.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if bevel:
        mod = o.modifiers.new("bevel", "BEVEL")
        mod.width = bevel
        mod.segments = 4
    o.data.materials.append(material)
    for p in o.data.polygons:
        p.use_smooth = True
    if parent:
        o.parent = parent
        o.matrix_parent_inverse = parent.matrix_world.inverted()
    return o

def empty(name, loc, parent=None):
    e = bpy.data.objects.new(name, None)
    e.location = loc
    scene.collection.objects.link(e)
    if parent:
        e.parent = parent
        e.location = Vector(loc) - parent.matrix_world.translation
    bpy.context.view_layer.update()
    return e

def key(obj, path, frame, value, interp="BEZIER"):
    setattr(obj, path, value) if not isinstance(value, tuple) else None
    if isinstance(value, tuple):
        getattr(obj, path)[:] = value
    obj.keyframe_insert(path, frame=frame)

def show(obj, frames_on):
    """frames_on: list of (start, end) during which object renders."""
    obj.hide_render = True
    obj.keyframe_insert("hide_render", frame=1)
    for s, e in frames_on:
        obj.hide_render = False
        obj.keyframe_insert("hide_render", frame=s)
        obj.hide_render = True
        obj.keyframe_insert("hide_render", frame=e)
    obj.hide_viewport = obj.hide_render

S = lambda sec: int(round(sec * FPS)) + 1  # seconds -> frame

# ---------- materials ----------
M_SKIN   = mat("skin",   (0.85, 0.52, 0.32), 0.45)
M_HOODIE = mat("hoodie", (0.95, 0.25, 0.02), 0.6)
M_PANTS  = mat("pants",  (0.03, 0.05, 0.16), 0.6)
M_PHONES = mat("phones", (0.2, 0.9, 0.05), 0.35, emit=0.05)
M_PHONEB = mat("phonesdark", (0.04, 0.04, 0.05), 0.4)
M_FACE   = mat("face",   (0.02, 0.02, 0.02), 0.3)
M_WHITE  = mat("white",  (0.95, 0.95, 0.95), 0.3)
M_GRASS  = mat("grass",  (0.10, 0.45, 0.08), 0.7)
M_WALL   = mat("wall",   (0.30, 0.33, 0.52), 0.9)

# wall bump for plaster look
wn = M_WALL.node_tree
noise = wn.nodes.new("ShaderNodeTexNoise"); noise.inputs["Scale"].default_value = 60
bump = wn.nodes.new("ShaderNodeBump"); bump.inputs["Strength"].default_value = 0.15
wn.links.new(noise.outputs["Fac"], bump.inputs["Height"])
wn.links.new(bump.outputs["Normal"], wn.nodes["Principled BSDF"].inputs["Normal"])

# ---------- environment ----------
bpy.ops.mesh.primitive_plane_add(size=40, location=(0, 4, 0))
ground = bpy.context.object; ground.data.materials.append(M_GRASS)
gn = M_GRASS.node_tree
brick = gn.nodes.new("ShaderNodeTexBrick")
brick.offset = 0.0; brick.squash = 1.0
brick.inputs["Scale"].default_value = 2.0
brick.inputs["Mortar Size"].default_value = 0.05
brick.inputs["Mortar Smooth"].default_value = 0.6
brick.inputs["Brick Width"].default_value = 2.0
brick.inputs["Row Height"].default_value = 2.0
brick.inputs["Color1"].default_value = (0.06, 0.36, 0.05, 1)
brick.inputs["Color2"].default_value = (0.055, 0.34, 0.045, 1)
brick.inputs["Mortar"].default_value = (0.02, 0.12, 0.02, 1)
tc_ = gn.nodes.new("ShaderNodeTexCoord")
gn.links.new(tc_.outputs["Object"], brick.inputs["Vector"])
gb = gn.nodes.new("ShaderNodeBump"); gb.inputs["Strength"].default_value = 0.5; gb.invert = True
gn.links.new(brick.outputs["Fac"], gb.inputs["Height"])
gn.links.new(brick.outputs["Color"], gn.nodes["Principled BSDF"].inputs["Base Color"])
gn.links.new(gb.outputs["Normal"], gn.nodes["Principled BSDF"].inputs["Normal"])
bpy.ops.mesh.primitive_plane_add(size=40, location=(0, 10, 10), rotation=(math.radians(90), 0, 0))
wall = bpy.context.object; wall.data.materials.append(M_WALL)

# ---------- character rig ----------
root = empty("root", (0, 0, 0))
torso = box("torso", (2, 1, 2), (0, 0, 3), M_HOODIE, parent=root)
# hoodie pocket + strings
box("pocket", (1.2, 0.05, 0.5), (0, -0.52, 2.45), M_HOODIE, bevel=0.03, parent=torso)
box("str1", (0.06, 0.04, 0.5), (-0.25, -0.52, 3.55), M_WHITE, bevel=0.01, parent=torso)
box("str2", (0.06, 0.04, 0.5), (0.25, -0.52, 3.55), M_WHITE, bevel=0.01, parent=torso)

neck = empty("neck", (0, 0, 4.0), parent=torso)
head = box("head", (1.25, 1.2, 1.2), (0, 0, 4.62), M_SKIN, bevel=0.32, parent=neck)

# headphones: band + cups
bpy.ops.mesh.primitive_torus_add(major_radius=0.78, minor_radius=0.07, location=(0, 0, 4.72), rotation=(math.radians(90), 0, 0))
band = bpy.context.object; band.data.materials.append(M_PHONES)
band.parent = head; band.matrix_parent_inverse = head.matrix_world.inverted()
for sx in (-1, 1):
    bpy.ops.mesh.primitive_cylinder_add(radius=0.33, depth=0.22, location=(sx * 0.72, 0, 4.6), rotation=(0, math.radians(90), 0), vertices=32)
    cup = bpy.context.object; cup.data.materials.append(M_PHONES)
    bv = cup.modifiers.new("b", "BEVEL"); bv.width = 0.05; bv.segments = 3
    cup.parent = head; cup.matrix_parent_inverse = head.matrix_world.inverted()
    bpy.ops.mesh.primitive_cylinder_add(radius=0.2, depth=0.05, location=(sx * 0.84, 0, 4.6), rotation=(0, math.radians(90), 0), vertices=32)
    pad = bpy.context.object; pad.data.materials.append(M_PHONEB)
    pad.parent = head; pad.matrix_parent_inverse = head.matrix_world.inverted()

# ---------- face decal (atlas of expressions, projected on head front) ----------
import json
FACE_DIR = os.environ.get("FACE_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "faces"))
ATLAS = json.load(open(os.path.join(FACE_DIR, "atlas.json")))
COLS, ROWS, FACES = ATLAS["cols"], ATLAS["rows"], ATLAS["faces"]
M_HEAD = M_SKIN.copy(); M_HEAD.name = "head"
head.data.materials.clear(); head.data.materials.append(M_HEAD)
nt = M_HEAD.node_tree; N = nt.nodes.new; L = nt.links.new
bsdf = nt.nodes["Principled BSDF"]
tco = N("ShaderNodeTexCoord"); sep = N("ShaderNodeSeparateXYZ"); L(tco.outputs["Object"], sep.inputs[0])
nsep = N("ShaderNodeSeparateXYZ"); L(tco.outputs["Normal"], nsep.inputs[0])
def mnode(op, a, b=None):
    m = N("ShaderNodeMath"); m.operation = op
    for i, v in enumerate((a, b)):
        if v is None: continue
        if isinstance(v, (int, float)): m.inputs[i].default_value = v
        else: L(v, m.inputs[i])
    return m.outputs[0]
FW = 1.18  # width of head front covered by a face cell
u = mnode("MULTIPLY_ADD", sep.outputs["X"], None); u.node.inputs[1].default_value = 1 / FW; u.node.inputs[2].default_value = 0.5
v = mnode("MULTIPLY_ADD", sep.outputs["Z"], None); v.node.inputs[1].default_value = 1 / FW; v.node.inputs[2].default_value = 0.5
offU = N("ShaderNodeValue"); offU.name = "offU"; offV = N("ShaderNodeValue"); offV.name = "offV"
au = mnode("ADD", mnode("DIVIDE", u, float(COLS)), offU.outputs[0])
av = mnode("ADD", mnode("DIVIDE", v, float(ROWS)), offV.outputs[0])
vec = N("ShaderNodeCombineXYZ"); L(au, vec.inputs[0]); L(av, vec.inputs[1])
img = N("ShaderNodeTexImage"); img.image = bpy.data.images.load(os.path.join(FACE_DIR, "atlas.png"))
img.extension = "CLIP"; img.interpolation = "Cubic"; L(vec.outputs[0], img.inputs[0])
inside = mnode("MULTIPLY", mnode("MULTIPLY", mnode("GREATER_THAN", u, 0.0), mnode("LESS_THAN", u, 1.0)),
              mnode("MULTIPLY", mnode("GREATER_THAN", v, 0.0), mnode("LESS_THAN", v, 1.0)))
front = mnode("LESS_THAN", nsep.outputs["Y"], -0.25)
fac = mnode("MULTIPLY", mnode("MULTIPLY", inside, front), img.outputs["Alpha"])
mix = N("ShaderNodeMix"); mix.data_type = "RGBA"
L(fac, mix.inputs[0]); mix.inputs[6].default_value = bsdf.inputs["Base Color"].default_value[:]
L(img.outputs["Color"], mix.inputs[7]); L(mix.outputs[2], bsdf.inputs["Base Color"])

def set_face(name, frame=None):
    i = FACES.index(name)
    col, row = i % COLS, i // COLS
    offU.outputs[0].default_value = col / COLS
    offV.outputs[0].default_value = (ROWS - 1 - row) / ROWS
    if frame is not None:
        for n in (offU, offV):
            n.outputs[0].keyframe_insert("default_value", frame=frame)

# arms & legs with pivots
shL = empty("shL", (-1.5, 0, 3.8), parent=torso); shR = empty("shR", (1.5, 0, 3.8), parent=torso)
armL = box("armL", (1, 1, 2), (-1.5, 0, 3), M_HOODIE, parent=shL)
armR = box("armR", (1, 1, 2), (1.5, 0, 3), M_HOODIE, parent=shR)
box("handL", (0.98, 0.98, 0.35), (-1.5, 0, 2.15), M_SKIN, bevel=0.06, parent=armL)
box("handR", (0.98, 0.98, 0.35), (1.5, 0, 2.15), M_SKIN, bevel=0.06, parent=armR)
hipL = empty("hipL", (-0.5, 0, 2.0), parent=torso); hipR = empty("hipR", (0.5, 0, 2.0), parent=torso)
box("legL", (0.98, 1, 2), (-0.5, 0, 1), M_PANTS, parent=hipL)
box("legR", (0.98, 1, 2), (0.5, 0, 1), M_PANTS, parent=hipR)
# torso pivot at hips so it can bob: move torso origin? keep simple: animate root

# ---------- animation (6s) ----------
R = math.radians
scene.render.fps = FPS
scene.frame_start, scene.frame_end = 1, S(6.0)

# root: turned 35deg, then turns to camera at 2.0-2.6s, small hop at 3.2s
for t, rz, z in [(0, 35, 0), (2.0, 35, 0), (2.6, 0, 0), (3.1, 0, 0), (3.3, 0, 0.55), (3.55, 0, 0), (6, 0, 0)]:
    root.rotation_euler = (0, 0, R(rz)); root.keyframe_insert("rotation_euler", frame=S(t))
    root.location = (0, 0, z); root.keyframe_insert("location", frame=S(t))

# right arm wave 0-2s (rotate around Y axis: raise sideways), then down, then point at camera
def arm(o, t, rx, ry):
    o.rotation_euler = (R(rx), R(ry), 0); o.keyframe_insert("rotation_euler", frame=S(t))
arm(shR, 0, 0, -150)
for i, t in enumerate([0.3, 0.6, 0.9, 1.2, 1.5, 1.8]):
    arm(shR, t, 0, -165 if i % 2 == 0 else -135)
arm(shR, 2.4, 0, -5)
arm(shR, 3.1, 0, -5)
arm(shR, 3.35, 0, -60)   # surprise: arms flare
arm(shR, 3.9, 0, -5)
arm(shR, 4.6, 0, -5)
arm(shR, 5.0, 85, 0)     # point forward at camera
arm(shR, 6.0, 80, 0)
arm(shL, 0, 0, 5); arm(shL, 3.1, 0, 5); arm(shL, 3.35, 0, 60); arm(shL, 3.9, 0, 5); arm(shL, 6.0, 0, 5)

# legs: slight step during turn
for o, sgn in ((hipL, 1), (hipR, -1)):
    for t, a in [(0, 0), (2.1, 0), (2.3, 15 * sgn), (2.5, -10 * sgn), (2.7, 0), (6, 0)]:
        o.rotation_euler = (R(a), 0, 0); o.keyframe_insert("rotation_euler", frame=S(t))

# head: idle tilt, look at camera, tilt on smirk
for t, rx, ry, rz in [(0, 0, 6, -10), (1.0, 0, -6, -10), (2.0, 0, 6, -10), (2.6, 0, 0, 0),
                      (3.2, -8, 0, 0), (3.6, 0, 0, 0), (4.6, 0, 0, 0), (5.0, 0, 10, 0), (6.0, 0, 12, 0)]:
    neck.rotation_euler = (R(rx), R(ry), R(rz)); neck.keyframe_insert("rotation_euler", frame=S(t))

# idle breathing on torso scale
for t in [0, 0.75, 1.5, 2.25, 3.0, 3.75, 4.5, 5.25, 6.0]:
    i = int(t / 0.75)
    torso.scale = (1, 1, 1.0 + (0.015 if i % 2 else 0)); torso.keyframe_insert("scale", frame=S(t))

# expressions (face name, start second)
for t, f in [(0, "joy"), (2.0, "cute"), (3.15, "shock"), (4.5, "smug")]:
    set_face(f, S(t))
# make hide_render keys constant
for o in bpy.data.objects:
    ad = o.animation_data
    if ad and ad.action:
        for layer in getattr(ad.action, "layers", []):
            for strip in layer.strips:
                for cb in strip.channelbags:
                    for fc in cb.fcurves:
                        if fc.data_path == "hide_render" or "offU" in fc.data_path or "offV" in fc.data_path:
                            for kp in fc.keyframe_points: kp.interpolation = "CONSTANT"
        for fc in getattr(ad.action, "fcurves", []) or []:
            if fc.data_path == "hide_render":
                for kp in fc.keyframe_points: kp.interpolation = "CONSTANT"

def constant_keys(idblock):
    ad = idblock.animation_data
    if not (ad and ad.action): return
    for layer in getattr(ad.action, "layers", []):
        for strip in layer.strips:
            for cb in strip.channelbags:
                for fc in cb.fcurves:
                    for kp in fc.keyframe_points: kp.interpolation = "CONSTANT"
    for fc in getattr(ad.action, "fcurves", []) or []:
        for kp in fc.keyframe_points: kp.interpolation = "CONSTANT"
constant_keys(M_HEAD.node_tree)

# ---------- camera & lights ----------
cam_data = bpy.data.cameras.new("cam"); cam_data.lens = 40
cam = bpy.data.objects.new("cam", cam_data); scene.collection.objects.link(cam); scene.camera = cam
target = empty("target", (0, 0, 2.9))
tc = cam.constraints.new("TRACK_TO"); tc.target = target; tc.track_axis = "TRACK_NEGATIVE_Z"; tc.up_axis = "UP_Y"
for t, loc in [(0, (2.5, -15.5, 4.2)), (3.1, (0.8, -13.5, 4.0)), (3.3, (0.6, -11.0, 4.3)), (6.0, (0.3, -9.8, 4.3))]:
    cam.location = loc; cam.keyframe_insert("location", frame=S(t))
for t, z in [(0, 2.9), (3.1, 3.0), (3.3, 3.6), (6, 3.7)]:
    target.location = (0, 0, z); target.keyframe_insert("location", frame=S(t))

sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN")); scene.collection.objects.link(sun)
sun.data.energy = 2.6; sun.data.angle = R(8); sun.rotation_euler = (R(50), R(-12), R(-35))
fill = bpy.data.objects.new("fill", bpy.data.lights.new("fill", "AREA")); scene.collection.objects.link(fill)
fill.data.energy = 900; fill.data.size = 8; fill.location = (-6, -8, 7)
fill.rotation_euler = (R(55), 0, R(-35))
rim = bpy.data.objects.new("rim", bpy.data.lights.new("rim", "AREA")); scene.collection.objects.link(rim)
rim.data.energy = 400; rim.data.size = 3; rim.location = (5, 4, 8); rim.rotation_euler = (R(-40), R(30), 0)

world = bpy.data.worlds.new("w"); scene.world = world; world.use_nodes = True
world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.55, 0.65, 0.85, 1)
world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.35

# ---------- render ----------
r = scene.render
r.engine = os.environ.get("ENGINE", "CYCLES")
scene.cycles.device = "CPU"
scene.cycles.samples = int(os.environ.get("SAMPLES", 24))
scene.cycles.use_denoising = True
scene.cycles.max_bounces = 4
r.resolution_x, r.resolution_y = 720, 1280
r.image_settings.file_format = "PNG"
r.filepath = os.path.join(OUT, "f_")
scene.view_settings.view_transform = "Standard"

if os.environ.get("SHOWCASE"):
    # close-up stills of every face on the head
    M_HEAD.node_tree.animation_data_clear(); cam.animation_data_clear(); target.animation_data_clear()
    scene.frame_set(S(4.2))
    target.location = (0, 0, 4.55); cam.location = (1.4, -7.0, 5.2); cam_data.lens = 70
    r.resolution_x, r.resolution_y = 600, 600
    for f in FACES:
        set_face(f)
        r.filepath = os.path.join(OUT, f"face_{f}.png")
        bpy.ops.render.render(write_still=True)
elif FRAMES == "all":
    bpy.ops.render.render(animation=True)
else:
    for f in [int(x) for x in FRAMES.split(",")]:
        scene.frame_set(f)
        r.filepath = os.path.join(OUT, f"still_{f:04d}.png")
        bpy.ops.render.render(write_still=True)
