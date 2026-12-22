"""hand-painted looking surfaces: every picture is built from thousands of brush strokes -> assets/lk_<name>/ (all tile)"""
import numpy as np, cv2, os, sys
K = (os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + "/../../..").replace("\\", "/") + "/rick-match/assets/"); N = 2048
def hx(s): return np.array([int(s[i:i + 2], 16) for i in (1, 3, 5)], np.float32)
def nz(r, s, sx=None):
    f = np.fft.rfft2(r.normal(0, 1, (N, N)).astype(np.float32)); y = np.fft.fftfreq(N)[:, None]; x = np.fft.rfftfreq(N)[None]; q = np.fft.irfft2(f * np.exp(-2 * np.pi ** 2 * ((y * s) ** 2 + (x * (sx or s)) ** 2)), s=(N, N)); return (q / q.std()).astype(np.float32)
def line(im, P, c, w):
    P = np.asarray(P, np.float32); lo, hi = P.min(0) - w, P.max(0) + w
    for dx in (-N, 0, N):
        for dy in (-N, 0, N):
            if lo[0] + dx < N and hi[0] + dx > 0 and lo[1] + dy < N and hi[1] + dy > 0: cv2.polylines(im, [np.round((P + (dx, dy)) * 8).astype(np.int32)], False, tuple(float(v) for v in c), max(1, int(w)), cv2.LINE_AA, 3)
def strokes(im, r, n, L, w, ang, jit=.06, a=.55, spread=.25, warm=5, mask=None):
    """brush strokes that pick up the colour under them; ang = direction in degrees or a function of x, y"""
    o = im.copy(); X = r.uniform(0, N, (n, 2)); 
    for x, y in X:
        i, j = int(y) % N, int(x) % N
        if mask is not None and not mask[i, j]: continue
        c = im[i, j] * (1 + jit * r.normal()) + warm * r.normal() * np.array([1, .2, -1]); t = np.radians((ang(x, y) if callable(ang) else ang) + 57 * spread * r.normal()); l = L * r.uniform(.4, 1.2); d = np.array([np.cos(t), np.sin(t)]); q = np.array([-d[1], d[0]]) * l * .08 * r.normal()
        line(o, [(x, y) - d * l / 2, (x, y) + q, (x, y) + d * l / 2], c, w * r.uniform(.5, 1.3))
    return im * (1 - a) + o * a
def save(n, d, rough, h):
    p = K + "lk_" + n; os.makedirs(p, exist_ok=True); w = lambda f, a: cv2.imwrite(p + "/" + f, np.clip(a, 0, 255).astype(np.uint8), [1, 94]); w("Diffuse.jpg", d[..., ::-1]); w("Rough.jpg", rough); w("Displacement.jpg", h); print(n)
