#!/bin/bash
# unpack.sh <mp4 klasörü> <çıktı klasörü>: çekim mp4'lerini compose.py'nin okuduğu kare klasörlerine açar.
mkdir -p "$2"; one(){ n=$(basename "$1" .mp4); [ -d "$2/$n/frames" ] && return; mkdir -p "$2/$n/frames"; ffmpeg -v error -i "$1" -fps_mode passthrough "$2/$n/frames/%04d.png"; }; export -f one
ls "$1"/*.mp4 | xargs -P 4 -I{} bash -c 'one {} "'"$2"'"'
