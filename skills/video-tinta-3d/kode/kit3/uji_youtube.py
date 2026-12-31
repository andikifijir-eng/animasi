"""How a video survives the small YouTube Shorts stream (608x1080, ~0.75 Mbps VP9): python3 uji_youtube.py OUT.jpg T1,T2 A.mp4 [B.mp4 ...]
Encodes 3 s around each time, compares with the clean picture (SSIM, kept fine detail) and writes a sheet clean|stream per video."""
import subprocess,sys,cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor as TP
OUT,TS,*V=sys.argv[1:]; TS=[float(x) for x in TS.split(",")]; TM="D:/stick3d/tmp/luar/yt"
def fr(f,t): c=cv2.VideoCapture(f); c.set(0,t*1000); return c.read()[1]
def one(a):
    i,v,j,t=a; r=f"{TM}_{i}{j}r.mkv"; o=f"{TM}_{i}{j}.webm"; S=["-ss",str(t-1.5),"-t","3","-i",v,"-an"]; f="scale=608:1080:flags=bicubic"
    subprocess.run(["ffmpeg","-v","error","-y",*S,"-vf",f,"-c:v","libx264","-crf","4","-preset","ultrafast",r],check=True); subprocess.run(["ffmpeg","-v","error","-y","-i",r,"-c:v","libvpx-vp9","-b:v","750k","-maxrate","1100k","-bufsize","1500k","-deadline","good","-cpu-used","4","-row-mt","1","-threads","4",o],check=True)
    x=subprocess.run(["ffmpeg","-i",o,"-i",r,"-lavfi","ssim","-f","null","-"],capture_output=True,text=True).stderr; ss=float(x.split("All:")[1].split()[0]); A,B=fr(r,1.5),fr(o,1.5); L=lambda q: cv2.Laplacian(cv2.cvtColor(q,6),cv2.CV_32F).std(); return i,ss,L(B)/L(A),np.hstack([A,B])
with TP(2) as p: R=list(p.map(one,[(i,v,j,t) for i,v in enumerate(V) for j,t in enumerate(TS)]))
for i,v in enumerate(V): q=[r for r in R if r[0]==i]; print("ssim %.4f detail kept %.2f"%(np.mean([r[1] for r in q]),np.mean([r[2] for r in q])),v.split("/")[-1])
cv2.imwrite(OUT,np.vstack([np.hstack([r[3] for r in R if r[0]==i]) for i in range(len(V))]),[1,90])
