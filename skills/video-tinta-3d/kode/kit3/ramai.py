"""living crowd: every person of the background moves all the time and in an own way (user, 29 Dec 2026: "people move every second and nobody moves like the other").
Each look gets its own 26 s of acting (hands go to the table, chin, chips, talk with the hands; looks around; leans; breathes) and three reactions; the engine (mesin.js, klip) starts every seat
at another moment and speed and lets each one react after an own delay. Body pieces are moved by joints, nothing is swapped.
gerak(o, i, kind, seed) -> parts, clip ; KLIP goes into geo.bin by ekspor.py"""
import math, random, numpy as np, luwes
FS, T_, TR_ = 15, 26.0, 4.0; KLIP = []; sin, pi = math.sin, math.pi
s5 = lambda u: (u := min(1, max(0, u)), u * u * u * (u * (6 * u - 15) + 10))[1]
def jalur(r, nilai, tahan, pindah, T=T_):
    """values that are held for a while and glide to the next one; closes on itself after T seconds"""
    K, t = [], 0.0; v = nilai()
    while t < T - tahan[1] - pindah[1]: h, m = r.uniform(*tahan), r.uniform(*pindah); K.append((t + h, m, v, v := nilai())); t += h + m
    K.append((T - pindah[1] - .01, pindah[1], v, K[0][2]))
    def f(t):
        t %= T; w = K[0][2]
        for a, m, x, y in K:
            if t < a: return w
            if t < a + m: u = s5((t - a) / m); return tuple(p + (q - p) * u for p, q in zip(x, y))
            w = y
        return w
    return f
def riak(r, a, k0, k1): n = [(r.randint(k0, k1), r.uniform(0, 6.3), r.uniform(.5, 1)) for _ in range(3)]; return lambda t: a * sum(w * sin(2 * pi * k * t / T_ + p) for k, p, w in n) / 2
def diam_(r, kind, z, hip):      # resting and acting places of the two hands; (x, y, z, action) with action: how the hand keeps moving there
    if kind == 1:
        L = [(-.12, -.31, 1.40), (-.37, -.07, 1.13), (-.36, -.10, 1.15), (-.26, -.42, 1.46), (-.10, -.33, 1.38)]; R = [(.10, -.35, 1.36), (.37, -.07, 1.13), (.14, -.37, 1.60), (.28, -.44, 1.50), (.36, -.12, 1.16)]
    else:
        L = [(-.25, -.52, z), (-.31, -.46, z), (-.13, -.56, z + .01), (-.30, -.50, 1.44), (-.12, -.37, 1.49), (-.20, -.64, z)]; R = [(.26, -.50, z), (.31, -.47, z), (.14, -.54, z + .01), (.31, -.50, 1.46), (.12, -.37, 1.49), (.22, -.63, z)]
    return L, R
def tangan(r, L, kind):
    bobot = [4, 3, 3, 2, 1.6, 2][:len(L)]; last = [None]
    def n():
        while True:
            i = r.choices(range(len(L)), bobot)[0]
            if i != last[0]: break
        last[0] = i; p = L[i]; return (p[0] + r.uniform(-.03, .03), p[1] + r.uniform(-.03, .02), p[2], 1.0 if p[2] > 1.42 and abs(p[0]) > .2 else 0.0)
    return jalur(r, n, (1.2, 4.2), (.55, .95))
def ambil(o):
    return np.stack([np.asarray(q._w, float) if not q.hide_render and q._w is not None else np.zeros((4, 4)) for q in PC])
