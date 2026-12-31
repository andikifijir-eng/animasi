"""props with the shape of the real thing (user, 29 Dec 2026: look up the object first). Run with exec() after tempat31/benda31/tempat32/benda32; replaces their simpler versions.
real sizes used: carved gilt frame = raised outer edge, hollow, flat frieze, fine inner edge, leaf carving at corners and middles; A-frame easel = flat beech bars, mast with top clamp, ledge with lip, wing nuts;
phone 71 x 147 x 8 mm with rounded corners, bezel, camera island; drink can 66 x 122 mm, neck 54 mm, rolled rim, pull tab; gavel = turned barrel with grooves, handle with swelling. Window views: Poly Haven panoramas (CC0)."""
import numpy as _np
emas31 = lambda: foto("emas31", "lk_kuningan", .7, (1.25, .92, .46), .5, .06, sat=.9)
def figura31(M, w, h, png, cx, z, T=None):
    g = emas31(); M = T or M; PR = _np.array([(0, .030), (.004, .040), (.010, .042), (.016, .036), (.020, .034), (.026, .040), (.040, .046), (.060, .050), (.080, .050), (.094, .048), (.100, .058), (.108, .078), (.116, .096), (.126, .106), (.136, .106), (.144, .098), (.150, .080), (.152, .040), (.152, .0)])
    o = _np.concatenate([_np.linspace(0, .024, 6), _np.linspace(.028, .096, 13), _np.linspace(.100, .152, 11), [.152]]); d = _np.interp(o, PR[:, 0], PR[:, 1]); d[-1] = 0
    for L, C in (((w, h), 0), ((w, h), 2), ((h, w), 1), ((h, w), 3)):
        n = int(L[0] / .014) + 24; u = _np.linspace(-1, 1, n); a = u[:, None] * (L[0] / 2 + o[None]); q = L[0] / 2 + o[None] - _np.abs(a); r = o[None]; t = (r - .062) / .036
        k = _np.exp(-(q / .17) ** 4) + _np.exp(-(a / .15) ** 4); s = _np.where(q < .25, q, a); daun_ = _np.cos(46 * _np.abs(s) + 1.5 * t * _np.sign(t) * 2.2) * _np.cos(1.35 * t) + .45 * _np.cos(92 * _np.abs(s) + 4 * _np.abs(t)); y = d[None] + .0105 * k * daun_ * _np.clip(1 - t * t, 0, 1)
        y = y + .0022 * _np.cos(a * 2 * _np.pi / .021) * _np.exp(-((r - .012) / .006) ** 2) + .0040 * _np.cos(a * 2 * _np.pi / .055 + 60 * (r - .125)) * _np.exp(-((r - .128) / .012) ** 2)
        b = L[1] / 2 + r + 0 * a; X, Z = ((a, b), (b, -a), (-a, -b), (-b, a))[C]; V_ = _np.stack([cx + X, -y, z + h / 2 + Z], -1).reshape(-1, 3); m = len(o); i, j = _np.meshgrid(_np.arange(n - 1), _np.arange(m - 1), indexing="ij"); i = i.ravel() * m + j.ravel(); M.add(V_, _np.stack([i, i + m, i + m + 1, i + 1], 1), g, smooth=True)
    pq(M, cx - w / 2 - .002, cx + w / 2 + .002, z - .002, z + h + .002, -.026, pm(png, .5, .10)); block(M, cx - w / 2 - .10, cx + w / 2 + .10, -.022, 0, z - .10, z + h + .10, wag31())
def _bilah(M, p, q, a, b, m, atas=(1, 0, 0)):
    """flat wooden bar from p to q, a wide (along atas), b thick, edges slightly broken"""
    p, q = _np.array(p, float), _np.array(q, float); w = q - p; w /= _np.linalg.norm(w); u = _np.array(atas, float); u = u - w * (u @ w); u /= _np.linalg.norm(u); v = _np.cross(w, u); c = min(a, b) * .16; R = [(sx * (a / 2 - (c if k else 0)), sy * (b / 2 - (0 if k else c))) for sx, sy, k in ((1, -1, 0), (1, 1, 0), (1, 1, 1), (-1, 1, 1), (-1, 1, 0), (-1, -1, 0), (-1, -1, 1), (1, -1, 1))]
    V_ = [e + u * x + v * y for e in (p, q) for x, y in R]; M.add(V_, [(i, (i + 1) % 8, (i + 1) % 8 + 8, i + 8) for i in range(8)], m); M.add(V_, [(0, 7, 6, 5), (0, 5, 4, 1), (1, 4, 3, 2), (8, 13, 14, 15), (8, 9, 12, 13), (9, 10, 11, 12)], m)
