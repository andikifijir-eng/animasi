import cv2,numpy as np,glob,sys,os
def st(F,n):
    R=[]
    for i in F:
        i=cv2.resize(i,(270,480),interpolation=3); L=cv2.cvtColor(i.astype(np.float32)/255,cv2.COLOR_BGR2Lab).reshape(-1,3); y=cv2.cvtColor(i,6).astype(np.float32); h,w=y.shape; c=y[h//4:3*h//4,w//4:3*w//4].mean(); e=np.r_[y[:h//10].ravel(),y[-h//10:].ravel(),y[:,:w//10].ravel(),y[:,-w//10:].ravel()].mean(); hi=L[L[:,0]>np.percentile(L[:,0],85)]; g=cv2.GaussianBlur(y,(0,0),12); R.append([y.mean(),*np.percentile(y,[5,50,95]),np.hypot(L[:,1],L[:,2]).mean(),L[:,2].mean(),hi[:,2].mean(),e/c,(y-g).std(),g.std()])
    m=np.median(R,0); print("%-34s bright %3.0f p5 %3.0f p50 %3.0f p95 %3.0f col %4.1f yellow %5.1f hiYellow %5.1f edge/mid %.2f detail %4.1f big %4.1f"%((n[:34],)+tuple(m)))
def vid(p,k=40):
    c=cv2.VideoCapture(p); n=c.get(7); F=[]
    for t in np.linspace(.03,.96,k): c.set(1,int(t*n)); ok,i=c.read(); ok and F.append(i)
    return F
for p in sys.argv[1:]: st(vid(p) if not os.path.isdir(p) else [cv2.imread(q) for q in sorted(glob.glob(p+"/*.jp*g"))],os.path.basename(p))
