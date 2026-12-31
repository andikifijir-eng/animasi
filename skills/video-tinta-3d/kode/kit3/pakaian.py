"""crisp garment parts (user, 29 Dec 2026: 'things stuck on the clothes without a clear shape'). Cause: lapels, pocket flaps and seams were bumps inside one coarse body shape. Here the body is plain and every part is its own thin sheet cut from a drawn outline, laid on the body, with a rounded edge, a row of stitches and real buttons.
pasang(K) once, before people are built."""
import numpy as np, math, hashlib, inspect, os, bpy
from scipy.spatial import Delaunay, cKDTree
import badan3 as B, baju29 as B9, baju30 as B30
from badan3 import A, smin, smax, ell, cap, box, torus, rot, noise, simpan
CLIP = np.clip
# ---------------------------------------------------------------- plain bodies
def dasar_jas(p, lebar, perut):
    q = p.copy(); q[..., 0] = np.abs(q[..., 0]) / lebar; z = p[..., 2]; d = B9._dasar(p, q, perut); d = smin(d, smax(ell(q, (0, -.02 * perut, -.10), (.262 + .06 * perut, .215 + .07 * perut, .20)), -(z + .20), .012), .04)
    return d + .0035 * noise(p, 11, 3) + .0025 * noise(p, 23, 4) + .006 * np.sin(20 * z + 3 * noise(p, 5, 6)) * CLIP((.25 - z) / .3, 0, 1) * CLIP(np.abs(p[..., 0]) / .2, 0, 1)
def jas(lebar=1.0, perut=0.0):
    db, bk = dasar_jas, B9.buka
    def f(p):
        x, y, z = np.abs(p[..., 0]), p[..., 1], p[..., 2]; d = db(p, lebar, perut); dp = y < -.02; v = smax(x - bk(z), -(z - .285), .02); d = np.where(dp & (z > .2), smax(d, -np.maximum(v, -(d + .030)), .010), d)
        cut = smax(x - .006 - 1.1 * CLIP(-.085 - z, 0, .3) ** 1.15, z + .085, .010); d = np.where(dp, smax(d, -np.maximum(cut, -(d + .016)), .008), d)
        r = np.hypot(p[..., 0] / 1.06, y - .014); ko = smax(np.abs(r - .168 + .24 * (z - .68)) - .009, np.abs(z - .694 - .10 * y) - .040, .009); ko = smax(ko, -(y - .0), .012); return smin(d, ko, .012)      # collar stands behind the neck
    return simpan("jas_rapi", f, (-.52, -.46, -.24), (.52, .44, .82), .0090)
def dasar_hawai(p, lebar, perut):
    q = p.copy(); q[..., 0] = np.abs(q[..., 0]) / lebar; z = p[..., 2]; d = B9._dasar(p, q, perut); d = smin(d, smax(ell(q, (0, -.02 * perut, -.08), (.275 + .06 * perut, .228 + .08 * perut, .22)), -(z + .19), .010), .05); return d + .0045 * noise(p, 9, 3) + .007 * np.sin(17 * z + 4 * noise(p, 5, 6)) * CLIP((.30 - z) / .3, 0, 1)
def hawai(lebar=1.0, perut=0.0):
    db = dasar_hawai
    def f(p):
        x, y, z = np.abs(p[..., 0]), p[..., 1], p[..., 2]; d = db(p, lebar, perut); e = .012 + .36 * CLIP(z - .455, 0, .5); d = np.where((y < -.02) & (z > .4), smax(d, -np.maximum(smax(x - e, -(z - .455), .02), -(d + .024)), .010), d)
        r = np.hypot(p[..., 0] / 1.06, y - .014); ko = smax(np.abs(r - .166 + .24 * (z - .68)) - .009, np.abs(z - .690 - .10 * y) - .036, .009); return smin(d, smax(ko, -(y - .0), .012), .012)
    return simpan("hawai_rapi", f, (-.54, -.52, -.24), (.54, .46, .82), .0092)
