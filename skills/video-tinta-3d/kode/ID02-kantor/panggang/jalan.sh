#!/bin/bash
# export rooms, bake, pack.  jalan.sh [SIZE SPP]
source /d/stick3d/env.sh; export SHIM_MCCOMPAT=0x800000001 TEMP='D:\stick3d\tmp' TMP='D:\stick3d\tmp'; cd /d/stick3d/proj/ID02-kantor; mkdir -p panggang/out; bash bundel.sh; node panggang/server.js panggang & SV=$!
echo '{"S":1,"teks":false,"suara":false,"daftar":[1],"coba":"panggang"}' > panggang/p.json
bash /d/stick3d/tmp/kunci.sh node_modules/.bin/remotion render --config=remotion.config.mjs bundel film panggang/buang --sequence --image-format=jpeg --scale=.1 --concurrency=1 --log=verbose --props=panggang/p.json 2>&1 | grep -a "SIAP\|GAGAL\|rror" | cut -c1-500 | head -12; kill $SV; ls -la panggang/*.f32
