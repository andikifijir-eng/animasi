"""Open-wheel racing car of 1991 (raised nose, drooping front wing, airbox, slim side pods, slick tyres). Real measures times K.
Front toward -y, on the ground at z 0. cat(png) is the painted skin (kind "cat" in mesin.js), its picture is made by f1_tex.py with the same views (ATLAS).
body(M, m) -> car without wheels; roda(...) -> one wheel, turned about its own middle."""
import numpy as np
from math import pi, sin, cos
K = 1.32
AX = dict(d=(-1.56, .81, .330, .30), b=(1.32, .77, .335, .40))      # axle y, wheel middle x, radius, width (metres of the real car)
ATLAS = {"sisi": ((-2.8, 2.3, 0, 1.2), (0, .60, 1, 1)), "atas": ((-2.8, 2.3, -1.2, 1.2), (0, .05, 1, .55))}
KOK = (-.70, .16, .235)      # cockpit opening: y from, y to, half width


def pch(P, x):
    from scipy.interpolate import PchipInterpolator as I
    P = np.array(P, float); return np.stack([I(P[:, 0], P[:, i])(np.clip(x, P[0, 0], P[-1, 0])) for i in range(1, P.shape[1])], 1)


def uv_(G, N):
    """faces G (n,4,3) -> picture place: seen from the side or from above"""
    UV = np.zeros((len(G), 4, 2)); top = np.abs(N[:, 2]) > .62
    for q, r, c in ((~top, "sisi", 2), (top, "atas", 0)):
        (a0, a1, b0, b1), (x0, y0, x1, y1) = ATLAS[r]; UV[q] = np.stack([x0 + (G[q][..., 1] - a0) / (a1 - a0) * (x1 - x0), y0 + (G[q][..., c] - b0) / (b1 - b0) * (y1 - y0)], -1)
    return UV


def kulit(S, n=40, ny=70, x0=0.0, tutup=(1, 1), lubang=None):
    """smooth skin from sections (y, zc, half width, up, down, power): superellipse, upper and lower half different"""
    S = np.array(S, float); y = np.unique(np.concatenate([S[:, 0], np.linspace(S[0, 0], S[-1, 0], ny)])); Q = pch(S, y); a = np.linspace(0, 2 * pi, n, endpoint=False) + pi / n; R = []
    for yy, q in zip(y, Q):
        zc, hw, up, dn, p = q[:5]; xs = q[5] if len(q) > 5 else 0; e = 2 / p; c, s = np.cos(a), np.sin(a); R.append(np.stack([x0 + xs + hw * np.sign(c) * np.abs(c) ** e, np.full(n, yy), zc + np.where(s > 0, up, dn) * np.sign(s) * np.abs(s) ** e], 1))
    if tutup[0]: c = R[0].mean(0); R = [c + (R[0] - c) * f + np.array([0, -g, 0]) for f, g in ((.02, .028), (.5, .024), (.85, .012))] + R
    if tutup[1]: c = R[-1].mean(0); R = R + [c + (R[-1] - c) * f + np.array([0, g, 0]) for f, g in ((.85, .008), (.5, .014), (.02, .016))]
    P = np.concatenate(R); F = np.array([(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(len(R) - 1) for i in range(n)]); G = P[F]; N = np.cross(G[:, 2] - G[:, 0], G[:, 3] - G[:, 1]); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9
    if lubang: c = G.mean(1); keep = ~((c[:, 1] > lubang[0]) & (c[:, 1] < lubang[1]) & (np.abs(c[:, 0]) < lubang[2]) & (c[:, 2] > .52)); F, G, N = F[keep], G[keep], N[keep]
    return P, F, uv_(G, N)


def sayap(x0, x1, y, z, ch, m, M, th=.10, sudut=0.0, n=14, x0z=0.0, nx=1):
    """wing plank from x0 to x1: rounded front edge, thin back edge, sudut = tilt in degrees; x0z = how much the x0 end is higher"""
    u = (1 - np.cos(np.linspace(0, pi, n))) / 2; t = th * ch * 2.6 * (.2969 * np.sqrt(u) - .126 * u - .3516 * u ** 2 + .2843 * u ** 3 - .1036 * u ** 4); cam = -.10 * ch * np.sin(pi * u); up = np.stack([u * ch, cam + t], 1); lo = np.stack([u * ch, cam - t], 1)[::-1]; o = np.concatenate([up, lo[1:-1]]); a = np.radians(sudut); o = np.stack([o[:, 0] * cos(a) + o[:, 1] * sin(a), o[:, 0] * sin(a) - o[:, 1] * cos(a) * -1], 1); k = len(o); X = np.linspace(x0, x1, nx + 1); P = np.array([(x, y + p[0], z + p[1] + x0z * (1 - (x - x0) / (x1 - x0)) ** 1.3) for x in X for p in o]) * K
    F = np.array([(j * k + i, j * k + (i + 1) % k, (j + 1) * k + (i + 1) % k, (j + 1) * k + i) for j in range(nx) for i in range(k)]); G = P[F] / K; N = np.cross(G[:, 2] - G[:, 0], G[:, 3] - G[:, 1]); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9; M.add(P, F, m, uv_(G, N).reshape(-1, 2), smooth=True)
    for j in (0, nx): Q = P[j * k:(j + 1) * k]; M.add(np.concatenate([Q, Q.mean(0)[None]]), [(i, (i + 1) % k, k, k) for i in range(k)], m, [(.5, .02)] * (4 * k))


def pelat(M, x, P, th, m):
    """end plate: outline P (y, z) with thickness th in x"""
    P = np.array(P, float); n = len(P); A = np.concatenate([np.stack([np.full(n, x + s * th / 2), P[:, 0], P[:, 1]], 1) for s in (-1, 1)] + [np.array([[x - th / 2, *P.mean(0)], [x + th / 2, *P.mean(0)]])]); F = [(i, (i + 1) % n, 2 * n, 2 * n) for i in range(n)] + [(n + i, n + (i + 1) % n, 2 * n + 1, 2 * n + 1) for i in range(n)] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]; F = np.array(F); G = A[F]; N = np.tile([1., 0, 0], (len(F), 1)); M.add(A * K, F, m, uv_(G, N).reshape(-1, 2))


