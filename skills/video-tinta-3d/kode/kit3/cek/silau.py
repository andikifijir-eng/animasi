"""per shot: brightness, glare (share above 243), yellow of the whole picture and of the light parts. python3 silau.py VIDEO [PROJECT_DIR for shot times]"""
import cv2,sys,re,numpy as np
c=cv2.VideoCapture(sys.argv[1]); R=c.get(5); D=c.get(7)/R
if len(sys.argv)>2: s=open(sys.argv[2]+"/uji/cahaya_gerak.py",encoding="utf8").read(); T=eval(re.search(r"\nT=(\[.*?\])",s).group(1),{"D":D})
else: T=list(np.linspace(0,D,41))
A=[]
for a,b in zip(T,T[1:]):
    q=[]
    for u in (.35,.75):
        c.set(1,int((a+u*(b-a))*R)); ok,i=c.read()
        if not ok: continue
        i=cv2.resize(i,(270,480),interpolation=3); L=cv2.cvtColor(i.astype(np.float32)/255,cv2.COLOR_BGR2Lab); y=cv2.cvtColor(i,6); m=y>=np.percentile(y,80); q.append((y.mean(),100*(y>243).mean(),np.percentile(y,95),L[...,2].mean(),L[...,2][m].mean(),np.hypot(L[...,1],L[...,2]).mean()))
    A.append((a,)+tuple(np.mean(q,0)))
A=np.array(A)
if len(sys.argv)>2: [print("%5.1f bright %3.0f glare %4.1f%% p95 %3.0f yellow %5.1f lightpart %5.1f colour %4.1f%s"%(*r,("  <-- bright" if r[1]>135 or r[2]>9 else "")+("  <-- yellow" if r[4]>18 or r[5]>22 else ""))) for r in A]
print("%-40s median bright %.0f glare %.1f%% yellow %.1f light %.1f | worst bright %.0f glare %.1f%% yellow %.1f light %.1f"%(sys.argv[1][-40:],*np.median(A[:,[1,2,4,5]],0),*A[:,[1,2,4,5]].max(0)))
