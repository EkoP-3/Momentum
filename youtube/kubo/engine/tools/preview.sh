#!/bin/bash
# Sahne önizlemesi: her N. kareyi küçük boyda render edip tek görselde yan yana dizer.
# Kullanım: bash tools/preview.sh <klip> "<sahneler>" <çıktı.jpg> [adım=12] [genişlik=270] [paralel=4]
CLIP="$1"; SEGS="$2"; OUT="$3"; STEP="${4:-12}"; W="${5:-270}"; J="${6:-4}"
R="${DEST:-$HOME/town-story-engine}"; PY="${VENV:-$HOME/kubo-venv}/bin/python"; T="${TMPDIR:-/tmp}/kubo_prev_$CLIP"; mkdir -p "$T"; cd "$R" || exit 1
export SHIM_STEP="$STEP" PATH="$HOME/blender_shim:$PATH"
one() { rm -rf "$T/$1"; SEG="$1" "$PY" bounce/run.py "bounce/clips/$CLIP/story.py" --fps 24 --res "${W}x$((W * 16 / 9))" --samples 4 --sheet-only --out "$T/$1" > "$T/$1.log" 2>&1; echo "$1: $(ls "$T/$1/frames" 2>/dev/null | wc -l) kare $(grep -hE '^[A-Za-z]*(Error|Exception)|SystemExit' "$T/$1.log" | tail -1)"; }
export -f one; export CLIP T PY W
echo $SEGS | tr ' ' '\n' | xargs -P "$J" -I{} bash -c 'one {}'
"$PY" - "$T" "$OUT" $SEGS <<'PY'
import glob, sys
from PIL import Image, ImageDraw
T, out, segs = sys.argv[1], sys.argv[2], sys.argv[3:]
ims = []
for s in segs:
    for f in sorted(glob.glob(f"{T}/{s}/frames/*.png")):
        im = Image.open(f).convert("RGB"); d = ImageDraw.Draw(im); t = f"{s}/{int(f[-8:-4])}"
        d.rectangle((0, 0, 9 * len(t), 14), fill=(0, 0, 0)); d.text((3, 1), t, fill=(255, 230, 0)); ims.append(im)
if ims:
    w, h = ims[0].size; c = min(10, len(ims)); r = -(-len(ims) // c); S = Image.new("RGB", (c * w, r * h))
    for k, im in enumerate(ims):
        S.paste(im, (k % c * w, k // c * h))
    S.save(out, quality=88); print(out, S.size)
PY
