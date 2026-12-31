"""real-looking hills and mountains: rock lifted slowly while rain water cuts valleys into it, then coloured from photographs by slope, height and wetness.
   python bukit3d.py NAME ...      builds assets/bukit/NAME.npz + _d.jpg + _n.jpg + _r.jpg   (names in GUNUNG)
   python bukit3d.py langit OUT SKY NAME ELEV      paints a far mountain range, faded by air, into a round sky picture"""
import os, sys, numpy as np, cv2, numba as nb
A = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets"); D_ = A + "/bukit/"; pi = np.pi
GUNUNG = dict(kota=dict(jenis="semak", r0=50, r1=97, top=17, seed=5, flat=((270, 40), (90, 24))), rumah=dict(jenis="semak", r0=40, r1=87, top=13, seed=11, flat=((270, 60),)), gurun=dict(jenis="gurun", r0=30, r1=87, top=24, seed=17, flat=((270, 50),)), padang=dict(jenis="hijau", r0=44, r1=90, top=17, seed=8, flat=((270, 50),)), jauh=dict(jenis="semak", r0=30, r1=97, top=26, seed=23, flat=()))
@nb.njit(cache=True)
def kikis(h, U, base, dx, K, dt, steps, sc):
    n = h.shape[0]; N = n * n; f = h.ravel(); u = U.ravel(); b = base.ravel(); rec = np.zeros(N, np.int64); dist = np.ones(N); ar = np.ones(N)
    for s in range(steps):
        for i in range(N):
            if not b[i]: f[i] += u[i] * dt
        for y in range(n):
            for x in range(n):
                i = y * n + x; best = 0.0; rec[i] = i
                for a in (-1, 0, 1):
                    for c in (-1, 0, 1):
                        yy, xx = y + a, x + c
                        if (a or c) and 0 <= yy < n and 0 <= xx < n:
                            j = yy * n + xx; l = dx * (1.4142 if a and c else 1.0); g = (f[i] - f[j]) / l * (1 + .45 * np.random.random())
                            if g > best: best = g; rec[i] = j; dist[i] = l
        o = np.argsort(f); ar[:] = dx * dx
        for k in range(N - 1, -1, -1):
            i = o[k]
            if rec[i] != i: ar[rec[i]] += ar[i]
        for k in range(N):
            i = o[k]; j = rec[i]
            if b[i] or j == i: continue
            q = K * dt * np.sqrt(ar[i]) / dist[i]; v = (f[i] + q * f[j]) / (1 + q); m = f[j] + sc * dist[i]; f[i] = min(v, m)
    return ar.reshape(n, n)
def bising(n, cell, seed, okt=4):
    r = np.random.default_rng(seed); z = np.zeros((n, n), np.float32); a = 1.0
    for o in range(okt): k = max(2, int(n / cell * 2 ** o) + 3); z += a * cv2.resize(r.normal(0, 1, (k, k)).astype(np.float32), (n, n), interpolation=cv2.INTER_CUBIC); a *= .5
    return z / z.std()
def ubin(nama, n, luas, meter, putar=0.0):
    """photo repeated over the ground, mean 1 per channel, second larger copy mixed in so the repeat does not show"""
    p = [q for q in (A + "/%s/Diffuse.jpg" % nama,) if os.path.exists(q)]; t = cv2.imread(p[0]).astype(np.float32); out = 0
    for m, w, a in ((meter, .6, putar), (meter * 2.7, .4, putar + 1.1)):
        s = cv2.resize(t, (512, 512), interpolation=cv2.INTER_AREA); g = np.arange(n) * luas / n; X, Y = np.meshgrid(g, g); u = (X * np.cos(a) - Y * np.sin(a)) / m * 512; v = (X * np.sin(a) + Y * np.cos(a)) / m * 512; out = out + w * cv2.remap(s, (u % 511).astype(np.float32), (v % 511).astype(np.float32), 1)
    return out / out.mean((0, 1))