def kuda31(name="kuda31"):
    M = Mesh(); k = foto("kd31c", "oak_veneer_01", .9, (.86, .62, .40), .35, .02, sat=.8); e = foto("kn_mur", "lk_kuningan", .3, (1.1, .86, .5), .3, -.05)
    for s in (-1, 1): _bilah(M, (s * .50, -.075, .0), (s * .085, .105, 2.42), .062, .030, k)
    _bilah(M, (0, .85, 0), (0, .145, 2.30), .062, .030, k); _bilah(M, (0, .055, .62), (0, .115, 2.70), .070, .034, k); _bilah(M, (-.40, -.02, .62), (.40, -.02, .62), .034, .060, k, (0, 1, 0)); _bilah(M, (-.17, .088, 1.98), (.17, .088, 1.98), .032, .060, k, (0, 1, 0))
    block(M, -.50, .50, -.165, .045, .948, .980, k); block(M, -.50, .50, -.185, -.165, .940, 1.005, k); block(M, -.075, .075, -.03, .075, .86, .948, k); block(M, -.11, .11, -.085, .10, 2.375, 2.415, k); block(M, -.045, .045, .03, .125, 2.33, 2.46, k); block(M, -.11, .11, -.10, -.085, 2.35, 2.415, k)
    for x, y, z in ((0, -.045, .905), (0, .02, 2.395), (-.41, -.055, .62), (.41, -.055, .62)): seg(M, (x, y + .03, z), (x, y - .035, z), .009, e, 10); [seg(M, (x, y - .03, z), (x + q * .030, y - .042, z + .012), .008, e, 8) for q in (-1, 1)]
    return M.done(name)
def _papan(M, w, h, r, y0, y1, m, c=.0025, n=8):
    """slab with rounded corners standing in the xz plane, front to -y"""
    A_n = _np.linspace(0, _np.pi / 2, n); L = lambda k: _np.array([(sx * (w / 2 - r) + (r - k) * _np.cos(a + o), sz * (h / 2 - r) + (r - k) * _np.sin(a + o)) for sx, sz, o in ((1, 1, 0), (-1, 1, _np.pi / 2), (-1, -1, _np.pi), (1, -1, 1.5 * _np.pi)) for a in A_n]); N_ = 4 * n; V_ = []
    for k, y in ((c, y0), (0, y0 + c), (0, y1 - c), (c, y1)): V_ += [(x, y, z) for x, z in L(k)]
    M.add(V_, [(i + N_ * j, (i + 1) % N_ + N_ * j, (i + 1) % N_ + N_ * (j + 1), i + N_ * (j + 1)) for j in range(3) for i in range(N_)], m, smooth=True)
    for q, y, s in ((0, y0, 1), (3, y1, -1)): P = V_[q * N_:(q + 1) * N_] + [(0, y, 0)]; M.add(P, [(i, (i + 1) % N_, N_, N_)[::s] if 0 else ((N_, i, (i + 1) % N_, (i + 1) % N_) if s < 0 else (N_, (i + 1) % N_, i, i)) for i in range(N_)], m)
def ponsel31(name="hp31"):
    M = Mesh(); b = fl("hpb31b", (.028, .030, .036), .32, .5, .7); g = fl("hpr31", (.42, .42, .44), .28, .9, .7); _papan(M, .1130, .2320, .0170, -.0060, .0062, g); _papan(M, .1110, .2300, .0162, -.0072, -.0052, b, .001); _papan(M, .1110, .2300, .0162, .0056, .0070, b, .001); pq(M, -.0505, .0505, -.110, .110, -.0075, nyl("hpl31", (.50, .70, .86), .9)); _papan(M, .022, .005, .0024, -.0082, -.0076, b, .0004)
    T = Tilt(M, matr((-.026, 0, .086), 0, 0, 0)); _papan(T, .046, .046, .011, .0066, .0108, g, .001)
    for x, z in ((-.011, .011), (.011, .011), (-.011, -.011)): M.tube([(0, -.0106), (.0085, -.0106), (.0090, -.0128), (0, -.0130)], b, (-.026 + x, 0, .086 + z), 20, axis="y")
    block(M, .0562, .0578, -.0022, .0022, .020, .048, g); [block(M, -.0578, -.0562, -.0022, .0022, z, z + .018, g) for z in (.030, .054)]; return M.done(name)