def body(M, m, mt, seg, torus, bayang=0):
    """mt: dict of materials: hitam (carbon), gelap (deep dark), krom, karet, jok, merah (rain lamp), kaca"""
    ht, gl, kr, jk = mt["hitam"], mt["gelap"], mt["krom"], mt["jok"]; T = lambda q: tuple(np.array(q) * K); sg = lambda a, b, r, q=8, mm=None: seg(M, T(a), T(b), r * K, mm or ht, q)
    def add(P, F, UV, mm=m): M.add(P * K, F, mm, UV.reshape(-1, 2), smooth=True)
    # one-piece shell: nose, tub, engine cover (section: y, zc, half width, up, down, power)
    add(*kulit([(-2.62, .335, .055, .035, .035, 2.4), (-2.50, .345, .095, .062, .060, 2.6), (-2.15, .375, .135, .095, .090, 2.8), (-1.75, .405, .175, .130, .125, 3.0), (-1.30, .425, .220, .165, .170, 3.2), (-.95, .430, .265, .200, .205, 3.3), (-.70, .425, .300, .235, .230, 3.4), (-.30, .420, .318, .262, .255, 3.6), (.16, .420, .310, .275, .260, 3.4), (.40, .420, .280, .300, .260, 2.8), (.80, .400, .235, .270, .250, 2.4), (1.25, .350, .165, .205, .200, 2.3), (1.62, .310, .100, .120, .130, 2.4)], ny=84, n=44, lubang=KOK))
    # airbox: rises behind the head and runs down into the cover
    add(*kulit([(.215, .84, .100, .125, .16, 2.6), (.30, .83, .118, .150, .30, 2.6), (.48, .78, .120, .170, .36, 2.4), (.80, .69, .100, .150, .34, 2.3), (1.15, .56, .070, .110, .26, 2.2), (1.50, .43, .035, .060, .14, 2.2)], n=30, ny=40))
    P = np.array([(.080 * np.sign(cos(a)) * abs(cos(a)) ** .8, .183, .845 + .098 * np.sign(sin(a)) * abs(sin(a)) ** .8) for a in np.linspace(0, 2 * pi, 26, endpoint=False)]); M.add(np.concatenate([P, [[0, .186, .845]]]) * K, [(i, (i + 1) % 26, 26, 26) for i in range(26)], gl); A = P * [1.18, 1, 1] + [0, .004, 0]; [sg(A[i], A[(i + 1) % 26], .012, 6, m) for i in range(26)]
    # side pods with an open mouth in front, narrow at the back
    for s in (-1, 1):
        S = [(-.42, .305, .245, .195, .215, 5.0, s * .595), (-.30, .305, .262, .205, .225, 5.0, s * .600), (.10, .300, .270, .205, .225, 4.6, s * .600), (.55, .280, .235, .180, .205, 4.0, s * .545), (.95, .250, .165, .135, .175, 3.4, s * .430), (1.30, .225, .095, .090, .150, 3.0, s * .310)]; add(*kulit(S, n=36, ny=46, tutup=(0, 1))); a = np.linspace(0, 2 * pi, 36, endpoint=False) + pi / 36
        def mulut(f, y, d=0): return [(s * .595 + .245 * f * np.sign(cos(q)) * abs(cos(q)) ** .4, y, .305 + (.195 if sin(q) > 0 else .215) * f * np.sign(sin(q)) * abs(sin(q)) ** .4) for q in a]
        A, B, C_ = mulut(1, -.42), mulut(.90, -.435), mulut(.88, -.20); Q = np.array(A + B + C_ + [(s * .595, -.19, .305)]); n = 36; M.add(Q * K, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m, [(.5, .3)] * (4 * n), smooth=True); M.add(Q * K, [(n + i, n + (i + 1) % n, 2 * n + (i + 1) % n, 2 * n + i) for i in range(n)] + [(2 * n + i, 2 * n + (i + 1) % n, 3 * n, 3 * n) for i in range(n)], gl)
        [M.add(np.array([(s * .595 - .20 + .057 * i, -.235, .13), (s * .595 - .195 + .057 * i, -.235, .13), (s * .595 - .195 + .057 * i, -.235, .47), (s * .595 - .20 + .057 * i, -.235, .47)]) * K, [(0, 1, 2, 3)], kr) for i in range(8)]      # radiator fins
        sg((s * .33, -.42, .30), (s * .36, -1.05, .16), .012); M.add(np.array([(s * .34, -.98, .09), (s * .345, -.44, .09), (s * .345, -.44, .47), (s * .34, -.98, .34)]) * K, [(0, 1, 2, 3)], ht)
        # floor, exhaust, mirror
        M.block(sorted((s * .20 * K, s * .90 * K)), (-.46 * K, 1.02 * K), (.055 * K, .088 * K), ht, 0); y = np.linspace(1.02, 1.62, 7); [sg((s * .20, a_, .10 + .16 * ((a_ - 1.02) / .6) ** 1.6), (s * .20, b_, .10 + .16 * ((b_ - 1.02) / .6) ** 1.6), .035) for a_, b_ in zip(y, y[1:])]
        sg((s * .17, 1.20, .30), (s * .17, 1.72, .33), .034, 14, kr); sg((s * .17, 1.60, .325), (s * .17, 1.725, .331), .027, 14, gl)
        sg((s * .27, -.86, .60), (s * .46, -.90, .70), .011); P_, F_, U_ = kulit([(-.965, .715, .030, .022, .022, 2.6, s * .50), (-.93, .715, .075, .042, .042, 3, s * .50), (-.88, .715, .080, .045, .045, 3.4, s * .50)], n=20, ny=8); add(P_, F_, U_); M.add(np.array([(s * .50 - .068, -.862, .682), (s * .50 + .068, -.862, .682), (s * .50 + .068, -.862, .748), (s * .50 - .068, -.862, .748)]) * K, [(0, 1, 2, 3)], mt["cermin"])
        # suspension: two arms above, two below, push rod, steering arm; drive shaft at the back
        yd, xd, rd, wd = AX["d"]; yb, xb, rb, wb = AX["b"]; hx = s * (xd - wd * .32); sg((s * .16, yd - .34, .47), (hx, yd, .47), .013); sg((s * .19, yd + .28, .49), (hx, yd, .47), .013); sg((s * .15, yd - .30, .27), (hx, yd, .20), .013); sg((s * .19, yd + .34, .27), (hx, yd, .20), .013); sg((s * .19, yd + .06, .52), (hx, yd, .21), .014); sg((s * .16, yd - .16, .40), (hx, yd - .11, .38), .010)
        hx = s * (xb - wb * .36); sg((s * .13, yb - .42, .46), (hx, yb, .48), .015); sg((s * .10, yb + .22, .44), (hx, yb, .48), .015); sg((s * .15, yb - .40, .20), (hx, yb, .19), .016); sg((s * .10, yb + .26, .20), (hx, yb, .19), .016); sg((s * .09, yb, .335), (hx, yb, .335), .024, 12, kr); sg((s * .14, yb - .10, .50), (hx, yb, .22), .014)
        for yy, xx, ww in ((yd, xd, wd), (yb, xb, wb)): M.tube([(0, -.05 * K), (.150 * K, -.05 * K), (.150 * K, .05 * K), (0, .05 * K)], gl, T((s * (xx - ww * .30), yy, .33)), 24, axis="x", hull=False)
    # gearbox, rain lamp
    add(*kulit([(1.35, .30, .11, .11, .12, 4), (1.75, .30, .085, .085, .09, 4), (1.86, .30, .060, .065, .065, 4)], n=20, ny=8), mm=ht); M.block((-.045 * K, .045 * K), (1.86 * K, 1.895 * K), (.26 * K, .34 * K), mt["merah"], 0)
    # front wing: two planks a side that droop from the nose to the end plates
    for s in (-1, 1):
        a, b = sorted((s * .07, s * .70)); sayap(*((a, b) if s > 0 else (b, a)), -2.60, .165, .34, m, M, .075, 4, x0z=.135, nx=8); sayap(*((s * .16, s * .70)), -2.29, .205, .16, m, M, .07, 20, x0z=.09, nx=8)
        pelat(M, s * .705, [(-2.66, .10), (-2.62, .25), (-2.50, .315), (-2.12, .325), (-1.99, .28), (-1.97, .07), (-2.2, .055), (-2.60, .06)], .016, m); pelat(M, s * .745, [(-2.60, .055), (-2.60, .075), (-1.97, .075), (-1.97, .055)], .08, ht)
    # rear wing
    sayap(-.49, .49, 1.50, .845, .27, m, M, .085, 7, nx=6); sayap(-.49, .49, 1.745, .885, .13, m, M, .07, 30, nx=6); sayap(-.49, .49, 1.655, .43, .15, ht, M, .08, 10, nx=2); [pelat(M, s * .498, [(1.42, .40), (1.44, .92), (1.52, .965), (1.88, .985), (1.93, .94), (1.93, .46), (1.80, .34), (1.52, .32)], .018, m) for s in (-1, 1)]; [sg((s * .06, 1.70, .33), (s * .06, 1.66, .85), .013) for s in (-1, 1)]
    # cockpit: tub, seat, belts, rim, screen, wheel
    y0, y1, w = KOK; rim = lambda f=1.0, z=0: [(f * w * np.sign(cos(a)) * abs(cos(a)) ** .55, (y0 + y1) / 2 + f * (y1 - y0) / 2 * np.sign(sin(a)) * abs(sin(a)) ** .55) for a in np.linspace(0, 2 * pi, 40, endpoint=False)]; zt = lambda y: float(pch([(-.95, .63), (-.70, .655), (-.30, .678), (.16, .692), (.4, .72)], np.array([y]))[0, 0]) - .012; R_ = rim(1.03); n = len(R_)
    [sg((*R_[i], zt(R_[i][1])), (*R_[(i + 1) % n], zt(R_[(i + 1) % n][1])), .021, 8, mt["karet"]) for i in range(n)]; A = np.array([(*q, zt(q[1]) + .002) for q in rim(1.02)] + [(*q, .20) for q in rim(.92)] + [(0, (y0 + y1) / 2, .20)]); M.add(A * K, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [(n + i, n + (i + 1) % n, 2 * n, 2 * n) for i in range(n)], gl)
    P_, F_, U_ = kulit([(-.02, .40, .19, .30, .18, 4), (.06, .42, .20, .30, .18, 4), (.12, .42, .19, .28, .18, 4)], n=24, ny=6); add(P_, F_, U_, jk); sg((-.12, .12, .73), (.12, .12, .73), .040, 10, jk)
    [M.add(np.array([(s * .07 - .022, -.045, .30), (s * .07 + .022, -.045, .30), (s * .09 + .022, -.03, .69), (s * .09 - .022, -.03, .69)]) * K, [(0, 1, 2, 3)], mt["sabuk"]) for s in (-1, 1)]
    if not bayang: torus(M, .125 * K, .017 * K, mt["karet"], T((0, -.52, .60)), nu=30, nv=8); sg((0, -.52, .60), (0, -.72, .54), .014); [sg((0, -.52, .60), (.12 * cos(q), -.52, .60 + .12 * sin(q)), .008) for q in (.15, pi - .15, -pi / 2)]
    a = np.linspace(-1.25, 1.25, 17); lo = [(.250 * sin(q), -.80 - .10 * cos(q) + .12, .642) for q in a]; hi = [(.215 * sin(q), -.72 - .10 * cos(q) + .12, .642 + .105 * max(.25, cos(q * .9))) for q in a]; k = len(a); M.add(np.array(lo + hi) * K, [(i, i + 1, k + i + 1, k + i) for i in range(k - 1)], mt["kaca"], smooth=True); [sg(hi[i], hi[i + 1], .006, 6) for i in range(k - 1)]
    [sg((s * .055, .19, .72), (0, .17, .985), .016, 8, kr) for s in (-1, 1)]