def tanah(nama, n=448):
    q = GUNUNG[nama]; r0, r1 = q["r0"], q["r1"]; L = 2 * r1 + 2; dx = L / n; g = (np.arange(n) + .5) * dx - L / 2; X, Y = np.meshgrid(g, g); R = np.hypot(X, Y); th = np.degrees(np.arctan2(Y, X)); d = np.ones_like(X)
    for a, w in q["flat"]: d = np.minimum(d, np.clip((np.abs((th - a + 180) % 360 - 180) - w * .55) / (w * .45), 0, 1))
    wob = bising(n, 60, q["seed"], 3) * 5; base = (R + wob * .8 < r0) | (d <= 0.02); U = np.clip((R + wob - r0) / 26, .12, 1) * d * np.clip(1 + .55 * bising(n, 90, q["seed"] + 1, 2), .25, 2.4); h = (np.random.default_rng(q["seed"]).random((n, n)) * .2 + .25 * np.abs(bising(n, 24, q["seed"] + 2, 5))) * ~base
    h = h.astype(np.float64); sc = dict(semak=2.6, gurun=4.0, hijau=2.2)[q["jenis"]]; ar = kikis(h, U.astype(np.float64), base, dx, .32, .25, 260, sc)
    m = R < r1; h *= q["top"] * (1.35 if q["jenis"] != "hijau" else 1.15) / np.percentile(h[m & ~base], 98.5); h = np.minimum(h, q["top"] * 1.7); h = cv2.GaussianBlur(h.astype(np.float32), (0, 0), dict(semak=1.7, gurun=.9, hijau=2.6)[q["jenis"]]); wx, wy = bising(n, 14, 71, 3) * 1.1 / dx, bising(n, 14, 72, 3) * 1.1 / dx; I, J = np.meshgrid(np.arange(n, dtype=np.float32), np.arange(n, dtype=np.float32)); h, ar = (cv2.remap(v.astype(np.float32), I + wx, J + wy, 1, borderMode=cv2.BORDER_REPLICATE) for v in (h, ar)); h = h + (.10 if q["jenis"] != "gurun" else .22) * np.clip(h, 0, 2) * bising(n, 3.2, 73, 3); return h, ar.astype(np.float32), L, base
