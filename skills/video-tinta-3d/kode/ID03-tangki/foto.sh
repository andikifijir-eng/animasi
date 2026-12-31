#!/bin/bash
# foto.sh NAME S COLS SCALE t1 t2 ...   pictures at story times -> uji/NAME/*.jpg and sheet uji/NAME.jpg
source /d/stick3d/env.sh; export SHIM_MCCOMPAT=0x800000001 TEMP='D:\stick3d\tmp' TMP='D:\stick3d\tmp'; cd /d/stick3d/proj/ID03-tangki; N=$1 S=$2 C=$3 Z=$4; shift 4; L=$(IFS=,; echo "$*" | sed -E "s/(^|,)\./\10./g"); rm -rf uji/$N; bash bundel.sh
echo "{\"S\":$S,\"teks\":${TEKS:-false},\"suara\":false,\"daftar\":[$L]}" > uji/$N.json
bash /d/stick3d/tmp/kunci.sh node_modules/.bin/remotion render --config=remotion.config.mjs bundel film uji/$N --sequence --image-format=jpeg --jpeg-quality=92 --scale=$Z --concurrency=1 --log=verbose --props=uji/$N.json 2>&1 | grep -a "Tab 0" | grep -a "SIAP\|GAGAL\|THREE\|rror" | cut -c1-900 | head -${B:-8}
python3 lembar.py $N $C ${LB:-400} "$@"
