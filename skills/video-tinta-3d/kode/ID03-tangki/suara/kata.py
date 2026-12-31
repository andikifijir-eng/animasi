import whisper,json
m=whisper.load_model("small"); r=m.transcribe("audio/asli.wav",language="id",word_timestamps=True,fp16=False)
W=[[round(w["start"],3),round(w["end"],3),w["word"].strip()] for s in r["segments"] for w in s["words"]]
json.dump(W,open("audio/kata_asli.json","w",encoding="utf8"),ensure_ascii=False); print(" ".join(f"{a:.1f}:{t}" for a,b,t in W))
