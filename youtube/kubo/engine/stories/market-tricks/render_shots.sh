#!/bin/bash
# render_shots.sh <çıktı klasörü> <çekim...>   Çekimleri kare klasörü olarak render eder; yarım kalan yerden sürer.
# ENV: Q=final|preview  RES=1280x720  SA=12 (örnek)  JOBS=2 (aynı anda çekim)
OUT=$(mkdir -p "$1" && cd "$1" && pwd); shift; HERE=$(cd "$(dirname "$(readlink -f "$0")")" && pwd); bash "$HERE/link.sh"; V=${KUBO_VENV:-$HOME/kubo-venv}; cd ~/town-story-engine || exit 1
export PATH=$HOME/blender_shim:$PATH Q=${Q:-final} RES=${RES:-1280x720} SA=${SA:-12} OUT V HERE
one(){ n=$1; f=$("$V/bin/python" -c "import sys; sys.path.insert(0,'$HERE'); import shots as X; f=24 if '$n' in X.FPS24 else 12; print(f, round(X.dur('$n')*f))"); set -- $f; [ "$(ls "$OUT/$n/frames" 2>/dev/null | wc -l)" -ge "$2" ] && { echo "$n hazır"; return; }
  for try in 1 2 3 4; do [ "$(ls "$OUT/$n/frames" 2>/dev/null | wc -l)" -ge "$2" ] && break      # Blender ara sıra düşer: kaldığı yerden sürdür
  K="$OUT/$n/keep"; mkdir -p "$K"; mv "$OUT/$n/frames/"*.png "$K/" 2>/dev/null
  SHIM_KEEP="$K" SHOT=$n "$V/bin/python" bounce/run.py bounce/clips/market/story.py --fps $1 --res $RES --samples $SA --sheet-only --quality $Q --out "$OUT/$n" > "$OUT/$n.log" 2>&1; done; echo "$n $(ls "$OUT/$n/frames" 2>/dev/null | wc -l)/$2 $(date +%H:%M)"; }
export -f one; printf '%s\n' "$@" | xargs -P ${JOBS:-2} -I{} bash -c 'one {}'
