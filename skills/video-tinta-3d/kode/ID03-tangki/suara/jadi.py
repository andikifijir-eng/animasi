import json,re,difflib,shutil
W=json.load(open("audio/kata_baru.json",encoding="utf8")); N=re.findall(r"\S+",open("naskah.txt",encoding="utf8").read())
f=lambda s:re.sub(r"[^a-z0-9]","",s.lower()); a=[f(w[2]) for w in W]; b=[f(n) for n in N]; O=[]
for op,i,j,k,l in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
    if op=="equal": O+=[(N[k+q],W[i+q][0],W[i+q][1]) for q in range(l-k)]
    elif l>k:
        s,e=(W[i][0],W[j-1][1]) if j>i else (O[-1][2]-.05,O[-1][2]); tot=sum(len(x) for x in N[k:l]); c=s
        for q in range(k,l): d=(e-s)*len(N[q])/tot; O.append((N[q],c,c+d)); c+=d
json.dump([{"w":w,"s":round(s,3),"e":round(e,3)} for w,s,e in O],open("/d/stick3d/proj/ID03-tangki/src/kata.json".replace("/d/","D:/"),"w",encoding="utf8"),ensure_ascii=False,indent=0)
shutil.copy("audio/vo.wav","D:/stick3d/proj/ID03-tangki/public/suara.wav"); print(len(O),O[-1],[x for x in O if "sana" in x[0] or "dijumlah" in x[0] or "bank" in x[0]])
