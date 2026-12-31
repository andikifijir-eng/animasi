# npy -> webp + bytes in public/b ; noise removed a little
import numpy as np, json, sys, os
from PIL import Image
import cv2; from halus import halus
D='D:/stick3d/proj/ID02-kantor/'; O=D+'public/b/'; os.makedirs(O,exist_ok=True); s=sys.argv[1]; J={}
for v in sys.argv[2:]:
    X=np.load(f'{D}panggang/out/{s}_{v}.npy').astype('f4'); Y=np.load(f'{D}panggang/out/{s}_{v}_v.npy').astype('f4'); X=halus(X); L=X.mean(-1); lit=X[L>1e-4]; R=float(min(12,np.percentile(lit,99.7)*1.15)); q=np.clip(X/R,0,1)**(1/2.2);  q=np.clip(q*255+np.random.default_rng(1).random(q.shape)-.5,0,255).round().astype('u1'); Image.fromarray(q[::-1]).save(O+f'{s}_{v}.webp',quality=94,method=4); (np.clip(Y/R,0,1)**(1/2.2)*255).round().astype('u1').tofile(O+f'{s}_{v}.v'); J[v]=R; print(s,v,'range',round(R,2),'median',np.median(lit).round(3),'v',np.median(Y).round(3) if len(Y) else '')
json.dump({'rentang':J},open(O+s+'.json','w')); import shutil; shutil.copy(f'{D}panggang/out/{s}.uv',O+s+'.uv'); print({f:os.path.getsize(O+f)//1024 for f in os.listdir(O) if f.startswith(s)})
