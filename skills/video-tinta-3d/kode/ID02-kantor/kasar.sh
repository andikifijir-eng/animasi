#!/bin/bash
# kasar.sh NAME S SCALE FPS [frames a-b]  silent rough video with captions
source /d/stick3d/env.sh; export SHIM_MCCOMPAT=0x800000001 TEMP='D:\stick3d\tmp' TMP='D:\stick3d\tmp'; cd /d/stick3d/proj/ID02-kantor; bash bundel.sh
echo "{\"S\":$2,\"teks\":true,\"suara\":false,\"laju\":$4}" > uji/$1.json; F=${5:+--frames=$5}
bash /d/stick3d/tmp/kunci.sh node_modules/.bin/remotion render --config=remotion.config.mjs bundel film uji/$1.mp4 --codec=h264 --crf=20 --image-format=jpeg --jpeg-quality=90 --scale=$3 --concurrency=1 $F --log=verbose --props=uji/$1.json 2>&1 | grep -a "SIAP\|GAGAL\|THREE\|rror\|GAMBAR" | cut -c1-400 > uji/$1.log
