#!/bin/bash
cd "$(dirname "$0")" || exit 1
# kecil.sh   whole story, few samples, half size, with sound -> uji/kecil.mp4
mkdir -p uji; SU=false; [ -f public/suara.wav ] && SU=true   # no sound file yet: render silent
 export SHIM_MCCOMPAT=0x800000001; s=$(date +%s)
(cd ekspor; python3 ekspor.py 1 2106 > ../uji/ekspor_penuh.log 2>&1) || { tail -8 uji/ekspor_penuh.log; exit 1; }; tail -2 uji/ekspor_penuh.log | cut -c1-200; echo "ekspor $(( $(date +%s)-s ))"; bash bundel.sh
node_modules/.bin/remotion render --config=remotion.config.mjs bundel uji uji/kecil.mp4 --codec=h264 --crf=18 --image-format=jpeg --jpeg-quality=88 --concurrency=1 --scale=0.5 --props="{\"S\":5,\"suara\":$SU}" --log=verbose > uji/kecil.log 2>&1; echo "keluar $? $(( $(date +%s)-s )) detik"; ls -la uji/kecil.mp4
