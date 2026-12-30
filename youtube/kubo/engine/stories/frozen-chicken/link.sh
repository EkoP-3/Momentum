#!/bin/bash
# Bölümün dosyalarını motora bağlar.
HERE="$(cd "$(dirname "$0")" && pwd)"; R="$HOME/town-story-engine"; mkdir -p "$R/bounce/clips/chicken"; ln -sf "$HERE/story.py" "$R/bounce/clips/chicken/story.py"
printf 'import sys\nsys.path.insert(0, "%s")\nimport evening\n\n\ndef build(rng, lk):\n    evening.build(lk)\n' "$HERE" > "$R/bounce/render/setlib/fc_kitchen.py"
echo '{"use": "Chicken", "look": "hall", "surface": "tile", "stage": [-14, -4, 12, 9], "spots": [], "ambience": null, "lanes": [], "regions": []}' > "$R/bounce/render/setlib/fc_kitchen.json"
"$HOME/kubo-venv/bin/python" "$HERE/art.py"