def palu31(name="palu31"):
    M = Mesh(); k = wal31(); P = [(0, .132), (.034, .131), (.050, .126), (.057, .116), (.058, .100), (.054, .092), (.050, .088), (.056, .082), (.060, .070), (.061, .040), (.056, .032), (.056, .026), (.061, .020), (.062, .0)]; M.tube([(r, -x) for r, x in P] + [(r, x) for r, x in P[::-1][1:]], k, (0, 0, 0), 32, axis="x"); [M.tube([(.0568, a - .003), (.0580, a), (.0568, a + .003)], emas31(), (0, 0, 0), 32, axis="x") for a in (-.029, .029)]
    M.tube([(0, -.385), (.014, -.384), (.020, -.374), (.021, -.355), (.017, -.335), (.014, -.325), (.018, -.300), (.0205, -.250), (.019, -.190), (.0145, -.130), (.012, -.090), (.015, -.075), (.012, -.062), (.011, 0)], k, (0, 0, 0), 22, axis="y"); return M.done(name)
def _labelkaleng():
    """printed sleeve of the can: own drawing, no brand"""
    from PIL import Image, ImageDraw, ImageFont
    for n, a, b, t in (("kl_m", (176, 22, 26), (120, 8, 14), "COLA"), ("kl_b", (14, 92, 110), (6, 50, 66), "SODA")):
        p = HERE + "/art/%s.png" % n
        if os.path.exists(p): continue
        W_, H_ = 1200, 620; I = Image.new("RGB", (W_, H_), a); D = ImageDraw.Draw(I)
        for x in range(-H_, W_, 300): D.polygon([(x, H_), (x + 90, H_), (x + 90 + H_, 0), (x + H_, 0)], fill=b)
        for c in (300, 900): f = ImageFont.truetype("arialbi.ttf", 150); D.ellipse((c - 215, 170, c + 215, 450), fill=(236, 232, 222)); q = D.textlength(t, font=f); D.text((c - q / 2, 222), t, font=f, fill=a)
        f = ImageFont.truetype("arial.ttf", 20)
        for c in (20, 620): [D.text((c, 180 + 26 * i), s, font=f, fill=(232, 228, 220)) for i, s in enumerate(("Serve cold", "355 ml", "Sparkling", "drink"))]; D.rectangle((c, 470, c + 90, 540), fill=(240, 238, 232)); [D.rectangle((c + 6 + i * 5, 474, c + 8 + i * 5 + (i % 3 == 0), 532), fill=(20, 20, 22)) for i in range(16)]
        D.rectangle((0, 0, W_, 14), fill=(200, 200, 204)); D.rectangle((0, H_ - 14, W_, H_), fill=(200, 200, 204)); I.save(p)
def kaleng(M, x, y, z, c, rebah=0):
    _labelkaleng(); al = foto("alkl", "lk_logam", .4, (.80, .81, .84), .2, -.10); T = Tilt(M, matr((x, y, z), 0, 0, (x * 37 + y * 11) % 6.28)) if not rebah else Tilt(M, matr((x, y, z + .047), pi / 2, 0, rebah)); n = 40; th = _np.linspace(0, 2 * _np.pi, n + 1); P = [(.0400, .0085), (.0445, .0115), (.0464, .0170), (.0466, .024), (.0466, .140), (.0462, .1450), (.0440, .1515), (.0405, .1575)]
    T.add([(r * _np.sin(a), -r * _np.cos(a), h) for r, h in P for a in th], [(i + (n + 1) * j, i + 1 + (n + 1) * j, i + 1 + (n + 1) * (j + 1), i + (n + 1) * (j + 1)) for j in range(len(P) - 1) for i in range(n)], pm("kl_m" if c[0] > c[2] else "kl_b", .24, .04, .7), [uv for j in range(len(P) - 1) for i in range(n) for uv in ((i / n, P[j][1] / .16), ((i + 1) / n, P[j][1] / .16), ((i + 1) / n, P[j + 1][1] / .16), (i / n, P[j + 1][1] / .16))], smooth=True)
    T.tube([(0, .010), (.026, .006), (.034, .0), (.037, .001), (.0405, .0088)], al, (0, 0, 0), 36); T.tube([(.0405, .1570), (.0385, .1605), (.0392, .1640), (.0384, .1655), (.0370, .1645), (.0362, .1590), (.0335, .1575), (0, .1580)], al, (0, 0, 0), 36); T.tube([(0, .1580), (.0045, .1582), (.0045, .1605), (0, .1608)], al, (0, 0, 0), 12); torus_z(T, .0085, .0016, al, (0, .0105, .1602), 18, 6); block(T, -.006, .006, -.012, .004, .1596, .1608, al); T.tube([(0, .1581), (.0105, .1581), (.0105, .1583), (0, .1583)], fl("lbkl", (.02, .02, .02), .8), (0, -.0185, 0), 16)