def lum(d): return d @ np.array([.3, .59, .11], np.float32)
def bata(name="bata", R=14, C=6, pal=("#b07850", "#bc8258", "#a26a48", "#c49468", "#966044", "#b88860", "#ac7450", "#cda478", "#8c5a42"), mt="#6a5444", seed=4):
    r = np.random.default_rng(seed); bh, bw = N / R, N / C; pal = [hx(c) for c in pal]
    d = np.ones((N, N, 3), np.float32) * hx(mt); d *= 1 + .07 * nz(r, 14)[..., None]; h = np.full((N, N), 60, np.float32); edge = []
    for j in range(R):
        for i in range(C):
            x0, y0 = (i + (j % 2) * .5) * bw + 9, j * bh + 8; x1, y1 = x0 + bw - 18, y0 + bh - 16; c = pal[r.integers(len(pal))] * r.uniform(.88, 1.10); k = r.uniform(10, 24, 4); J = lambda: r.uniform(-5, 5)
            top = [(x0 + k[0], y0 + J()), (x0 + bw * .3, y0 + J()), (x0 + bw * .62, y0 + J()), (x1 - k[1], y0 + J())]; rt = [(x1 + J(), y0 + k[1]), (x1 + J(), y1 - k[2])]; bot = [(x1 - k[2], y1 + J()), (x0 + bw * .55, y1 + J()), (x0 + k[3], y1 + J())]; lf = [(x0 + J(), y1 - k[3]), (x0 + J(), y0 + k[0])]; P = np.array(top + rt + bot + lf, np.float32); g = r.uniform(150, 215)
            for dx in (0, -N):
                q = np.round((P + (dx, 0)) * 8).astype(np.int32); cv2.fillPoly(d, [q], tuple(map(float, c)), cv2.LINE_AA, 3); cv2.fillPoly(h, [q], g, cv2.LINE_AA, 3)
            edge.append((np.array(lf[::-1][1:] + lf[::-1][:1] + top), np.array(rt[1:] + bot + lf[:1]), c, (x0, y0, x1, y1)))
    m = h > 100; d = strokes(d, r, 9000, 110, 17, 4, .09, .7, .18, 7, m); d = strokes(d, r, 9000, 50, 8, 10, .10, .6, .5, 7, m)
    for hi, lo, c, (x0, y0, x1, y1) in edge:
        line(d, lo + (-4, -4), c * .52, 9); line(d, hi + (4, 5), np.minimum(255, c * 1.42 + 22), 6)
        for _ in range(r.integers(1, 4)): x, y = r.uniform(x0 + 30, x1 - 70), r.uniform(y0 + 26, y1 - 26); line(d, [(x, y), (x + r.uniform(20, 90), y + r.uniform(-6, 6))], np.minimum(255, c * r.choice([.68, 1.28])), r.uniform(3, 7))
        if r.random() < .28: x, y = r.uniform(x0 + 30, x1 - 60), y0; line(d, np.cumsum([(x, y)] + [(r.uniform(-14, 18), r.uniform(18, 40)) for _ in range(3)], 0), c * .38, 4)
        if r.random() < .3: x, y = r.choice([x0 + 12, x1 - 14]), r.choice([y0 + 12, y1 - 12]); cv2.circle(d, (int(x) % N, int(y)), int(r.uniform(7, 15)), tuple(map(float, hx(mt))), -1, cv2.LINE_AA)
    s = nz(r, 150); d *= (1 + .08 * s + .05 * nz(r, 50))[..., None]; save(name, d, 215 + 0 * h, cv2.GaussianBlur(h, (0, 0), 3) + .15 * (lum(d) - 110))
def papan(name, seed, n, cols, gap="#24140e", vert=True, cut=0, knot=.6, rough=170, grain=1.0):
    """boards; vert = grain runs down the picture"""
    r = np.random.default_rng(seed); W = N / n; d = np.zeros((N, N, 3), np.float32); h = np.full((N, N), 160, np.float32); cols = [hx(c) for c in cols]; J = []
    for i in range(n):
        c0, q = int(i * W), int((i + 1) * W); o_ = r.uniform(0, N); ys = [o_ + N * (k + r.uniform(-.22, .22) * (cut > 1)) / cut for k in range(cut)] if cut else [0]; 
        for a, b in zip(ys, ys[1:] + [ys[0] + N]):
            c = cols[r.integers(len(cols))] * r.uniform(.9, 1.1); idx = np.arange(int(a), int(b)) % N; d[idx, c0:q] = c; J.append((c0, q, a, b, c))
    d = strokes(d, r, 7000, 260, 16, 90, .10, .7, .05, 8)
    for c0, q, a, b, c in J:
        for k in range(int(W / 11 * grain)):      # drawn grain: long wavering lines
            x = r.uniform(c0 + 10, q - 10); L = r.uniform(.25, 1) * (b - a); y0 = r.uniform(a, b - L); t = np.linspace(0, 1, 14); wv = r.uniform(3, 11); P = np.stack([np.clip(x + wv * np.sin(5 * t + r.uniform(0, 6)) + wv * .5 * np.sin(13 * t + r.uniform(0, 6)), c0 + 6, q - 6), y0 + L * t], 1); line(d, P, np.minimum(255, c * (r.uniform(.60, .82) if r.random() < .7 else r.uniform(1.12, 1.3))), r.uniform(2, 5))
        if r.random() < knot and W > 90:
            x, y = r.uniform(c0 + W * .3, q - W * .3), r.uniform(a + 60, b - 60)
            for k in range(5, 0, -1): cv2.ellipse(d, (int(x), int(y) % N), (int(k * 4.2), int(k * 8.5)), r.uniform(-6, 6), 0, 360, tuple(map(float, c * (.45 if k == 1 else .62 + .09 * (k % 2) * 3))), -1 if k in (1, 5) else 3, cv2.LINE_AA)
        g = hx(gap); line(d, [(q, a), (q, b)], g, 11); line(d, [(q - 9, a + 4), (q - 9, b - 4)], c * .58, 7); line(d, [(c0 + 9, a + 5), (c0 + 9 + r.uniform(-2, 2), (a + b) / 2), (c0 + 9, b - 5)], np.minimum(255, c * 1.38 + 14), 5); line(h, [(q, a), (q, b)], (30, 30, 30), 13)
        if cut:
            line(d, [(c0, a), (q, a)], g, 9); line(d, [(c0 + 6, a + 9), (q - 10, a + 9)], np.minimum(255, c * 1.35 + 12), 4); line(h, [(c0, a), (q, a)], (30, 30, 30), 10)
            for x in (c0 + W * .25, q - W * .25):
                for y in (a + 34, b - 30): cv2.circle(d, (int(x), int(y) % N), 6, tuple(map(float, c * .35)), -1, cv2.LINE_AA)
    d = strokes(d, r, 3500, 120, 7, 90, .08, .45, .05, 6); d *= (1 + .07 * nz(r, 140) + .05 * nz(r, 30, 8))[..., None]; H = cv2.GaussianBlur(h, (0, 0), 3) + .25 * (lum(d) - lum(d).mean()); ro = rough + .25 * (lum(d) - lum(d).mean())
    if not vert: d, H, ro = np.rot90(d).copy(), np.rot90(H).copy(), np.rot90(ro).copy()
    save(name, d, ro, H)
