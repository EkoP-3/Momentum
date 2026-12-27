#!/bin/bash
# MyInstants sesleri depoya girmez (bizim eserimiz değil); bu komut audio/ altına yeniden indirir.
cd "$(dirname "$0")/audio"
for n in snore-mimimimimi vine-boom jixaw-metal-pipe-falling-sound crunchy-bite chip-bag wooden-floor-creaks light-switch-on; do
  [ -s $n.mp3 ] || curl -sSfL -m 40 -A "Mozilla/5.0" -o $n.mp3 "https://www.myinstants.com/media/sounds/$n.mp3"; done
