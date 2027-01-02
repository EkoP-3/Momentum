#!/bin/bash
# MyInstants efektleri (depoya konmaz): bash fetch_sounds.sh <klasör>
mkdir -p "$1" && cd "$1" || exit 1
for n in chain-metal-hit_F93dVu2 chain-hit stamp cash-register-cha-ching_6aNWTGV ka-chingg elevator-ding record-scratch-clean crickets-chirping pop-sound-effect_AsEdnw2 card-flip page-flip-01a typewriterclick sad-trombone-short wrong-answer-buzzer whoosh-clean slide-whistle-fall-and-boomp confetti-pop-sound cartoon-boing_7vRWDlc correct-ding-ding crowd-aww awww-crowd drum-roll-with-cymbal-crash_3hrkGoY shocked-sound-effect-gasp; do
  ( [ -s $n.mp3 ] || curl -sSfL -m 40 -A "Mozilla/5.0" -o $n.mp3 "https://www.myinstants.com/media/sounds/$n.mp3" ) & done; wait
