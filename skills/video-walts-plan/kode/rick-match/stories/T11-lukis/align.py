"""word times of audio/vo.mp3 mapped onto vo.txt, pauses cut to CAP, small tempo lift -> audio/vo.wav + vo_words.json"""
import whisper, json, difflib, re, subprocess, sys
CAP, TEMPO = .30, float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
S = open("vo.txt", encoding="utf-8").read().split(); n = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
r = whisper.load_model("base.en" if 0 else "base").transcribe("audio/vo.mp3", word_timestamps=True, language="en", fp16=False)
W = [w for s in r["segments"] for w in s["words"]]; print(r["text"])
A, B = [n(x) for x in S], [n(w["word"]) for w in W]; out = [None] * len(S)
for tag, a0, a1, b0, b1 in difflib.SequenceMatcher(None, A, B, False).get_opcodes():
    if tag == "equal":
        for k in range(a1 - a0): out[a0 + k] = (W[b0 + k]["start"], W[b0 + k]["end"])
    else:
        print("DIFF", S[a0:a1], [w["word"] for w in W[b0:b1]])
        if a1 > a0 and b1 > b0:
            s, e = W[b0]["start"], W[b1 - 1]["end"]; d = (e - s) / (a1 - a0)
            for k in range(a1 - a0): out[a0 + k] = (s + k * d, s + (k + 1) * d)
assert all(out), [S[i] for i, o in enumerate(out) if not o]
json.dump(dict(words=[dict(w=w, s=float(a), e=float(b)) for w, (a, b) in zip(S, out)]), open("audio/words.json", "w"), indent=0)
