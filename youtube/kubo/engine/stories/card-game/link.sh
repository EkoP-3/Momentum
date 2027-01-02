#!/bin/bash
# Setleri, kadroyu ve dokuları motora bağlar.
HERE="$(cd "$(dirname "$0")" && pwd)"; R="$HOME/town-story-engine"; mkdir -p "$R/bounce/clips/cards"; ln -sf "$HERE/story.py" "$R/bounce/clips/cards/story.py"
for z in casino hangar office gate sky door; do
  printf 'import sys\nsys.path.insert(0, "%s")\nimport cg_set\n\n\ndef build(rng, lk):\n    cg_set.build("%s", lk)\n' "$HERE" "$z" > "$R/bounce/render/setlib/cg_$z.py"
  echo '{"use": "Card Game", "look": "hall", "surface": "wood", "stage": [-12, -6, 12, 10], "spots": [], "ambience": null, "lanes": [], "regions": []}' > "$R/bounce/render/setlib/cg_$z.json"
done
[ -d "$R/assets/avatars_classic/kubo_boss/faces" ] || (cd "$R" && "$HOME/kubo-venv/bin/python" "$HERE/../../make_cards_cast.py")
# art.py eski bölümlerin çizimlerinden de yararlanır; temiz makinede hazır dokular kopyalanır
[ -f "$R/assets/generated/cg_ok" ] || { mkdir -p "$R/assets/generated"; cp "$HERE"/tex/cg_* "$R/assets/generated/"; touch "$R/assets/generated/cg_ok"; }
[ "$HERE/art.py" -ot "$R/assets/generated/cg_ok" ] || "$HOME/kubo-venv/bin/python" "$HERE/art.py"
