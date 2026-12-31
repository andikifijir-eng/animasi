"""Bandingkan video dengan patokan Rick (24 video lama + 2 video baru 31 Des 2026).
   python3 kit3/cek/patokan.py VIDEO [VIDEO...]      ukur dan nilai (sekitar 15 detik per video)
   python3 kit3/cek/patokan.py --acuan DAFTAR.txt    ukur ulang acuan -> patokan.json (satu jalur video per baris)
Yang diukur: terang, bayangan, kekuatan warna, keramaian garis halus, pergantian pandangan, isi suara di sela kata.
Yang TIDAK diukur (lihat dengan mata, PATOKAN_2D.md): bentuk tokoh, akting, satu dunia, cerita."""
import sys, os, json, subprocess, numpy as np
from concurrent.futures import ThreadPoolExecutor
from scipy.signal import stft
J = os.path.join(os.path.dirname(os.path.abspath(__file__)), "patokan.json"); W, H, F = 180, 320, 10
NAMA = dict(terang="terang tengah", gelap="bayangan tergelap (p5)", warna="kekuatan warna", halus="keramaian garis halus", ganti="ganti pandangan per menit", sela="isi suara di sela kata (dB)", sela_tinggi="efek halus di sela kata (dB)")


def baca(v, *a):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", v, *a, "-"], capture_output=True)
    if r.returncode or not r.stdout: raise SystemExit("tidak terbaca: %s\n%s" % (v, r.stderr.decode(errors="ignore")[-300:]))
    return r.stdout


def gambar(v):
    a = np.frombuffer(baca(v, "-an", "-vf", "fps=%d,scale=%d:%d" % (F, W, H), "-f", "rawvideo", "-pix_fmt", "rgb24"), np.uint8).reshape(-1, H, W, 3)
    T = len(a) / F; q = a[::5].astype(np.float32); q = np.concatenate([q[:, :210], q[:, 245:300]], 1)  # tanpa pita teks
    Y = q @ np.array([.2126, .7152, .0722], np.float32); rg = q[..., 0] - q[..., 1]; yb = (q[..., 0] + q[..., 1]) / 2 - q[..., 2]
    cf = np.sqrt(rg.std((1, 2)) ** 2 + yb.std((1, 2)) ** 2) + .3 * np.hypot(rg.mean((1, 2)), yb.mean((1, 2)))
    d = np.abs(np.diff(Y, axis=1)).mean((1, 2)) + np.abs(np.diff(Y, axis=2)).mean((1, 2))
    # pandangan berganti: susunan warna gambar berubah besar dalam setengah detik
    b = a[:, :210, ::2] // 43; k = (b[..., 0].astype(int) * 36 + b[..., 1] * 6 + b[..., 2]).reshape(len(a), -1); h = np.stack([np.bincount(x, minlength=216) for x in k]) / k.shape[1]
    n = F // 2; g = np.abs(h[n:] - h[:-n]).sum(1) / 2; p = [j for j in range(1, len(g) - 1) if g[j] > .45 and g[j] == g[max(0, j - n):j + n + 1].max()]; p = [x for i, x in enumerate(p) if i == 0 or x - p[i - 1] > 2]
    return dict(terang=np.median(Y.mean((1, 2))), gelap=np.median(np.percentile(Y, 5, (1, 2))), warna=np.median(cf), halus=np.median(d), ganti=len(p) / T * 60)


def suara(v):
    x = np.frombuffer(baca(v, "-vn", "-ac", "1", "-ar", "44100", "-f", "f32le"), np.float32); f, t, Z = stft(x, 44100, nperseg=2048, noverlap=2048 - 441); P = np.abs(Z) ** 2
    sm = lambda y: np.convolve(y, np.ones(5) / 5, "same"); B = lambda lo, hi: sm(10 * np.log10(P[(f >= lo) & (f < hi)].sum(0) + 1e-12)); s, a, hi = B(140, 3400), B(20, 16000), B(5000, 16000); c = s < np.median(s) - 9; e = np.flatnonzero(np.diff(np.r_[0, c.astype(int), 0])).reshape(-1, 2)
    i = np.concatenate([np.arange(p + 4, q - 4) for p, q in e if q - p >= 14 and p > 30 and q < len(s) - 60] or [np.array([], int)]); m = np.median(a)
    return dict(sela=np.median(a[i]) - m, sela_tinggi=np.median(hi[i]) - m) if len(i) else {}  # tanpa sela sama sekali = musik penuh


def ukur(v):
    with ThreadPoolExecutor(2) as e: g, s = e.submit(gambar, v), e.submit(suara, v); return {k: round(float(x), 1) for k, x in {**g.result(), **s.result()}.items()}


if __name__ == "__main__":
    if sys.argv[1:2] == ["--acuan"]:
        L = [l.strip() for l in open(sys.argv[2], encoding="utf-8") if l.strip()]
        with ThreadPoolExecutor(3) as e: R = dict(zip([os.path.basename(p) for p in L], e.map(ukur, L)))
        json.dump(R, open(J, "w", encoding="utf-8"), indent=0); print(len(R), "acuan tersimpan")
    A = list(json.load(open(J, encoding="utf-8")).values())
    for v in [p for p in sys.argv[1:] if not p.startswith("--") and p.lower().endswith((".mp4", ".mov", ".webm"))]:
        r = ukur(v); print("\n" + os.path.basename(v))
        for k, n in NAMA.items():
            q = sorted(a[k] for a in A if k in a); lo, md, hi = np.percentile(q, [10, 50, 90])
            print("  %-34s %7s | Rick %6.1f (%.1f sampai %.1f) %s" % (n, r.get(k, "-"), md, lo, hi, "" if k not in r or lo <= r[k] <= hi else "<-- di bawah" if r[k] < lo else "<-- di atas"))
