#!/bin/bash
# Hızlı önizleme: preview.sh "<sahneler>" çıktı.jpg [kare adımı] [genişlik] [sütun] [örnek]
bash "$(dirname "$0")/link.sh"; cd ~/town-story-engine; export PATH=$HOME/blender_shim:$PATH; ST=${3:-4}; W=${4:-480}; SA=${6:-4}; D=$(mktemp -d "${TMPDIR:-/tmp}/mkprev.XXXX")
one(){ n=$1; SHIM_STEP=$ST SHOT=$n timeout 280 ~/kubo-venv/bin/python bounce/run.py bounce/clips/market/story.py --fps 12 --res ${W}x$([ -n "$VERT" ] && echo $((W*16/9)) || echo $((W*9/16))) --samples $SA --sheet-only --quality preview --out $D/$n > $D/$n.log 2>&1; grep -E "Error|Traceback" -A6 $D/$n.log | head -12; echo "$n $(ls $D/$n/frames 2>/dev/null | wc -l) $(($(date +%s)-T0))s"; }
export -f one; export ST W D SA T0=$(date +%s); echo $1 | tr ' ' '\n' | xargs -P 4 -I{} bash -c 'one {}'
~/kubo-venv/bin/python - "$2" "${5:-4}" $D $1 <<'Q'
import sys,glob; from PIL import Image,ImageDraw
out,cols,D,*N=sys.argv[1:]; cols=int(cols); a=[(n,f,Image.open(f).convert("RGB")) for n in N for f in sorted(glob.glob(f"{D}/{n}/frames/*.png"))]; w,h=a[0][2].size; S=Image.new("RGB",(cols*w,-(-len(a)//cols)*h)); d=ImageDraw.Draw(S)
for i,(n,f,x) in enumerate(a): p=(i%cols*w,i//cols*h); S.paste(x,p); d.text((p[0]+4,p[1]+4),f"{n} {f[-8:-4]}",fill="yellow",stroke_width=2,stroke_fill="black")
S.save(out,quality=88)
Q
