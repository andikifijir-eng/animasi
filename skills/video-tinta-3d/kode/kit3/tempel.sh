#!/bin/bash
# tempel.sh BASE.mp4 OUT.mp4 DIR A-B [A-B ...]   lays re-rendered frames DIR/tambal_A-B.mp4 (0-based, 60 fps) over the full video
source /d/stick3d/env.sh; B=$1; O=$2; D=$3; shift 3; I="-i $B"; F=""; L="0:v"; k=1
for r in "$@"; do a=${r%-*}; b=${r#*-}; I="$I -i $D/tambal_$r.mp4"; F="$F[$k:v]setpts=PTS-STARTPTS+$a/60/TB[p$k];[$L][p$k]overlay=eof_action=pass:format=yuv420:enable='between(n,$a,$b)'[o$k];"; L="o$k"; k=$((k+1)); done
ffmpeg -v error -y $I -filter_complex "${F%;}" -map "[$L]" -an -r 60 -pix_fmt yuvj420p -color_range pc -colorspace bt470bg -c:v libx264 -preset fast -crf 10 $O; ffprobe -v error -count_packets -select_streams v:0 -show_entries stream=nb_read_packets,pix_fmt,color_range,color_space -of csv=p=0 $O
