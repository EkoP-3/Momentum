#!/bin/bash
# Bölümün dosyalarını motora bağlar.
HERE="$(cd "$(dirname "$0")" && pwd)"; R="$HOME/town-story-engine"; mkdir -p "$R/bounce/clips/mosquito"; ln -sf "$HERE/story.py" "$R/bounce/clips/mosquito/story.py"
printf 'import sys\nsys.path.insert(0, "%s")\nimport room\n\n\ndef build(rng, lk):\n    room.build(lk)\n' "$HERE" > "$R/bounce/render/setlib/mq_room.py"
echo '{"use": "Mosquito", "look": "hall", "surface": "wood", "stage": [-14, -4, 12, 9], "spots": [], "ambience": null, "lanes": [], "regions": []}' > "$R/bounce/render/setlib/mq_room.json"