def dasar_hoodie(p, lebar, perut):
    q = p.copy(); q[..., 0] = np.abs(q[..., 0]) / lebar; z = p[..., 2]; w = .014 * np.sin(46 * z + 5 * noise(p, 9, 2)) * CLIP((.22 - z) / .2, 0, 1) + .010 * noise(p, 26, 4)
    d = smin(ell(q, (0, .0, .43), (.255, .175, .30)), ell(q, (0, -.05 * perut, .13), (.235 + .07 * perut, .175 + .12 * perut, .25)), .14); d = smin(d, cap(q, (0, .01, .62), (.235, .01, .605), .095, .098), .08); return d + w * .28 + B.lipat(p, (.25, .1, 1), 15, 3, .012) * CLIP((.50 - z) / .2, .25, 1)
def hoodie(lebar=1.0, perut=0.0):
    db = dasar_hoodie
    def f(p):
        q = p.copy(); q[..., 0] = np.abs(q[..., 0]) / lebar; a = np.arctan2(p[..., 0], p[..., 1]); d = db(p, lebar, perut); d = smin(d, torus(rot(p, 0, -16, (0, .02, .70)), (0, .035, .705), .150, .062, 1.12, 1.15), .030); d = smin(d, ell(p, (0, .235, .56), (.185, .105, .175)), .07)
        d = smin(d, torus(p, (0, -.02 * perut, -.095), .212 + .06 * perut, .040, 1.04 * lebar, .92) + .0030 * np.sin(56 * a), .018); return smin(d, ell(q, (0, .005 - .03 * perut, -.015), (.246 + .06 * perut, .202 + .07 * perut, .140)), .03)
    return simpan("hoodie_rapi", f, (-.52, -.44, -.2), (.52, .44, .88), .0100)
def rajut(lebar=1.0, perut=0.0):
    def f(p):
        q = p.copy(); q[..., 0] = np.abs(q[..., 0]) / lebar; d = B9._dasar(p, q, perut) + .005 * noise(p, 9, 2) + .005 * np.sin(22 * p[..., 2] + 3 * noise(p, 5, 6)) * CLIP((.22 - p[..., 2]) / .2, 0, 1); a = np.arctan2(p[..., 0], p[..., 1]); d = smin(d, smax(np.abs(ell(q * A(1, 1, .3), (0, -.03 * perut, -.03), (.248 + .06 * perut, .204 + .07 * perut, .5))) - .012 + .0038 * np.sin(52 * a), np.abs(p[..., 2] + .105) - .050, .014), .030)
        return smin(d, torus(rot(p, 0, -13, (0, .02, .68)), (0, .012, .634), .166, .026, 1.06, 1.02) + .0036 * np.sin(44 * a), .014)
    return simpan("rajut_rapi", f, (-.52, -.44, -.2), (.52, .44, .80), .0088)
def dasar_trek(p, lebar, perut): return B9._dasar(p, np.concatenate([np.abs(p[..., :1]) / lebar, p[..., 1:]], -1), perut) + .004 * noise(p, 10, 2)
def trek(lebar=1.0, perut=0.0):
    """track jacket: ribbed hem, ribbed stand-up collar that opens at the zip"""
    def f(p):
        z = p[..., 2]; q = p.copy(); q[..., 0] = np.abs(q[..., 0]) / lebar; a = np.arctan2(p[..., 0], p[..., 1]); d = dasar_trek(p, lebar, perut); d = smin(d, smax(np.abs(ell(q * A(1, 1, .3), (0, -.03 * perut, -.03), (.248 + .06 * perut, .204 + .07 * perut, .5))) - .012 + .0032 * np.sin(60 * a), np.abs(z + .105) - .044, .014), .026)
        r = np.hypot(p[..., 0] / 1.05, p[..., 1] - .012); ko = smax(np.abs(r - .172 - .30 * CLIP(.70 - z, 0, .1)) - .014 + .0026 * np.sin(60 * a), np.abs(z - .690 - .16 * p[..., 1]) - .052, .012); ko = smax(ko, -smax(np.abs(p[..., 0]) - .012 - .35 * CLIP(z - .66, 0, .1), p[..., 1], .004), .006); return smin(d, ko, .014)
    return simpan("trek_rapi", f, (-.52, -.44, -.2), (.52, .44, .82), .0088)
