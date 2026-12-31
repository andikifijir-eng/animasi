#!/bin/bash
# jalan.sh PROJECT STORY END [N=8]   works out all shifts, joins them, checks: starts with the shots spread evenly over N programs
bash /d/stick3d/cartoon-kit/rick-match/kit3/cek/atasi.sh $1 $2 $3; cut -c1-150 /d/stick3d/proj/$1/uji/tembus.txt | head -${4:-70}
