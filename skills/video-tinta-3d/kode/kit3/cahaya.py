import cv2,numpy as np,sys,os
from concurrent.futures import ThreadPoolExecutor
cv2.setNumThreads(1);C="D:/ccc/"
N=["He Rewrote His Bank's Contract. They Signed It.mp4","He Sold One Look at His Cards for $25.mp4","The Box No Strong Man Could Lift.mp4","T07_full.mp4","How a Mirror Rigged a Horse Race.mp4","Why Sailors Carried Storm Oil.mp4","How One Cart Stopped an Entire Army.mp4","An Unstoppable Spear vs an Unbreakable Shield.mp4","The Job Nobody Wants in Japan.mp4","Levels of Pirate Cannonballs.mp4","Why the Second Draw Always Wins.mp4","The Burglar Who Only Moved Furniture.mp4","Why Perfect Railroads Don't Work.mp4","The Pink Prison Cell Experiment.mp4"]
def f(n):
    V=cv2.VideoCapture(C+n);T=int(V.get(7));R=[];S=[]
    for i in np.linspace(5,T-10,40).astype(int):
        V.set(1,int(i));ok,a=V.read()
        if not ok:continue
        a=cv2.resize(a,(180,320),interpolation=3);h=cv2.cvtColor(a,cv2.COLOR_BGR2HSV);g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(float);l=cv2.cvtColor(a,cv2.COLOR_BGR2LAB).astype(float);R.append([g.mean(),np.percentile(g,25),np.percentile(g,50),np.percentile(g,90),(g<50).mean()*100,np.hypot(l[...,1]-128,l[...,2]-128).mean()]);S.append(a)
    return n,np.mean(R,0).round(0),S
r=list(ThreadPoolExecutor(5).map(f,N));print("rata2 p25 median p90 gelap% warna")
for n,m,S in r:print(m.astype(int),n[:46])
cv2.imwrite("cahaya.jpg",np.vstack([np.hstack([S[k] for k in (4,9,14,19,24,29,34)]) for n,m,S in [r[0],r[1],r[4],r[7],r[9]]]))
