#!/bin/bash
# tabrak.sh NAME a b step   who goes through what between a and b -> uji/NAME.txt
source /d/stick3d/env.sh; export SHIM_MCCOMPAT=0x800000001 TEMP='D:\stick3d\tmp' TMP='D:\stick3d\tmp'; cd /d/stick3d/proj/ID02-kantor; [ "$NB" ] || bash bundel.sh; rm -rf uji/$1
echo "{\"S\":1,\"teks\":false,\"suara\":false,\"daftar\":[$2,$3,$4],\"coba\":\"lacak\"}" > uji/$1.json
node_modules/.bin/remotion render --config=remotion.config.mjs bundel film uji/$1 --frames=0-0 --sequence --image-format=jpeg --scale=.1 --concurrency=1 --log=verbose --props=uji/$1.json 2>&1 | grep -a "TABRAK\|GAGAL\|rror" | sed 's/.*TABRAK //; s/\]".*/]/; s/\]\x1b.*/]/; s/\][^]]*\[39m.*/]/' | sort -u > uji/$1.txt
python3 - uji/$1.txt <<'P'
import sys,json
G={}
for l in open(sys.argv[1],encoding='utf8'):
    try: s,t,n,k,x,y,z=json.loads(l)
    except Exception: print(l[:300]); continue
    g=G.setdefault((s,n),[t,t,0,None]); g[0]=min(g[0],t); g[1]=max(g[1],t)
    if k>g[2]: g[2]=k; g[3]=(x,y,z)
for (s,n),g in sorted(G.items(),key=lambda q:(q[1][0])): print(f'{s[:22]:22} {n[:44]:44} {g[0]}-{g[1]} n{g[2]} {g[3]}')
print(len(G),'pairs')
P
