#!/bin/bash
# lalu.sh ROOMS NAME S COLS SCALE t...   bake these rooms, then pictures
cd /d/stick3d/proj/ID02-kantor; R=$1; shift; bash panggang/jalan.sh > panggang/log2.txt 2>&1; bash panggang/semua.sh 4096 64 "$R" >> panggang/log2.txt 2>&1; tail -3 panggang/log2.txt | cut -c1-200; bash foto.sh "$@"
