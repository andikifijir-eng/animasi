"""works out the smallest shifts that keep hands and arms out of things and people. Only shots that start in [T0, T1) are handled, so several can run side by side.
atasi.py PROJECT STORY T0 T1 [rounds=3]   -> uji/geser_<T0>.json in the project; gabung_geser.py joins them into STORY/geser.json"""
import os; exec(compile(open(os.path.dirname(os.path.abspath(__file__)) + "/tubuh.py", encoding="utf8").read(), "tubuh.py", "exec"))
import aman, json; DT = .1; PUTAR = int(DT and (os.environ.get("PUTAR") or 3)); TOL = .018; ST_ = G["STEP"]; NM_ = {o.n: o for o in G["ORG"]}; _k = [q["t"] for q in G["VIEWS"] if q["d"] == 0]; AKHIR = G["END"] / 30 - .4
DIR = [np.array(d, float) / np.linalg.norm(d) for d in ((0, 0, 1), (1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (.7, 0, .7), (-.7, 0, .7), (0, .7, .7), (0, -.7, .7), (.7, .7, 0), (.7, -.7, 0), (-.7, .7, 0), (-.7, -.7, 0))]
SENDIRI = set()
PEGANG = tuple(x for x in os.environ.get("PEGANG", "").split(",") if x) or ("\0",)      # things that are being held: their own hand must not be pushed off them
def nilai(o, q, OBS):
    s = 0.0
    for p, x in LGN[o.n][q]:
        if x.hide_render: continue
        a = benda(x)
        for b in OBS:
            if p[:5] == "upper" and id(b) in SENDIRI: continue
            v, _ = potong(a, b); s += max(0, v - TOL)
            if s > 3: return s
    return s
LGN = {n: {q: [(p, x) for p, x in L if p[-2:] == " " + q] for q in "lr"} for n, L in BG.items()}; KEP = {n: [x for p, x in L if p == "head"] for n, L in BG.items()}; BDN = {n: [x for p, x in L if p == "body"] for n, L in BG.items()}
HASIL = {}
for c, t0 in enumerate(_k):
    if not T0 <= t0 < T1: continue
    t1 = _k[c + 1] if c + 1 < len(_k) else AKHIR; N = max(2, int(np.ceil((t1 - t0) / DT)) + 1); S = {}; JL = [min(t0 + i * DT, t1 - .002) for i in range(N)]
    for putar in range(PUTAR):
        for n in S:
            for q in S[n]: aman.G.setdefault(n, {})[q] = [[t0, DT, S[n][q].tolist()]]
        jelek = 0; prev = {}
        for i, t in enumerate(JL):
            ST_(t); ro = G["RO"][G["shot"](t)]; BD = [b for b in (benda(o) for o in G["MOV"] if not o.hide_render and not o.name.startswith(PEGANG) and getattr(o, "data", None) is not None and len(getattr(o.data, "F", ()))) if b] + [b for _, b in kamar(ro)]; HD_ = [n for n in NM_ if any(not x.hide_render for _, x in BG[n])]; LAIN = {n: [benda(x) for _, x in BG[n] if not x.hide_render] for n in HD_}
            for n in HD_:
                o = NM_[n]; kw = getattr(o, "_kw", None)
                if not kw: continue
                for q in "lr":
                    if kw.get(q) is None: continue
                    sisi = [benda(x) for p, x in LGN[n]["l"] if q == "r" and not x.hide_render and p[:5] != "upper"]; sdr = [benda(x) for x in KEP[n] + BDN[n] if not x.hide_render] if q else []; SENDIRI.clear(); SENDIRI.update(id(b) for b in sdr + sisi); OBS = BD + [b for m in HD_ if m != n for b in LAIN[m]] + sdr + sisi
                    arm = [benda(x) for _, x in LGN[n][q] if not x.hide_render]; lo = np.min([a[1] for a in arm], 0) - .33; hi = np.max([a[2] for a in arm], 0) + .33; OBS = [b for b in OBS if b and (b[1] < hi).all() and (b[2] > lo).all()]
                    v = nilai(o, q, OBS)
                    if v <= 0: prev[n, q] = np.zeros(3); continue
                    jelek += 1; g0 = S.get(n, {}).get(q, np.zeros((N, 3)))[i]; pv = prev.get((n, q), np.zeros(3)); best = (9e9, np.zeros(3))
                    k = {a: b for a, b in kw.items() if a != "hip"}; lain_ = {w: aman.geser(n, w, t) for w in "lr"}
                    def coba(d):
                        global best
                        kk_ = dict(k); [kk_.__setitem__(w, tuple(np.array(k[w], float) + lain_[w] + (d if w == q else 0))) for w in "lr" if k.get(w) is not None]; aman.ASLI(o, kw["hip"], **kk_); s = nilai(o, q, OBS); c_ = 8 * s + np.linalg.norm(d) * (1 if s <= 0 else 1) + .6 * np.linalg.norm(d - pv); 
                        if c_ < best[0]: best = (c_, d)
                        return s
                    if np.linalg.norm(pv) > 0: coba(pv)
                    for r in (.025, .05, .09, .15, .24, .34):
                        if best[0] < r: break
                        for d in DIR: coba(d * r)
                    prev[n, q] = best[1]; S.setdefault(n, {}).setdefault(q, np.zeros((N, 3))); S[n][q][i] = g0 + best[1]; ST_(t)
        if not jelek: break
        for n in S:      # widen each shift a little in time, then make it soft
            for q in S[n]:
                A_s = S[n][q]; m = np.linalg.norm(A_s, axis=1); B = np.array([A_s[max(0, i - 1) + int(np.argmax(m[max(0, i - 1):i + 2]))] for i in range(N)]); K_ = np.exp(-.5 * (np.arange(-4, 5) / .9) ** 2); K_ /= K_.sum(); S[n][q] = np.stack([np.convolve(np.pad(B[:, j], 4, mode="edge"), K_, "valid") for j in range(3)], 1)
    for n in S:
        for q in S[n]: HASIL.setdefault(n, {}).setdefault(q, []).append([t0, DT, np.round(S[n][q], 4).tolist()])
    for n in S:
        for q in S[n]: aman.G[n][q] = []
    print("shot %.2f  hands still touching in last round: %d   biggest shift %s" % (t0, jelek, {n + " " + q: round(float(np.linalg.norm(S[n][q], axis=1).max()), 2) for n in S for q in S[n]}), flush=True)
json.dump(HASIL, open("D:/stick3d/proj/%s/uji/geser_%g.json" % (PRJ, T0), "w")); print("done", T0, T1)
