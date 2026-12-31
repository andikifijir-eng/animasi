#!/bin/bash
# gerak.sh PROJECT STORY END [PROGRAMS=8]   gerak_halus over a whole story, parts side by side
source /d/stick3d/env.sh; export PYTHONUTF8=1; cd /d/stick3d/cartoon-kit/rick-match/kit3/cek; U=/d/stick3d/proj/$1/uji; rm -f $U/gh_*.log
python3 -c "
n=${4:-8}; E=$3; [print(round(E*i/n,2), round(E*(i+1)/n,2)) for i in range(n)]" | tr -d '\r' | xargs -P ${4:-8} -L 1 bash -c 'timeout 300 python3 gerak_halus.py '$1' '$2' $0 $1 > '$U'/gh_$0.log 2>&1 || echo GAGAL $0 $(tail -1 '$U'/gh_$0.log)'
cat $U/gh_*.log | grep " n=" | cut -c1-105 | sort
