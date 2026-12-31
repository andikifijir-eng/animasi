"""supple arms and hands for the 3D people (after the user's notes of 29 Dec 2026: motion blinked, arms looked like tubes).
- one hand per side whose fingers really bend: every change of shape runs through in-between shapes, never a swap in one picture
- wrists turn smoothly: cek/luwes_hitung.py runs the whole story once and stores soft tracks in luwes.npz next to adegan.py
- arms with a shoulder, a taper, an elbow and a narrow wrist; they keep their roll (no spinning sleeves)
siap(K3, folder) before the people are built, pasang(K3) after aman.pasang."""
import os, math, numpy as np, badan3 as B
from badan3 import A, smin, smax, ell, cap, box, noise, simpan
LANGKAH = 8; T_ = [0.0]; TR = {}; REKAM = None
JR = ((.053, .067, .0200, .152), (.018, .075, .0208, .161), (-.017, .070, .0202, .156), (-.050, .056, .0178, .143))
def sudut(P, lebar):
    """joint points of four fingers and the thumb from bend angles"""
    J = []
    for i, (x, L, r, z) in enumerate(JR):
        a = A(x, 0., z); t = 0.0; sp = math.radians((2.4 - i * 1.7) * (1.2 + 2.2 * lebar)); Q = [a]
        for k, g in enumerate(P[i]): t += math.radians(g); a = a + L * (1, .70, .58)[k] * A(math.sin(sp) * math.cos(t), -math.sin(t), math.cos(t)); Q.append(a)
        J.append(Q)
    a = A(.050, -.012, .046); t = 0.0; ab = math.radians(P[5]); m = min(1, max(0, (24 - P[5]) / 8)); Q = [a]
    for k, g in enumerate(P[4]): t += math.radians(g); a = a + (.060, .050, .040)[k] * A(math.sin(ab) * math.cos(t) - math.sin(t) * .55 * m, -math.sin(t) * .9, math.cos(ab) * math.cos(t)); Q.append(a)
    return J + [Q]
FAN = (.012, .003, -.006, -.016)      # how far each fingertip leans outward when the hand holds a note
def uang_():
    """the pinch: four relaxed, slightly spread fingers flat behind the sheet, the thumb bowed over it with its pad on the paper"""
    R = []
    for i, (P, r) in enumerate(B.UF): L = [A(*map(float, v)) for v in P]; x0 = JR[i][0]; R.append([A(x0 + FAN[i] * w, v[1], v[2]) for v, w in zip(L, (0, .45, .78, 1))])
    c = B.UC + B.UM * (.0160 + B.UG); return R + [[A(.038, -.014, .034), A(.069, -.043, .098), c - B.UD * .046 + A(.024, 0, 0) + B.UM * .013, c + B.UD * .010]]
def titik(p):
    if p == "uang": return uang_()
    return sudut(B.POSE[p], 1.0 if p == "buka" else 0.0)
def antara(a, b, u):
    """the hand part way from shape a to shape b; bones keep their length"""
    if "uang" not in (a, b):
        P, Q = B.POSE[a], B.POSE[b]; return sudut(tuple(tuple(x + (y - x) * u for x, y in zip(P[i], Q[i])) if i < 5 else P[5] + (Q[5] - P[5]) * u for i in range(6)), (a == "buka") * (1 - u) + (b == "buka") * u)
    R = []
    for P, Q in zip(titik(a), titik(b)):
        L = [P[0] + (Q[0] - P[0]) * u]
        for k in range(1, 4): da, db = P[k] - P[k - 1], Q[k] - Q[k - 1]; na, nb = np.linalg.norm(da), np.linalg.norm(db); d = da / na * (1 - u) + db / nb * u; L.append(L[-1] + d / (np.linalg.norm(d) + 1e-9) * (na + (nb - na) * u))
        R.append(L)
    return R
