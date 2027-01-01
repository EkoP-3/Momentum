#!/bin/bash
# Bölümün setlerini ve çizimlerini motora bağlar.
HERE="$(cd "$(dirname "$0")" && pwd)"; R="$HOME/town-story-engine"; bash "$HERE/../market-tricks/link.sh"; mkdir -p "$R/bounce/clips/scam"; ln -sf "$HERE/story.py" "$R/bounce/clips/scam/story.py"
for z in home office queue jail view; do
  printf 'import sys\nsys.path.insert(0, "%s")\nimport scam_set\n\n\ndef build(rng, lk):\n    scam_set.build("%s", lk)\n' "$HERE" "$z" > "$R/bounce/render/setlib/sc_$z.py"
  echo '{"use": "Scam Call", "look": "hall", "surface": "wood", "stage": [-14, -4, 12, 9], "spots": [], "ambience": null, "lanes": [], "regions": []}' > "$R/bounce/render/setlib/sc_$z.json"
done
[ "$HERE/../../make_scam_cast.py" -ot "$R/assets/avatars_classic/plunk_3/faces" ] || (cd "$R" && "$HOME/kubo-venv/bin/python" "$HERE/../../make_scam_cast.py")
[ "$HERE/art.py" -ot "$R/assets/generated/sc_art_ok" ] || "$HOME/kubo-venv/bin/python" "$HERE/art.py" 2>/dev/null
