#!/bin/bash
# Bir bölümün tamamını GPU'lu bilgisayarda tek seferde render eder ve ham videoyu çıkarır.
# Kullanım (Momentum kökünden): bash youtube/kubo/engine/render_gpu.sh <hikaye> <klip>
#   örn: bash youtube/kubo/engine/render_gpu.sh gossip-gray gossip_gray
# Girdi:  youtube/kubo/engine/stories/<hikaye>/{plan.json,timings.json,script.txt}
# Çıktı:  <motor>/bounce/clips/<klip>/out.mp4 (+ frames/, audio/final_audio.wav)
# Sonra kurgu: python youtube/kubo/stories/<hikaye>/compose.py <motor>/bounce/clips/<klip> work <hikaye>_final.mp4
set -e
STORY="$1"; CLIP="$2"
REPO="$(cd "$(dirname "$0")/../../.." && pwd)"
DEST="${DEST:-$HOME/town-story-engine}"
PY="${PYTHON:-python3}"
C="$DEST/bounce/clips/$CLIP"
mkdir -p "$C"
cp "$REPO/youtube/kubo/engine/stories/$STORY/"{plan.json,timings.json,script.txt} "$C/"
[ -f "$C/story.py" ] || cp "$DEST/bounce/clips/demo/story.py" "$C/story.py"
cd "$DEST"
QUALITY="${QUALITY:-final}"            # final = ışın izleme açık; hızlı deneme için QUALITY=preview
"$PY" bounce/tools/story_render.py "bounce/clips/$CLIP" \
  --res 720x1280 --samples "${SAMPLES:-32}" --quality "$QUALITY" --jobs "${JOBS:-2}" --no-captions --music-db 200
echo "Bitti: $C/out.mp4"