def gerak(o, i, kind, seed, muka, kk, hip, z=1.165, tawar=0):
    global PC; r = random.Random(seed * 101 + i); PC = [q for q in o.O if q.data.materials[0].name != "garis3"]; L, R = diam_(r, kind, z, hip); fl, fr = tangan(r, L, kind), tangan(r, R, kind); s = 1 if i % 2 else -1
    kp = jalur(r, lambda: (r.uniform(-38, 38), r.uniform(-5, 15), r.uniform(-6, 6)), (.7, 2.8), (.32, .60)); bd = jalur(r, lambda: (r.uniform(-1, 9) + (4 if kind != 1 else 0), r.uniform(-3, 3), r.uniform(-.018, .018), r.uniform(-7, 7)), (1.6, 4.5), (.9, 1.6))
    n1, n2, n3, n4, n5, n6, n7 = (riak(r, a, *k) for a, k in ((1.6, (9, 30)), (1.4, (9, 30)), (.010, (12, 40)), (.010, (12, 40)), (.8, (5, 14)), (.030, (24, 46)), (.030, (24, 46)))); nf = r.randint(6, 8); W = []
    ld = lambda x: ((-x * .8, -.75, .30), (0, .2, 1.0)); dg = lambda sg: ((-sg * .35, .10, .95), (sg * .3, -1, .2))
    def tubuh(t, m, l, rr, kp_, le, ro, dx, bh, dl=None, dr=None):
        nap = sin(2 * pi * nf * t / T_ + i); o.pose((hip[0] + dx, hip[1], hip[2]), muka=m, kepala=kp_, lean=le, roll=ro, l=l, r=rr, ld=dl, rd=dr, kaki=kk, duduk=0 if kind == 1 else 1, napas=.008 * nap, dada=.014 * nap, bahu=(bh, 0)); W.append(ambil(o))
    def arah(p, sg):      # finger direction: flat on the table, up at the chin, open while talking
        if kind == 1 and p[2] < 1.3: return None
        if p[2] < 1.3: return (-sg * .25, -1, -.04), (0, 0, 1)
        if p[3] > .5: return (-sg * .15, -.75, .65), (sg * .5, .3, .8)
        return ((-sg * .5, -.1, .86), (0, -1, .2)) if abs(p[0]) < .2 and p[2] > 1.45 else ((-sg * .85, -.30, .30), (0, -1, .35))
    N = int(FS * T_)
    for q in range(N):
        t = q / FS; a, b = fl(t), fr(t); k3, k4 = 1 + 2.4 * a[3], 1 + 2.4 * b[3]; h = kp(t); d = bd(t)
        tubuh(t, muka[0], (a[0] + n3(t) * k3, a[1] + n4(t + 3) * k3, a[2] + n6(t) * a[3] + .004), (b[0] + n4(t) * k4, b[1] + n3(t + 5) * k4, b[2] + n7(t) * b[3] + .004), (h[0] + n1(t), h[1] + n2(t), h[2] + n1(t + 9)), d[0] + n5(t), d[1] + n5(t + 7), d[2], d[3] + .18 * h[0], arah(a, -1), arah(b, 1))
    M = int(FS * TR_); y = z if kind != 1 else 1.40; w = lambda k, t: sin(2 * pi * k * t / TR_)
    for q in range(M):      # pleased: nods, one hand opens
        t = q / FS; p = (s * .30, -.48, 1.50 + .035 * w(5, t)) if not tawar else (s * (.40 + .02 * w(3, t)), -.24, 2.10 + .03 * w(5, t)); o_ = (-s * .26, -.50 if kind != 1 else -.32, y); A_, B_ = (p, o_) if s < 0 else (o_, p); tubuh(t, muka[1], A_, B_, (10 * s + 5 * w(1, t), 2 + 6 * w(6, t), 4 * w(1, t + .5)), 7 + 2 * w(2, t), 2 * w(1, t), .01 * w(1, t), 5 * s, *(arah((*x, float(x[2] > 1.45)), g) for x, g in ((A_, -1), (B_, 1))))
    for q in range(M):      # laughing: body shakes, leans back, then forward
        t = q / FS; tubuh(t, muka[2], (-.27, -.40 if kind != 1 else -.30, y), (.27, -.44 if kind != 1 else -.33, 1.44 + .03 * w(9, t)), (-10 * s + 7 * w(1, t), -7 + 4 * w(11, t), 5 * w(1, t + 1)), -3 + 5 * w(1, t) + 1.2 * w(12, t), 2.5 * w(2, t), .012 * w(2, t), -6 * s, *(arah((*x, float(x[2] > 1.42)), g) for x, g in (((-.27, -.4, y), -1), ((.27, -.44, 1.44), 1))))
    for q in range(M):      # startled: hands up, looks from one side to the other
        t = q / FS; k = .03 * w(4, t); tubuh(t, muka[3], (-.34, -.42, 1.56 + k + .04 * w(1, t)), (.34, -.40, 1.58 - k), (14 * w(1, t) + 6 * s, -4 + 3 * w(3, t), 4 * w(2, t)), -2 + 3 * w(1, t + .7), 2 * w(1, t), .01 * w(2, t), 6 * w(1, t), ((.2, -.35, .95), (-.1, .9, .4)), ((-.2, -.35, .95), (.1, .9, .4)))
    W = np.stack(W); J = [(0, N), (N, M), (N + M, M), (N + 2 * M, M)]
    for j, q in enumerate(PC):      # wrists turn softly
        if not any(q in x for y_ in o.tg.values() for x in y_.values()): continue
        for a, n in J:
            S = W[a:a + n, j, :3, :3]; det = np.sign(np.linalg.det(S[0])) if np.abs(S[0]).sum() else 0
            if not det: continue
            mr = np.diag((det, 1, 1)); k = np.linalg.norm(S[0], axis=0).mean(); Q = np.array([luwes.ke_q(x / k @ mr) for x in S])
            for u in range(1, n): Q[u] = -Q[u] if Q[u] @ Q[u - 1] < 0 else Q[u]
            if Q[-1] @ Q[0] < 0 : P_ = np.concatenate([-Q[-9:], Q, -Q[:9]])
            else: P_ = np.concatenate([Q[-9:], Q, Q[:9]])
            g = np.exp(-.5 * (np.arange(-9, 10) / 2.6) ** 2); g /= g.sum(); F = np.stack([np.convolve(P_[:, c], g, "valid") for c in range(4)], 1); W[a:a + n, j, :3, :3] = np.stack([luwes.ke_R(x) @ mr * k for x in F])
    G = []; on = [np.abs(W[:, j]).sum((1, 2)) > 0 for j in range(len(PC))]      # pieces that always move together become one
    for j in range(len(PC)):
        if not on[j].any(): continue
        f = int(np.argmax(on[j]))
        for g in G:
            j0 = g[0]
            if (on[j0] != on[j]).any(): continue
            X = np.linalg.inv(W[f, j0]) @ W[f, j]
            if np.abs(W[on[j], j0] @ X - W[on[j], j]).max() < 2e-3: g.append(j); break
        else: G.append([j])
    return PC, G, W, J
