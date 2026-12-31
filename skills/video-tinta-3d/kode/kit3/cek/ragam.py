"""Berapa 'tampilan' berbeda per menit di sebuah video (tempat, waktu, warna, sudut).
python3 kit3/cek/ragam.py VIDEO...   HANYA KETERANGAN sejak 27 Des 2026: 63 video >1 jt rata-rata 8,9, 48 video sepi 9,2, jadi tidak ada sasaran.
Dua gambar dihitung beda kalau lebih dari 45 % warnanya berpindah."""
import subprocess, sys
import numpy as np
def ragam(p):
    r = subprocess.run(['ffmpeg','-v','error','-i',p,'-vf','fps=1,scale=36:64,format=rgb24','-f','rawvideo','-'], capture_output=True).stdout
    X = np.frombuffer(r, np.uint8).reshape(-1, 64, 36, 3).astype(np.float32) / 255
    q = (X * 3.999).astype(int); idx = q[..., 0] * 16 + q[..., 1] * 4 + q[..., 2]
    H = np.stack([np.bincount(i.ravel(), minlength=64) / 2304 for i in idx]); rep = []
    for i in range(len(H)):
        if all(np.abs(H[i] - H[j]).sum() / 2 > .45 for j in rep): rep.append(i)
    return len(rep), len(rep) / len(H) * 60
if __name__ == '__main__':
    for p in sys.argv[1:]:
        n, m = ragam(p); print(f"{m:4.1f} tampilan/menit ({n}) {p}")
