"""FULLER mix (user, 30 Dec 2026: "terasa sepi, kurang banget sfx dan backsound"): louder music that gives way less, audible rooms, no long holes, a soft whoosh on camera changes, rise + low hit before reveals.
stereo mixer shared by T30, T31, T32: voice in the middle, recorded effects placed where the picture shows them, a background and a small echo for every place, music cut in parts on its own beats.
cue   (id, time of the hit, dB against the voice, seconds, what, start in the file or None = next unused strong hit, where: None middle | number -1..1 | (x, y) in the room)
place (start, [(id, dB, low-pass Hz, offset)], echo seconds, echo dB)
music (start, end, piece, offset in the piece, dB, fade in, fade out)     the last part runs into the first one, so the video loops"""
import os, re, sys, json, math, subprocess, numpy as np
from pathlib import Path
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly
MUS, RUANG, EFEK = float(os.environ.get('MUS', 7)), 8.0, 5.0      # dB added to music, rooms, effects
SR = 48000; U = "D:/stick3d/unduh/"; LAMA = "D:/stick3d/cartoon-kit/sfx_library/"; db = lambda v: 10 ** (v / 20); L10 = lambda v: 20 * np.log10(v + 1e-9)
def cari(k):
    for p in (U + "suara/fs/%s/%s.mp3" % (k, k), U + "suara/incompetech/%s/%s.mp3" % (k, k), *(U + "t%d_suara/%s.mp3" % (n, k) for n in (29, 28, 27, 26, 24))):
        if os.path.exists(p): return p
    p = next((str(p) for p in Path(LAMA).rglob(k + "_*.mp3")), None); assert p, "no sound " + k; return p
_c = {}
def muat(k):
    if k not in _c: _c[k] = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", cari(k), "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).T.astype(float)
    return _c[k]
def rms(x, n=1024): x = x if x.ndim == 1 else np.sqrt((x ** 2).mean(0)); m = len(x) // n * n; return np.sqrt((x[:m].reshape(-1, n) ** 2).mean(1)) + 1e-7
def fade(x, i, o): n = x.shape[-1]; e = np.ones(n); a, b = max(1, min(n, int(i * SR))), max(1, min(n, int(o * SR))); e[:a] *= np.sin(np.linspace(0, np.pi / 2, a)); e[-b:] *= np.cos(np.linspace(0, np.pi / 2, b)); return x * e
def even(x, k, mx):
    n = int(.1 * SR); m = x if x.ndim == 1 else np.sqrt((x ** 2).mean(0)); e = np.array([np.sqrt((m[max(0, i - n):i + 2 * n] ** 2).mean()) + 1e-7 for i in range(0, len(m), n)]); r = np.median(e[e > e.max() * .1]); g = np.where(e > r * .12, np.clip((r / e) ** k, db(-mx), db(mx)), 1.0); g = np.convolve(np.pad(g, 1, mode="edge"), [.25, .5, .25], "valid"); return x * np.interp(np.arange(len(m)), np.arange(len(g)) * n + n / 2, g)
_h = {}
def bersih(k):
    """an effect without the rumble under it"""
    if k not in _h: _h[k] = sosfilt(butter(2, 32 if k in ("397596", "512389") else 75, "high", fs=SR, output="sos"), muat(k))
    return _h[k]
def puncak(k):
    """strong separate hits in a recording, loudest first (seconds)"""
    e = rms(bersih(k), 256); d = np.maximum(0, np.diff(np.r_[e[0], e])); o = []; 
    for i in np.argsort(-(e * (d > 0))):
        if e[i] < .35 * e.max() or len(o) > 24: break
        if all(abs(i - j) > 80 for j in o): o.append(int(i))
    return [i * 256 / SR for i in o] or [int(np.argmax(e)) * 256 / SR]
def ketuk(k, at, w=.35):
    """nearest strong beat of a piece"""
    x = muat(k); a = max(0, int((at - w) * SR)); e = rms(x[:, a:a + int(2 * w * SR)], 240); d = np.maximum(0, np.diff(np.log(e))); return at if len(d) < 4 else a / SR + int(np.argmax(d)) * 240 / SR
def gema(sec, seed):
    n = int(sec * SR); g = np.random.default_rng(seed); z = np.arange(n) / SR; h = np.array([sosfilt(butter(2, [250, 4200], "band", fs=SR, output="sos"), g.standard_normal(n)) for _ in range(2)]) * np.exp(-6.9 * z / sec); h[:, :int(.008 * SR)] = 0; return h / np.sqrt((h ** 2).sum(1, keepdims=True))
