"""finds motion that blinks or jumps: every person, every frame at 60 a second
gerak_halus.py PROJECT STORY T0 T1      lists hand shape swaps, jumps of a part in one frame, sudden turns, parts that come and go; cuts between shots are left out"""
import sys, collections, numpy as np
MULAI_, SAMPAI_ = float(sys.argv[3]), float(sys.argv[4]); PRJ, STO = sys.argv[1:3]; sys.argv = ["x", PRJ, STO, "0", "1"]
exec(open("D:/stick3d/cartoon-kit/rick-match/kit3/cek/tubuh.py", encoding="utf8").read().split("BG = {o.n")[0])
CUT = sorted({q[0] for q in G["SH"]}); S = G["STEP"]; L = {}; out = collections.defaultdict(list)
def bagian(o):
    D = {}
    for q in "lr":
        if hasattr(o, "tgn"):
            if not o.tgn[q][0].hide_render: D["hand " + q] = (o.tgn[q][0].fase, np.asarray(o.tgn[q][0].np(), float))
        else:
            for n, xs in o.tg[q].items():
                if not xs[0].hide_render: D["hand " + q] = (n, np.asarray(xs[0].np(), float))
        for n, xs in (("forearm " + q, o.lb[q]), ("upper " + q, o.la[q])):
            if not xs[0].hide_render: D[n] = ("", np.asarray(xs[0].np(), float))
    x = o.wj or o.K[0]
    if not x.hide_render: D["head"] = ("", np.asarray(x.np(), float))
    if not o.bdn[0].hide_render: D["body"] = ("", np.asarray(o.bdn[0].np(), float))
    return D
def dekat(o, a, b):      # two neighbouring finger positions are a soft change, not a swap
    import luwes; K = {v: k for k, v in luwes.KODE[o.bt, o.tb].items()}; x, y = K[a], K[b]; n = luwes.LANGKAH; f = lambda k, p: (k[2] if k[1] == p[1] and k[0] == p[0] else 0 if k[0] == p[0] else n if k[0] == p[1] else 99); p = x if x[1] else y; return bool(p[1]) and abs(f(x, p) - f(y, p)) <= 3
unit = lambda M: M[:3, :3] / np.linalg.norm(M[:3, :3], axis=0)
for f in range(int(MULAI_ * 60), int(SAMPAI_ * 60)):
    t = f / 60; S(t); shot = sum(c <= t + 1e-6 for c in CUT)
    for o in G["ORG"]:
        D = bagian(o)
        for p in set(D) | {k[1] for k in L if k[0] == o.n}:
            h = L.setdefault((o.n, p), []); 
            if h and h[-1][3] != shot: h.clear()
            if p not in D: 
                if h: out[o.n, p, "gone"].append((t, 0)); h.clear()
                continue
            nm, M = D[p]; c = M[:3, 3].copy()
            if h and h[-1][0] != nm and not (hasattr(o, "tgn") and p[:4] == "hand" and dekat(o, h[-1][0], nm)): out[o.n, p, "swap"].append((t, 0)); h[-1] = (nm,) + h[-1][1:]
            h.append((nm, c, unit(M), shot))
            if len(h) > 3: h.pop(0)
            if len(h) == 3:
                a = np.linalg.norm(h[2][1] - 2 * h[1][1] + h[0][1]); w = lambda i: np.degrees(np.arccos(np.clip((np.trace(h[i][2].T @ h[i + 1][2]) - 1) / 2, -1, 1)))
                if a > .035: out[o.n, p, "jump"].append((t, a))
                if abs(w(1) - w(0)) > 14: out[o.n, p, "twist"].append((t, abs(w(1) - w(0))))
for k, v in sorted(out.items()): print("%-8s %-10s %-6s n=%-4d %s" % (*k, len(v), "  ".join("%.2f(%.2f)" % q for q in sorted(v, key=lambda q: -q[1])[:7])))
