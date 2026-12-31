"""Bundles of money that look like paper: every bundle is a stack with page edges, bent notes, a tight paper band; the note is our own play-money print.
python3 uang3d.py  builds assets/uang/u_d.jpg _n.jpg _r.jpg and note.png.  In a set: bahan(nyata), satu(M, mat, x, y, z, a, k, r), tumpuk(...) -> heap without bundles cutting into each other."""
import numpy as np, os
from math import pi, sin, cos
D_ = "D:/stick3d/cartoon-kit/rick-match/assets/uang/"; HX, HY, HB = .27, .118, .088      # half length, half width, height of one bundle
NOTE, SISI, PITA = (0, .56, 1, 1), (0, .30, 1, .54), (0, 0, 1, .28)      # u0 v0 u1 v1 in the picture (v up)
def buat():
    import cv2; from PIL import Image, ImageDraw, ImageFont
    os.makedirs(D_, exist_ok=True); W, H = 2048, 2048; r = np.random.default_rng(4); w, h = 2048, 900; S = 2
    im = Image.new("L", (w * S, h * S), 0); d = ImageDraw.Draw(im); F = lambda s, f="georgiab.ttf": ImageFont.truetype("C:/Windows/Fonts/" + f, s * S)      # ink: 255 = full ink
    def kur(P, t, v): d.line([(x * S, y * S) for x, y in P], fill=v, width=t)
    x = np.linspace(70, w - 70, 700)
    for k in range(46): p = k / 46 * 2 * pi; kur(np.c_[x, h / 2 + 330 * np.sin(x / 236 + p) * np.cos(x / 700 + p * .5)], 2, 46)      # fine wave net
    for i in range(3): m = 30 + i * 17; d.rectangle([m * S, m * S, (w - m) * S, (h - m) * S], outline=(235, 120, 200)[i], width=(12, 3, 5)[i] * S)
    e = np.linspace(0, 2 * pi, 900)
    for a, b in np.c_[np.arange(100, w - 80, 46), np.arange(100, w - 80, 46)]: [d.ellipse([(a - 14) * S, (y - 14) * S, (a + 14) * S, (y + 14) * S], outline=150, width=S * 2) for y in (56, h - 56)]
    def roset(cx, cy, R1, R2, n, v): [kur(np.c_[cx + (R1 + (R2 - R1) * (.5 + .5 * np.sin(n * e + f))) * np.cos(e), cy + (R1 + (R2 - R1) * (.5 + .5 * np.sin(n * e + f))) * np.sin(e)], 3, v) for f in np.linspace(0, 2 * pi, 9)[:-1]]
    roset(430, h / 2, 90, 215, 14, 120); roset(w - 430, h / 2, 90, 215, 14, 120)
    for cx in (430, w - 430): d.ellipse([(cx - 128) * S, (h / 2 - 128) * S, (cx + 128) * S, (h / 2 + 128) * S], fill=215); d.text((cx * S, h / 2 * S), "100", font=F(124), fill=8, anchor="mm")
    cx, cy = w / 2, h / 2; d.ellipse([(cx - 285) * S, (cy - 350) * S, (cx + 285) * S, (cy + 350) * S], fill=0, outline=240, width=12 * S); d.ellipse([(cx - 262) * S, (cy - 327) * S, (cx + 262) * S, (cy + 327) * S], outline=150, width=3 * S)
    yy, xx = np.mgrid[0:h * S, 0:w * S].astype(np.float32) / S; A = np.array(im).astype(np.float32); el = ((xx - cx) / 255) ** 2 + ((yy - cy) / 320) ** 2 < 1      # engraved portrait of a bean head in a hat
    hd = ((xx - cx) / 128) ** 2 + ((yy - cy + 20) / 150) ** 2; bd = (((xx - cx) / 215) ** 2 + ((yy - cy - 330) / 175) ** 2 < 1) & el; hat = (abs(xx - cx) < 118) & (yy < cy - 90) & (yy > cy - 255) | (abs(xx - cx) < 178) & (abs(yy - cy + 92) < 13); ln = lambda f, a, k: ((np.sin((xx * cos(a) + yy * sin(a)) * f) * .5 + .5) < k)
    A = np.where(el & ~(hd < 1) & ~bd & ~hat & ln(.55, 0, .34), 150, A); A = np.where((hd < 1) & el, np.where(ln(.6, .9, np.clip((xx - cx) / 300 + .10, 0, .6)) | (hd > .95), 200, 0), A); A = np.where(bd, np.where(ln(.62, -.8, .66), 225, 40), A); A = np.where(hat & el, np.where(ln(.7, 1.57, .85), 238, 90), A)
    im = Image.fromarray(A.clip(0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    for s in (-1, 1): d.ellipse([(cx + s * 48 - 13) * S, (cy - 38) * S, (cx + s * 48 + 13) * S, (cy - 6) * S], fill=245)
    d.arc([(cx - 50) * S, (cy + 10) * S, (cx + 50) * S, (cy + 80) * S], 20, 160, fill=235, width=7 * S)
    for a, b, k in ((178, 160, "lm"), (w - 178, 160, "rm"), (178, h - 160, "lm"), (w - 178, h - 160, "rm")): d.text(((a - (55 if k == "lm" else -55)) * S, b * S), "100", font=F(116), fill=240, anchor=k)
    d.text((w * .345 * S, 168 * S), "BANK", font=F(58), fill=215, anchor="mm"); d.text((w * .655 * S, 168 * S), "NOTE", font=F(58), fill=215, anchor="mm"); d.text((w * .345 * S, (h - 160) * S), "ONE", font=F(56), fill=215, anchor="mm"); d.text((w * .655 * S, (h - 160) * S), "HUNDRED", font=F(50), fill=215, anchor="mm")
    ink = np.array(im.resize((w, h), 1)).astype(np.float32) / 255; paper = np.array([176, 203, 196.]); inkc = np.array([54, 72, 44.])      # BGR: grey green paper, dark green ink
    n = lambda s, a=1.: (lambda q: a * q / q.std())(cv2.GaussianBlur(r.normal(0, 1, (H, W)).astype(np.float32), (0, 0), s)); cre = n(70); fib = n(1.0)
    C = np.zeros((H, W, 3), np.float32); hh = np.zeros((H, W), np.float32); y0 = int(H * (1 - NOTE[3])); y1 = int(H * (1 - NOTE[1])); nt = paper * (1 - ink[..., None]) + inkc * ink[..., None]; tint = np.exp(-((np.arange(w) / w - .5) / .30) ** 2)[None, :, None]; nt = nt * (1 + .05 * tint)
    C[y0:y1] = cv2.resize(nt, (W, y1 - y0), interpolation=3); hh[y0:y1] = cv2.resize(ink, (W, y1 - y0), interpolation=3) * 1.1
    a, b = int(H * (1 - SISI[3])), int(H * (1 - SISI[1])); m = b - a      # cut edge of a hundred sheets: thin wavy lines, some dark gaps, green rim colour of the print
    yy, xx = np.mgrid[0:m, 0:W].astype(np.float32); wv = n(120)[:m] * 1.6; row = r.uniform(.70, 1.06, 700).astype(np.float32); row[r.random(700) < .13] *= .55; q = np.clip((yy + wv + 60) / 5.2, 0, 698); i = q.astype(int); fr = q - i; g = row[i] * np.where(fr < .22, .74, 1); g *= 1 + .05 * n(8)[:m]; C[a:b] = np.array([168, 196, 190.]) * g[..., None]; C[a:b] *= np.where(row[i] > .98, 1.06, 1)[..., None]; hh[a:b] = g * 3.2
    a, b = int(H * (1 - PITA[3])), H; C[a:b] = np.array([196, 222, 232.]); s = Image.new("RGB", (W, b - a), (232, 222, 196)); d = ImageDraw.Draw(s); d.rectangle([0, 40, W, 128], fill=(186, 122, 34)); d.rectangle([0, b - a - 128, W, b - a - 40], fill=(186, 122, 34)); [d.text((x, (b - a) / 2), "$10,000", font=ImageFont.truetype("C:/Windows/Fonts/ariblk.ttf", 150), fill=(120, 70, 16), anchor="mm") for x in (512, 1536)]; C[a:b] = np.array(s)[..., ::-1]
    C *= (1 + .035 * cre + .022 * fib)[..., None]; hh += .5 * n(26) + .16 * fib; gx, gy = np.gradient(cv2.GaussianBlur(hh, (0, 0), .8))[::-1]; N = np.dstack([gy * 1.0, gx * 0 - gx, np.ones_like(gx) * 1.2]); N = np.dstack([-gx, gy, np.ones_like(gx) * 1.2]); N /= np.linalg.norm(N, axis=2, keepdims=True)
    cv2.imwrite(D_ + "u_d.jpg", C.clip(0, 255).astype(np.uint8), [1, 93]); cv2.imwrite(D_ + "u_n.jpg", ((N * .5 + .5) * 255).astype(np.uint8)[..., ::-1], [1, 93]); cv2.imwrite(D_ + "u_r.jpg", np.full((256, 256), 200, np.uint8)); cv2.imwrite(D_ + "note.png", C[y0:y1].clip(0, 255).astype(np.uint8))
def bahan(nyata): return nyata.fotouv("uang3d", D_ + "u_d.jpg", D_ + "u_r.jpg", 0, D_ + "u_n.jpg", (1, 1, 1))
def _tb(M, P, F, m, U, **q): M.add(P, F, m, [U[i] for f in F for i in f], **q)      # pictures per point -> per corner
def _uv(B, u, v): return (B[0] + (B[2] - B[0]) * u, B[1] + (B[3] - B[1]) * v)
def satu(M, m, x, y, z, a, k=1.0, r=None, rata=False, polos=False):
    """one bundle, its foot at z; r: random.Random; rata: flat top (someone stands on it)"""
    c, s = cos(a), sin(a); f = lambda u, v, w: (x + (u * c - v * s) * k, y + (u * s + v * c) * k, z + w * k); X = np.linspace(-1, 1, 13); NY = 5; Yv = np.linspace(-1, 1, NY); NL = 5; amp = 0 if rata else 1; q = [r.uniform(-1, 1) for _ in range(8)]; u1, v1 = r.choice((0, 1)), r.choice((0, 1))
    top = lambda u, v: HB * (.90 + .10 * min(1, abs(u) / .55) ** 1.5) + amp * (.007 * max(0, abs(u) - .55) / .45 * (q[0] if u < 0 else q[1]) + .006 * max(0, abs(u) - .5) * (v * q[2]))
    P = [f(u * HX, v * HY, top(u, v)) for v in Yv for u in X]; F = [(j * 13 + i, j * 13 + i + 1, (j + 1) * 13 + i + 1, (j + 1) * 13 + i) for j in range(NY - 1) for i in range(12)]; fu = lambda u, v: _uv(NOTE, .012 + .976 * (1 - u if u1 else u), .02 + .96 * (1 - v if u1 else v)); _tb(M, P, F, m, [fu((u + 1) / 2, (v + 1) / 2) for v in Yv for u in X], smooth=True)
    R = [(u, -1) for u in X] + [(1, v) for v in Yv[1:]] + [(u, 1) for u in X[::-1][1:]] + [(-1, v) for v in Yv[::-1][1:]]; n = len(R); L_ = np.cumsum([0] + [np.hypot((R[i + 1][0] - R[i][0]) * HX, (R[i + 1][1] - R[i][1]) * HY) for i in range(n - 1)]) / .56      # page edges: rows pushed in and out a little
    P, U = [], []
    for j in range(NL + 1):
        t = j / NL; dx, dy, g = (0, 0, 0) if j == NL else (r.uniform(-.005, .005), r.uniform(-.0035, .0035), r.uniform(-.004, .001))
        for i, (u, v) in enumerate(R): P.append(f(u * (HX + g) + dx * (1 - (abs(u) < .3)), v * (HY + g) + dy * (abs(u) > .3), top(u, v) * t)); U.append(_uv(SISI, L_[i], .03 + .94 * t))
    _tb(M, P, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(NL) for i in range(n - 1)], m, U)
    b, e = .050, .0032; hy, ht = HY + e, top(0, 0) + e; G = [(-hy, 0), (-hy, ht - .008), (-hy + .008, ht), (hy - .008, ht), (hy, ht - .008), (hy, 0)]; l = np.cumsum([0] + [np.hypot(G[i + 1][0] - G[i][0], G[i + 1][1] - G[i][1]) for i in range(5)]); off, wd = (.43, .14) if polos else (r.uniform(0, .4), .6)      # paper band, tight around the middle
    P = [f(sx * b, v, w) for sx in (-1, 1) for v, w in G]; U = [_uv(PITA, off + wd * l[i] / l[-1], .02 + .96 * (sx < 0)) for sx in (-1, 1) for i in range(6)]; _tb(M, P, [(i + 6, i + 7, i + 1, i) for i in range(5)][::1], m, U); [_tb(M, [f(sx * b, v, w) for v, w in G] + [f(sx * b, v * .96, w - .006 if w > 0 else 0) for v, w in G], [((i, i + 1, i + 7, i + 6) if sx < 0 else (i + 6, i + 7, i + 1, i)) for i in range(5)], m, [_uv(PITA, .3, .5)] * 12) for sx in (-1, 1)]
def _potong(A, B):
    """do two turned rectangles (x, y, angle, half length, half width) overlap?"""
    for p, q in ((A, B), (B, A)):
        for t in (p[2], p[2] + pi / 2):
            n = np.array([cos(t), sin(t)]); h = lambda o: o[3] * abs(cos(o[2] - t)) + o[4] * abs(sin(o[2] - t))
            if abs(n @ (np.array(p[:2]) - np.array(q[:2]))) > h(p) + h(q): return False
    return True
def tumpuk(M, m, rx, ry, nl, k, r, atas=(0, 0)):
    """heap in layers: half size (rx, ry) at the foot, atas at the top; bundles never cut into each other, each rests on the layer below. Returns the height of the top."""
    lx, ly = 2 * HX * k * 1.03, 2 * HY * k * 1.07; T = HB * k
    for j in range(nl):
        u = j / max(1, nl - 1); ax, ay = rx + (atas[0] - rx) * u, ry + (atas[1] - ry) * u; nx, ny = max(1, round(2 * ax / lx)), max(1, round(2 * ay / ly)); L = []; last = j == nl - 1 and atas != (0, 0)
        C = [((i - (nx - 1) / 2) * lx + (.25 * lx if ii % 2 and nx > 1 and not last else 0) * (-1) ** j, (ii - (ny - 1) / 2) * ly) for ii in range(ny) for i in range(nx)]
        if not last and nx > 2: C = [p for p in C if (abs(p[0]) / (ax + .10)) ** 3.2 + (abs(p[1]) / (ay + .10)) ** 3.2 < 1.25]
        for x, y in C:
            for s in (1, .7, .45, .25, .1, 0):
                g = .35 if last else 1; o = (x + r.uniform(-.05, .05) * s * g, y + r.uniform(-.03, .03) * s * g, r.uniform(-.30, .30) * s * g, HX * k, HY * k)
                if not any(_potong(o, b) for b in L) and not any(_potong(o, (p[0], p[1], 0, HX * k * .98, HY * k * .98)) for p in C if p[1] * 1e3 + p[0] > y * 1e3 + x): break
            L.append(o); satu(M, m, o[0], o[1], j * T, o[2], k, r, last)
    return nl * T
if __name__ == "__main__": buat()