def warna(nama, h, ar, L, N=3072):
    q = GUNUNG[nama]; j = q["jenis"]; H = cv2.resize(h, (N, N), interpolation=cv2.INTER_CUBIC); px = L / N; big = H.copy(); fine = bising(N, N * 1.6 / L, 3, 5)
    rock = ubin("rocky_trail", N, L, 7.0, .3); soil = ubin("dry_ground_01", N, L, 5.0, .9); gray = lambda t: (t.mean(2) - 1); gy, gx = np.gradient(big, px); sl = np.hypot(gx, gy); wet = cv2.resize(np.log(ar), (N, N), interpolation=cv2.INTER_CUBIC); wet = cv2.GaussianBlur(wet, (0, 0), 3); wet = np.clip((wet - np.percentile(wet, 40)) / (np.percentile(wet, 97) - np.percentile(wet, 40)), 0, 1)
    st = np.clip((sl - (.75 if j != "gurun" else .8)) / .5 + .25 * fine, 0, 1); lubang = big - cv2.GaussianBlur(big, (0, 0), 2.2 / px); ao = np.clip(1 + .30 * lubang, .62, 1.18); c = lambda b, g, r: np.array([b, g, r], np.float32); mixx = lambda a, b, w: a * (1 - w[..., None]) + b * w[..., None]
    # bushes: round dark crowns, many in the wet valleys, few on dry ridges
    r = np.random.default_rng(9); cr = np.zeros((N, N), np.float32); lit = np.zeros((N, N), np.float32); n_ = dict(semak=30000, gurun=5000, hijau=9000)[j]; xy = r.uniform(0, N, (n_ * 3, 2)).astype(int); keep = r.random(len(xy)) < (.10 + .95 * wet[xy[:, 1], xy[:, 0]] + .18 * (gy[xy[:, 1], xy[:, 0]] < 0)) * (1 - .55 * st[xy[:, 1], xy[:, 0]]); xy = xy[keep][:n_]
    for x, y in xy.tolist(): s = r.uniform(.25, 1.0) * (1 if j != "gurun" else .6) / px; cv2.ellipse(cr, (x, y), (int(s), int(s * r.uniform(.7, 1))), r.uniform(0, 180), 0, 360, float(r.uniform(.55, 1)), -1); cv2.circle(lit, (int(x - s * .3), int(y - s * .3)), max(1, int(s * .5)), float(r.uniform(.3, 1)), -1)
    cr = cv2.GaussianBlur(cr, (0, 0), 1.2) * np.clip(1 + .35 * bising(N, N * .35 / L, 4, 2), .3, 1.5); cr = np.clip(cr, 0, 1); lit = cv2.GaussianBlur(lit, (0, 0), 1.6)
    if j == "gurun":
        pita = np.interp((big * 1.0 + .5 * bising(N, 500, 8, 3)) % 7.0, [0, .8, 1.6, 2.4, 3.6, 4.4, 5.6, 7], [0, .9, .2, .7, .1, 1, .35, 0]).astype(np.float32); batu = mixx(np.ones((N, N, 3), np.float32) * c(74, 104, 158), np.ones((N, N, 3), np.float32) * c(120, 158, 200), pita) * rock ** 1.3; dasar = c(112, 158, 198) * soil; hijau = c(52, 86, 92)
    elif j == "hijau": batu = c(112, 122, 124) * rock ** 1.2; g1 = ubin("leafy_grass", N, L, 4.0, .5); dasar = mixx(c(48, 122, 98) * g1, c(70, 146, 142) * g1, np.clip(.45 + .3 * bising(N, 300, 6, 4), 0, 1)); hijau = c(30, 74, 52)
    else: batu = c(110, 134, 152) * rock ** 1.3; dasar = mixx(c(92, 138, 166) * soil, c(78, 128, 142) * soil, np.clip(.4 + .35 * bising(N, 260, 6, 4), 0, 1)); hijau = c(36, 72, 66)
    C = mixx(dasar, batu, st); C = mixx(C, np.ones_like(C) * hijau * (1 + .55 * lit[..., None]), cr * .92) * (ao * (1 + .05 * fine))[..., None]; C[..., :] *= (1 - .16 * wet * (1 - cr))[..., None]
    hd = H / px + (gray(rock) * 5 * st + gray(soil) * 2 * (1 - st) + cr * .42 / px * .5 + fine * .06 / px * .4) ; hd = cv2.GaussianBlur(hd.astype(np.float32), (0, 0), 1.0) - cv2.GaussianBlur(H / px, (0, 0), .5 / px * .5); ny, nx = np.gradient(hd); nx, ny = -nx * .9, -ny * .9; z = 1 / np.sqrt(nx * nx + ny * ny + 1); NM = np.stack([z, ny * z, nx * z], -1) * .5 + .5
    return np.clip(C, 0, 255).astype(np.uint8), (NM * 255).astype(np.uint8)
def jala(nama, h, L, k=84, n=1000):
    """round mesh, close rows near the viewer"""
    q = GUNUNG[nama]; r0, r1 = q["r0"] - 6, q["r1"]; s = np.linspace(0, 1, k) ** 1.15; T, S = np.meshgrid(np.linspace(0, 2 * pi, n, endpoint=False), s); R = r0 + (r1 - r0) * S; X, Y = R * np.cos(T), R * np.sin(T); m = h.shape[0]; f = lambda v: ((v + L / 2) / L * m - .5).astype(np.float32); Z = cv2.remap(h, f(X), f(Y), cv2.INTER_CUBIC); Z = Z - .35 * np.clip(1 - S * 14, 0, 1) - .10
    P = np.stack([X, Y, Z], -1).reshape(-1, 3); i = (np.arange(k - 1)[:, None] * n + np.arange(n)).ravel(); j = (np.arange(k - 1)[:, None] * n + (np.arange(n) + 1) % n).ravel(); F = np.stack([i, j, j + n, i + n], 1); uv = np.stack([(P[:, 0] + L / 2) / L, (P[:, 1] + L / 2) / L], 1); return P, F, uv[F], (k, n)
