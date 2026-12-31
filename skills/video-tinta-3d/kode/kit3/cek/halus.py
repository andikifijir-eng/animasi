import cv2,sys,numpy as np
# smoothness: repeated frames, and sudden jumps in the camera path inside a view
for p in sys.argv[1:]:
    c=cv2.VideoCapture(p); fps=c.get(5); G=[]
    while 1:
        ok=c.grab()
        if not ok: break
        G.append(cv2.resize(cv2.cvtColor(c.retrieve()[1],6),(180,320),interpolation=3).astype(np.float32))
    H=cv2.createHanningWindow((180,320),5); V=[];S=[]
    for a,b in zip(G,G[1:]): (x,y),r=cv2.phaseCorrelate(a,b,H); V.append((x*6,y*6,r)); S.append(abs(a-b).mean())
    V=np.array(V);S=np.array(S); j=np.hypot(*(V[2:,:2]-2*V[1:-1,:2]+V[:-2,:2]).T); ok=(V[2:,2]>.15)&(V[1:-1,2]>.15)&(V[:-2,2]>.15)
    print(p[-52:],"fps %.0f frames %d repeated %d | speed px/frame p50 %.1f p95 %.1f | jerk p50 %.2f p90 %.2f p99 %.1f"%(fps,len(G),(S<.05).sum(),np.median(np.hypot(V[:,0],V[:,1])),np.percentile(np.hypot(V[:,0],V[:,1]),95),np.median(j[ok]),np.percentile(j[ok],90),np.percentile(j[ok],99)))
