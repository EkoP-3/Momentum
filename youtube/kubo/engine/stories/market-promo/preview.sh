#!/bin/bash
# preview.sh "<çekimler>" çıktı.jpg [kare adımı] [genişlik] [sütun] [örnek]
bash "$(dirname "$0")/link.sh"; HERE="$(cd "$(dirname "$0")" && pwd)"; cd ~/town-story-engine; export PATH=$HOME/blender_shim:$PATH KB_BLUR=0 HERE ST=${3:-6} W=${4:-300} SA=${6:-4} T0=$(date +%s); D=$(mktemp -d "${TMPDIR:-/tmp}/prprev.XXXX"); export D
one(){ n=$1; F=$(~/kubo-venv/bin/python -c "import sys;sys.path.insert(0,'$HERE');import tempo as X;print(24 if '$n' in X.FPS24 else 12)"); SHIM_CHUNK=24 BQ_STEP=$((F==24?ST*2:ST)) SHOT=$n timeout 400 ~/kubo-venv/bin/python bounce/run.py bounce/clips/market_promo/story.py --fps $F --res ${W}x$((W*16/9/2*2)) --samples $SA --sheet-only --quality preview --out $D/$n > $D/$n.log 2>&1; grep -hE "Error|Traceback" -A6 $D/$n.log | head -14; echo "$n $(ls $D/$n/frames 2>/dev/null | wc -l) $(($(date +%s)-T0))s"; }
export -f one; echo $1 | tr ' ' '\n' | xargs -P 4 -I{} bash -c 'one {}'
~/kubo-venv/bin/python - "$2" "${5:-8}" $D $1 <<'Q'
import sys,glob; from PIL import Image,ImageDraw
out,cols,D,*N=sys.argv[1:]; cols=int(cols); a=[(n,f,Image.open(f).convert("RGB")) for n in N for f in sorted(glob.glob(f"{D}/{n}/frames/*.png"))]; w,h=a[0][2].size; S=Image.new("RGB",(cols*w,-(-len(a)//cols)*h)); d=ImageDraw.Draw(S)
for i,(n,f,x) in enumerate(a): p=(i%cols*w,i//cols*h); S.paste(x,p); d.text((p[0]+4,p[1]+4),f"{n} {f[-8:-4]}",fill="yellow",stroke_width=2,stroke_fill="black")
S.save(out,quality=88)
Q
