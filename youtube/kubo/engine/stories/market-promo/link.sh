#!/bin/bash
# Tanıtım çekimlerini motora bağlar; setler market-tricks/link.sh'den gelir.
HERE="$(cd "$(dirname "$0")" && pwd)"; bash "$HERE/../market-tricks/link.sh"; R="$HOME/town-story-engine"; mkdir -p "$R/bounce/clips/market_promo"; ln -sf "$HERE/story.py" "$R/bounce/clips/market_promo/story.py"
[ -f "$R/assets/generated/mk_pr_full.png" ] && [ "$HERE/art.py" -ot "$R/assets/generated/mk_pr_full.png" ] || "${KUBO_VENV:-$HOME/kubo-venv}/bin/python" "$HERE/art.py"
