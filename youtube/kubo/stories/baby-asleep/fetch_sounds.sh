#!/bin/bash
# MyInstants sesleri depoya girmez (bizim eserimiz değil); bu komut audio/ altına yeniden indirir.
mkdir -p "$(dirname "$0")/audio"; cd "$(dirname "$0")/audio"
for n in crying-baby-sound squeaky-dog-toy squeaky-dog-toy-slow cartoon-boing_7vRWDlc phone-ringing-to-call water-drop-plop baby-laughing_6etPntD; do
  [ -s $n.mp3 ] || curl -sSfL -m 40 -A "Mozilla/5.0" -o $n.mp3 "https://www.myinstants.com/media/sounds/$n.mp3"; done