class Lihat:
    """left / right of a point in the picture, from the camera list in adegan.py (read only)"""
    def __init__(s, H):
        s.S = []
        try:
            q = open(H + "/adegan.py", encoding="utf8").read(); q = q[q.index("\nSH = ["):]; q = q[:q.index("]\n") + 1]; f = lambda *a: tuple(a[:3]); ns = {k: f for k in re.findall(r"([A-Za-z_]\w*)\(", q)}; ns.update({k: k for k in set(re.findall(r"[A-Za-z_]\w*", q))  if k not in ns and k != "SH"}); ns.update(_mx=0.0, _my=0.0); exec(q, {"__builtins__": {}}, ns); s.S = ns["SH"]
        except Exception as e: print("no camera list, everything in the middle:", repr(e)[:120])
    def __call__(s, t, w):
        if w is None: return 0.0
        if not isinstance(w, tuple): return float(w)
        if not s.S: return 0.0
        i = max(j for j, q in enumerate(s.S) if q[0] <= t + 1e-6 or j == 0); q = s.S[i]; b = s.S[i + 1][0] if i + 1 < len(s.S) else q[0] + 2; u = min(1, max(0, (t - q[0]) / max(.1, b - q[0]))); e, l = ([a + (c - a) * u for a, c in zip(q[m], q[m + 2])] for m in (4, 5)); f = (l[0] - e[0], l[1] - e[1]); d = (w[0] - e[0], w[1] - e[1]); n = math.hypot(*f) or 1; fw, rt = (d[0] * f[0] + d[1] * f[1]) / n, (d[0] * f[1] - d[1] * f[0]) / n
        s.sudut = abs(math.degrees(math.atan2(rt, fw)))
        return .75 * max(-1, min(1, math.atan2(rt, fw) / math.radians(24)))
DESIR = [("701104", .45, .45), ("816261", .15, .13), ("161415", .75, .35), ("623709", .10, .08), ("449645", .12, .10)]      # id, moment of the peak, lead
def desir(CUES, S, T):
    """a soft air sound when the camera jumps to a new place, only where nothing else sounds and never closer than 1.5 s"""
    o = []; ada = [c[1] for c in CUES]; last = -9
    for t in S[1:]:
        if t - last < 1.5 or any(-.30 < a - t < .25 for a in ada) or t > T - .8: continue
        k, p, l = DESIR[len(o) % len(DESIR)]; o.append((k, t - l + .04, -19, l + .40, "camera", p - l + .004 * len(o), (.35, -.35, 0)[len(o) % 3])); last = t
    return o
def sambung(LAGU, T, sisa=.38):
    """no long holes: a part plays on until just before the next one"""
    L = [list(q) for q in LAGU]
    for q, r in zip(L, L[1:]):
        if r[0] - q[1] > sisa: q[1] = r[0] - sisa; q[6] = .12
    return [tuple(q) for q in L]
def naik(t, d=1.1, lv=-15): return ("877966", t - d, lv, d + .03, "rise", 2.25 - d, None)      # swells up and stops exactly at t
_dn = []
def dentum(t, lv=-9): _dn.append(t); k, a = (("408141", .02), ("754422", 0.), ("856174", .42))[(len(_dn) - 1) % 3]; return (k, t, lv, 1.5, "low hit", a, None)      # three recordings in turn
def denyut(a, b, lv=-13): return [("249716", a + i * .95, lv, .5, "heartbeat", 10.12 + .001 * i, None) for i in range(int((b - a) / .95) + 1)]
def uang(t, lv=-15): return ("453763", t, lv, 1.2, "till bell", .86, .2)
def kor(t, lv=-15, d=1.6): return ("870652", t, lv, d, "crowd ooh", .2, None)
def hp(x):      # what a phone speaker plays
    return sosfilt(butter(4, [220, 7000], "band", fs=SR, output="sos"), x)
def penuh(x):
    """music for a phone: less deep bass, its overtones made audible, so that a bass line is still heard as a tune"""
    lo = sosfilt(butter(2, 170, "low", fs=SR, output="sos"), x); r = np.sqrt((lo ** 2).mean()) + 1e-9; h = np.tanh(lo / r * 1.6) * r; h = sosfilt(butter(2, [200, 1200], "band", fs=SR, output="sos"), h); return x - lo * .55 + h * 1.6
