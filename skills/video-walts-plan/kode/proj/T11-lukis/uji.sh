#!/bin/bash
cd "$(dirname "$0")" || exit 1
# uji.sh NAME S COLS t1 t2 ...   stills at story times; stops when the export fails
mkdir -p uji; N=$1; S=$2; C=$3; shift 3
L=$(python3 -c "import sys;print(','.join(str(int(float(t)*30+.5)+1) for t in sys.argv[1:]))" "$@")
(cd ekspor; python3 ekspor.py 1 1 $L > ../uji/ekspor.log 2>&1) || { tail -12 uji/ekspor.log; exit 1; }; tail -2 uji/ekspor.log | cut -c1-300
bash bundel.sh >/dev/null; bash deret.sh $N $S 0-$(($#-1)) $C | tail -1
