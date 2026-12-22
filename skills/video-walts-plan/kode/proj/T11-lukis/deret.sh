#!/bin/bash
cd "$(dirname "$0")" || exit 1
# deret.sh NAME S A-B [SCALE]   many test pictures with one browser -> uji/NAME/*.jpg and a sheet uji/NAME.jpg
export SHIM_MCCOMPAT=0x800000001; 
mkdir -p uji; rm -rf uji/$1; node_modules/.bin/remotion render --config=remotion.config.mjs bundel uji uji/$1 --sequence --image-format=jpeg --jpeg-quality=92 --frames=$3 --concurrency=1 --log=verbose --props="{\"S\":$2,\"teks\":false,\"suara\":false,\"opt\":${OPT:-{\}}}" > uji/$1.log 2>&1
grep -a "SIAP\|rror\|WARN\|THREE" uji/$1.log | cut -c1-600 | head -12
python3 - uji/$1 ${4:-4} <<'P'
import sys,glob,cv2,numpy as np,re
F=sorted(glob.glob(sys.argv[1]+"/*.jp*g"),key=lambda p:int(re.findall(r"\d+",p.split("/")[-1].split("\\")[-1])[-1])); n=int(sys.argv[2]); I=[]
for i,p in enumerate(F): a=cv2.resize(cv2.imread(p),(450,800),interpolation=3); cv2.putText(a,"%d"%i,(10,40),0,1.1,(0,0,255),3); I.append(a)
I+=[I[0]*0]*(-len(I)%n)
if I: cv2.imwrite(sys.argv[1]+".jpg",np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]),[1,88])
print(len(F))
P
