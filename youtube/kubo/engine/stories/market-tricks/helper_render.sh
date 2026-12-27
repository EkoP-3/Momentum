#!/bin/bash
# Yardımcı oturum için tek komut: helper_render.sh <draft|final> <grup no> <grup sayısı> <dal> [a|b]
# Motoru kurar, grubun çekimlerini render eder, her çekimi mp4 olarak <dal>'a gönderir. Yarıda kalırsa aynı komut sürdürür.
MODE=$1; G=$2; NG=$3; BR=$4; PT=${5:-all}; HERE="$(cd "$(dirname "$0")" && pwd)"; ROOT="$(git -C "$HERE" rev-parse --show-toplevel)"; V="$HOME/kubo-venv"; OUT="$HOME/market_$MODE"; P="$ROOT/youtube/kubo/stories/market-tricks/parts_$MODE"; mkdir -p "$OUT" "$P"
[ -f "$HOME/town-story-engine/settings.json" ] || bash "$HERE/../../setup.sh" > "$HOME/setup.log" 2>&1 || { tail -20 "$HOME/setup.log"; echo HELPER_FAILED setup; exit 1; }
"$V/bin/python" -c "import skia" 2>/dev/null || "$V/bin/pip" install -q skia-python==144.1 || "$V/bin/pip" install -q skia-python
[ -d "$HOME/town-story-engine/assets/avatars_classic/morris" ] || ( cd "$HOME/town-story-engine" && "$V/bin/python" "$HERE/../../make_market_cast.py" ) || { echo HELPER_FAILED cast; exit 1; }
git -C "$ROOT" checkout -q -B "$BR" 2>/dev/null
if [ "$MODE" = draft ]; then export Q=preview RES=480x270 SA=4 JOBS=4 SHIM_CHUNK=10; CRF=16; else export Q=final RES=1280x720 SA=12 JOBS=2 SHIM_CHUNK=8; CRF=10; fi
[ -n "$VERT" ] && { export VERT RES=720x1280; OUT="${OUT}_short"; P="${P}_short"; mkdir -p "$OUT" "$P"; }      # dikey tanıtım Short'u
push(){ git -C "$ROOT" add "$P"; git -C "$ROOT" diff --cached --quiet && return; git -C "$ROOT" commit -qm "Market video: $MODE render parts (group $G)"; for i in 1 2 3 4; do git -C "$ROOT" push -q -u origin "$BR" && return; sleep $((4 * i)); done; }
LIST=$("$V/bin/python" - "$HERE" "$G" "$NG" "$PT" <<'Q'
import sys; sys.path.insert(0, sys.argv[1]); import shots as X
g, n = int(sys.argv[2]), int(sys.argv[3]); S = sorted([s for s in X.ORDER if s[:2] != "d_" and (sys.argv[4] == "all" or (s not in X.DONE and (s in X.BATCH_B) == (sys.argv[4] == "b")))], key=lambda s: -X.dur(s) * (2 if s in X.FPS24 else 1)); L = [0.0] * n; B = [[] for _ in range(n)]
for s in S: i = L.index(min(L)); L[i] += X.dur(s) * (2 if s in X.FPS24 else 1); B[i].append(s)
print(" ".join(sorted(B[g - 1], key=X.ORDER.index)))
Q
)
[ -n "$SHOTS" ] && LIST="$SHOTS"      # yalnız adı verilen çekimler (yükü yeniden paylaştırmak için)
T0=$(date +%s); for n in $LIST; do echo $n; done | xargs -n 2 | while read -r four; do
  todo=""; for n in $four; do [ -f "$P/$n.mp4" ] || todo="$todo $n"; done; [ -z "$todo" ] && continue
  bash "$HERE/render_shots.sh" "$OUT" $todo < /dev/null
  for n in $todo; do f=$("$V/bin/python" -c "import sys; sys.path.insert(0,'$HERE'); import shots as X; f=24 if '$n' in X.FPS24 else 12; print(f, round(X.dur('$n')*f))"); set -- $f; have=$(ls "$OUT/$n/frames" 2>/dev/null | wc -l)
    [ "$have" -ge "$2" ] && ffmpeg -nostdin -v error -y -framerate $1 -i "$OUT/$n/frames/%04d.png" -c:v libx264 -crf $CRF -preset slow -pix_fmt yuv420p "$P/$n.mp4" || echo "$n EKSIK $have/$2"; done
  push; echo "$(ls "$P" | wc -l) hazir, $(( ($(date +%s) - T0) / 60 )) dk"; done
miss=0; for n in $LIST; do [ -f "$P/$n.mp4" ] || { echo "missing $n"; miss=1; }; done; [ $miss = 0 ] && echo HELPER_DONE || echo HELPER_FAILED missing
