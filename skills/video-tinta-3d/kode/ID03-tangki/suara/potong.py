"""shorten the pauses of the recording, keep the voice itself untouched; words get their new times"""
import json,wave,numpy as np,re
w=wave.open("audio/asli.wav"); sr=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
h=sr//100; e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]); d=20*np.log10(e/np.percentile(e,95)+1e-6)
q=d<-34; P=[]; i=0
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]: j+=1
        if j-i>=20: P.append([i/100,j/100])
        i=j
    else: i+=1
W=json.load(open("audio/kata_asli.json",encoding="utf8")); K=[]
for a,b in P:
    if a<.05: K.append((a,max(a,b-.04))); continue
    if b>=len(q)/100-.03: K.append((a+.45,b)); continue
    pr=[t for s,_,t in W if s<a+.02][-1]; mau=.27 if pr[-1] in ".?" else .17
    if b-a>mau+.03: m=(b-a-mau)/2; K.append((a+mau*.6,b-mau*.4))
out=[]; p=0; f=int(.008*sr)
for a,b in K+[(len(x)/sr,None)]:
    s=x[int(p*sr):int(a*sr)].copy()
    if len(s)>2*f: s[:f]*=np.linspace(0,1,f); s[-f:]*=np.linspace(1,0,f)
    out.append(s); p=b if b else 0
y=np.concatenate(out); o=wave.open("audio/vo.wav","w"); o.setparams((1,2,sr,0,"NONE","")); o.writeframes((np.clip(y,-1,1)*32767).astype(np.int16).tobytes()); o.close()
def baru(t): return round(t-sum(max(0,min(t,b)-a) for a,b in K if t>a),3)
N=re.findall(r"\S+",open("naskah.txt",encoding="utf8").read())
json.dump([[baru(a),baru(b),t] for a,b,t in W],open("audio/kata_baru.json","w"),ensure_ascii=False)
print(len(x)/sr,"->",len(y)/sr,"pauses",len(P),"words",len(W),"script",len(N)); print(" ".join(f"{baru(a):.2f}:{t}" for a,b,t in W))
