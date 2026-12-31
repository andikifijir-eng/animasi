#!/bin/bash
# atasi.sh PROJECT STORY END [PROGRAMS=8]   sixteen parts, a few at a time, then joins them and checks the result
source /d/stick3d/env.sh; export PYTHONUTF8=1; cd /d/stick3d/cartoon-kit/rick-match/kit3/cek; U=/d/stick3d/proj/$1/uji; N=${4:-8}; rm -f $U/geser_*.json $U/at_*.log $U/tb_*.log /d/stick3d/cartoon-kit/rick-match/stories/$2/geser.json /d/stick3d/cartoon-kit/rick-match/stories/$2/luwes.npz; L=$(python3 -c "print(*['%.2f %.2f'%($3*i/16,$3*(i+1)/16) for i in range(16)],sep='\n')")
echo "$L" | xargs -P $N -L 1 bash -c 'python3 atasi.py '$1' '$2' $0 $1 > '$U'/at_$0.log 2>&1'; python3 gabung_geser.py $1 $2
echo "$L" | xargs -P $N -L 1 bash -c 'python3 tembus.py '$1' '$2' $0 $1 .2 .035 > '$U'/tb_$0.log 2>&1'; cat $U/tb_*.log | grep " x " | sort -k1n > $U/tembus.txt; wc -l $U/tembus.txt; grep -L "looked" $U/tb_*.log; grep -L "done" $U/at_*.log
