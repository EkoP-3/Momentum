#!/bin/bash
# MyInstants sesleri depoya girmez (bizim eserimiz değil); bu komut audio/ altına yeniden indirir.
mkdir -p "$(dirname "$0")/audio"; cd "$(dirname "$0")/audio"
for n in camera-shutter-sound-effect camera-shutter cartoon-slip-sfx cartoon-slip-up body-fall-cartoon body-fall-sound-effect cartoon-splat crowd-screaming buzzer-error audience-aww-deltarune 01-aww-sound wheee_1amtjHo squeak bowling-pins; do
  [ -s $n.mp3 ] || curl -sSfL -m 40 -A "Mozilla/5.0" -o $n.mp3 "https://www.myinstants.com/media/sounds/$n.mp3"; done
