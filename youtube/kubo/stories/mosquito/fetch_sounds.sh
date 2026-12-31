#!/bin/bash
# MyInstants sesleri depoya girmez (bizim eserimiz değil); bu komut audio/ altına yeniden indirir. Müzik için: apt install fluidsynth fluid-soundfont-gm
mkdir -p "$(dirname "$0")/audio"; cd "$(dirname "$0")/audio"
for n in pan-hit-sound-effect clap gulp_xuE0ZRB nervous-gulp_6ErE5dC vacuum-cleaner-sound-effect slash-sword fast-whoosh swish-sound-effect; do
  [ -s $n.mp3 ] || curl -sSfL -m 40 -A "Mozilla/5.0" -o $n.mp3 "https://www.myinstants.com/media/sounds/$n.mp3"; done