def bagian_trek(lebar, perut):
    f = lambda p: dasar_trek(p, lebar, perut); D, J = [], []
    for s in (1, -1):
        m = (lambda P: P) if s > 0 else cermin; D.append(lembar(f, m([(.118, .115, .004), (.150, .230, .004), (.168, .226, .004), (.136, .110, .004)]), .0045)); J += [benang(f, m([(.108, .108), (.142, .238), (.178, .234)]), .0012), benang(f, m([(.022, .54), (.10, .50), (.19, .52)]), .0012)]
    return dict(kain=gabung(D), benang=gabung(J))
# ---------------------------------------------------------------- sheets
def halus(P, bulat=.010, langkah=.005):
    """closed outline: corners rounded a little, points every 5 mm. P = [(x, z) or (x, z, r)]"""
    Q = []; n = len(P)
    for i in range(n):
        a, b, c = np.array(P[i - 1][:2], float), np.array(P[i][:2], float), np.array(P[(i + 1) % n][:2], float); r = P[i][2] if len(P[i]) > 2 else bulat; u, v = a - b, c - b; lu, lv = np.linalg.norm(u), np.linalg.norm(v); r = min(r, lu * .45, lv * .45)
        if r < 1e-4: Q.append(b); continue
        p, q = b + u / lu * r, b + v / lv * r; Q += [p * (1 - t) ** 2 + 2 * b * t * (1 - t) + q * t * t for t in np.linspace(0, 1, 7)]
    Q = np.array(Q); Q = Q[np.r_[True, np.linalg.norm(np.diff(Q, axis=0), axis=1) > 1e-5]]; R = np.vstack([Q, Q[:1]]); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(R, axis=0), axis=1))]; m = max(12, int(s[-1] / langkah)); t = np.linspace(0, s[-1], m, endpoint=False); return np.stack([np.interp(t, s, R[:, i]) for i in (0, 1)], 1)
def dalam(P, L):
    x, z = P[:, 0][:, None], P[:, 1][:, None]; a, b = L, np.roll(L, -1, 0); c = (a[:, 1] > z) != (b[:, 1] > z); return ((c & (x < (b[:, 0] - a[:, 0]) * (z - a[:, 1]) / np.where(np.abs(b[:, 1] - a[:, 1]) < 1e-12, 1e-12, b[:, 1] - a[:, 1]) + a[:, 0])).sum(1) % 2) == 1
def muka(f, X, Z):
    """front of the body at (x, z): point and outward direction"""
    Y = np.arange(-.50, .10, .006); G = np.stack(np.broadcast_arrays(X[:, None], Y[None], Z[:, None]), -1); D = f(G.reshape(-1, 3)).reshape(len(X), -1); i = np.argmax(D < 0, 1); i = np.where((D < 0).any(1), np.maximum(i, 1), len(Y) - 1); a, b = Y[i - 1].copy(), Y[i].copy()
    for _ in range(12): m = (a + b) / 2; s = f(np.stack([X, m, Z], -1)) < 0; b = np.where(s, m, b); a = np.where(s, a, m)
    P = np.stack([X, b, Z], -1); e = .006; N = np.stack([f(P + np.eye(3)[k] * e) - f(P - np.eye(3)[k] * e) for k in range(3)], -1); return P, N / (np.linalg.norm(N, axis=1, keepdims=True) + 1e-9)