def bentuk(J, besar, uang=0):
    uang = float(uang); UMn = [float(v) for v in B.UM]
    J_ = [[list(map(float, np.round(q, 5))) for q in Q] for Q in J]
    def f(p):
        p = p / besar; x, y, z = p[..., 0], p[..., 1], p[..., 2]; q = p.copy(); q[..., 1] = y * 1.18; d = cap(q, (0, 0, -.004), (0, 0, .036), .0400, .0445)
        for i, (kx, L, r, kz) in enumerate(JR): d = smin(d, cap(p, (kx * .52, .002, .018), (kx * .98, .004, kz - .006), .0285, .0238), .020 + .016 * uang)
        d = smin(d, ell(p, (.040, -.019, .066), (.030, .026, .050)), .022); d = smin(d, ell(p, (-.044, -.014, .058), (.024, .022, .050)), .022); T0, T1 = J_[4][0], J_[4][1]
        if uang: d = smin(d, cap(p, T0, [T0[k] * .3 + T1[k] * .7 for k in range(3)], .034, .027), .030 * uang + .001)      # ball of the thumb
        d = d + .006 * np.exp(-((x / .026) ** 2 + ((z - .092) / .036) ** 2)) * (y < -.006)      # hollow of the palm
        jr = None
        for i, Q in enumerate(J_):
            r = (JR[i][2] if i < 4 else .0232) * (1 - .06 * uang * (i < 4)); e = 9; k_ = ((1, .94), (.95, .87), (.88, .74)) if i < 4 else ((1.08, .98), (.98, .92), (.93, .76))
            for k in range(3): e = np.minimum(e, cap(p, Q[k], Q[k + 1], r * k_[k][0], r * k_[k][1]))
            for k in (1, 2): e = smin(e, np.linalg.norm(p - A(*Q[k]), axis=-1) - r * ((1.02 if k == 1 else .94) - .05 * uang), .006 + .010 * uang)
            a, b = A(*Q[2]), A(*Q[3]); u = (b - a) / np.linalg.norm(b - a); v = A(*Q[2]) - A(*Q[1]); n = A(0, 1., 0) - u * u[1]; n = n if np.linalg.norm(n) > .25 else -v; n = n - u * (n @ u); n = n / np.linalg.norm(n)
            if i == 4: n = n * .55 + np.cross(u, n) * -.83; n = n * (1 - uang) + A(*UMn) * uang; n = n - u * (n @ u); n = n / np.linalg.norm(n)
            w = np.cross(u, n); c = b + n * r * (.60 + .10 * uang) - u * (.002 + .16 * r * uang); h = p - c; kk_ = np.sqrt((h @ w / (r * .62)) ** 2 + (h @ n / (r * .26)) ** 2 + (h @ u / (r * .86)) ** 2) * r * .26 - r * .26 + .0002 if 0 else np.maximum(np.abs(h @ n) - r * (.20 - .04 * uang), np.sqrt((h @ w / (.62 - .06 * uang)) ** 2 + (h @ u / (.84 - .16 * uang)) ** 2) - r); e = smin(e, kk_, .0032 * uang) if uang else np.minimum(e, kk_)      # nail
            if uang and i < 4:      # neighbours stay separate fingers instead of melting into one board
                jr = e if jr is None else smin(jr, e, .0105 - .0085 * uang)
                if i == 3: d = smin(d, jr, .0105)
            else: d = smin(d, e, .0105 if i < 4 else .017 + .004 * uang)
        return d * besar
    return simpan("tl", f, (-.16 * besar, -.24 * besar, -.10 * besar), (.25 * besar, .10 * besar, .42 * besar), .0056 * besar * (1 - .30 * uang))
KODE, DAFTAR = {}, {}      # (besar) -> key -> number ; list of meshes
def nomor(o, a, b="", i=0):
    k = (o.bt, o.tb); K = KODE.setdefault(k, {}); L = DAFTAR.setdefault(k, ([], []))
    if b and i >= LANGKAH: a, b, i = b, "", 0
    if not b or i <= 0 or a == b: a, b, i = a, "", 0
    elif a > b: a, b, i = b, a, LANGKAH - i
    if (a, b, i) not in K:
        J = antara(a, b, i / LANGKAH) if b else titik(a); w = ((a == "uang") * (1 - i / LANGKAH) + (b == "uang") * i / LANGKAH) if b else float(a == "uang"); V, F, N = bentuk(J, o.bt, round(w, 3)); nm = "tl%s_%s_%s%d" % (("%.2f" % o.bt).replace(".", ""), a, b, i); L[0].append(MESH(nm, V, F, N, KT[0])); L[1].append(MESH("g" + nm + "%.4f" % o.tb, V + N * o.tb * .8, F, N, GARIS())); K[a, b, i] = len(L[0]) - 1
    return K[a, b, i]
def pakai(o, q, i):
    k = (o.bt, o.tb)
    for x, L in zip(o.tgn[q], DAFTAR[k]): x.fase = i; x.data = L[i]
