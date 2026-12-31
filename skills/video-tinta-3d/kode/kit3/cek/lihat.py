import cv2,sys,numpy as np
v,o,st=sys.argv[1],sys.argv[2],float(sys.argv[3]); c=cv2.VideoCapture(v); R=c.get(5); n=int(c.get(7)); L=[]; k=0; nx=st/2
while c.grab():
    if k/R>=nx: i=cv2.resize(c.retrieve()[1],(234,416),interpolation=3); cv2.putText(i,"%.1f"%nx,(4,20),0,.6,(0,0,255),2); L.append(i); nx+=st
    k+=1
print(k,R)
for b in range(0,len(L),40): q=L[b:b+40]; q+=[L[0]*0]*(40-len(q)); cv2.imwrite("%s_%d.jpg"%(o,b//40),np.vstack([np.hstack(q[r*10:r*10+10]) for r in range(4)]),[1,88])
