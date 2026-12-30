#!/bin/bash
# Hareketli ön izleme kareleri: animatic.sh <çıktı klasörü> "<planlar>" [kare adımı=2, 0 = her kare, sahne yüklemesi az olduğu için daha hızlı] [genişlik=270]
bash "$(dirname "$0")/link.sh" >/dev/null; cd ~/town-story-engine; export PATH=$HOME/blender_shim:$PATH O=$1 ST=${3:-2} W=${4:-270}; mkdir -p "$O"
one(){ SHIM_CHUNK=10 SHIM_STEP=$ST SHOT=$1 ~/kubo-venv/bin/python bounce/run.py bounce/clips/chicken/story.py --res ${W}x$((W*16/9)) --samples 3 --sheet-only --quality preview --out "$O/$1" > "$O/$1.log" 2>&1; grep -E "Error|Traceback" -A6 "$O/$1.log" | head; echo "$1 $(ls "$O/$1/frames" | wc -l) $(date -u +%H:%M)"; }
export -f one; echo $2 | tr ' ' '\n' | xargs -P 4 -I{} bash -c 'one {}'
