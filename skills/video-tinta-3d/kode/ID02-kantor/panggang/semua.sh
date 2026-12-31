#!/bin/bash
# semua.sh SIZE SPP   bake all rooms (runs behind the lock) and pack
source /d/stick3d/env.sh; export TEMP='D:\stick3d\tmp' TMP='D:\stick3d\tmp'; D=D:/stick3d/proj/ID02-kantor/panggang; cd /d/stick3d/proj/ID02-kantor/panggang
b() { n=$1; shift; bash /d/stick3d/tmp/kunci.sh /d/stick3d/blender53/blender.exe -b -P bakar.py -- $D $n $SZ $SP "$@" 2>&1 | grep -a "LOG\|rror\|Trace" | cut -c1-300; python3 kemas.py $n "$@"; }
SZ=$1 SP=$2; for n in ${3:-DM LB KT}; do case $n in LB) b LB siang malam;; *) b $n malam;; esac; done; echo BERES
