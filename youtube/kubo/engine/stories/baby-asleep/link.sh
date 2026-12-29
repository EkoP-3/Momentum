#!/bin/bash
# Bölümün dosyalarını motora bağlar.
HERE="$(cd "$(dirname "$0")" && pwd)"; R="$HOME/town-story-engine"; mkdir -p "$R/bounce/clips/baby"; ln -sf "$HERE/story.py" "$R/bounce/clips/baby/story.py"
for z in room hall; do
  printf 'import sys\nsys.path.insert(0, "%s")\nimport nursery\n\n\ndef build(rng, lk):\n    nursery.%s(lk)\n' "$HERE" "$z" > "$R/bounce/render/setlib/nb_$z.py"
  echo '{"use": "Baby", "look": "hall", "surface": "wood", "stage": [-14, -4, 12, 9], "spots": [], "ambience": null, "lanes": [], "regions": []}' > "$R/bounce/render/setlib/nb_$z.json"
done
"$HOME/kubo-venv/bin/python" "$HERE/faces.py"
