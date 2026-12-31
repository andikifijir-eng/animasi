#!/bin/bash
# gerak.sh NAME S SCALE FPS a-b a-b ...   short moving sample of story parts, with the voice -> uji/NAME.mp4 + strip uji/NAME.jpg
source /d/stick3d/env.sh; export SHIM_MCCOMPAT=0x800000001 TEMP='D:\stick3d\tmp' TMP='D:\stick3d\tmp'; cd /d/stick3d/proj/ID03-tangki; N=$1 S=$2 Z=$3 F=$4; shift 4; rm -rf uji/$N; bash bundel.sh >/dev/null
python3 - "$N" "$S" "$F" "$@" <<'P'
import sys,json
n,s,f=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); T=[]; A=[]
for p in sys.argv[4:]:
    a,b=map(float,p.split('-')); k=round((b-a)*f); T+=[round(a+i/f,4) for i in range(k)]; A.append((a,k/f))
json.dump(dict(S=s,teks=True,suara=False,daftar=T),open(f'uji/{n}.json','w')); fl=''.join(f'[1:a]atrim={a}:{a+d},asetpts=PTS-STARTPTS[a{i}];' for i,(a,d) in enumerate(A))+''.join(f'[a{i}]' for i in range(len(A)))+f'concat=n={len(A)}:v=0:a=1[o]'; open(f'uji/{n}.flt','w').write(fl); print(len(T),'frames')
P
bash /d/stick3d/tmp/kunci.sh node_modules/.bin/remotion render --config=remotion.config.mjs bundel film uji/$N --sequence --image-format=jpeg --jpeg-quality=92 --scale=$Z --concurrency=1 --log=verbose --props=uji/$N.json 2>&1 | grep -a "GAGAL" | cut -c1-600 | head -3
G=$(ls uji/$N | head -1 | sed 's/[0-9]\+/%0'$(ls uji/$N | head -1 | grep -o '[0-9]\+' | head -1 | tr -d '\n' | wc -c)'d/'); ffmpeg -y -v error -framerate $F -i "uji/$N/$G" -i public/suara.wav -filter_complex "$(cat uji/$N.flt)" -map 0:v -map "[o]" -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 160k uji/$N.mp4 && ls -la uji/$N.mp4
