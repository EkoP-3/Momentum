#!/tmp/claude-0/-home-user-Momentum/289a6395-15a7-5878-b3bf-7c4a5da09de0/scratchpad/venv/bin/python
"""Blender programı yerine bpy modülünü çalıştıran köprü. EEVEE ekran kartsız ortamda
birkaç karede bir çöktüğü için blender_render.py çağrılarını 5'er karelik parçalara böler."""
import json, os, subprocess, sys
PY = "/tmp/claude-0/-home-user-Momentum/289a6395-15a7-5878-b3bf-7c4a5da09de0/scratchpad/venv/bin/python"
args = sys.argv[1:]
script = expr = None; rest = []; i = 0
while i < len(args):
    a = args[i]
    if a in ("--python", "-P"): script = args[i + 1]; i += 2
    elif a == "--python-expr": expr = args[i + 1]; i += 2
    elif a == "--": rest = args[i + 1:]; break
    else: i += 1
if expr is not None:
    os.execv(PY, [PY, "-c", "import bpy\n" + expr])
if not script.endswith("blender_render.py") or "--frames" in rest:
    os.execv(PY, [PY, script, "--"] + rest)
n = len(json.load(open(rest[0]))["frames"])
CH = int(os.environ.get("SHIM_CHUNK", "5"))
STEP = int(os.environ.get("SHIM_STEP", "0"))      # preview stills: only every STEP-th frame
spans = [(a, a) for a in range(1, n + 1, STEP)] if STEP else [(a, min(n, a + CH - 1)) for a in range(1, n + 1, CH)]
def good(f):
    """A finished picture (a PNG cut short by a crash does not count)."""
    p = os.path.join(rest[1], "%04d.png" % f)
    return os.path.exists(p) and open(p, "rb").read()[-8:-4] == b"IEND"
KEEP = os.environ.get("SHIM_KEEP", "")            # finished frames of an interrupted run: use them, draw only the rest
if KEEP and os.path.isdir(KEEP) and not STEP:
    os.makedirs(rest[1], exist_ok=True)
    for f in os.listdir(KEEP): os.replace(os.path.join(KEEP, f), os.path.join(rest[1], f))
    for f in range(1, n + 1):                      # the renderer skips files that exist: drop the broken ones
        p = os.path.join(rest[1], "%04d.png" % f)
        if os.path.exists(p) and not good(f): os.remove(p)
    spans = [(a, b) for a, b in spans if not all(good(f) for f in range(a, b + 1))]
for a, b in spans:
    for attempt in range(3):
        r = subprocess.run([PY, script, "--"] + rest + ["--frames", "%d-%d" % (a, b)], capture_output=True, text=True)
        if "RENDERED" in r.stdout:
            break
        done = all(os.path.exists(os.path.join(rest[1], "%04d.png" % f)) for f in range(a, b + 1))
        if done:
            break
    else:
        # the chunk keeps crashing: fall back to one frame per process, 3 tries each
        for f in range(a, b + 1):
            out = os.path.join(rest[1], "%04d.png" % f)
            for attempt in range(3):
                if os.path.exists(out):
                    break
                subprocess.run([PY, script, "--"] + rest + ["--frames", "%d-%d" % (f, f)], capture_output=True, text=True)
            if not os.path.exists(out):
                sys.stdout.write(r.stdout[-3000:]); sys.stderr.write(r.stderr[-3000:]); sys.exit(1)
print("RENDERED", 1, n, "->", rest[1])
