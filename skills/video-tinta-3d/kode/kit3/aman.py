"""hands that never go through things: small shifts of the wrists, worked out beforehand by cek/atasi.py and stored in geser.json next to adegan.py.
pasang(Orang class, folder) once after the people exist; set aman.T = t at the start of every STEP(t)."""
import json, os, numpy as np
T, G, ASLI = 0.0, {}, None
def geser(n, q, t):
    L = G.get(n, {}).get(q)
    if not L: return np.zeros(3)
    for a, dt, v in L:      # one block per shot: start, step, shifts
        if a - 1e-6 <= t < a + dt * (len(v) - 1) + 1e-6: u = max(0, (t - a) / dt); i = min(int(u), len(v) - 2); f = u - i; return np.array(v[i]) * (1 - f) + np.array(v[i + 1]) * f
    return np.zeros(3)
def pasang(C, folder):
    global ASLI, G
    p = folder + "/geser.json"; G = json.load(open(p)) if os.path.exists(p) else {}
    if ASLI is not None: return
    ASLI = C.pose
    def pose(o, hip, **k):
        o._kw = dict(k, hip=hip); k = dict(k)
        for q in "lr":
            if k.get(q) is not None: k[q] = tuple(np.array(k[q], float) + geser(o.n, q, T))
        ASLI(o, hip, **k)
    C.pose = pose