def lembar(f, P, tebal=.009, pudar=None, bulat=.010):
    """thin sheet with outline P on the front of f; pudar(x, z) 0..1 sinks it into the body on the hidden side"""
    L = halus(P, bulat); L = L if ((L[:, 0] * np.roll(L[:, 1], -1) - np.roll(L[:, 0], -1) * L[:, 1]).sum() > 0) else L[::-1]; T = np.roll(L, -1, 0) - np.roll(L, 1, 0); T /= np.linalg.norm(T, axis=1, keepdims=True); In = np.stack([-T[:, 1], T[:, 0]], 1); lo, hi = L.min(0), L.max(0)
    X, Z = np.meshgrid(np.arange(lo[0], hi[0], .009), np.arange(lo[1], hi[1], .009)); Q = [L]; tr = cKDTree(L)
    for d in (.0012, .0032, .0065): q = L + In * d; Q.append(q[(tr.query(q)[0] > d * .85) & dalam(q, L)])
    g = np.stack([X.ravel(), Z.ravel()], 1); g = g[dalam(g, L)]; Q.append(g[tr.query(g)[0] > .0095]); Q = np.vstack(Q); F = Delaunay(Q).simplices; F = F[dalam(Q[F].mean(1), L)]; d = tr.query(Q)[0]; r = min(tebal * 1.1, .010); u = CLIP(1 - d / r, 0, 1); h = tebal * np.sqrt(1 - u * u); h[:len(L)] = -.006
    if pudar is not None: h = h * CLIP(pudar(Q[:, 0], Q[:, 1]), 0, 1) - .006 * (1 - CLIP(pudar(Q[:, 0], Q[:, 1]), 0, 1))
    V, N = muka(f, Q[:, 0], Q[:, 1]); V = V + N * h[:, None]; a = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); s = (a * N[F].mean(1)).sum(1) < 0; F[s] = F[s][:, ::-1]; a[s] *= -1; n = np.zeros_like(V); [np.add.at(n, F[:, i], a) for i in range(3)]; return V, np.c_[F, F[:, 2]], n / (np.linalg.norm(n, axis=1, keepdims=True) + 1e-12)
def benang(f, J, tinggi, r=.0012, pj=.0095, sela=.0050):
    """row of stitches along J = [(x, z)...] standing on a sheet of height tinggi"""
    J = np.array(J, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(J, axis=0), axis=1))]; at = lambda t: np.stack([np.interp(t, s, J[:, i]) for i in (0, 1)], -1); k = np.arange(sela, s[-1] - pj, pj + sela)
    if not len(k): return None
    q = np.linspace(0, 1, 5); t = (k[:, None] + pj * q[None]).ravel(); p = at(t); P, N = muka(f, p[:, 0], p[:, 1]); P = P + N * (tinggi + r * .2 + np.tile(np.array([-.0022, .0010, .0014, .0010, -.0022]), len(k)))[:, None]; P = P.reshape(len(k), 5, 3); N = N.reshape(len(k), 5, 3); T = np.gradient(P, axis=1); T /= np.linalg.norm(T, axis=-1, keepdims=True) + 1e-12; S = np.cross(T, N); a = np.linspace(0, 2 * np.pi, 6, endpoint=False); M = S[:, :, None] * np.cos(a)[None, None, :, None] + N[:, :, None] * np.sin(a)[None, None, :, None]; V = P[:, :, None] + M * r; i, j, c = np.meshgrid(np.arange(len(k)), np.arange(4), np.arange(6), indexing="ij"); I = lambda i, j, c: (i * 30 + j * 6 + c % 6).ravel(); return V.reshape(-1, 3), np.stack([I(i, j, c), I(i, j, c + 1), I(i, j + 1, c + 1), I(i, j + 1, c)], 1), M.reshape(-1, 3)
def kancing1():
    def f(p):
        r = np.hypot(p[..., 0], p[..., 2]); d = smax(r - .0165, np.abs(p[..., 1]) - .0040, .003); d = smin(d, np.hypot(r - .0138, p[..., 1] + .0040) - .0026, .001); return smax(d, -np.minimum.reduce([np.hypot(p[..., 0] - a, p[..., 2] - b) - .0019 for a in (-.0040, .0040) for b in (-.0040, .0040)]), .0006)
    return simpan("kancing_rapi", f, (-.022, -.012, -.022), (.022, .010, .022), .0018)