def sapuan(name, seed, c, jit=.09, ang=None, extra=None, rough=190, blot=.07):
    """plain paint, plaster, card: broad visible brush work in several directions"""
    r = np.random.default_rng(seed); n1 = nz(r, 170); d = np.ones((N, N, 3), np.float32) * hx(c) * (1 + blot * n1 + .5 * blot * nz(r, 60))[..., None]; an = ang if ang is not None else (lambda x, y: 65 * n1[int(y) % N, int(x) % N]); sp = .15 if ang is not None else .5
    d = strokes(d, r, 5000, 260, 46, an, jit, .6, sp, 6); d = strokes(d, r, 6000, 150, 20, an, jit, .5, sp, 6); d = strokes(d, r, 5000, 90, 6, an, jit * 1.5, .5, sp, 5)
    if extra: extra(d, r)
    save(name, d, rough + .3 * (lum(d) - lum(d).mean()), 128 + .5 * (lum(d) - lum(d).mean()))
def retak(d, r):
    for _ in range(9): P = np.cumsum([(r.uniform(0, N), r.uniform(0, N))] + [(r.uniform(-50, 60), r.uniform(15, 80)) for _ in range(6)], 0); c = d[int(P[0][1]) % N, int(P[0][0]) % N]; line(d, P + (3, 3), c * 1.18, 3); line(d, P, c * .55, 3)
def kardus(d, r):
    for y in range(0, N, 32): line(d, [(0, y + r.uniform(-1, 1)), (N, y + r.uniform(-1, 1))], d[y, 5] * .93, 3)
    for _ in range(60): x, y = r.uniform(0, N, 2); c = d[int(y), int(x)]; L = r.uniform(30, 160); line(d, [(x, y), (x + L, y + r.uniform(-10, 10))], np.minimum(255, c * r.choice([.76, 1.18])), r.uniform(2, 5))
