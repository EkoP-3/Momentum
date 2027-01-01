#!/bin/bash
# Seti motora bağlar.
HERE="$(cd "$(dirname "$0")" && pwd)"; R="$HOME/town-story-engine"; mkdir -p "$R/bounce/clips/gphoto"; ln -sf "$HERE/story.py" "$R/bounce/clips/gphoto/story.py"
printf 'import sys\nsys.path.insert(0, "%s")\nimport gp_room\n\n\ndef build(rng, lk):\n    gp_room.build(rng, lk)\n' "$HERE" > "$R/bounce/render/setlib/gp_room.py"
echo '{"use": "Group Photo", "look": "hall", "surface": "wood", "stage": [-12, -4, 12, 13], "spots": [], "ambience": null, "lanes": [], "regions": []}' > "$R/bounce/render/setlib/gp_room.json"
[ -f "$R/assets/generated/gp_full.png" ] || "$HOME/kubo-venv/bin/python" "$HERE/art.py"