def kancing(f, T, tinggi, k=1.0):
    V, F, N = kancing1(); T = np.array(T, float); P, n = muka(f, T[:, 0], T[:, 1]); O = []
    for p, m in zip(P, n): y = -m; x = np.cross(y, (0, 0, 1.)); x /= np.linalg.norm(x); R = np.stack([x, y, np.cross(x, y)], 1); O.append((V * k @ R.T + p + m * (tinggi + .003), F, N @ R.T))
    return gabung(O)
def gabung(L):
    L = [q for q in L if q is not None]; V, F, N, n = [], [], [], 0
    for v, f, m in L: V.append(v); F.append(f + n); N.append(m); n += len(v)
    return np.vstack(V), np.vstack(F), np.vstack(N)
cermin = lambda P: [(-p[0], *p[1:]) for p in P]
def _cache(nama, buat, *k):
    h = hashlib.md5((open(__file__, encoding="utf8").read() + repr(k)).encode()).hexdigest()[:10]; p = B.CC + "%s_%s.npz" % (nama, h)
    if not os.path.exists(p): O = buat(); q = p[:-4] + "_%d.npz" % os.getpid(); np.savez(q, **{"%s_%d" % (n, i): a for n, m in O.items() for i, a in enumerate(m)}); B._taruh(q, p)
    z = np.load(p); return {n: tuple(z["%s_%d" % (n, i)] for i in range(3)) for n in dict.fromkeys(k_.rsplit("_", 1)[0] for k_ in z.files)}
def bagian_jas(lebar, perut, rompi=0):
    f = lambda p: dasar_jas(p, lebar, perut); e = lambda z: float(B9.buka(z)); D, J = [], []
    for s in (1, -1):
        m = (lambda P: P) if s > 0 else cermin
        kl = [(e(z) - .004, z, 0) for z in np.linspace(.275, .555, 12)][1:]; kl = [(-.006, .262, 0)] + kl + [(.128, .556, .004), (.176, .528, .004), (.150, .47, .05), (.085, .37, .06), (.030, .285, .03)]; D.append(lembar(f, m(kl), .0120)); J.append(benang(f, m([(.026, .292), (.079, .374), (.143, .474), (.163, .524)]), .0116))
        kr = [(e(z) - .004, z, 0) for z in np.linspace(.545, .705, 8)] + [(.172, .700, .01), (.186, .640, .03), (.166, .578, .004), (.128, .560, .004)]; D.append(lembar(f, m(kr), .0150)); J.append(benang(f, m([(.132, .570), (.158, .585), (.176, .640), (.166, .690)]), .0146))
        if not rompi or 1: c = .150 * lebar; g = lambda x: .075 - .10 * (x - .15); D.append(lembar(f, m([(c - .064, g(c - .064) + .021, .003), (c + .064, g(c + .064) + .021, .003), (c + .062, g(c + .062) - .024, .014), (c - .062, g(c - .062) - .024, .014)]), .0085)); J.append(benang(f, m([(c - .056, g(c - .056) + .012), (c - .055, g(c - .055) - .012), (c - .046, g(c - .046) - .0165), (c + .046, g(c + .046) - .0165), (c + .055, g(c + .055) - .012), (c + .056, g(c + .056) + .012)]), .0082))
    g = lambda x: .425 + .15 * (x - .15); D.append(lembar(f, [(.108, g(.108) + .011, .002), (.194, g(.194) + .011, .002), (.194, g(.194) - .012, .002), (.108, g(.108) - .012, .002)], .0060)); J.append(benang(f, [(.111, g(.111) - .006), (.191, g(.191) - .006)], .0058))
    tp = lambda z: -.010 + 1.1 * max(0., -.075 - z) ** 1.15; D.append(lembar(f, [(-.010, .275, 0)] + [(tp(z), z, 0) for z in np.linspace(.0, -.17, 9)] + [(.150, -.165, 0), (.110, .275, 0)], .0065, lambda x, z: (.095 + .3 * CLIP(-z, 0, 1) - x) / .06)); J.append(benang(f, [(-.001, .262), (-.001, .0)] + [(tp(z) + .009, z) for z in np.linspace(-.02, -.15, 6)], .0063))
    return dict(kain=gabung(D), benang=gabung(J), kancing=kancing(f, [(.030, .225), (.030, .100)], .0064))
