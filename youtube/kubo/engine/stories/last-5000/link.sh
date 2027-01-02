#!/bin/bash
# Setleri, kadroyu ve dokuları motora bağlar.
HERE="$(cd "$(dirname "$0")" && pwd)"; R="$HOME/town-story-engine"; PY="$HOME/kubo-venv/bin/python"; bash "$HERE/../card-game/link.sh"
for z in casino hangar office gate sky door ramp hub invest doors cabin street key; do
  printf 'import sys\nsys.path.insert(0, "%s")\nimport l5_set\n\n\ndef build(rng, lk):\n    l5_set.build("%s", lk)\n' "$HERE" "$z" > "$R/bounce/render/setlib/l5_$z.py"
  echo '{"use": "Last 5000", "look": "hall", "surface": "wood", "stage": [-24, -40, 24, 14], "spots": [], "ambience": null, "lanes": [], "regions": []}' > "$R/bounce/render/setlib/l5_$z.json"
done
[ -f "$R/assets/avatars_classic/wk_c/avatar.json" ] || (cd "$R" && "$PY" "$HERE/../../make_fedex_cast.py")
[ -f "$R/assets/generated/cg_label.png" ] || "$PY" "$HERE/art5.py"
