#!/bin/bash
# Son kalite: render_shots.sh "<plan adları>" (Momentum kökünden; gerekirse motoru kurar). Çıktı: youtube/kubo/stories/quiet-3am/parts/<plan>.mp4. Yarıda kalırsa aynı komut sürdürür.
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"; R="$HOME/town-story-engine"; V="$HOME/kubo-venv"
[ -f "$R/settings.json" ] || bash "$HERE/../../setup.sh" "$R"
mkdir -p "$HERE/../../../stories/quiet-3am/parts" "$R/bounce/clips/quiet_3am"; OUT="$(cd "$HERE/../../../stories/quiet-3am/parts" && pwd)"; ln -sf "$HERE/story.py" "$R/bounce/clips/quiet_3am/story.py"
"$V/bin/python" "$HERE/faces.py"; cd "$R"; export PATH="$HOME/blender_shim:$PATH" SHIM_CHUNK="${SHIM_CHUNK:-8}"
for n in $1; do
  f="$OUT/$n.mp4"; [ -f "$f" ] && { echo "$n zaten var"; continue; }
  want=$("$V/bin/python" -c "import sys; sys.path.insert(0,'$HERE'); import story; print(round(dict(story.ORDER)['$n']*24))"); D="bounce/clips/quiet_3am/out/$n"
  SHOT=$n "$V/bin/python" bounce/run.py bounce/clips/quiet_3am/story.py --res 720x1280 --samples 12 --sheet-only --quality final --out "$D" > "/tmp/qt_$n.log" 2>&1 || tail -5 "/tmp/qt_$n.log"
  have=$(ls "$D/frames" 2>/dev/null | wc -l); echo "$n $(date -u +%H:%M) $have/$want"; [ "$have" -ge "$want" ] || { echo "$n EKSİK"; exit 1; }
  ffmpeg -v error -y -framerate 24 -i "$D/frames/%04d.png" -c:v libx264 -crf 12 -preset slow -pix_fmt yuv420p "$f"
done
echo PART_DONE