def bagian_hawai(lebar, perut):
    f = lambda p: dasar_hawai(p, lebar, perut); e = lambda z: .012 + .36 * max(0., z - .455); D, J = [], []
    for s in (1, -1):
        m = (lambda P: P) if s > 0 else cermin; D.append(lembar(f, m([(e(z) - .004, z, 0) for z in np.linspace(.462, .700, 11)] + [(.160, .700, .01), (.182, .628, .03), (.150, .520, .010), (.040, .474, .012)]), .0120)); J.append(benang(f, m([(.045, .485), (.143, .530), (.171, .628), (.156, .690)]), .0116))
    D.append(lembar(f, [(-.022, .455, .004), (.022, .455, .004), (.022, -.165, .002), (-.022, -.165, .002)], .0045)); [J.append(benang(f, [(x, .445), (x, -.155)], .0043)) for x in (-.016, .016)]
    D.append(lembar(f, [(.080, .420, .003), (.186, .420, .003), (.186, .325, .016), (.133, .300, .012), (.080, .325, .016)], .0055)); J.append(benang(f, [(.087, .412), (.087, .328), (.133, .308), (.179, .328), (.179, .412)], .0053)); J.append(benang(f, [(.084, .398), (.182, .398)], .0053)); return dict(kain=gabung(D), benang=gabung(J), kancing=kancing(f, [(0, z) for z in (.405, .285, .165, .045, -.075)], .0045, .85))
def bagian_hoodie(lebar, perut):
    f = lambda p: dasar_hoodie(p, lebar, perut); P = [(-.158, .005, .010), (-.164, .080, .012), (-.100, .222, .012), (.100, .222, .012), (.164, .080, .012), (.158, .005, .010)]; J = [benang(f, [(-.090, .213), (.090, .213)], .0098), benang(f, [(-.148, .014), (.148, .014)], .0098)]
    for s in (1, -1):
        for d in (.010, .019): J.append(benang(f, [(s * (.158 - d * 1.05), .076), (s * (.098 - d * .75), .212)], .0098))
        J.append(benang(f, [(s * .150, .014), (s * .154, .070)], .0098))
    return dict(kain=lembar(f, P, .0100), benang=gabung([j for j in J if j is not None]))
def dasar_kerah(p, lebar, perut, jn):
    """what the collar leaves lie on: chest, neck cone, and the roll of the jumper"""
    q = p.copy(); q[..., 0] = np.abs(q[..., 0]) / lebar; d = B9._dasar(p, q, perut) + (.012 if jn != "rajut" else 0); r = np.hypot(p[..., 0] / 1.05, p[..., 1] - .012); z = p[..., 2]; d = smin(d, smax((r - .167 - .42 * CLIP(.715 - z, 0, .2)) * .92, z - .722, .006), .02)
    return smin(d, torus(rot(p, 0, -13, (0, .02, .68)), (0, .012, .634), .166, .027, 1.06, 1.02), .02) if jn == "rajut" else d
def kemeja(lebar=1.0, perut=0.0, dada=1):
    """shirt front inside the V and the band around the neck; the leaves are separate sheets"""
    def f(p):
        q = p.copy(); q[..., 0] = np.abs(q[..., 0]) / lebar; x = np.abs(p[..., 0]); z = p[..., 2]; r = np.hypot(p[..., 0] / 1.05, p[..., 1] - .012); ko = smax(np.abs(r - .163 - .10 * CLIP(.70 - z, 0, .1)) - .0075, np.abs(z - .690) - .038, .006)
        kb = smax(np.abs(r - .175 - .42 * CLIP(.715 - z, 0, .2)) - .0070, np.abs(z - .690) - .035, .006); ko = smin(ko, smax(kb, .02 - p[..., 1], .008), .004)
        if not dada: return ko
        d = B9._dasar(p, q, perut) + .020; d = smax(d, smax(x - B9.buka(z) - .035, p[..., 1] + .04, .01), .01); return smin(smax(d, .26 - z, .01), ko, .010)
    return simpan("kemeja_rapi", f, (-.28, -.36, .22), (.28, .24, .78), .0062)