KT = [None]
# ---------------------------------------------------------------- sleeves and bare arms; +y = the outer side of the elbow
_r = lambda z, Z, R: np.interp(z, Z, R)
def _tabung(p, Z, R, z0, z1, gepeng=1.0): x, y, z = p[..., 0], p[..., 1] * gepeng, p[..., 2]; e = np.maximum(np.maximum(z0 - z, z - z1), 0); return np.sqrt(x * x + y * y + e * e) - _r(np.clip(z, z0, z1), Z, R)
def lipatan(p, z0, w, am, sd): a = np.arctan2(p[..., 0], -p[..., 1]); z = p[..., 2] + .020 * np.cos(a) + .010 * noise(p, 7, sd); return am * np.sin(92 * z + 2.2 * noise(p, 5, sd + 1)) * np.exp(-((p[..., 2] - z0) / w) ** 2) * (.62 + .38 * np.cos(a))      # creases, deepest on the inner side of the elbow
def lengan_atas(r=.098): f = lambda p: _tabung(p, (0, .06, .15, .25, .33), (.104, .103, .093, .084, .083), 0, .33) + lipatan(p, .275, .060, .0058, 4) + lipatan(p, .06, .05, .0030, 9) + .0035 * noise(p, 15, 8); return simpan("la_luwes", f, (-.16, -.16, -.16), (.16, .16, .50), .0092)
def lengan_bawah(r=.092, manset=1):
    def f(p):
        a = np.arctan2(p[..., 1], p[..., 0]); d = _tabung(p, (0, .06, .15, .24, .27), (.083, .087, .076, .063, .062), 0, .240) + lipatan(p, .035, .050, .0055, 5) + lipatan(p, .210, .036, .0042, 12) + .0035 * noise(p, 16, 5); d = np.minimum(d, ell(p, (0, .046, .004), (.040, .046, .045)) + .004)
        return smin(d, smax(np.abs(np.hypot(p[..., 0], p[..., 1]) - .0565 + .0016 * np.sin(26 * a)) - .0095, np.abs(p[..., 2] - .258) - .024, .008), .008) if manset else d
    return simpan("lb_luwes", f, (-.15, -.15, -.15), (.15, .15, .40), .0084)
def atas_rapi(r=.099): f = lambda p: _tabung(p, (0, .06, .15, .25, .33), (.105, .104, .092, .082, .080), 0, .33) + lipatan(p, .285, .050, .0040, 14) + .0025 * noise(p, 12, 8); return simpan("la9_luwes", f, (-.16, -.16, -.16), (.16, .16, .50), .0092)
def bawah_rapi(r=.090): f = lambda p: smax(np.minimum(_tabung(p, (0, .06, .15, .24, .30), (.080, .084, .075, .064, .062), 0, .33) + lipatan(p, .035, .045, .0040, 15) + .0025 * noise(p, 14, 5), ell(p, (0, .044, .004), (.040, .045, .045)) + .004), p[..., 2] - .258, .010); return simpan("lb9_luwes", f, (-.15, -.15, -.15), (.15, .15, .34), .0084)
def manset9(): f = lambda p: smax(np.abs(np.hypot(p[..., 0], p[..., 1]) - .0555) - .0075, np.abs(p[..., 2] - .262) - .020, .006); return simpan("manset_luwes", f, (-.1, -.1, .20), (.1, .1, .32), .0068)
def pergelangan(): f = lambda p: cap(p, (0, 0, .19), (0, 0, .306), .046, .0430); return simpan("perg_luwes", f, (-.08, -.08, .10), (.08, .08, .38), .0070)      # the bare wrist belongs to the forearm, so a bent hand never comes out of the cuff
def telanjang(): f = lambda p: smin(_tabung(p * A(1, 1, 1), (0, .05, .13, .22, .29, .33), (.060, .067, .063, .052, .046, .046), -.02, .33, 1.06), ell(p, (0, .036, .002), (.032, .034, .036)), .014); return simpan("ltlj_luwes", f, (-.12, -.12, -.12), (.12, .12, .40), .0084)
def siku(): f = lambda p: _tabung(p, (.16, .24, .33), (.074, .069, .062), .16, .33); return simpan("siku_luwes", f, (-.12, -.12, .04), (.12, .12, .42), .0090)
# ---------------------------------------------------------------- soft tracks
def ke_q(R):
    m = np.asarray(R, float); t = np.trace(m)
    if t > 0: s = math.sqrt(t + 1) * 2; q = (s / 4, (m[2, 1] - m[1, 2]) / s, (m[0, 2] - m[2, 0]) / s, (m[1, 0] - m[0, 1]) / s)
    else: i = int(np.argmax(np.diag(m))); j, k = (i + 1) % 3, (i + 2) % 3; s = math.sqrt(max(1e-12, 1 + m[i, i] - m[j, j] - m[k, k])) * 2; q = [0.0] * 4; q[0] = (m[k, j] - m[j, k]) / s; q[i + 1] = s / 4; q[j + 1] = (m[j, i] + m[i, j]) / s; q[k + 1] = (m[k, i] + m[i, k]) / s
    return np.array(q) / np.linalg.norm(q)
