#!/bin/bash
# orang.sh NAME MODE   sheet of everybody walking (0 front, 3 side): 8 moments of one step -> uji/NAME.jpg
source /d/stick3d/env.sh; export TEMP='D:\stick3d\tmp' TMP='D:\stick3d\tmp'; cd /d/stick3d/proj/ID03-tangki; bash bundel.sh | grep -i error; L=$(for i in 0 1 2 3 4 5 6 7; do echo -n "$2.$(printf %03d $((100+i*23))),"; done); echo "{\"S\":1,\"teks\":false,\"suara\":false,\"daftar\":[${L%,}],\"coba\":\"orang\"}" > uji/$1.json; rm -rf uji/$1
node_modules/.bin/remotion render --config=remotion.config.mjs bundel film uji/$1 --sequence --image-format=jpeg --concurrency=1 --log=verbose --props=uji/$1.json 2>&1 | grep -a "GAGAL\|rror" | cut -c1-500 | head -4
python3 -c "
from PIL import Image;import glob
F=sorted(glob.glob('uji/$1/*'));W=Image.new('RGB',(8*240,640))
for i,f in enumerate(F):
    m=Image.open(f); W.paste(m.crop((0,0,540,300)).resize((240,133)),(i*240,0)); W.paste(m.crop((0,318,270,620)).resize((240,268)),(i*240,135)); W.paste(m.crop((270,318,540,620)).resize((240,268)),(i*240,405))
W.save('uji/$1.jpg')"
