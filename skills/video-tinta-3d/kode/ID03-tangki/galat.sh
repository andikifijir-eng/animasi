#!/bin/bash
# galat.sh t1 t2 ..  shader errors only, tiny pictures
source /d/stick3d/env.sh; export SHIM_MCCOMPAT=0x800000001 TEMP='D:\stick3d\tmp' TMP='D:\stick3d\tmp'; cd /d/stick3d/proj/ID03-tangki; bash bundel.sh; L=$(IFS=,; echo "$*"); echo "{\"S\":1,\"teks\":false,\"suara\":false,\"daftar\":[$L]}" > uji/ge.json
node_modules/.bin/remotion render --config=remotion.config.mjs bundel film uji/ge --sequence --image-format=jpeg --scale=.1 --concurrency=1 --log=verbose --props=uji/ge.json 2>&1 | grep -a "ERROR: \|^.\{0,12\}> [0-9]*:" | sort | uniq -c | cut -c1-260 | head -40
