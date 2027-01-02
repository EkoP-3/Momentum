#!/bin/bash
# Çekimleri tarayıcıda çizer: draw.sh "<çekimler>" çıktı_klasörü "<cap ayarları>" [kare listesi|all] [aynı anda]
# 1) sahneyi Blender verisine çevirir (bake), 2) three.js'e aktarır, 3) Chromium'da çizer. Aktarım $T3/ex altında kalır; NOEX=1 ile yeniden aktarılmaz.
HERE="$(cd "$(dirname "$0")" && pwd)"; E="$(cd "$HERE/../.." && pwd)"; export HERE E T3="${T3:?three.js çalışma klasörü}" OUT="$2" QS="$3" FR="${4:-all}"; PY=$HOME/kubo-venv/bin/python; export PY
[ -n "$NOEX$SKIPLINK" ] || bash "$HERE/link.sh"; mkdir -p "$OUT"
one(){ n=$1; cd "$HOME/town-story-engine"; L="$OUT/$n.log"; if [ -z "$NOEX" ]; then b="$T3/bk/$n"; rm -rf "$b"; mkdir -p "$b"
  rm -f "$T3/ex/$n/tex/"*.png
  SHOT=$n BAKEONLY=1 timeout 200 $PY "$E/web3d/bake_only.py" "$HERE/story.py" --fps ${BFPS:-24} --res 1280x720 --out "$b" > "$L" 2>&1; cd bounce/render; SHOT=$n XOUT=$T3/ex/$n XF=$E/web3d/export.py timeout 280 $PY "$E/web3d/run_x.py" -- "$b/bake.json" "$b/f" --res 1280x720 --samples 4 --quality final >> "$L" 2>&1; fi
  N=$($PY -c "import json;print(len(json.load(open('$T3/ex/$n/scene.json'))['cams']))" 2>/dev/null); [ -z "$N" ] && { echo "$n HATA"; grep -E "Error|error" "$L" | grep -v freed | tail -3; return; }
  case $FR in all) r=1-$N;; mid) r=$((N/2+1));; two) r=$((N/5+1)),$((N*4/5));; *) r=$FR;; esac; cd "$T3"; node cap.cjs "$OUT" "$n:$r" "$QS" > "$OUT/$n.cap" 2>&1; echo "$n $N $(tail -1 "$OUT/$n.cap") $(grep -hE '^(ERR|FAIL)' "$OUT/$n.cap" | head -2)"; }
export -f one; echo $1 | tr ' ' '\n' | xargs -P ${5:-4} -I{} bash -c 'one {}'
