#!/bin/bash
# Bir bölümün sahnelerinin bir kısmını ayrı bir bulut oturumunda render eder (render'ı oturumlara bölmek için).
# Kullanım (Momentum deposunun kökünden):
#   bash youtube/kubo/engine/render_part.sh <hikaye> <klip> "<segment listesi>"
#   örn: bash youtube/kubo/engine/render_part.sh lie-shrink lie_shrink "12 13 14 15"
# Girdi:  youtube/kubo/engine/stories/<hikaye>/{plan.json,timings.json,script.txt}
# Çıktı:  youtube/kubo/stories/<hikaye>/parts/seg_XX.mp4 (her segmentin kareleri, 24 fps, crf 12)
# Yarıda kalırsa aynı komutla tekrar çalıştır: biten segmentler atlanır.
set -e
STORY="$1"; CLIP="$2"; SEGS="$3"
REPO="$(cd "$(dirname "$0")/../../.." && pwd)"
DEST="${DEST:-$HOME/town-story-engine}"
VENV="${VENV:-$HOME/kubo-venv}"
[ -f "$DEST/settings.json" ] || bash "$REPO/youtube/kubo/engine/setup.sh" "$DEST"
"$VENV/bin/python" -c "import bpy; print('bpy', bpy.app.version_string)"
C="$DEST/bounce/clips/$CLIP"
mkdir -p "$C"
cp "$REPO/youtube/kubo/engine/stories/$STORY/"{plan.json,timings.json,script.txt} "$C/"
cp "$DEST/bounce/clips/demo/story.py" "$C/story.py" 2>/dev/null || cat > "$C/story.py" <<'PY'
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools"))
import plan_story  # noqa: E402
FPS, SEGMENTS, frames_of, build = plan_story.load(os.path.dirname(os.path.abspath(__file__)))
PY
OUT="$REPO/youtube/kubo/stories/$STORY/parts"
mkdir -p "$OUT"
cd "$DEST"; export PATH="$HOME/blender_shim:$PATH"
OPTS="--res 720x1280 --samples 12 --jobs 1 --no-captions --music-db 200"
for i in $SEGS; do
  f="$OUT/seg_$(printf %02d "$i").mp4"
  [ -f "$f" ] && { echo "seg $i zaten var"; continue; }
  want=$("$VENV/bin/python" -c "
import sys; sys.path.insert(0,'bounce/tools'); import plan_story
s=plan_story.Plan('bounce/clips/$CLIP').segments()[$i]; a,b=plan_story.frames_of(s[1],s[2]); print(b-a)")
  "$VENV/bin/python" bounce/tools/story_render.py "bounce/clips/$CLIP" $OPTS --segs "$i" 2>&1 | grep -E "^segment $i " | head -1 || true
  have=$(ls "$C/segs/$i/frames" 2>/dev/null | wc -l)
  echo "seg $i $(date -u +%H:%M) $have/$want"
  if [ "$have" -ge "$want" ]; then
    ffmpeg -v error -y -framerate 24 -i "$C/segs/$i/frames/%04d.png" -c:v libx264 -crf 12 -preset slow \
      -pix_fmt yuv420p "$f"
  else
    echo "seg $i EKSİK"; exit 1
  fi
done
echo PART_DONE