def roda(M, depan, mt, cepat=False):
    """wheel about its own middle, outside toward +x; cepat = turning fast (spokes melted into one bright disc)"""
    _, _, r, w = AX["d" if depan else "b"]; r, w = r * K, w * K; h = w / 2; q = np.linspace(0, 2 * pi, 44, endpoint=False); kr, ab = mt["karet"], mt["pelek"]
    def putar(prof, m, sm=True): k = len(prof); M.add([(x, a * cos(b), a * sin(b)) for a, x in prof for b in q], [(i * 44 + j, i * 44 + (j + 1) % 44, (i + 1) * 44 + (j + 1) % 44, (i + 1) * 44 + j) for i in range(k - 1) for j in range(44)], m, smooth=sm)
    ri = r * .555; putar([(ri, -h * .98), (r * .80, -h * 1.03), (r * .93, -h * .98), (r * .985, -h * .88), (r, -h * .70), (r, h * .70), (r * .985, h * .88), (r * .93, h * .98), (r * .80, h * 1.03), (ri, h * .98)], kr); putar([(r * .70, h * 1.026), (r * .735, h * 1.034)], mt["kuning"]); putar([(ri * 1.03, h * .985), (ri * 1.02, h * 1.0), (ri * .97, h * .99), (ri * .93, h * .72), (ri * .91, h * .1)], ab); putar([(ri * 1.03, -h * .985), (ri * .95, -h * .95), (ri * .90, -h * .1)], ab)
    d = h * .42
    if cepat: putar([(ri * .93, d), (ri * .5, d + .02), (ri * .22, d + .03)], mt["kabur"])
    else:
        for i in range(6):
            a = 2 * pi * i / 6; u, v = np.array([0, cos(a), sin(a)]), np.array([0, -sin(a), cos(a)]); X = np.array([1., 0, 0]); A = [u * ri * f + v * b * g + X * e for f, b, e in ((.16, .040 * K, d + .035), (.55, .026 * K, d + .030), (.94, .044 * K, d + .01)) for g in (-1, 1)]; B = [p - X * .035 for p in A]; M.add(A + B, [(0, 1, 3, 2), (2, 3, 5, 4), (0, 2, 8, 6), (2, 4, 10, 8), (1, 3, 9, 7), (3, 5, 11, 9)], ab)
        putar([(ri * .92, d - .06), (ri * .1, d - .06)], mt["gelap"])
    putar([(ri * .26, d), (ri * .25, d + .045), (ri * .13, d + .055)], ab); putar([(ri * .12, d + .03), (ri * .12, d + .085), (ri * .03, d + .09)], mt["krom"])
