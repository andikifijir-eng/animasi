"""brightness, dark share and colour strength of videos (target: mean 105-130, colour >= 24): python3 cahaya.py VIDEO [VIDEO ...]"""
import cv2,numpy as np,sys,os
from concurrent.futures import ThreadPoolExecutor
cv2.setNumThreads(1);C="";N=sys.argv[1:]
def f(n):
    V=cv2.VideoCapture(C+n);T=int(V.get(7));R=[];S=[]
    for i in np.linspace(5,T-10,40).astype(int):
        V.set(1,int(i));ok,a=V.read()
        if not ok:continue
        a=cv2.resize(a,(180,320),interpolation=3);h=cv2.cvtColor(a,cv2.COLOR_BGR2HSV);g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(float);l=cv2.cvtColor(a,cv2.COLOR_BGR2LAB).astype(float);R.append([g.mean(),np.percentile(g,25),np.percentile(g,50),np.percentile(g,90),(g<50).mean()*100,np.hypot(l[...,1]-128,l[...,2]-128).mean()]);S.append(a)
    return n,np.mean(R,0).round(0),S
r=list(ThreadPoolExecutor(5).map(f,N));print("rata2 p25 median p90 gelap% warna")
for n,m,S in r:print(m.astype(int),n[-46:])
cv2.imwrite("cahaya.jpg",np.vstack([np.hstack([S[k] for k in (4,9,14,19,24,29,34)]) for n,m,S in r]))
