#!/bin/bash
# lacak.sh  list vehicles that pop up, vanish or teleport inside the picture
source /d/stick3d/env.sh; export SHIM_MCCOMPAT=0x800000001 TEMP='D:\stick3d\tmp' TMP='D:\stick3d\tmp'; cd /d/stick3d/proj/ID02-kantor; bash bundel.sh; rm -rf uji/lacak
echo '{"S":1,"teks":false,"suara":false,"daftar":[1],"coba":"lacak"}' > uji/lacak.json
bash /d/stick3d/tmp/kunci.sh node_modules/.bin/remotion render --config=remotion.config.mjs bundel film uji/lacak --sequence --image-format=jpeg --scale=.2 --concurrency=1 --log=verbose --props=uji/lacak.json 2>&1 | grep -a "SIAP\|GAGAL\|rror" | cut -c1-520
