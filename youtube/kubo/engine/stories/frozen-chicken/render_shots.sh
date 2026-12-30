#!/bin/bash
# Son kalite: render_shots.sh "<plan adları>" (Momentum kökünden; gerekirse motoru kurar). Çıktı: youtube/kubo/stories/frozen-chicken/parts/<plan>.mp4. Yarıda kalırsa aynı komut sürdürür.
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"; R="$HOME/town-story-engine"; V="$HOME/kubo-venv"
[ -f "$R/settings.json" ] || bash "$HERE/../../setup.sh" "$R"
mkdir -p "$HERE/../../../stories/frozen-chicken/parts" "$R/bounce/clips/chicken"; OUT="$(cd "$HERE/../../../stories/frozen-chicken/parts" && pwd)"; bash "$HERE/link.sh"
cd "$R"; export PATH="$HOME/blender_shim:$PATH" SHIM_CHUNK="${SHIM_CHUNK:-8}"
for n in $1; do
  f="$OUT/$n.mp4"; [ -f "$f" ] && { echo "$n zaten var"; continue; }
  want=$("$V/bin/python" -c "import sys; sys.path.insert(0,'$HERE'); import story; print(round(dict(story.ORDER)['$n']*24))"); D="bounce/clips/chicken/out/$n"
  SHOT=$n "$V/bin/python" bounce/run.py bounce/clips/chicken/story.py --res 720x1280 --samples 12 --sheet-only --quality final --out "$D" > "/tmp/fc_$n.log" 2>&1 || tail -5 "/tmp/fc_$n.log"
  have=$(ls "$D/frames" 2>/dev/null | wc -l); echo "$n $(date -u +%H:%M) $have/$want"; [ "$have" -ge "$want" ] || { echo "$n EKSİK"; exit 1; }
  ffmpeg -v error -y -framerate 24 -i "$D/frames/%04d.png" -c:v libx264 -crf 12 -preset slow -pix_fmt yuv420p "$f"
done
echo PART_DONE