def campur(H, T, CUES, TEMPAT, LAGU, REDAM=(), nama=""):
    N = int(T * SR); lihat = Lihat(H); CUES = list(CUES); CUES += desir(CUES, [q[0] for q in lihat.S], T); LAGU = sambung(LAGU, T); print('music gaps left:', [(q[1], round(r[0] - q[1], 2)) for q, r in zip(LAGU, LAGU[1:]) if r[0] - q[1] > .2]); rg = np.random.default_rng(7); vo = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", H + "/audio/vo.wav", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True, check=True).stdout, np.float32).astype(float); vo = np.pad(vo, (0, max(0, N - len(vo))))[:N]; vo = even(vo, .30, 4); r = rms(vo); V = np.sqrt((r[r > np.percentile(r, 95) * .12] ** 2).mean())
    e = rms(vo); on = np.convolve(np.pad((e > V * .14) * 1.0, 9, mode="edge"), np.hanning(19) / np.hanning(19).sum(), "valid"); duk = np.interp(np.arange(N), np.arange(len(on)) * 1024 + 512, on); W = json.load(open(H + "/audio/vo_words.json", encoding="utf8"))
    fx = np.zeros((2, N)); pakai = {}; ulang = []; tutup = []; luar = []; daftar = []; bandp = butter(2, [900, 3600], "band", fs=SR, output="sos"); vb = sosfilt(bandp, vo); VB = np.sqrt((vb ** 2).mean())
    for c in sorted(CUES, key=lambda c: c[1]):
        k, at, lv, d, what, start, wh = (*c, None, None)[:7]; src = bersih(k); used = pakai.setdefault(k, []); st = 2 ** ((.0 if not used else (1, -1, .6, -.6, 1.5, -1.5)[len(used) % 6]) * (.9 if d < .8 else .3) / 12); t0 = at
        if start is None: pk = puncak(k); p = next((p for p in pk if all(abs(p - u) > .15 for u in used)), pk[len(used) % len(pk)]); a = max(0, p - .03); at -= (p - a) / st
        else: p = a = start
        if any(abs(p - u) < .15 for u in used): ulang.append((k, t0, len(used) + 1))
        used.append(p); x = src[:, int(a * SR):int((a + d * st) * SR)]; m = x.shape[1]; assert m > 200, c; n = int(m / st); q = np.linspace(0, m - 1, n); x = np.array([np.interp(q, np.arange(m), y) for y in x]); x = fade(x, .004 if start is None else .015, min(.3, d * .45)); lihat.sudut = 0; pan = lihat(t0, wh); lihat.sudut > 30 and luar.append((round(t0, 2), what, round(lihat.sudut))); mono = x.mean(0); mono = mono if rms(mono, 512).max() > .3 * rms(x, 512).max() else x[0]; wide = .5 if d >= .9 else .15; th = (pan + 1) * np.pi / 4; y = np.array([mono * np.cos(th), mono * np.sin(th)]) * np.sqrt(2) + wide * (x - x.mean(0)); y *= V * db(lv + EFEK) / rms(y, 2048).max() if y.shape[1] > 2048 else 0; i = int(at * SR); y = y[:, max(0, -i):]; i = max(0, i); y = y[:, :N - i]; fx[:, i:i + y.shape[1]] += y; daftar.append((t0, k, what, round(pan, 2), lv))
        for w in W:      # does it hide a word? compare the band where words are understood
            a_, b_ = max(i, int(w["s"] * SR)), min(i + y.shape[1], int(w["e"] * SR))
            if b_ - a_ > .06 * SR: z = sosfilt(bandp, y.mean(0)); g = L10(np.sqrt((z[a_ - i:b_ - i] ** 2).mean())) - max(L10(np.sqrt((vb[a_:b_] ** 2).mean())), L10(VB) - 9); g > -5 and tutup.append((round(t0, 2), what, w["w"], round(float(g), 1)))
    bg, wet = np.zeros((2, N)), np.zeros((2, N))
    for j, (a, L, sec, wl) in enumerate(TEMPAT):
        b = TEMPAT[j + 1][0] if j + 1 < len(TEMPAT) else T; p, q = max(0, a - .08), min(T, b + .08); n = int((q - p) * SR); i = int(p * SR)
        for k, lv, f, off in L:
            x = muat(k); x = x[:, int(off * SR):]; c = int(.5 * SR); 
            while x.shape[1] < n + c: u = np.linspace(0, np.pi / 2, c); x = np.concatenate([x[:, :-c], x[:, -c:] * np.cos(u) + x[:, :c] * np.sin(u), x[:, c:]], 1)
            x = x[:, :n].copy()
            if np.abs(x[0] - x[1]).max() < 1e-4 * np.abs(x).max(): s_ = int(.017 * SR); x[1] = np.roll(x[1], s_)      # mono recording: make it wide
            x = sosfilt(butter(4, f, "low", fs=SR, output="sos"), x) if f else x; x = fade(x * V * db(lv + RUANG) / np.sqrt((x ** 2).mean()), .16, .16)[:, :N - i]; bg[:, i:i + x.shape[1]] += x
        z = np.zeros((2, N)); a_, b_ = int(a * SR), int(b * SR); z[:, a_:b_] = fx[:, a_:b_]; h = gema(sec, j + 1); wet += np.array([fftconvolve(z[c].copy(), h[c])[:N] for c in (0, 1)]) * db(wl)
    m = np.zeros((2, N)); hh = gema(1.3, 99); laporan = []; first = ketuk(LAGU[0][2], LAGU[0][3])
    for j, (a, b, k, off, lv, fi, fo) in enumerate(LAGU):
        n = int((b - a) * SR); x = muat(k); off = first - (b - a) if off == "putar" else first if j == 0 else ketuk(k, off); s_ = int(off * SR); assert s_ >= 0 and s_ + n <= x.shape[1] + 10, (k, off, b - a, x.shape[1] / SR); y = even(penuh(x[:, s_:s_ + n]), .65, 8); y = y[:, :n]; g = V * db(lv + MUS) / np.median(rms(hp(y))); y = y * g; i = int(a * SR); tail = fade(y, 0, 0)[:, -int(.35 * SR):].copy() if b < T - .05 else None; y = fade(y, fi, fo); y = y[:, :N - i]; m[:, i:i + y.shape[1]] += y; laporan.append("%.2f-%.2f %s" % (a, b, k))
        if tail is not None and fo <= .15: w_ = np.array([fftconvolve(tail[c], hh[c]) for c in (0, 1)]) * db(-9); i = int(b * SR) - tail.shape[1]; w_[:, :tail.shape[1]] *= np.linspace(0, 1, tail.shape[1]); w_ = w_[:, :N - i]; m[:, i:i + w_.shape[1]] += w_      # the last note rings on into the silence
    B = sosfilt(butter(1, [900, 3600], "band", fs=SR, output="sos"), m); m = (m - B * duk * (1 - db(-4))) * db(-2 * duk); bg = bg * db(-1.5 * duk); t = np.arange(N) / SR; g = np.zeros(N)
    for a, b, d in REDAM: g += d * np.clip(np.minimum((t - a) / .12, (b - t) / .25 + 1), 0, 1)
    m *= db(g); say = rms(vo) > V * .2; print('music on a phone speaker, under words: %.1f dB' % L10(np.median(rms(hp(m))[:len(rms(vo))][say]) / np.sqrt((rms(hp(vo))[say] ** 2).mean()))); lev = lambda x: L10(np.median(rms(x)[:len(say)][say[:len(rms(x))]]) / V); f_ = rms(fx + wet, 2048); act = f_ > V * db(-30)
    print("== %s  music under words %.1f dB, places %.1f dB, effects median %.1f dB; %d effects = %.0f a minute, %d different recordings" % (nama, lev(m), lev(bg), L10(np.median(f_[act]) / V), len(CUES), len(CUES) / T * 60, len(pakai))); print("music:", " | ".join(laporan)); print("same hit used twice:", ulang or "none"); print("hides a word (dB of effect against the word, 0.9-3.6 kHz):", tutup or "none"); print("outside the picture (degrees from the middle):", luar or "none"); print("left/right:", " ".join("%.1f:%+.1f" % (q[0], q[3]) for q in daftar if q[3]))
    return np.array([vo, vo]) + fx + wet + bg + m
