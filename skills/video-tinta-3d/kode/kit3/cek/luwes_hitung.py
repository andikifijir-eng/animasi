"""soft hand tracks: runs the story once at 60 pictures a second and stores luwes.npz next to adegan.py
luwes_hitung.py PROJECT STORY T0 T1 -> uji/lw_<T0>.npz ;  luwes_hitung.py PROJECT STORY gabung"""
import sys, os, glob, re, json, numpy as np
PRJ, STO = sys.argv[1:3]; OUTD = "D:/stick3d/proj/%s/uji/" % PRJ; FD = "D:/stick3d/cartoon-kit/rick-match/stories/%s/" % STO
if sys.argv[3] != "gabung":
    os.environ["TANPA_LUWES"] = "1"; A0, A1 = float(sys.argv[3]), float(sys.argv[4]); sys.argv = ["x", PRJ, STO, "0", "1"]
    exec(open("D:/stick3d/cartoon-kit/rick-match/kit3/cek/tubuh.py", encoding="utf8").read().split("BG = {o.n")[0])
    import luwes; S = G["STEP"]; CUT = [q["t"] for q in G["VIEWS"] if q["d"] == 0]; R_ = {}
    for f in range(int(round(A0 * 60)), int(round(A1 * 60))):
        luwes.REKAM = {}; S(f / 60)
        for (n, q), (p, r, nm) in luwes.REKAM.items(): R_.setdefault((n, q), []).append((f, sum(c <= f / 60 + 1e-6 for c in CUT), *p, *r, luwes_n := nm))
    json.dump({"%s_%s" % k: [[float(x) if not isinstance(x, str) else x for x in e] for e in v] for k, v in R_.items()}, open(OUTD + "lw_%07.3f.json" % A0, "w")); print("done", A0, A1); sys.exit()
D = {}
for p in sorted(glob.glob(OUTD + "lw_*.json")):
    for k, v in json.load(open(p)).items(): D.setdefault(k, []).extend(v)
NM = sorted({e[-1] for v in D.values() for e in v}); H = dict(nama=np.array(NM)); GRIP = ("uang", "genggam", "kepal"); n = 8; NF = int(max(e[0] for v in D.values() for e in v)) + 1; ganti = 0
def halus(X, s):      # soft filter that keeps the ends of a shot in place
    m = len(X); r = int(3 * s + .5); w = np.exp(-.5 * (np.arange(-r, r + 1) / s) ** 2); w /= w.sum(); Y = np.concatenate([np.repeat(X[:1], r, 0), X, np.repeat(X[-1:], r, 0)]); return np.stack([np.convolve(Y[:, c], w, "valid") for c in range(X.shape[1])], 1)
for k, v in D.items():
    P, Q, B, ada = np.zeros((NF, 3)), np.zeros((NF, 4)), np.zeros((NF, 3), int), np.zeros(NF, int); v.sort(key=lambda e: e[0]); i = 0
    while i < len(v):
        j = i
        while j + 1 < len(v) and v[j + 1][0] == v[j][0] + 1 and v[j + 1][1] == v[i][1]: j += 1
        S = v[i:j + 1]; f0 = int(S[0][0]); m = len(S); p = np.array([e[2:5] for e in S]); q = np.array([e[5:9] for e in S]); s = [NM.index(e[9]) for e in S]
        for a in range(1, m):
            if q[a] @ q[a - 1] < 0: q[a] = -q[a]
        P[f0:f0 + m] = halus(p, 2.0); q = halus(halus(q, 5.0), 3.0); Q[f0:f0 + m] = q / np.linalg.norm(q, axis=1)[:, None]; ada[f0:f0 + m] = int(v[i][1]) + 1; b = np.array([(x, x, 0) for x in s])
        G_ = [a for a in range(1, m) if s[a] != s[a - 1]]
        for z, a in enumerate(G_):
            ganti += 1; kiri, kanan = (13, 1) if NM[s[a]] in GRIP and NM[s[a - 1]] not in GRIP else (1, 13) if NM[s[a - 1]] in GRIP and NM[s[a]] not in GRIP else (8, 8); lo = G_[z - 1] if z else 0; hi = G_[z + 1] if z + 1 < len(G_) else m; x0 = max(a - kiri, (lo + a) // 2 if z else 0); x1 = min(a + kanan, (a + hi) // 2 if z + 1 < len(G_) else m)
            for x in range(x0, x1): u = (x - x0 + 1) / (x1 - x0 + 1); u = u * u * (3 - 2 * u); b[x] = (s[a - 1], s[a], int(round(u * n)))
        B[f0:f0 + m] = b; i = j + 1
    H["pos_" + k], H["rot_" + k], H["bt_" + k], H["ada_" + k] = P.astype(np.float32), Q.astype(np.float32), B, ada
np.savez(FD + "luwes.npz", **H); print("tracks", len(D), "soft shape changes", ganti)
