#!/bin/bash
# MyInstants efektlerini indirir (depoya konmaz): fetch_sounds.sh klasör ; sonra MI=klasör python sound.py ...
mkdir -p "$1"; cd "$1"; for n in microphone-hit minecraft-sheep2 that-crowd-gasp_MuxiSxq police-radio-chirp prison-door-closing-sound-effect; do
  [ -s $n.mp3 ] || curl -sSfL -m 40 -A "Mozilla/5.0" -o $n.mp3 "https://www.myinstants.com/media/sounds/$n.mp3"; done