def bagian_kerah(lebar, perut, jn, dasi):
    f = lambda p: dasar_kerah(p, lebar, perut, jn); D, J = [], []
    for s in (1, -1):
        m = (lambda P: P) if s > 0 else cermin; D.append(lembar(f, m([(.005, .708, .003), (.020, .640, .02), (.062, .566, .003), (.122, .628, .02), (.150, .716, .004)]), .0085, None, .006)); J.append(benang(f, m([(.020, .668), (.030, .640), (.063, .580), (.113, .632), (.134, .690)]), .0083))
    O = dict(kain=gabung(D), benang=gabung(J)); fd = lambda p: B9._dasar(p, np.concatenate([np.abs(p[..., :1]) / lebar, p[..., 1:]], -1), perut) + .020
    if jn != "rajut" and not dasi: O["kain"] = gabung([O["kain"], lembar(fd, [(-.017, .60, .002), (.017, .60, .002), (.012, .30, .002), (-.012, .30, .002)], .0040)]); O["kancing"] = kancing(fd, [(0, .535), (0, .44), (0, .36)], .0040, .55)
    return O
BG = dict(trek=bagian_trek, setelan=bagian_jas, rompi=bagian_jas, hawai=bagian_hawai, hoodie=bagian_hoodie)
def helaihalus(V, F, U, n, sd=5):
    """loose fine hairs that follow the locks, so the outline is hair and not a shell"""
    g = np.random.default_rng(sd); f = F[g.choice(len(F), n)]; a, b, c, d = (V[f[:, i]] for i in range(4)); w = g.random((n, 1)); P = a + (d - a) * w + (b - a) * g.random((n, 1)); T = b - a; T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-9; N = np.cross(d - a, b - a); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9; ps = P - V.mean(0); N *= np.sign((N * ps).sum(1, keepdims=True)) + 1e-9
    S = np.cross(T, N); L = g.uniform(.035, .085, (n, 1)); m = g.normal(0, .22, (n, 1)); na = g.uniform(.05, .26, (n, 1)); u = [0, .35, .7, 1]; C = [P - .002 * N + L * q * T + L * (m * q * q * S + na * q * (1.15 - .75 * q) * N) for q in u]; r = g.uniform(.0011, .0020, (n, 1)); k = 3; VV = np.stack([c_ + r * (1 - .85 * q) * (S * math.cos(6.2832 * i / k) + N * math.sin(6.2832 * i / k)) for q, c_ in zip(u, C) for i in range(k)], 1); NN = np.stack([S * math.cos(6.2832 * i / k) + N * math.sin(6.2832 * i / k) for q in u for i in range(k)], 1)
    Q = np.array([(j * k + i, (j + 1) * k + i, (j + 1) * k + (i + 1) % k, j * k + (i + 1) % k) for j in range(3) for i in range(k)]); FF = (Q[None] + 12 * np.arange(n)[:, None, None]).reshape(-1, 4); x = g.random((n, 1, 1)); v0 = g.uniform(.35, 1, (n, 1, 1)); UU = np.broadcast_to(np.stack([np.broadcast_to(x * 2, (n, 9, 4)), np.broadcast_to(v0, (n, 9, 4))], -1), (n, 9, 4, 2)).reshape(-1, 4, 2); return VV.reshape(-1, 3), FF, NN.reshape(-1, 3), UU.copy()
