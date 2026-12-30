#!/bin/bash
# Kurulum: town-story-engine'i (MIT) indirir, Kubo yamalarını ve avatarını ekler, Blender köprüsünü kurar.
# Kullanım: bash youtube/kubo/engine/setup.sh [hedef_klasör]
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
DEST="${1:-$HOME/town-story-engine}"
VENV="${VENV:-$HOME/kubo-venv}"
COMMIT=709befbdfc002d8065014fffa1e86fe174f5b930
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
if ! ldconfig -p 2>/dev/null | grep -q libEGL.so.1; then    # bpy render needs EGL/GL even headless
  (apt-get install -y -q libegl1 libgl1 >/dev/null 2>&1 || (apt-get update -q >/dev/null && apt-get install -y -q libegl1 libgl1 >/dev/null)) || true
fi
[ -x "$VENV/bin/python" ] || python3 -m venv "$VENV"
"$VENV/bin/pip" install -q bpy==5.3.1 skia-python==144.1 pocketsphinx scipy opencv-python-headless soundfile pillow numpy
"$VENV/bin/python" "$HERE/make_avatars.py"      # agent + pilot (Forever Ticket)
"$VENV/bin/python" "$HERE/make_costumes.py"      # 1920ler kostümleri (Eiffel Sale)
"$VENV/bin/python" "$HERE/make_costumes_1518.py"  # 1518 Strazburg kostümleri (Dance Plague)
"$VENV/bin/python" "$HERE/make_costumes_1983.py"  # 1983 Sovyet üniformaları (Petrov)
"$VENV/bin/python" "$HERE/make_costumes_1971.py"  # 1971 kostümleri (D.B. Cooper)
"$VENV/bin/python" "$HERE/make_costumes_1941.py"  # 1941 kostümleri (Garbo)
"$VENV/bin/python" "$HERE/make_costumes_walter.py"  # komşu Walter (Say My Name)
"$VENV/bin/python" "$HERE/make_kubo_looks.py"  # Kubo'nun yeni görünüşleri (kubo_a..d)
mkdir -p assets/generated/faces
"$VENV/bin/python" "$HERE/make_snack_art.py"  # cips paketi, tablolar ve yüzler (3 AM Snack)
"$VENV/bin/python" "$HERE/make_snack_family.py"  # pijamalı anne baba (3 AM Snack)
"$VENV/bin/python" "$HERE/make_market_cast.py"  # müdür ve gündüz kıyafetli anne (Market Tricks, Frozen Chicken)
mkdir -p assets/generated && cp "$HERE/avatar/cooper_tv.png" assets/generated/   # son sahnedeki TV görüntüsü
cp "$HERE"/avatar/smn_*.jpg assets/generated/   # Walter'ın duvarı ve tablosu
mkdir -p "$HOME/blender_shim"
sed "s#^PY = .*#PY = \"$VENV/bin/python\"#; 1s#.*#\#!$VENV/bin/python#" "$HERE/blender_shim.py" > "$HOME/blender_shim/blender"
chmod +x "$HOME/blender_shim/blender"
"$VENV/bin/python" - "$HOME/blender_shim/blender" <<'PY'
import json, os, sys
s = json.load(open("settings.example.json"))
s["blender"] = sys.argv[1]; s["render_jobs"] = 1
json.dump(s, open("settings.json", "w"), indent=2)
PY
echo "hazır: $DEST  (render: --jobs 1; Blender köprüsü $HOME/blender_shim/blender)"