def rakserver32(M, x, y, rz, sd=1):
    """19 inch cabinet: perforated steel fronts of different height, handles, small lamps, patch cables that hang in soft bows beside the units"""
    T = Tilt(M, matr((x, y, 0), 0, 0, rz)); r = random.Random(sd); g = foto("sv32b", "lk_logam", .9, (.075, .078, .088), .25, .12, sat=.2); block(T, -.42, -.375, -.05, .80, 0, 2.75, g); block(T, .375, .42, -.05, .80, 0, 2.75, g); block(T, -.42, .42, .06, .80, 0, 2.75, g); block(T, -.42, .42, -.05, .80, 2.69, 2.75, g); block(T, -.42, .42, -.05, .80, 0, .09, g); C = [nyl("sl32%d" % i, c, 1.7) for i, c in enumerate(((.10, .9, .35), (.12, .5, 1), (1, .55, .08)))]
    z = .11; j = 0; al = foto("svh", "lk_logam", .4, (.50, .51, .54), .2, -.05); F_ = [foto("svp32%d" % i, "lk_logam", .6, c, .25, .10, sat=.2) for i, c in enumerate(((.16, .165, .185), (.10, .105, .115), (.24, .245, .26)))]; gl = fl("svl", (.012, .012, .014), .9)
    while z < 2.60:
        h = .056 * r.choice((1, 2, 2, 4)); h = min(h, 2.67 - z); f = F_[r.randrange(3)]; block(T, -.370, .370, -.028, .06, z, z + h - .004, f); m = max(1, round(h / .056))
        for s in (-1, 1): seg(T, (s * .352, -.052, z + .010), (s * .352, -.052, z + h - .014), .006, al, 8); [seg(T, (s * .352, -.026, z + q), (s * .352, -.052, z + q), .006, al, 8) for q in (.010, h - .014)]
        for i in range(m):
            zz = z + .056 * i
            if j % 3 == 1: [block(T, a, a + .060, -.0325, -.028, zz + .008, zz + .046, F_[2]) for a in _np.arange(-.32, .20, .066)]; [block(T, a + .006, a + .054, -.0332, -.0325, zz + .013 + .009 * u, zz + .017 + .009 * u, gl) for a in _np.arange(-.32, .20, .066) for u in range(3)]
            else: [block(T, a, a + .009, -.0288, -.028, zz + .010 + .013 * u, zz + .017 + .013 * u, gl) for a in _np.arange(-.31, .16, .014) for u in range(3)]
            [T.ball(.0045, C[r.randrange(3)], (.235 + .018 * u, -.030, zz + .034), 8) for u in range(5) if r.random() < .75]
        z += h; j += 1
    for i in range(7):
        a, za, zb = -.24 + .06 * i, .35 + .33 * i + r.uniform(-.1, .1), 0; zb = za + r.choice((-1, 1)) * r.uniform(.35, .7); zb = min(2.5, max(.25, zb)); m = fl("kb32%d" % (i % 4), ((.05, .16, .42), (.45, .30, .06), (.08, .28, .14), (.30, .30, .32))[i % 4], .55); sx = -.395 if i % 2 else .395; K_ = _np.array([(a, -.028, za), (a, -.075, za - .02), (sx * .75, -.085, za - .05), (sx, -.075, (za + zb) / 2), (sx * .75, -.085, zb - .05), (a + .05, -.075, zb - .02), (a + .05, -.028, zb)]); t = _np.linspace(0, 1, 26); n = len(K_) - 1; from_ = lambda u: sum(math.comb(n, k) * u ** k * (1 - u) ** (n - k) * K_[k] for k in range(n + 1)); Q = [tuple(from_(u)) for u in t]; [seg(T, p, q, .0065, m, 7) for p, q in zip(Q, Q[1:])]
