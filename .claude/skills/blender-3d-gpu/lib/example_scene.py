"""Örnek: blok karakter + ev + ağaç, kısa yürüme animasyonu.
Çalıştır:  blender -b --python example_scene.py -- out_klasoru [still|anim] [EEVEE|CYCLES]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import blox3d as B  # noqa: E402

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
out = argv[0] if argv else "out"
mode = argv[1] if len(argv) > 1 else "still"
engine = argv[2] if len(argv) > 2 else "EEVEE"
os.makedirs(out, exist_ok=True)

B.reset()
print("render cihazı:", B.use_gpu())
B.ground()
B.sun()
B.block_house("house", (-5, 10, 0))
B.block_tree("tree", (5, 9, 0))
kid = B.blocky_character("kid", (0, 0, 0), yaw=0, shirt="#ff8a1f", pants="#22304f")
B.pose(kid, arm_l=20, arm_r=-20, head_turn=10)
cam = B.camera(loc=(0, -17, 4.5), target=(0, 4, 3.0), lens=35)

if mode == "anim":
    B.move(kid, 1, loc=(-4, 0, 0), yaw=-90)
    B.move(kid, 72, loc=(4, 0, 0))
    B.walk_cycle(kid, 1, 72)
    B.render_frames(os.path.join(out, "frames"), 1, 72, res=(720, 1280), engine=engine)
else:
    B.render_still(os.path.join(out, "still.png"), res=tuple(int(x) for x in os.environ.get("RES","1080x1920").split("x")), engine=engine)
B.save_blend(os.path.join(out, "scene.blend"))
