#!/bin/bash
# luwes.sh PROJECT STORY END [PROGRAMS=6]   soft tracks for all hands (luwes.npz); run again after every change of movement or of geser.json
source /d/stick3d/env.sh; export PYTHONUTF8=1; cd /d/stick3d/cartoon-kit/rick-match/kit3/cek; U=/d/stick3d/proj/$1/uji; rm -f $U/lw_*.json $U/lw_*.log
python3 -c "
n=${4:-8}; E=$3; [print(round(E*i/n,2), round(E*(i+1)/n,2)) for i in range(n)]" | tr -d '\r' | xargs -P ${4:-8} -L 1 bash -c 'timeout 400 python3 luwes_hitung.py '$1' '$2' $0 $1 > '$U'/lw_$0.log 2>&1 || { echo GAGAL $0; tail -3 '$U'/lw_$0.log; }'
python3 luwes_hitung.py $1 $2 gabung
