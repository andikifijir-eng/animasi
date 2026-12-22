#!/bin/bash
cd "$(dirname "$0")" || exit 1
# whole story in Three.js + Remotion -> uji/penuh.mp4
mkdir -p uji; SU=false; [ -f public/suara.wav ] && SU=true   # no sound file yet: render silent
 export SHIM_MCCOMPAT=0x800000001; s=$(date +%s)
node_modules/.bin/remotion render --config=remotion.config.mjs bundel uji uji/penuh.mp4 --codec=h264 --crf=16 --image-format=jpeg --jpeg-quality=95 --concurrency=1 --log=verbose --props="{\"S\":${1:-48},\"suara\":$SU}" > uji/penuh.log 2>&1; echo "keluar $? lama $(( $(date +%s) - s )) detik"; grep -aic "context lost" uji/penuh.log; ls -la uji/penuh.mp4