_JD = {}
def _pandang(png, w, h, k):
    """view out of a window: a part of a real panorama, cut to the size of the window, slightly out of focus"""
    import cv2; L = {"kotamalam": [("neuer_zollhof", .02, .36, .56, 1), ("neuer_zollhof", .30, .36, .56, 1), ("modern_buildings_night", .80, .34, .56, 1)], "kampusr": [("garden_nook", .24, .30, .60, 0), ("garden_nook", .82, .30, .60, 0), ("garden_nook", .44, .30, .60, 0)], "jalan": [("urban_street_01", .55, .30, .60, 0), ("urban_street_01", .26, .30, .60, 0), ("wide_street_01", .05, .30, .60, 0)]}[png]
    n, u, a, b, mlm = L[k % len(L)]; f = "jd_%s_%d_%d" % (png, k % len(L), round(100 * w / h)); p = HERE + "/art/" + f + ".png"
    if not os.path.exists(p):
        I = cv2.imread("D:/stick3d/unduh/jendela/%s.jpg" % n); H_, W_ = I.shape[:2]; I = I[int(a * H_):int(b * H_)]; l = min(int(I.shape[0] * w / h), W_); I = _np.roll(I, -int(u * W_), 1)[:, :l]; s = 900 / max(I.shape[:2]); I = cv2.resize(I, None, fx=s, fy=s, interpolation=cv2.INTER_AREA); I = cv2.GaussianBlur(I, (0, 0), 1.6).astype(float); I = I * (.62, .50, .46) if mlm else 255 * (I / 255) ** .92; cv2.imwrite(p, _np.clip(I, 0, 255).astype(_np.uint8))
    return f
if "_jd31" not in globals(): _jd31 = jendela31
def jendela31(M, x, y, rz, w, z0, z1, m, png="kampusr", glow=.62, kisi=4):
    _JD[png] = _JD.get(png, -1) + 1; q = "jalan" if png == "kampusr" and any(s in HERE for s in ("T32",)) else png; return _jd31(M, x, y, rz, w, z0, z1, m, _pandang(q, 2 * w, z1 - z0, _JD[png]), glow * (.9 if png == "kotamalam" else 1), kisi)
# ------------------------------------------------------------------ measured after real ones (searched 29 Dec 2026): reading glass lens 75 of 205 mm, note strap 29 of 156 mm, attache case with corner caps and two latches, flute 235 x 63 mm
def lup31(name="lup31"):
    """reading glass: ribbed brass rim, domed lens, ferrule with a pin, turned handle; pivot stays where the hand holds"""
    M = Mesh(); g, k = em31(), wag31(); [torus(M, .104, r_, g, (0, y_, .24), nu=44, nv=10) for r_, y_ in ((.0085, 0), (.0060, -.008), (.0060, .008))]
    M.tube([(0, -.012), (.05, -.009), (.098, -.001), (.098, .001), (.05, .009), (0, .012)], nyata.bening("klp31", (.80, .90, .94), .16), (0, 0, .24), 40, axis="y", hull=False); M.tube([(.016, .062), (.019, .064), (.019, .076), (.015, .080), (.013, .108), (.017, .112), (.017, .122), (.008, .134), (0, .134)], g, (0, 0, 0), 24); M.ball(.0045, g, (0, -.0145, .094), 8)
    M.tube([(0, -.196), (.010, -.195), (.019, -.186), (.0235, -.165), (.0225, -.130), (.018, -.070), (.0165, -.020), (.0185, .030), (.0205, .050), (.016, .064), (0, .064)], k, (0, 0, 0), 28); return M.done(name)
