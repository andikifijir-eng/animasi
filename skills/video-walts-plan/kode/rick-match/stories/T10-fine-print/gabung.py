"""T10: pictures of adegan.py (one camera flight, no joins) -> grade, captions, voice + music + one sound per visible action.
python gabung.py FRAMES_DIR OUT.mp4 [crf] [preset]      never overwrites"""
import os, re, sys, json, subprocess, cv2, numpy as np
from pathlib import Path
from scipy.io import wavfile
from concurrent.futures import ProcessPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, HERE + "/../../kit3"]
from grade import grade
END = 2097
ROOT, OUT = sys.argv[1], sys.argv[2]; T = END / 30; GRADE = json.load(open(HERE + "/grade.json"))


def frame(f):
    im = cv2.imread("%s/f%04d.png" % (ROOT, f)); assert im is not None, f; im = grade(im, *GRADE); return im if im.shape[0] == 1920 else cv2.resize(im, (1080, 1920), interpolation=cv2.INTER_LANCZOS4)


# ------------------------------------------------------------------ sound
SR = 48000; X = (os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + "/../../..").replace("\\", "/") + "/sfx_library/"); N = int(T * SR)
def rd(f, a=0, d=None): x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a)] + (["-t", str(d)] if d else []) + ["-i", f, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.float32); assert len(x), f; return x.copy()
def rms(x, n=1024): return np.sqrt((x[:len(x) // n * n].reshape(-1, n) ** 2).mean(1)) + 1e-7
def fade(x, i=.01, o=.08): n = len(x); e = np.ones(n); a, b = max(1, int(i * SR)), min(n, int(o * SR)); e[:a] = np.linspace(0, 1, a); e[-b:] *= np.linspace(1, 0, b); return x * e
def lib(k): return next(str(p) for p in Path(X).rglob(k + "_*.mp3"))
# id, time of the hit, dB against the voice, seconds kept, what is heard, start in the file (None = the loudest point lands on the time given)
# own sounds made here (the library has none): ketikN keys, kertas paper, pena pen, scan, tikN clock, cap stamp, dus carton, gunting scissors
CUES = [('ketik6', 0.28, -12, 0.42, 'mengetik', None),
        ('ketik3', 0.98, -14, 0.3, 'mengetik', None),
        ('60013', 1.78, -14, 0.4, 'terbang ke bank', None),
        ('kertas', 2.42, -10, 0.5, 'surat dilempar', None),
        ('kertas', 3.42, -11, 0.3, 'surat ditangkap', None),
        ('834347', 9.66, -5, 1.1, '45% raksasa jatuh', None),
        ('337816', 10.98, -9, 0.3, 'tutup pemindai', None),
        ('scan', 11.05, -13, 1.1, 'pemindai menyala', None),
        ('ketik5', 12.55, -11, 0.4, 'mengetik', None),
        ('834347', 13.56, -5, 1.0, '0% menimpa 45%', None),
        ('60013', 14.46, -10, 0.3, 'mendorong', None),
        ('550295', 14.86, -7, 0.4, 'FEES roboh', None),
        ('550295', 15.18, -6, 0.4, 'LIMIT roboh', None),
        ('ketik8', 16.4, -11, 0.62, 'mengetik baris', None),
        ('ketik7', 17.08, -11, 0.55, 'mengetik baris', None),
        ('pena', 18.84, -9, 0.55, 'tanda tangan', None),
        ('60013', 19.98, -9, 0.5, 'amplop dilempar', None),
        ('kertas', 20.62, -11, 0.3, 'amplop mendarat', None),
        ('tik5', 21.25, -10, 1.0, 'jam berdetak', None),
        ('114609', 22.75, -15, 0.7, 'mendengkur', None),
        ('pena', 22.98, -9, 0.6, 'bank tanda tangan', None),
        ('cap', 24.36, -4, 0.3, 'cap dibanting', None),
        ('60013', 24.95, -11, 0.5, 'kartu terbang', None),
        ('kertas', 25.86, -11, 0.2, 'kartu ditangkap', None),
        ('dus', 26.34, -9, 0.16, 'dus masuk kereta', None),
        ('dus', 26.55, -10, 0.16, 'dus masuk kereta', None),
        ('dus', 26.76, -9, 0.16, 'dus masuk kereta', None),
        ('dus', 26.97, -10, 0.16, 'dus masuk kereta', None),
        ('dus', 27.18, -9, 0.16, 'dus masuk kereta', None),
        ('dus', 27.39, -10, 0.16, 'dus masuk kereta', None),
        ('dus', 27.6, -9, 0.16, 'dus masuk kereta', None),
        ('dus', 27.81, -10, 0.16, 'dus masuk kereta', None),
        ('kertas', 28.8, -10, 0.24, 'tagihan mendarat', None),
        ('kertas', 29.06, -10, 0.24, 'tagihan mendarat', None),
        ('kertas', 29.32, -10, 0.24, 'tagihan mendarat', None),
        ('kertas', 29.58, -10, 0.24, 'tagihan mendarat', None),
        ('gunting', 29.9, -7, 0.3, 'kartu digunting', None),
        ('kertas', 30.68, -10, 0.3, 'tagihan diangkat', None),
        ('834347', 32.92, -6, 0.8, 'INTEREST jatuh', None),
        ('834347', 33.56, -6, 0.8, 'FEES jatuh', None),
        ('834347', 34.18, -5, 0.9, 'LATE FEES jatuh', None),
        ('60013', 37.35, -11, 0.6, 'terbang ke sidang', None),
        ('337816', 38.12, -4, 0.4, 'palu hakim', None),
        ('324894', 39.05, -14, 0.8, 'tertawa', 0.4),
        ('kertas', 39.15, -11, 0.3, 'kontrak diangkat', None),
        ('kertas', 42.05, -9, 0.4, 'kontrak pindah tangan', None),
        ('ketik9', 45.1, -11, 0.75, 'mengetik', None),
        ('pena', 46.78, -9, 0.6, 'bank tanda tangan', None),
        ('cap', 50.66, -3, 0.3, 'cap dibanting', None),
        ('cap', 51.96, -9, 0.2, 'uang ditaruh', None),
        ('761495', 53.05, -9, 0.8, 'satu koin', None),
        ('834347', 58.4, -6, 1.0, '$180,000 naik', None),
        ('558991', 58.85, -10, 1.0, 'hujan koin', None),
        ('cap', 62.5, -4, 0.25, 'gugatan dibanting', None),
        ('80449', 64.98, -5, 1.0, 'jeruji jatuh', None),
        ('cap', 66.1, -10, 0.2, 'cap sambil tidur', None),
        ('114609', 66.45, -11, 0.9, 'mendengkur', None),
        ('cap', 66.95, -9, 0.2, 'cap sambil tidur', None),
        ('cap', 67.42, -9, 0.2, 'cap sambil tidur', None)]
def foley(k, d):
    g = np.random.default_rng(len(k) + int(d * 100)); n = int((d + .25) * SR); x = np.zeros(n); tt = lambda m: np.arange(m) / SR
    if k == "kartu":      # paper edge snaps: a short bright rush, then a soft pat on the felt
        m = int(.05 * SR); w = np.diff(g.standard_normal(m + 1)) * np.exp(-tt(m) / .011) * np.minimum(1, tt(m) / .002); x[:m] += w; m = int(.06 * SR); a = int(.035 * SR); p = np.convolve(g.standard_normal(m), np.ones(60) / 60, "same") * np.exp(-tt(m) / .014); x[a:a + m] += 5 * p; return x[:int(.16 * SR)]
    def thud(f, dec, m, no): z = tt(m); return np.sin(2 * np.pi * f * z * (1 - .8 * z)) * np.exp(-z / dec) + no * np.convolve(g.standard_normal(m), np.ones(12) / 12, "same") * np.exp(-z / .012)
    m = int(.12 * SR)
    if k == "cap": m = int(.22 * SR); x[:m] += thud(105, .05, m, 2.2) + .5 * thud(320, .018, m, 0); return x[:m]
    if k == "dus": w = thud(g.uniform(150, 230), .028, m, 2.6); x[:m] += w; return x[:m]
    if k == "kertas": n = int(max(.12, d) * SR); z = np.linspace(0, 1, n); w = np.diff(g.standard_normal(n + 1)); f = np.interp(z, np.linspace(0, 1, 9), g.uniform(.2, 1, 9)) * np.sin(np.pi * z) ** .6; return w * f * (1 + 1.5 * (g.random(n) > .9985))
    if k == "pena": n = int(d * SR); z = tt(n); w = np.diff(g.standard_normal(n + 1)); w = np.convolve(w, np.ones(3) / 3, "same"); return w * (.25 + np.abs(np.sin(2 * np.pi * 6.5 * z))) * np.minimum(1, (d - z) / .05)
    if k == "scan": n = int(d * SR); z = tt(n); return (np.sin(2 * np.pi * (190 + 130 * z) * z) + .4 * np.sin(2 * np.pi * 760 * z) + .5 * np.convolve(g.standard_normal(n), np.ones(20) / 20, "same")) * np.sin(np.pi * z / d) ** .4
    if k == "gunting":
        for at, a_ in ((0, .5), (.13, 1.0)): i = int(at * SR); z = tt(m); x[i:i + m] += a_ * (np.diff(g.standard_normal(m + 1)) * np.exp(-z / .02) + .5 * np.sin(2 * np.pi * 4300 * z) * np.exp(-z / .025) + .3 * np.sin(2 * np.pi * 6100 * z) * np.exp(-z / .02))
        return x[:int(.3 * SR)]
    c = int(k.lstrip("ketikt") or 1)
    for i_, q in enumerate(np.linspace(0, d, c) if k[:3] == "tik" else np.sort(g.uniform(0, d, 1)) if c == 1 else np.linspace(0, d, c) + g.uniform(-.02, .02, c)):
        q = max(0, q); i = int(q * SR); z = tt(m); e_ = (np.sin(2 * np.pi * (2100 if i_ % 2 else 1650) * z) * np.exp(-z / .006) + .4 * g.standard_normal(m) * np.exp(-z / .002)) if k[:3] == "tik" else (g.standard_normal(m) * np.exp(-z / .004) + .8 * np.sin(2 * np.pi * g.uniform(380, 560) * z) * np.exp(-z / .010)) * g.uniform(.6, 1); x[i:i + m] += e_[:len(x[i:i + m])]
    return x
pi_ = np.pi
MUTE = [(18.0, 18.8, -7), (20.9, 22.8, -9), (43.4, 44.5, -7), (54.2, 57.6, -4), (59.95, 61.6, -8), (68.6, 69.9, -10)]      # music and bar hum step back where the story goes quiet
MUS = .110      # music about 19 dB under the voice (Rick -17 to -30); louder covers the effects, softer leaves the pauses empty
MUSIC = "music/520931_rogue_strings_rag_by_code_box.mp3"


def even(x, k, mx):
    """pull the level of each 0.3 s toward the usual level by the share k, at most mx dB; silence is not lifted"""
    n = int(.1 * SR); e = np.array([np.sqrt((x[max(0, i - n):i + 2 * n] ** 2).mean()) + 1e-7 for i in range(0, len(x), n)]); ref = np.median(e[e > e.max() * .1]); g = np.where(e > ref * .12, np.clip((ref / e) ** k, 10 ** (-mx / 20), 10 ** (mx / 20)), 1.0); g = np.convolve(np.pad(g, 1, mode="edge"), [.25, .5, .25], "valid"); return x * np.interp(np.arange(len(x)), np.arange(len(g)) * n + n / 2, g)


def loop(m):
    """silence cut at both ends, then repeated with a soft crossing"""
    r = rms(m); ok = np.flatnonzero(r > np.median(r) * .25); m = m[ok[0] * 1024:(ok[-1] + 1) * 1024]; x = int(1.2 * SR); out = m; u = np.linspace(0, np.pi / 2, x)
    while len(out) < N: out = np.concatenate([out[:-x], out[-x:] * np.cos(u) + m[:x] * np.sin(u), m[x:]])
    return out[:N]


def steps():      # gain curve from MUTE, 0.25 s slopes
    t = np.arange(N) / SR; g = np.zeros(N)
    for a, b, d in MUTE: g += d * np.clip(np.minimum((t - a) / .25, (b - t) / .25 + 1), 0, 1)
    return 10 ** (g / 20)


def sound(wav):
    vo = rd(HERE + "/audio/vo.wav", 0, T); vo = np.pad(vo, (0, max(0, N - len(vo))))[:N]; vo = even(vo, .30, 4); r = rms(vo); Vv = np.sqrt((r[r > np.percentile(r, 95) * .12] ** 2).mean()); fx = np.zeros(N)
    for k, at, lv, d, what, start in CUES:
        own = not k[0].isdigit(); src = foley(k, d) if own else rd(lib(k))
        if own: x = src
        elif start is None: e = rms(src, 256); p = int(np.argmax(e > .7 * e.max())) * 256; a = max(0, p - int(.03 * SR)); at -= (p - a) / SR; x = src[a:a + int(d * SR)]
        else: x = src[int(start * SR):int((start + d) * SR)]
        x = fade(x, .001 if own else .004 if start is None else .03, min(.15, d * .4)); x = x * (Vv * 10 ** (lv / 20) / (rms(x, 512).max() if own else rms(x, 2048).max())); i = max(0, int(at * SR)); x = x[:N - i]; fx[i:i + len(x)] += x
    m = loop(rd(X + MUSIC)); m = even(m, .85, 10); m = fade(m * Vv * MUS / np.median(rms(m)), .3, .4); b = rd(lib("36321"), 5, T); b = np.resize(b, N); b = fade(b * Vv * .035 / np.median(rms(b)), .3, .5); y = vo + fx + (m + .4 * b) * steps(); raw = wav[:-4] + "_raw.wav"; wavfile.write(raw, SR, (y / np.abs(y).max() * .7).astype(np.float32)); g = 0.0
    for _ in range(3):      # raise to -14 LUFS through a limiter, measured
        af = "volume=%.2fdB,alimiter=limit=0.84:level=false:attack=3:release=60" % g; e = subprocess.run(["ffmpeg", "-i", raw, "-af", af + ",ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr; I = float(e[e.rindex("I:"):].split()[1]); g += -14 - I
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", raw, "-af", "volume=%.2fdB,alimiter=limit=0.84:level=false:attack=3:release=60" % g, "-ac", "2", wav], check=True); print("SOUND %d hits, %.0f per minute, LUFS before last step %.1f" % (len(CUES), len(CUES) / T * 60, I))


def captions():
    from composite import build_ass
    p = Path(HERE + "/dbg/cap_full.ass"); p.parent.mkdir(exist_ok=True); build_ass([dict(word=w["w"], start=w["s"], end=min(w["e"], T)) for w in json.load(open(HERE + "/audio/vo_words.json", encoding="utf-8")) if w["s"] < T - .05], p)
    big = "Style: Big,Segoe UI Black,104,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,0,0,0,0,100,100,0,0,1,7,3,5,40,40,0,1"; p.write_text("\n".join(big if l.startswith("Style: Big,") else l for l in p.read_text(encoding="utf-8").split("\n")).replace(r"\pos(540,1180)", r"\pos(540,1345)"), encoding="utf-8"); q = p.read_text(encoding="utf-8"); q = re.sub(r"\\t\([^)]*\)", "", q); q = re.sub(r"\\fsc[xy][\d.]+|\\fad\([^)]*\)", "", q); p.write_text(q, encoding="utf-8"); esc = lambda q: str(q).replace("\\", "/").replace(":", r"\:"); return "subtitles='%s':fontsdir='%s'" % (esc(p), esc(os.path.abspath(HERE + "/../05-marathon/fonts")))


if __name__ == "__main__":
    assert not os.path.exists(OUT), "exists: " + OUT
    wav = OUT[:-4] + "_suara.wav"; sound(wav)
    c = subprocess.Popen(["ffmpeg", "-v", "error", "-n", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "30", "-i", "-", "-i", wav, "-vf", captions() + ",scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", (sys.argv + ["", "slow"])[4] if len(sys.argv) > 4 else "slow", "-crf", sys.argv[3] if len(sys.argv) > 3 else "16", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-color_range", "tv", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-t", "%.4f" % T, "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
    with ProcessPoolExecutor(5) as po:
        for a in range(1, END + 1, 24):      # small batches keep memory low
            for im in po.map(frame, range(a, min(END, a + 23) + 1)): c.stdin.write(im.tobytes())
    c.stdin.close(); assert c.wait() == 0; print("wrote", OUT)
