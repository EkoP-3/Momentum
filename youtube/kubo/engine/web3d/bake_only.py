"""bounce/run.py'yi yalnız bake.json yazana kadar çalıştırır; Blender render'ı başlamaz."""
import os, runpy, subprocess, sys
R = os.path.expanduser("~/town-story-engine/bounce"); sys.path.insert(0, R)
_r = subprocess.run
def stop(cmd, *a, **k):
    if any("blender_render.py" in str(c) for c in cmd): print("BAKE OK"); sys.stdout.flush(); os._exit(0)
    return _r(cmd, *a, **k)
subprocess.run = stop; subprocess.call = subprocess.check_call = subprocess.Popen = stop
sys.argv[0] = os.path.join(R, "run.py"); runpy.run_path(sys.argv[0], run_name="__main__")