def rumput():
    r = np.random.default_rng(21); n1, n2 = nz(r, 190), nz(r, 60); P = [hx(c) for c in ("#3f6a2a", "#5a8a34", "#74a63e", "#8fbc4a", "#a9cc5c", "#4c7a38")]; d = np.ones((N, N, 3), np.float32) * hx("#4a7630") * (1 + .10 * n1 + .06 * n2)[..., None]
    for k in range(52000):
        x, y = r.uniform(0, N, 2); i, j = int(y) % N, int(x) % N; u = np.clip(2.3 + 1.0 * n1[i, j] + .6 * n2[i, j] + 1.1 * r.normal(), 0, 4.99); c = P[int(u)] * r.uniform(.86, 1.12) if r.random() > .06 else P[5] * .8; l = r.uniform(22, 62); a = -np.pi / 2 + .42 * r.normal(); e = np.array([np.cos(a), np.sin(a)]) * l; line(d, [(x, y), (x + e[0] * .45, y + e[1] * .55), (x + e[0] + 9 * r.normal(), y + e[1])], c, r.uniform(3, 7))
    for _ in range(130): x, y = r.uniform(0, N, 2); c = hx(r.choice(["#f6f0d8", "#f4d25a", "#f6f0d8"])); [line(d, [(x, y), (x + 7 * np.cos(q), y + 7 * np.sin(q))], c, 7) for q in np.arange(0, 6.28, 1.26)]
    save("rumput", d, 215 + 0 * n1, 128 + .7 * (lum(d) - lum(d).mean()))
def genteng():
    r = np.random.default_rng(22); R, C = 12, 12; h = N / R; w = N / C; d = np.ones((N, N, 3), np.float32) * hx("#5a5450"); H = np.full((N, N), 90, np.float32)
    for j in range(R, -1, -1):
        for i in range(-1, C + 1):
            x, y = (i + (j % 2) * .5) * w, j * h; c = hx("#c8c2ba") * r.uniform(.74, 1.12) * np.array([1, r.uniform(.95, 1.02), r.uniform(.92, 1.04)]); P = [(x + 5, y - h * .25), (x + w - 5, y - h * .25), (x + w - 5, y + h * .72), (x + w * .8, y + h * .96), (x + w * .5, y + h * 1.03 + r.uniform(-6, 6)), (x + w * .2, y + h * .96), (x + 5, y + h * .72)]
            for dy in (0, -N): q = np.round((np.array(P, np.float32) + (0, dy)) * 8).astype(np.int32); cv2.fillPoly(d, [q], tuple(map(float, c)), cv2.LINE_AA, 3); cv2.fillPoly(H, [q], r.uniform(140, 190), cv2.LINE_AA, 3)
            for _ in range(9): a = x + r.uniform(12, w - 12); line(d, [(a, y + r.uniform(0, 30)), (a + r.uniform(-5, 5), y + h * r.uniform(.5, .88))], c * r.choice([.8, 1.16]), r.uniform(3, 9))
            line(d, P[2:], c * .42, 10); line(d, np.array(P[3:6]) + (0, -11), np.minimum(255, c * 1.3 + 16), 5); line(d, [(x, y - h * .2), (x, y + h * .7)], c * .45, 6)
    save("genteng", d * (1 + .07 * nz(r, 130))[..., None], 205 + 0 * H, cv2.GaussianBlur(H, (0, 0), 3))