def ke_R(q): w, x, y, z = q / np.linalg.norm(q); return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)], [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])
def jejak(n, q, t):
    """(wrist, turn, shape a, shape b, step) from the soft track, None where there is none"""
    L = TR.get((n, q))
    if L is None: return None
    u = t * 60; i = int(math.floor(u + 1e-6)); j = i + 1
    if i < 0 or i >= len(L[0]) or not L[3][i, 0]: return None
    f = min(1, max(0, u - i)); j = j if j < len(L[0]) and L[3][j, 0] == L[3][i, 0] else i; k = i if f < .5 else j; return L[0][i] * (1 - f) + L[0][j] * f, L[1][i] * (1 - f) + L[1][j] * f, *L[2][k]
def siap(K, folder):
    """before the people are built"""
    global MESH, GARIS; MESH, GARIS = K.mesh, K.garis; C = K.Orang; p = folder + "/luwes.npz"
    if os.path.exists(p) and not os.environ.get("TANPA_LUWES"):
        z = np.load(p, allow_pickle=False); NMP = [str(x) for x in z["nama"]]
        for k in z.files:
            if k.startswith("pos_"): n, q = k[4:].rsplit("_", 1); s = z["bt_" + k[4:]]; TR[n, q] = (z[k], z["rot_" + k[4:]], [(NMP[a], NMP[b], int(c)) for a, b, c in s], z["ada_" + k[4:]][:, None])
    B.tangan = lambda pose="santai", besar=1.0: bentuk(titik(pose), besar)
    B.lengan_atas, B.lengan_bawah = lengan_atas, lengan_bawah; import baju29 as B9, baju30 as B30; B9.lengan_atas, B9.lengan_bawah, B9.manset = atas_rapi, bawah_rapi, manset9; B30.lengantelanjang, B30.siku = telanjang, siku
    INIT = C.__init__
    def init(s, nama, g, k=1.0, muka=("fokus",), tangan=("santai",), **kw):
        INIT(s, nama, g, k, muka, tangan if g.get("diam") else tangan[:1], **kw)
        for q in "lr": s.lb[q] = s.lb[q] + s.dua(*pergelangan(), s.tg[q][tangan[0]][0].data.materials[0], "perg", None, s.k * s.bt * .9)
        if g.get("diam"): return
        s.tgn = {}
        for q in "lr":
            a = s.tg[q][tangan[0]]; KT[0] = KT[0] or a[0].data.materials[0]; s.tgn[q] = a[:2]
            for x in a: x.warna = [x.data.materials[0].name]
            s.tg[q] = {p: a for p in tangan}
        for q in "lr":
            nomor(s, tangan[0]); k_ = (s.bt, s.tb)
            for x, L in zip(s.tgn[q], DAFTAR[k_]): x.flip = L
            pakai(s, q, nomor(s, tangan[0]))
    P0 = C.pose
    def pose0(o, hip, **k): P0(o, hip, **k); return lengan(o)
    C.__init__, C.pose, C.pose_asli = init, pose0, P0
def lengan(o):
    """sleeves keep their roll: they follow the plane through shoulder and hand, never spin"""
    for q, sg in (("l", -1), ("r", 1)):
        S, E = o.la[q][0]._w[:3, 3].copy(), o.lb[q][0]._w[:3, 3].copy(); Tt = np.asarray(getattr(o, "h" + q), float); u = Tt - S; m = np.cross(u, o.Rb @ A(sg * .75, .45, -.75)); m = m / (np.linalg.norm(m) + 1e-9)
        for L, a, b in ((o.la[q], S, E), (o.lb[q], E, Tt)): o.set(L, o.sumbu(b - a, np.cross(m, b - a)), a)
def pasang(K):
    """after aman.pasang"""
    import aman; C = K.Orang; POSE = C.pose
    def pose(o, hip, **k):
        if not hasattr(o, "tgn"): POSE(o, hip, **k); return lengan(o)
        J = {q: jejak(o.n, q, aman.T) for q in "lr"} if REKAM is None else {}
        for q in "lr":
            if J.get(q): k[q] = tuple(J[q][0] - aman.geser(o.n, q, aman.T))      # the shift is already in the track
        POSE(o, hip, **k); lengan(o)
        for q, sg in (("l", -1), ("r", 1)):
            Tt = np.asarray(getattr(o, "h" + q), float)
            x = o.tgn[q][0]; mir = np.diag([-1., 1, 1]) if sg == 1 else np.eye(3); Rt = x._w[:3, :3] / o.k @ mir; nm = k.get(q + "p", "santai"); nm = nm if nm in o.tg[q] else next(iter(o.tg[q]))
            if REKAM is not None: REKAM[o.n, q] = (Tt.copy(), ke_q(Rt), nm)
            if J.get(q): _, qt, a, b, i = J[q]; o.set(o.tgn[q], ke_R(np.asarray(qt)) @ mir, Tt); pakai(o, q, nomor(o, a, b, i))
            else: pakai(o, q, nomor(o, nm))
    C.pose = pose
