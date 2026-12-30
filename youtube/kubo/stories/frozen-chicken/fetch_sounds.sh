#!/bin/bash
# MyInstants sesleri depoya girmez (bizim eserimiz değil); bu komut audio/ altına yeniden indirir.
mkdir -p "$(dirname "$0")/audio"; cd "$(dirname "$0")/audio"
for n in iphone-glass ice-crack-eff water-drop-plop chicken-clucks-lovingly big-anvil-hit car-horn-beep bonk_7zPAD7C chicken-on-tree-screaming; do
  [ -s $n.mp3 ] || curl -sSfL -m 40 -A "Mozilla/5.0" -o $n.mp3 "https://www.myinstants.com/media/sounds/$n.mp3"; done
