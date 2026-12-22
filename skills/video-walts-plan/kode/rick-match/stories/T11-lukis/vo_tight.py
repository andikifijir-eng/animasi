"""pauses longer than CAP cut to CAP, then a small tempo lift (pitch kept) -> audio/vo.wav, audio/vo_words.json. From T07/vo_tight.py"""
import json, subprocess, sys
CAP, TEMPO = float(sys.argv[1]), float(sys.argv[2]); SRC = "audio/vo.mp3"
W = json.load(open("audio/words.json"))["words"]; dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", SRC]))
segs = []; a = 0.0
for w0, w1 in zip(W, W[1:]):
    if w1["s"] - w0["e"] > CAP: segs.append((a, w0["e"] + CAP * .55)); a = w1["s"] - CAP * .45
segs.append((a, min(dur, W[-1]["e"] + .25)))
def remap(t):
    acc = 0.0
    for s0, s1 in segs:
        if t <= s1: return (acc + max(0.0, t - s0)) / TEMPO
        acc += s1 - s0
    return acc / TEMPO
fc = ["[0:a]atrim=%.3f:%.3f,asetpts=PTS-STARTPTS,afade=t=in:d=0.008,afade=t=out:st=%.3f:d=0.008[s%d]" % (s0, s1, s1 - s0 - .008, i) for i, (s0, s1) in enumerate(segs)]
fc.append("".join("[s%d]" % i for i in range(len(segs))) + "concat=n=%d:v=0:a=1,atempo=%.4f,aformat=sample_rates=48000:channel_layouts=mono[a]" % (len(segs), TEMPO))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-filter_complex", ";".join(fc), "-map", "[a]", "audio/vo.wav"], check=True)
out = [dict(w=w["w"], s=round(remap(w["s"]), 3), e=round(remap(w["e"]), 3)) for w in W]; json.dump(out, open("audio/vo_words.json", "w"), indent=0)
T = sum(b - a for a, b in segs) / TEMPO; print("cuts %d %.2f -> %.2f s, wpm %.0f" % (len(segs) - 1, dur, T, len(W) / T * 60))
print(" ".join("%s%s" % ("\n%.2f " % w["s"] if i == 0 or out[i - 1]["w"][-1] in '.,?"' else "", w["w"]) for i, w in enumerate(out)))