def seng():
    r = np.random.default_rng(23); x = np.arange(N); k = 14; p = np.sin(2 * np.pi * k * x / N); d = np.ones((N, N, 3), np.float32) * hx("#c4c6c4") * (1 + .20 * p + .08 * np.sin(4 * np.pi * k * x / N))[None, :, None]; d = strokes(d, r, 9000, 200, 13, 90, .07, .7, .05, 5); d = strokes(d, r, 5000, 90, 6, 90, .10, .5, .06, 6); n = nz(r, 34, 12) + .7 * nz(r, 120)
    for y0 in (0, N // 2): line(d, [(0, y0 + 6), (N, y0 + 6)], hx("#5c5e60"), 11); line(d, [(0, y0 + 17), (N, y0 + 17)], hx("#ecece6"), 5); [cv2.circle(d, (int((i + .5) * N / k), y0 + 40), 9, tuple(map(float, hx("#6c6660"))), -1, cv2.LINE_AA) for i in range(k)]
    for _ in range(46): a, b = r.uniform(0, N), r.choice([20, N // 2 + 20]) + r.uniform(0, 30); L = r.uniform(60, 420); c = hx(r.choice(["#a87048", "#8e5c3c", "#b88860"])); q = d.copy(); line(q, [(a, b), (a + r.uniform(-6, 6), b + L)], c, r.uniform(6, 22)); d = d * .5 + q * .5
    save("seng", d * (1 + .05 * n)[..., None], 150 + 8 * n, 128 + 70 * np.repeat(p[None], N, 0))
def bintik(d, r):
    for _ in range(9000): x, y = r.uniform(0, N, 2); c = d[int(y), int(x)]; line(d, [(x, y), (x + r.uniform(1, 8), y + r.uniform(-3, 3))], np.clip(c * r.choice([.7, .8, 1.25, 1.4]), 0, 255), r.uniform(2, 7))
    retak(d, r); retak(d, r)
def lantaib(d, r):
    retak(d, r)
    for _ in range(26): x, y = r.uniform(0, N, 2); q = d.copy(); cv2.ellipse(q, (int(x), int(y)), (int(r.uniform(30, 130)), int(r.uniform(20, 80))), r.uniform(0, 180), 0, 360, tuple(map(float, d[int(y), int(x)] * .72)), -1, cv2.LINE_AA); d[:] = d * .72 + q * .28
    for _ in range(60): x, y = r.uniform(0, N, 2); a = r.uniform(-.3, .3); L = r.uniform(120, 500); line(d, [(x, y), (x + L * np.cos(a), y + L * np.sin(a))], d[int(y), int(x)] * r.choice([.86, 1.12]), r.uniform(2, 6))
def tenun(d, r):
    for q in range(0, N, 16): d[q:q + 5] *= .90; d[:, q:q + 5] *= .92
ALL = dict(rumput=rumput, genteng=genteng, seng=seng, aspal=lambda: sapuan("aspal", 31, "#83828a", .07, None, bintik, 215, .05), beton=lambda: sapuan("beton", 32, "#b4b2ac", .05, None, lantaib, 150, .06), kain=lambda: sapuan("kain", 33, "#d4d0c8", .05, 4, tenun, 220, .04), siding=lambda: papan("siding", 34, 8, ("#cfccc4", "#c2beb6", "#dad6ce"), "#54504c", False, 1, .15, 185, .5), trotoar=lambda: bata("trotoar", 5, 3, ("#b8a888", "#c4b494", "#aa9c80", "#cdbfa0", "#a09480", "#bcae98"), "#6c6250", 6), bata=bata, dinding=lambda: papan("dinding", 5, 8, ("#e2cfa4", "#d8c293", "#e8d8b0", "#cdb584"), "#6a4c30", True, 0, .35, 200, .7), kayu=lambda: papan("kayu", 6, 4, ("#a8683a", "#b87644", "#955a32"), "#2c160c", False, 3, .9, 150, 1.3), gelap=lambda: papan("gelap", 7, 4, ("#6a3c22", "#744428", "#5c321c"), "#1c0e08", True, 2, .9, 160, 1.2),
    lantai=lambda: papan("lantai", 8, 7, ("#a87848", "#b88654", "#986a40", "#c49460", "#8c603a"), "#2a140c", True, 3, .8, 120, 1.1), langit=lambda: papan("langit", 9, 6, ("#8a5c38", "#7c5030", "#966640"), "#1e100a", False, 2, .7, 180, 1.0), panel=lambda: papan("panel", 10, 9, ("#c4c4c4", "#b6b6b6", "#cecece"), "#3c3c3c", True, 0, .2, 170, .55),
    plester=lambda: sapuan("plester", 11, "#d8c49c", .07, None, retak), cat=lambda: sapuan("cat", 12, "#bcbcbc", .07, 78, None, 150, .05), kardus=lambda: sapuan("kardus", 13, "#c69a62", .06, 3, kardus, 215), logam=lambda: sapuan("logam", 14, "#aeb2b8", .08, 20, None, 110))
def jalan(n): ALL[n]()
if __name__ == "__main__":
    from multiprocessing import Pool
    with Pool(4) as p: [q.get() for q in [p.apply_async(ALL[n]) if 0 else p.apply_async(jalan, (n,)) for n in (sys.argv[1:] or ALL)]]
    I = [cv2.resize(cv2.imread(K + "lk_%s/Diffuse.jpg" % n), (480, 480), interpolation=3) for n in ALL]; I += [I[0] * 0] * (-len(I) % 4); cv2.imwrite(os.path.dirname(os.path.abspath(__file__)) + "/dbg/lukis.jpg", np.vstack([np.hstack(I[i:i + 4]) for i in range(0, len(I), 4)]))