def gelassampanye31(name):
    """flute: thin foot, drawn stem, long bowl that closes a little at the mouth, bubbles in the wine"""
    M = Mesh(); q = nyata.bening("gsp31", (.88, .92, .92), .30); M.tube([(0, 0), (.054, 0), (.056, .002), (.050, .005), (.020, .010), (.0065, .020), (.0048, .040), (.0046, .100), (.0065, .118), (.016, .132), (.028, .158), (.0365, .200), (.0385, .240), (.0360, .290), (.0335, .312), (.0322, .312), (.0345, .290), (.0370, .240), (.0350, .200), (.026, .160), (.014, .138), (0, .134)], q, (0, 0, 0), 36)
    M.tube([(0, .137), (.013, .141), (.0252, .163), (.0340, .201), (.0358, .240), (.0350, .272), (0, .272)], nyata.bening("spg31", (.94, .72, .26), .66), (0, 0, 0), 30); r = random.Random(sum(map(ord, name))); b = nyata.bening("glb31", (1, .96, .84), .65); [M.ball(r.uniform(.0009, .0019), b, (.024 * r.uniform(-1, 1), .024 * r.uniform(-1, 1), r.uniform(.17, .27)), 5) for _ in range(34)]; return M.done(name)
if "ikat31" in globals():
    _ikat0 = ikat31
    def ikat31(M, a, b, z, png, r, rz=0.0, pita=(.74, .70, .60), balik=False):
        """bundle with a paper strap of real width and its glued seam"""
        _ikat0(M, a, b, z, png, r, rz, pita, balik); T = Tilt(M, matr((a, b, z), 0, 0, rz)); p, q = fl("pt31%.2f" % pita[0], pita, .7), fl("ptb31%.2f" % pita[0], tuple(v * .62 for v in pita), .7); block(T, -.028, .028, -UD / 2 - .0036, UD / 2 + .0036, -.0014, UH + .0026, p); [block(T, s - .0016, s + .0016, -UD / 2 - .0040, UD / 2 + .0040, -.0010, UH + .0030, q) for s in (-.022, .022)]; block(T, -.028, .028, UD / 2 - .040, UD / 2 - .0385, UH + .0024, UH + .0034, q)
    _koper0 = koper31
    def koper31(name="kpr31"):
        """attache case: leather shell, stitched rims, corner caps, two key latches, bracketed handle, hinges, lid stays"""
        o = _koper0(name); M = Mesh(); g = em31(); w, l, h = .54, .36, .17; j = fl("jht31", (.62, .46, .26), .8); T = Tilt(M, matr((0, l, h), rad(-14)))
        for x in (-w, w):
            for y in (-l, l): empuk(M, (x * .985, y * .978, .030), (.040, .040, .036), g, .35, 16, 8); empuk(M, (x * .985, y * .978, h - .020), (.036, .036, .024), g, .35, 16, 8)
        n = 40; [block(M, -w + 2 * w * (i + .2) / n, -w + 2 * w * (i + .75) / n, s * (l + .0008) - .0014, s * (l + .0008) + .0014, z - .0016, z + .0016, j) for i in range(n) for s in (-1, 1) for z in (.014, h - .012)]
        for a in (-.32, .32): block(M, a - .046, a + .046, -l - .018, -l - .013, .070, .158, g); block(M, a - .030, a + .030, -l - .028, -l - .017, .118, .146, g); M.tube([(0, 0), (.0095, 0), (.0095, .004), (.004, .005), (0, .005)], g, (a, -l - .018, .094), 14, axis="y"); [M.ball(.0045, g, (a + s * .038, -l - .018, z), 6) for s in (-1, 1) for z in (.078, .150)]; block(T, a - .040, a + .040, -.112, -.106, 2 * l - .001, 2 * l + .004, g)
        for s in (-1, 1): torus(M, .017, .0045, g, (s * .085, -l - .014, .062), nu=16, nv=8); block(M, s * .085 - .020, s * .085 + .020, -l - .010, -l, .046, .078, g)
        for a in (-.36, 0, .36): seg(M, (a - .05, l + .004, h), (a + .05, l + .004, h), .009, g, 12); block(M, a - .046, a + .046, l, l + .004, h - .045, h - .004, g)
        for s in (-1, 1): seg(M, (s * (w - .034), l - .20, h - .010), (s * (w - .034), l + .012, h + .26), .0045, g, 8)
        x = M.done(name + "b"); L = [o, x]; e = E_(name + "e"); [kid(q, e) for q in L]; e.all = L; return e
