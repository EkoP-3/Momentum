#!/bin/bash
# Hızlı önizleme: preview.sh "<sahneler>" çıktı.jpg [kare adımı] [genişlik] [sütun]. Her çalıştırma yeni bir klasöre yazar.
export TMPDIR="${TMPDIR:-/tmp}"
bash "$(dirname "$0")/link.sh" >/dev/null; cd ~/town-story-engine; export PATH=$HOME/blender_shim:$PATH; ST=${3:-4}; W=${4:-270}; D=$(mktemp -d "${TMPDIR:-/tmp}/mqprev.XXXX")
one(){ n=$1; SHIM_STEP=$ST SHOT=$n timeout 280 ~/kubo-venv/bin/python bounce/run.py bounce/clips/mosquito/story.py --res ${W}x$((W*16/9)) --samples 3 --sheet-only --quality preview --out $D/$n > $D/$n.log 2>&1; grep -E "Error|Traceback" -A6 $D/$n.log | head -12; echo "$n $(ls $D/$n/frames 2>/dev/null | wc -l)"; }
export -f one; export ST W D; echo $1 | tr ' ' '\n' | xargs -P 4 -I{} bash -c 'one {}'
~/kubo-venv/bin/python - "$2" "${5:-10}" $D $1 <<'Q'
import sys,glob; from PIL import Image,ImageDraw
out,cols,D,*N=sys.argv[1:]; cols=int(cols); a=[(n,f,Image.open(f).convert("RGB")) for n in N for f in sorted(glob.glob(f"{D}/{n}/frames/*.png"))]; w,h=a[0][2].size; S=Image.new("RGB",(cols*w,-(-len(a)//cols)*h)); d=ImageDraw.Draw(S)
for i,(n,f,x) in enumerate(a): p=(i%cols*w,i//cols*h); S.paste(x,p); d.text((p[0]+4,p[1]+4),f"{n} {f[-8:-4]}",fill="yellow")
S.save(out,quality=88)
Q
