#!/bin/bash
# Son kalite (three.js, 1920x1080): render_final.sh "<çekimler>" — Momentum kökünden. Motoru ve three.js'i gerekirse kurar.
# Çıktı: youtube/kubo/stories/last-5000/parts/<çekim>.mp4. Yarıda kalırsa aynı komut sürdürür (biten çekimleri atlar).
HERE="$(cd "$(dirname "$0")" && pwd)"; E="$(cd "$HERE/../.." && pwd)"; OUT="$E/../stories/last-5000/parts"; mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"
export T3="${T3:-$HOME/three-work}"; W="${W:-$HOME/l5-frames}"; PY="$HOME/kubo-venv/bin/python"; mkdir -p "$T3" "$W"
[ -f "$HOME/town-story-engine/settings.json" ] || bash "$E/setup.sh" "$HOME/town-story-engine" || { echo KURULUM HATASI; exit 1; }
[ -d "$T3/node_modules/three" ] || (cp "$E"/web3d/{app.js,cap.cjs,index.html} "$T3/"; cd "$T3" && npm i --silent three@0.180 >/dev/null 2>&1); [ -d "$T3/node_modules/three" ] || { echo THREE KURULAMADI; exit 1; }
bash "$HERE/link.sh" > /dev/null; export HERE OUT W PY NOEX
want(){ "$PY" -c "import sys; sys.path.insert(0,'$HERE'); import shots as X; print(round(X.T['$1'][1]*24))" 2>/dev/null; }
one(){ n=$1; f="$OUT/$n.mp4"; [ -f "$f" ] && { echo "$n zaten var"; return; }; w=$(want $n); d="$W/$n"
  for k in 1 2; do [ "$(ls "$d"/*.png 2>/dev/null | wc -l)" = "$w" ] && break; rm -rf "$d"; SKIPLINK=1 bash "$HERE/draw.sh" "$n" "$d" "w=1920&h=1080&s=8&bl=.12&ak=.95" all 1 > "/tmp/l5_$n.log" 2>&1; done
  h=$(ls "$d"/*.png 2>/dev/null | wc -l); echo "$n $(date -u +%H:%M) $h/$w"; [ "$h" = "$w" ] || { echo "$n EKSİK"; tail -3 "/tmp/l5_$n.log"; return; }
  ffmpeg -v error -y -framerate 24 -i "$d/${n}_%04d.png" -c:v libx264 -crf 17 -preset medium -threads 2 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf "scale=out_color_matrix=bt709" "$f.tmp.mp4" && mv "$f.tmp.mp4" "$f" && rm -rf "$d" "$T3/bk/$n"; [ -n "$NOEX" ] || rm -rf "$T3/ex/$n"; }
export -f one want; echo $1 | tr ' ' '\n' | xargs -P ${JOBS:-4} -I{} bash -c 'one {}'
for n in $1; do [ -f "$OUT/$n.mp4" ] || { echo "PART_EKSIK $n"; bad=1; }; done; [ -n "$bad" ] && exit 1; echo PART_DONE