def pasang(K):
    import luwes      # only to be sure that kit3 is on the path
    J0, H0, R0, B0, KN, S0, HT, KM, TK0 = B9.setelan, B30.hawai, B9.rajut, B.badan, B9.kancing, K.Orang.__init__, K.helaitex, B9.kemeja, B30.trek; K.helaitex = lambda nama, akar, ujung, garis=.62, sd=1: HT(nama, akar, ujung, garis, sd)
    D0 = K.Orang.dua
    def dua(s, V, F, N, mat, n, UV=None, w=1.0, mentah=0):
        L = D0(s, V, F, N, mat, n, UV, w, mentah)
        if UV is not None and len(F) and n.startswith(("rambut", "jenggot", "kumis")) and not s.g.get("diam") and not mentah: X = helaihalus(np.asarray(V, float), np.asarray(F, int), UV, 1700 if n == "rambut" else 700); L = L + [s.ob(K.mesh("hh_" + n + mat.name, X[0], X[1], X[2], mat, X[3]), None)]
        return L
    K.Orang.dua = dua
    def init(s, nama, g, *a, **k):
        if len(a) < 5: k.setdefault("tebal", .0021)      # the ink line around people is only a hint now
        dekat = not g.get("diam"); jn = g.get("bjenis", "hoodie")
        if dekat: B9.setelan, B30.hawai, B9.rajut, B.badan, B9.kancing = jas, hawai, rajut, (lambda j="hoodie", l=1.0, p=0.0: hoodie(l, p) if j == "hoodie" else B0(j, l, p)), (lambda p=0.0: tuple(x[:0] for x in kancing1())); B9.kemeja = kemeja; B30.trek = trek
        try: S0(s, nama, g, *a, **k)
        finally: B9.setelan, B30.hawai, B9.rajut, B.badan, B9.kancing, B9.kemeja, B30.trek = J0, H0, R0, B0, KN, KM, TK0
        if not dekat:      # crowd: real eyes, brows and lips as well, one fixed expression each
            import wajah3 as W3; W_ = g.get("wanita", 0)
            for e, o in s.muka.items(): o.data.materials[0].spec["wjd"] = dict(kulit=list(g["kulit"]), iris=list(g["iris"]), alis=list(g["alis"]), wanita=W_, bintik=g.get("bintik", 0), mata=list(g.get("mata", (.090, .080, .0565, .148, .012) if W_ else (.084, .066, .046, .148, .008))), tebal=g.get("talis", .022 if W_ else .034), turun=g.get("turun", 0), par=[float(x) for x in W3.muka(e)])
        if dekat and jn in BG:
            l, p = s.leb, g.get("perut", 0); O = _cache("bg_" + jn, lambda: BG[jn](l, p), jn, l, p); bm = s.bdn[0].data.materials[0]; c = bm.spec.get("tint", bm.spec.get("mul", (.3, .3, .3))); c = c if isinstance(c, (list, tuple)) else bm.spec["mul"]; t = [min(.8, max(.012, v * (.70 if max(c) > .10 else 2.0))) for v in c]
            s.bdn += s.dua(*O["kain"], bm, "bg" + jn, None, .45); s.bdn.append(s.ob(K.mesh("bn%s%s" % (jn, g["id"]), *O["benang"], K.kilap("bnng" + g["id"], t, .7, 0, 0)), None))
            if "kancing" in O: s.bdn += s.dua(*O["kancing"], K.kilap("kanc" + g["id"], g.get("kancing", (.05, .034, .026)), .3, 0, .5), "kc" + jn, None, .22)
        if dekat and jn in ("setelan", "rompi", "rajut"):
            l, p, ds = s.leb, g.get("perut", 0), int(bool(g.get("dasi") or g.get("kupu"))); O = _cache("kr_" + jn, lambda: bagian_kerah(l, p, jn, ds), jn, l, p, ds); km = bpy.data.materials["kemeja9" + g["id"]]; c = km.spec["tint"]; s.bdn += s.dua(*O["kain"], km, "kr" + jn, None, .42); s.bdn.append(s.ob(K.mesh("bk%s" % g["id"], *O["benang"], K.kilap("bnkr" + g["id"], [min(.8, max(.012, v * (.74 if max(c) > .10 else 2.0))) for v in c], .7, 0, 0)), None))
            if "kancing" in O: s.bdn += s.dua(*O["kancing"], K.kilap("kckm" + g["id"], (.62, .60, .55) if max(c) < .5 else (.42, .40, .36), .3, 0, .5), "kckm", None, .2)
    K.Orang.__init__ = init