def ikat(PC, G, W, K, kasar, g, nama):
    """one coarse mesh per joint and material; returns [(mesh, joint)] and stores the clip"""
    out = []; no = len(KLIP)
    for gi, js in enumerate(G):
        f = int(np.argmax(np.abs(W[:, js[0]]).sum((1, 2)) > 0)); D = np.diag((np.sign(np.linalg.det(W[f, js[0], :3, :3])), 1, 1, 1)); inv = np.linalg.inv(W[f, js[0]] @ D); W[:, js[0]] = W[:, js[0]] @ D; H = {}
        for j in js:
            m = PC[j].data; V, F, N, U = kasar(np.asarray(m.P), np.asarray(m.F), np.asarray(m.VN), None if m.UV is None else np.asarray(m.UV).reshape(len(m.F), -1, 2), g if "kp" not in m.name else g * .72); M = inv @ W[f, j]; V = V @ M[:3, :3].T + M[:3, 3]; N = N @ np.linalg.inv(M[:3, :3]); N /= np.linalg.norm(N, axis=1)[:, None] + 1e-9; F = F[:, ::-1] if np.linalg.det(M[:3, :3]) < 0 else F; H.setdefault(m.materials[0].name, []).append((V, F, N, U, m.materials[0]))
        for k, L in H.items():
            o_ = 0; V, F, N, U = [], [], [], []
            for a, b, c, d, m in L: V.append(a); F.append(b + o_); N.append(c); U.append(np.zeros((len(b), 4, 2)) if d is None else d); o_ += len(a)
            out.append(K.mesh("pm_%03d_%02d_%s" % (no, gi, nama + k), np.concatenate(V), np.concatenate(F), np.concatenate(N), m, np.concatenate(U) if any(d is not None for *_, d, _m in L) else None))
    KLIP.append(dict(w=W[:, [g_[0] for g_ in G]][:, :, :3, :].astype(np.float32), fs=FS)); return out
