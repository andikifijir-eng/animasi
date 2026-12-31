import whisper,re,difflib
m=whisper.load_model("small"); r=m.transcribe("audio/mix.wav",language="id",fp16=False)
k=lambda s:re.findall(r"\w+",s.lower()); a=k(open("../naskah.txt",encoding="utf8").read()); b=k(r["text"]); s=difflib.SequenceMatcher(None,a,b,autojunk=False)
print("cocok %.0f%%"%(100*s.ratio()),[(a[i:j],b[x:y]) for t,i,j,x,y in s.get_opcodes() if t!="equal"][:25])
