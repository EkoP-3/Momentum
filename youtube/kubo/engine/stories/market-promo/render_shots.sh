#!/bin/bash
# render_shots.sh <çıktı klasörü> "<çekimler>"   Son kalite; yarım kalan yerden sürer. ENV: JOBS=2 Q=final SA=12 STEP=1
OUT=$(mkdir -p "$1" && cd "$1" && pwd); HERE=$(cd "$(dirname "$(readlink -f "$0")")" && pwd); bash "$HERE/link.sh" 2>/dev/null; V=${KUBO_VENV:-$HOME/kubo-venv}; cd ~/town-story-engine || exit 1
export PATH=$HOME/blender_shim:$PATH Q=${Q:-final} SA=${SA:-12} RES=${RES:-720x1280} STEP=${STEP:-1} OUT V HERE
one(){ n=$1; set -- $("$V/bin/python" -c "import sys; sys.path.insert(0,'$HERE'); import tempo as X; f=24 if '$n' in X.FPS24 else 12; print(f, -(-round(X.dur('$n')*f)//$STEP))")
  for try in 1 2 3 4; do [ "$(ls "$OUT/$n/frames" 2>/dev/null | wc -l)" -ge "$2" ] && break; K="$OUT/$n/keep"; mkdir -p "$K"; mv "$OUT/$n/frames/"*.png "$K/" 2>/dev/null
  BQ_STEP=$STEP SHIM_CHUNK=24 SHIM_KEEP="$K" SHOT=$n "$V/bin/python" bounce/run.py bounce/clips/market_promo/story.py --fps $1 --res $RES --samples $SA --sheet-only --quality $Q --out "$OUT/$n" > "$OUT/$n.log" 2>&1; done; echo "$n $(ls "$OUT/$n/frames" 2>/dev/null | wc -l)/$2 $(date +%H:%M)"; }
export -f one; echo $2 | tr ' ' '\n' | xargs -P ${JOBS:-2} -I{} bash -c 'one {}'