def buat(nama):
    os.makedirs(D_, exist_ok=True); h, ar, L, b = tanah(nama); C, NM = warna(nama, h, ar, L); P, F, UV, kn = jala(nama, h, L); np.savez(D_ + nama + ".npz", P=P.astype(np.float32), F=F, UV=UV.astype(np.float32), kn=kn, h=h, L=L); cv2.imwrite(D_ + nama + "_d.jpg", C[::-1], [1, 93]); cv2.imwrite(D_ + nama + "_n.jpg", NM[::-1], [1, 95]); cv2.imwrite(D_ + nama + "_r.jpg", np.full((8, 8), 226, np.uint8))
    ly, lx = np.gradient(h, L / h.shape[0]); sh = np.clip((lx * .6 - ly * .5 + .8) / np.sqrt(lx * lx + ly * ly + 1), .15, 1.6); v = cv2.resize(C, h.shape[::-1], interpolation=3) * sh[..., None]; cv2.imwrite(D_ + nama + "_lihat.jpg", np.clip(v, 0, 255)[::-1]); print(nama, h.max(), len(F))
def langit(out, sky, nama, elev, udara=(.74, .60), geser=0.0):
    """far range drawn column by column from the eroded ground, sun from the left, blue air in front"""
    a = cv2.imread(sky).astype(np.float32); Hh, W = a.shape[:2]; z = np.load(D_ + nama + ".npz"); h, L = z["h"], float(z["L"]); C = cv2.cvtColor(cv2.imread(D_ + nama + "_d.jpg")[::-1].copy(), 4) if 0 else cv2.imread(D_ + nama + "_d.jpg")[::-1].astype(np.float32); ly, lx = np.gradient(h, L / h.shape[0]); sh = (np.clip((-lx * .75 - ly * .35 + .75) / np.sqrt(lx * lx + ly * ly + 1), .10, 1.7)).astype(np.float32); m = h.shape[0]; hz = a[int(Hh * .90)].mean(0) * .72 + np.array([222, 196, 170.]) * .26
    th = np.linspace(0, 2 * pi, W, endpoint=False) + geser; row = lambda e: Hh - 1 - (e + .06) / (pi / 2 + .06) * (Hh - 1); top = np.full(W, float(Hh)); rr = np.linspace(34, 97, 460); mx = h.max()
    lay = np.zeros((Hh, W, 3), np.float32); al = np.zeros((Hh, W), np.float32); Y_ = np.arange(Hh)[:, None]
    for r in rr:
        x, y = r * np.cos(th), r * np.sin(th); f = lambda v, k: ((v + L / 2) / L * k - .5).astype(np.float32)[None]; hh = cv2.remap(h, f(x, m), f(y, m), 1)[0]; s = cv2.remap(sh, f(x, m), f(y, m), 1)[0]; c = cv2.remap(C, f(x, C.shape[1]), f(y, C.shape[0]), 1)[0]; e = hh / mx * elev * (.55 + .45 * (r - 34) / 63) + .004 * (r - 34) / 63; t = np.maximum(row(e) , 0); w = udara[1] + (udara[0] - udara[1]) * (r - 34) / 63; k = (c * s[:, None] * 1.05) * (1 - w) + hz * w
        new = t < top - .01; lo = int(max(0, t[new].min() - 1)) if new.any() else Hh; mk = (Y_[lo:] >= t[None] - .5) & (Y_[lo:] < top[None] + .5) & new[None]; lay[lo:][mk] = np.broadcast_to(k[None], (Hh - lo, W, 3))[mk]; al[lo:][mk] = 1; top = np.minimum(top, t)
    tp = np.argmax(al > 0, 0); tp = np.clip(tp, 0, Hh - 8); ix = np.arange(W)
    for q in range(3): lay[tp + q, ix] = lay[tp + 4, ix]
    lay[int(row(.0035)):] = hz; al[int(row(.0035)):] = 1; al = cv2.GaussianBlur(al, (0, 0), .8); lay = np.where(al[..., None] > 0, lay, hz); a = a * (1 - al[..., None]) + cv2.GaussianBlur(lay, (0, 0), .5) * al[..., None]; cv2.imwrite(out, np.clip(a, 0, 255).astype(np.uint8))
if __name__ == "__main__":
    if sys.argv[1] == "langit": langit(sys.argv[2], sys.argv[3], sys.argv[4], float(sys.argv[5]), *([tuple(map(float, sys.argv[6].split(",")))] if len(sys.argv) > 6 else []))
    else: [buat(n) for n in sys.argv[1:]]
