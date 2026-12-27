#!/bin/bash
# Market dosyalarını motora bağlar (motorun kendi dosyaları değişmez).
HERE="$(cd "$(dirname "$0")" && pwd)"; R="$HOME/town-story-engine"; mkdir -p "$R/bounce/clips/market"; ln -sf "$HERE/story.py" "$R/bounce/clips/market/story.py"
for z in void aisle1 aisle3 peaches dairy checkout entrance curb promo; do
  printf 'import sys\nsys.path.insert(0, "%s")\nimport market_set\n\n\ndef build(rng, lk):\n    market_set.build("%s", lk)\n' "$HERE" "$z" > "$R/bounce/render/setlib/mk_$z.py"
  look=hall; [ $z = curb ] && look=day
  echo '{"use": "Market Tricks", "look": "'$look'", "surface": "wood", "stage": [-14, -4, 12, 9], "spots": [], "ambience": null, "lanes": [], "regions": []}' > "$R/bounce/render/setlib/mk_$z.json"
done
[ -f "$R/assets/generated/mk_cereal.png" ] && [ "$HERE/art.py" -ot "$R/assets/generated/mk_cereal.png" ] || "$HOME/kubo-venv/bin/python" "$HERE/art.py" 2>/dev/null
