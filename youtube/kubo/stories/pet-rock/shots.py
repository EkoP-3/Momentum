"""Pet-rock episode shots. Run one shot per Blender process:

  python shots.py -- SHOT OUTDIR [frames|all|list]

Each shot covers [start, end) seconds of the narration (words.json).
"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..")))
import bpy
import kubo_lib as K
from kubo_lib import R

FPS = K.FPS

SHOTS = {}
def shot(sid, start, end):
    def deco(fn):
        SHOTS[sid] = (start, end, fn)
        return fn
    return deco

def F(t):  # local seconds -> frame
    return int(round(t * FPS)) + 1

def idle_sway(ch, n, seed=0, amp=4):
    for i, f in enumerate(range(1, n + 1, 18)):
        s = 1 if (i + seed) % 2 == 0 else -1
        ch.pose(f, head=(0, amp * s * 0.6, amp * s))

# ---------------------------------------------------------------- shots
@shot("s01_intro", 0.0, 5.0)
def s01(n):
    K.town()
    K.lights()
    a = K.Char("wolfkid", K.SKINS[1], (0.85, 0.12, 0.12), K.PANTS[0], face="grin", acc=("cap",), loc=(-1.7, 0, 0), rot=12)
    K.wolf((-1.9, -2.6, 0), rot_z=20, scale=0.8)
    b = K.Char("owlkid", K.SKINS[2], (0.12, 0.35, 0.85), K.PANTS[1], face="sparkle", acc=("hair", "glasses"), loc=(1.8, 0.6, 0), rot=-12)
    K.owl((1.7, -1.9, 0), rot_z=-20, scale=1.0)
    c = K.random_kid(7, (0.2, 4.8, 0), rot=0, face="joy")
    K.wolf((1.4, 4.0, 0), rot_z=-30, scale=0.7, color=(0.85, 0.85, 0.9))
    for i, ch in enumerate((a, b, c)):
        idle_sway(ch, n, i)
    K.camera([(1, (0, -14.5, 5.6)), (n, (0, -11.5, 4.6))], [(1, (0, 0.5, 2.3)), (n, (0, 0.5, 2.2))], lens=34)

@shot("s02_gotrock", 5.0, 8.1)
def s02(n):
    K.town(); K.lights()
    k = K.kubo(face="cute")
    k.preset(1, "hold")
    k.set_face("cute", 1); k.set_face("worried", F(2.15))
    k.pose(F(2.1), head=(12, 0, 0)); k.pose(F(2.5), head=(18, 0, -6))
    K.rock((0, -1.6, 2.15), scale=1.25)
    K.camera([(1, (1.6, -8.5, 4.6)), (n, (1.0, -6.4, 4.3))], [(1, (0, -0.6, 3.6)), (n, (0, -0.6, 3.7))], lens=45)

@shot("s03_wolves", 8.1, 10.1)
def s03(n):
    K.town(); K.lights()
    a = K.Char("wolfkid", K.SKINS[1], (0.85, 0.12, 0.12), K.PANTS[0], face="grin", acc=("cap",), loc=(-1.2, 0, 0), rot=15)
    a.preset(1, "cross")
    w = K.wolf((2.2, -0.6, 0), rot_z=-25, scale=1.2)
    w.head.rotation_euler = (0, 0, R(-20)); w.head.keyframe_insert("rotation_euler", frame=1)
    w.head.rotation_euler = (R(-15), 0, R(15)); w.head.keyframe_insert("rotation_euler", frame=F(1.0))
    K.camera([(1, (3.5, -10, 1.8)), (n, (2.8, -8.6, 1.6))], [(1, (0.3, 0, 3.0)), (n, (0.3, 0, 3.0))], lens=35)

@shot("s04_owls", 10.1, 12.1)
def s04(n):
    K.town(); K.lights()
    b = K.Char("owlkid", K.SKINS[2], (0.12, 0.35, 0.85), K.PANTS[1], face="sparkle", acc=("hair", "glasses"), loc=(-1.0, 0, 0), rot=-10)
    b.preset(1, "cross"); b.pose(F(0.8), head=(0, 0, 0)); b.pose(F(1.3), head=(-8, 0, -12))
    K.owl((1.9, -0.8, 0), rot_z=-15, scale=1.3)
    K.camera([(1, (-2.8, -10, 3.2)), (n, (-2.2, -8.4, 3.0))], [(1, (0.4, 0, 2.6)), (n, (0.4, 0, 2.6))], lens=38)

def dragon_boy(loc=(0, 0, 0), rot=0, face="grin"):
    return K.Char("dragonboy", K.SKINS[3], (1.0, 0.75, 0.15), (0.45, 0.25, 0.05), face=face, acc=("crown",), loc=loc, rot=rot)

@shot("s05_dragon", 12.1, 15.1)
def s05(n):
    K.town(); K.lights()
    db = dragon_boy((-1.5, 0, 0), rot=10); db.preset(1, "cross")
    d = K.dragon((3.5, 4.5, 0), rot_z=-20)
    K.flap(d, 1, n + 12)
    K.camera([(1, (1.0, -14, 1.0)), (n, (0.5, -16, 4.5))], [(1, (1.5, 1.5, 4.2)), (n, (1.5, 1.5, 3.8))], lens=28)

def crowd(n, rows=((-4.5, -1.5), (-1.5, -1.5), (1.5, -1.5), (4.5, -1.5), (-3, 1.2), (0, 1.2), (3, 1.2)), kneel_at=None, rot=180, skip=()):
    kids = []
    for i, (x, y) in enumerate(rows):
        if i in skip:
            continue
        k = K.random_kid(20 + i, (x, y, 0), rot=rot, face="worried")
        if kneel_at is None:
            k.preset(1, "kneel", z=-1.5)
        else:
            k.preset(1, "idle", z=0)
            k.preset(kneel_at + (i % 3) * 2, "idle", z=0)
            k.preset(kneel_at + (i % 3) * 2 + 7, "kneel", z=-1.5)
        kids.append(k)
    return kids

@shot("s06_knelt", 15.1, 17.4)
def s06(n):
    K.town(); K.lights()
    db = dragon_boy((0, 8, 0), rot=0, face="smug"); db.preset(1, "arms_up")
    d = K.dragon((5, 11, 0), rot_z=-15); K.flap(d, 1, n + 12, period=14, amp=20)
    crowd(n, kneel_at=F(0.35))
    K.camera([(1, (2, -15, 11)), (n, (1.5, -13, 10))], [(1, (0, 5, 2.5)), (n, (0, 5, 2.8))], lens=30)

@shot("s07_grayrock", 17.4, 22.3)
def s07(n):
    K.town(); K.lights()
    k = K.kubo(face="cute", loc=(0, 0, 0), rot=22)
    k.preset(1, "idle", head=(28, 0, 0))
    k.set_face("cute", 1); k.set_face("worried", F(3.6))
    k.pose(F(3.4), head=(28, 0, 0)); k.pose(F(3.9), head=(30, 8, 8))
    K.rock((0.9, -2.0, 0), scale=1.2)
    K.camera([(1, (4.5, -8, 3.2)), (n, (3.6, -6.8, 2.8))], [(1, (-0.3, -1.2, 1.8)), (n, (-0.3, -1.2, 2.0))], lens=40)

@shot("s08_gossip", 22.3, 25.4)
def s08(n):
    K.town(); K.lights()
    ks = [K.random_kid(40, (-1.4, 0.4, 0), rot=-60, face="grin"),
          K.random_kid(41, (1.4, 0.4, 0), rot=60, face="joy"),
          K.random_kid(42, (0, 1.8, 0), rot=180, face="laugh")]
    ks[0].preset(1, "whisperL"); ks[1].preset(1, "whisperR"); ks[2].preset(1, "idle", head=(10, 0, 0))
    snap = F(1.8)
    for k, r0 in zip(ks, (-60, 60, 180)):
        k.pose(snap - 1, rz=r0)
        k.pose(snap + 3, rz=0)
        k.preset(snap + 3, "idle")
        k.set_face(k.name and "grin", snap + 2)
    K.camera([(1, (0, -9.5, 5.2)), (snap, (0, -8.5, 5.0)), (snap + 3, (0, -7.2, 4.8)), (n, (0, -7.0, 4.8))],
             [(1, (0, 0.8, 3.6)), (n, (0, 0.8, 3.9))], lens=38)

@shot("s09_bow", 25.4, 30.6)
def s09(n):
    K.town(); K.lights()
    db = dragon_boy((0, 8, 0), rot=0, face="smug"); db.preset(1, "point")
    d = K.dragon((5, 11, 0), rot_z=-15); K.flap(d, 1, n + 12, period=16, amp=15)
    crowd(n, skip=(6,))
    k = K.kubo(face="smug", loc=(3, 1.2, 0), rot=180)
    k.preset(1, "idle", rz=180)
    k.pose(F(3.9), rz=180); k.pose(F(4.4), rz=40)
    k.preset(F(4.4), "cross"); k.set_face("smug", 1)
    cut = F(3.3)
    K.camera([(1, (13, -12, 8)), (cut, (11, -11, 7)), (cut + 1, (8.6, -6.2, 4.8)), (n, (8.0, -5.4, 4.7))],
             [(1, (0, 3, 2.5)), (cut, (0, 3, 2.5)), (cut + 1, (3, 1.2, 4.3)), (n, (3, 1.2, 4.4))], lens=38)

@shot("s10_burn", 30.6, 33.1)
def s10(n):
    K.town(); K.lights()
    d = K.dragon((0, 6, 0), rot_z=0); K.flap(d, 1, n + 12, period=12, amp=25)
    d.neck.rotation_euler = (R(-8), 0, 0); d.neck.keyframe_insert("rotation_euler", frame=1)
    d.neck.rotation_euler = (R(12), 0, 0); d.neck.keyframe_insert("rotation_euler", frame=F(1.6))
    K.fire_glow(d, 1, 0.0); K.fire_glow(d, F(1.2), 2.0); K.fire_glow(d, n, 14.0)
    cam, _ = K.camera([(1, (3.0, -6.0, 2.4)), (n, (2.4, -4.6, 2.6))], [(1, (0, 0.6, 5.4)), (n, (0, 0.6, 5.2))], lens=30)
    K.shake(cam, F(1.6), n - 2, amp=0.05)

@shot("s11_crack", 33.1, 36.9)
def s11(n):
    K.town(); K.lights()
    k = K.kubo(face="laugh"); k.preset(1, "hold")
    rk = K.rock((0, -1.6, 2.15), scale=1.25, cracks=True)
    K.crack_glow(rk, 1, 0.0); K.crack_glow(rk, F(2.25), 0.0); K.crack_glow(rk, F(2.6), 4.0); K.crack_glow(rk, n, 12.0)
    k.set_face("laugh", 1); k.set_face("shock", F(2.6))
    k.pose(F(2.5), head=(12, 0, 0)); k.pose(F(2.8), head=(-6, 0, 0))
    cam, _ = K.camera([(1, (0.9, -6.2, 3.9)), (n, (0.6, -4.9, 3.6))], [(1, (0, -1.2, 3.3)), (n, (0, -1.2, 3.3))], lens=45)
    K.shake(cam, F(2.6), n - 2, amp=0.06)

@shot("s12_creature", 36.9, 40.1)
def s12(n):
    K.town(); K.lights()
    k = K.kubo(face="shock", loc=(0, 1.4, 0)); k.preset(1, "shock")
    c = K.creature((0, -1.0, 0), rot_z=0, scale=1.0)
    c.scale = (0.01,) * 3; c.keyframe_insert("scale", frame=1)
    c.scale = (0.01,) * 3; c.keyframe_insert("scale", frame=F(0.2))
    c.scale = (1.25,) * 3; c.keyframe_insert("scale", frame=F(0.45))
    c.scale = (1.0,) * 3; c.keyframe_insert("scale", frame=F(0.6))
    c.rotation_euler = (0, 0, 0); c.keyframe_insert("rotation_euler", frame=F(1.6))
    c.rotation_euler = (0, R(-12), 0); c.keyframe_insert("rotation_euler", frame=F(2.0))
    K.camera([(1, (0.7, -4.6, 0.9)), (n, (0.5, -3.7, 0.8))], [(1, (0, -0.6, 0.7)), (n, (0, -0.8, 0.5))], lens=40)

@shot("s13_stare1", 40.1, 41.6)
def s13(n):
    K.town(); K.lights()
    K.creature((0, 0, 0), rot_z=0, scale=1.0)
    K.camera([(1, (0, -2.2, 0.45)), (n, (0, -1.8, 0.42))], [(1, (0, 0, 0.38)), (n, (0, 0, 0.38))], lens=55)

@shot("s14_stare2", 41.6, 43.3)
def s14(n):
    K.town(); K.lights()
    d = K.dragon((0, 6, 0), rot_z=0)
    d.neck.rotation_euler = (R(14), 0, 0); d.neck.keyframe_insert("rotation_euler", frame=1)
    d.neck.rotation_euler = (R(22), 0, 0); d.neck.keyframe_insert("rotation_euler", frame=n)
    K.camera([(1, (0.8, -3.0, 0.8)), (n, (0.6, -2.2, 0.9))], [(1, (0, 1.2, 4.6)), (n, (0, 1.2, 4.4))], lens=30)

@shot("s15_runs", 43.3, 45.8)
def s15(n):
    K.town(); K.lights()
    K.creature((0, -2.5, 0), rot_z=180, scale=1.0)
    d = K.dragon((0, 8, 0), rot_z=0)
    t0 = F(1.45)
    d.rotation_euler = (0, 0, 0); d.keyframe_insert("rotation_euler", frame=t0)
    d.rotation_euler = (0, 0, R(180)); d.keyframe_insert("rotation_euler", frame=t0 + 6)
    d.location = (0, 8, 0); d.keyframe_insert("location", frame=t0 + 3)
    d.location = (2, 40, 6); d.keyframe_insert("location", frame=n + 6)
    K.flap(d, t0, n + 12, period=6, amp=45)
    K.camera([(1, (0.8, -7.5, 1.0)), (n, (0.8, -7.0, 1.1))], [(1, (0, 6, 3.2)), (n, (0, 8, 3.6))], lens=30)

@shot("s16_listens", 45.8, 49.7)
def s16(n):
    K.town(); K.lights("sunset")
    k = K.kubo(face="sparkle", rot=-15); k.preset(1, "idle")
    c = K.creature((1.5, -0.3, 4.0), rot_z=-15, scale=0.9)
    K.parent_keep(c, k.torso)
    k.set_face("sparkle", 1)
    K.camera([(1, (5, -10, 5)), (n, (3.5, -8.5, 4.8))], [(1, (0.3, 0, 3.8)), (n, (0.3, 0, 4.0))], lens=40)

@shot("s17_outro", 49.7, 52.6)
def s17(n):
    K.town(); K.lights("sunset")
    k = K.kubo(face="smug"); k.preset(1, "idle")
    k.pose(F(1.0), armR=(0, -5)); k.preset(F(1.3), "point")
    K.camera([(1, (0.6, -6.5, 4.7)), (n, (0.4, -5.2, 4.6))], [(1, (0, 0, 4.4)), (n, (0, 0, 4.5))], lens=40)

# ---------------------------------------------------------------- runner
def needed_frames(sid, speed):
    """edit_lib._frame_path ile aynı eşleme: çıktı karesi i -> kaynak zaman i*speed/FPS."""
    start, end, _ = SHOTS[sid]
    n = int(round((end - start) * FPS))
    last = list(SHOTS)[-1] == sid
    total_src = max(e for s, e, _ in SHOTS.values())
    out = set()
    i = 0
    while True:
        t = i * speed / FPS
        if t >= total_src:
            break
        if start <= t < end or (last and t >= start):
            out.add(min(n, int((t - start) * FPS) + 1))
        i += 1
    return sorted(out)

def build(sid):
    start, end, fn = SHOTS[sid]
    n = int(round((end - start) * FPS))
    sc = K.new_scene()
    sc.frame_start, sc.frame_end = 1, n
    fn(n)
    return sc, n

if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if args and args[0] == "count":
        sp = float(args[1])
        print(sum(len(needed_frames(k, sp)) for k in SHOTS))
        sys.exit(0)
    if not args or args[0] == "list":
        for k, (s, e, _) in SHOTS.items():
            print(k, s, e, int(round((e - s) * FPS)))
        sys.exit(0)
    sid, out = args[0], args[1]
    which = args[2] if len(args) > 2 else "all"
    os.makedirs(out, exist_ok=True)
    sc, n = build(sid)
    r = sc.render
    if which == "all":
        r.filepath = os.path.join(out, f"{sid}_")
        bpy.ops.render.render(animation=True)
    elif which.startswith("need"):
        # need:1.2 -> kurguda hızlandırılmış videonun gerçekten kullanacağı kareler (eksik olanlar)
        for f in needed_frames(sid, float(which.split(":")[1])):
            p = os.path.join(out, f"{sid}_{f:04d}.png")
            if os.path.exists(p):
                continue
            sc.frame_set(f)
            r.filepath = p
            bpy.ops.render.render(write_still=True)
    else:
        for f in [int(x) if x != "mid" else n // 2 for x in which.split(",")]:
            sc.frame_set(f)
            r.filepath = os.path.join(out, f"{sid}_still_{f:04d}.png")
            bpy.ops.render.render(write_still=True)