def ukur(f, af=""):
    e = subprocess.run(["ffmpeg", "-i", f, "-af", af + "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr; e = e[e.rindex("Summary"):]; q = lambda k: float(re.search(k + r":\s+(-?[\d.]+)", e).group(1)); return q("I"), q("LRA"), q("Peak")
def akhir(y, keluar, mp3=None):
    raw = keluar[0][:-4] + "_raw.wav"; wavfile.write(raw, SR, (y / np.abs(y).max() * .7).astype(np.float32).T); g = 0.0; lim = "volume=%.2fdB,aresample=192000,alimiter=limit=0.84:level=false:attack=3:release=60,aresample=48000"
    for _ in range(6): I = ukur(raw, lim % g + ",")[0]; g += -14 - I
    for f in keluar: subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", raw, "-af", lim % g, "-ac", "2", "-c:a", "pcm_s16le", f], check=True)
    os.remove(raw)
    if mp3: subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", keluar[0], "-b:a", "128k", mp3], check=True)
    print("%s: %.1f LUFS, range %.1f LU, true peak %.1f dBTP" % ((keluar[0],) + ukur(keluar[0])))
def teks(H, W3, T, KATA=((-0.02, 999, 1400),)):
    w = json.load(open(H + "/audio/vo_words.json", encoding="utf-8")); q_ = "\"“”"; cl = lambda t: t.strip(q_) if t.strip(q_).endswith("?") else t.strip(q_).rstrip(",.;:!"); C = [dict(a=round(q["s"], 3), b=round(min(q["e"] + .45, w[i + 1]["s"] if i + 1 < len(w) else T), 3), t=cl(q["w"])) for i, q in enumerate(w)]
    for c in C:
        for a, b, y in KATA:
            if a <= c["a"] < b: c["y"] = y; break
    json.dump(C, open(W3 + "src/teks.json", "w", encoding="utf-8")); print(len(C), "words")
