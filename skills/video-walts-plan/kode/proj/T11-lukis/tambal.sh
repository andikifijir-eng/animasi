#!/bin/bash
cd "$(dirname "$0")" || exit 1
# tambal.sh A-B [A-B ...]   render only these frames (0-based) again -> uji/tambal_A-B.mp4 ; needs a full export
mkdir -p uji; SU=false; [ -f public/suara.wav ] && SU=true
 export SHIM_MCCOMPAT=0x800000001
(cd ekspor; time python3 ekspor.py 1 2106 2>&1 | grep -a "rror\|items"); bash bundel.sh
for r in "$@"; do s=$(date +%s); node_modules/.bin/remotion render --config=remotion.config.mjs bundel uji uji/tambal_$r.mp4 --codec=h264 --crf=12 --image-format=jpeg --jpeg-quality=95 --concurrency=1 --frames=$r --props="{\"S\":48,\"suara\":$SU}" > uji/tambal_$r.log 2>&1; echo "$r keluar $? $(( $(date +%s)-s )) detik"; done
