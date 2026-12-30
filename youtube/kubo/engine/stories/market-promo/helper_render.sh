#!/bin/bash
# Yardımcı oturum: helper_render.sh "<çekimler>" (Momentum kökünden). Motoru kurar, render eder, youtube/kubo/stories/market-promo/parts/<çekim>.mp4 yazar. Aynı komut kaldığı yerden sürer.
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"; R="$HOME/town-story-engine"; [ -f "$R/settings.json" ] || bash "$HERE/../../setup.sh" "$R"
P="$HERE/../../../stories/market-promo/parts"; mkdir -p "$P"; OUT="$HOME/promo_frames"; JOBS="${JOBS:-2}" bash "$HERE/render_shots.sh" "$OUT" "$1"
for n in $1; do
  f=$(python3 -c "import sys; sys.path.insert(0,'$HERE'); import tempo as X; print(24 if '$n' in X.FPS24 else 12, round(X.dur('$n')*(24 if '$n' in X.FPS24 else 12)))"); set -- $f
  [ "$(ls "$OUT/$n/frames" | wc -l)" = "$2" ] || { echo "$n EKSİK $(ls "$OUT/$n/frames" | wc -l)/$2"; continue; }
  ffmpeg -nostdin -v error -y -framerate $1 -start_number 1 -i "$OUT/$n/frames/%04d.png" -c:v libx264 -crf 8 -preset slow -pix_fmt yuv444p "$P/$n.mp4"; echo "$n tamam $2 kare"
done
