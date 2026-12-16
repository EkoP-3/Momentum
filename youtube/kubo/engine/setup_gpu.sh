#!/bin/bash
# Ekran kartlı (GPU) bir bilgisayarda Kubo render hattını kurar.
# Fark: bulutta kullandığımız "bpy" köprüsü yerine gerçek Blender kullanılır.
# EEVEE ekran kartında çalışır; 720x1280 bir kare ~0,5–2 sn (bulutta ~14 sn).
#
# Kullanım (Momentum deposunun kökünden, Linux veya Windows'ta Git Bash/WSL):
#   BLENDER=/yol/blender bash youtube/kubo/engine/setup_gpu.sh [hedef_klasör]
#   Windows örneği: BLENDER="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"
# Gereken: Blender 5.3 (blender.org; bulutta bununla test edildi), Python 3.10+, ffmpeg, git, güncel ekran kartı sürücüsü.
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
DEST="${1:-$HOME/town-story-engine}"
COMMIT=709befbdfc002d8065014fffa1e86fe174f5b930
[ -n "$BLENDER" ] && [ -x "$BLENDER" ] || { echo "BLENDER=<blender yolu> ver"; exit 1; }
command -v ffmpeg >/dev/null || { echo "ffmpeg kurulu değil"; exit 1; }

if [ ! -d "$DEST/.git" ]; then
  GIT_LFS_SKIP_SMUDGE=1 git clone https://github.com/CocajolaOffical/town-story-engine "$DEST"
fi
cd "$DEST"
git checkout -q "$COMMIT"
git apply --check "$HERE/town-story-engine.patch" 2>/dev/null && git apply "$HERE/town-story-engine.patch"
mkdir -p assets/avatars_classic avatars_classic
cp -r "$HERE/avatar/kubo" assets/avatars_classic/
cp "$HERE/avatar/kubo.json" avatars_classic/kubo.json
if [ ! -d assets/avatars_classic/kai_hat ]; then   # Dex in the rain: kai + the rain hat from dad_rain (engine assets)
  python3 - <<'PY'
import json, os, shutil
A = "assets/avatars_classic"
shutil.copytree(A + "/kai", A + "/kai_hat")
d = json.load(open(A + "/kai_hat/avatar.json"))
r = json.load(open(A + "/dad_rain/avatar.json"))
hat = [a for a in r["accessories"] if "Hat" in a["name"]][0]
d["accessories"].append(hat)
shutil.copy(os.path.join(A, "dad_rain", hat["texture"]), os.path.join(A, "kai_hat", hat["texture"]))
json.dump(d, open(A + "/kai_hat/avatar.json", "w"))
PY
fi

PY="${PYTHON:-python3}"
"$PY" -m pip install -q -r requirements.txt 2>/dev/null || "$PY" -m pip install -q scipy opencv-python-headless soundfile pillow numpy

# settings.json: gerçek Blender + paralel iş sayısı (GPU'da 2 iş genelde en hızlısı)
"$PY" - "$BLENDER" <<'PYEOF'
import json, os, sys
s = json.load(open("settings.json")) if os.path.exists("settings.json") else json.load(open("settings.example.json"))
s["blender_exe"] = sys.argv[1]
s["render_jobs"] = int(os.environ.get("JOBS", "2"))
json.dump(s, open("settings.json", "w"), indent=2)
print("settings.json ->", s["blender_exe"], "jobs", s["render_jobs"])
PYEOF

# GPU kontrolü: EEVEE hangi ekran kartını görüyor?
"$BLENDER" -b --python-expr "import gpu; print('GPU:', gpu.platform.renderer(), '|', gpu.platform.vendor_get())" 2>/dev/null | grep GPU || true
"$PY" setup_check.py | tail -5
echo "Kurulum tamam. Render: bash youtube/kubo/engine/render_gpu.sh <hikaye> <klip>"
