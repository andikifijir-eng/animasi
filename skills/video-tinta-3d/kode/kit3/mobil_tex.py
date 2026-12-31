"""Pictures that are laid on the car body (kit3/mobil3d.py): glass with a dark cabin behind it, lamps, grille, door gaps, handles.
D = colour, P = (roughness, metal, cover: 0 = car paint), G = glow. python3 mobil_tex.py  -> assets/mobil/<type>_{d,p,g}.png"""
import os, sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from mobil3d import JENIS, ATLAS, HL
OUT = "D:/stick3d/cartoon-kit/rick-match/assets/mobil/"; Q = 2; N = 2048
class Papan:
    """one view of the atlas in metres: a runs right, b runs up"""
    def __init__(s, I, reg): s.I, (s.a0, s.a1, s.b0, s.b1), (s.x0, s.y0, s.x1, s.y1) = I, *ATLAS[reg]
    def px(s, p): return [((s.x0 + (a - s.a0) / (s.a1 - s.a0) * (s.x1 - s.x0)) * N * Q, (1 - (s.y0 + (b - s.b0) / (s.b1 - s.b0) * (s.y1 - s.y0))) * N * Q) for a, b in p]
    def k(s): return (s.x1 - s.x0) / (s.a1 - s.a0) * N * Q
    def poly(s, p, d, rough=.3, metal=0, cover=1.0, glow=0, r=0.0):
        """filled shape with round corners of radius r"""
        m = Image.new("L", s.I[0].size, 0); q = s.px(p); ImageDraw.Draw(m).polygon(q, fill=255); w = r * s.k()
        if w > 1:
            x = [a for a, _ in q]; y = [b for _, b in q]; bx = (int(min(x) - 3 * w), int(min(y) - 3 * w), int(max(x) + 3 * w), int(max(y) + 3 * w)); c = m.crop(bx).filter(ImageFilter.GaussianBlur(w * .55)).point(lambda v: max(0, min(255, int((v - 118) * 12)))); m = Image.new("L", s.I[0].size, 0); m.paste(c, bx[:2])
        s.I[0].paste(tuple(int(255 * v) for v in d), None, m); s.I[1].paste((int(255 * rough), int(255 * metal), int(255 * cover)), None, m); s.I[2].paste(int(255 * glow), None, m); return m
    def garis(s, p, w=.010, d=(.015, .015, .018), rough=.8, metal=0, cover=.93):
        z = max(1, int(w * s.k())); q = s.px(p)
        for i, c in ((0, tuple(int(255 * v) for v in d)), (1, (int(255 * rough), int(255 * metal), int(255 * cover)))): ImageDraw.Draw(s.I[i]).line(q, fill=c, width=z, joint="curve")
    def bulat(s, a, b, r, d, **k): t = np.linspace(0, 2 * np.pi, 40, endpoint=False); s.poly([(a + r * np.cos(u), b + r * np.sin(u)) for u in t], d, **k)
def besar(p, k): c = np.mean(p, 0); return [tuple(c + (np.array(q) - c) * (1 + k / (np.linalg.norm(np.array(q) - c) + 1e-6))) for q in p]
def kaca(P, p, r=.05, isi=(), rim=.030, chrome=False):
    """window: rubber (or a bright strip), dark glass, seats seen through it, lighter toward the bottom"""
    if chrome: P.poly(besar(p, rim + .014), (.72, .74, .76), .16, .9, r=r)
    P.poly(besar(p, rim), (.02, .02, .022), .55, r=r); m = P.poly(p, (.030, .040, .046), .04, 0, r=r); D = P.I[0]; g = D.copy(); q = Image.new("L", D.size, 0); d = ImageDraw.Draw(q); [d.polygon(P.px(x), fill=v) for x, v in isi]; q = q.filter(ImageFilter.GaussianBlur(5)); g.paste((64, 62, 58), None, q); a = np.array(p); lo, hi = a[:, 1].min(), a[:, 1].max(); t = Image.new("L", D.size, 0); td = ImageDraw.Draw(t); x0, x1 = a[:, 0].min(), a[:, 0].max(); [td.rectangle([*P.px([(x0, lo + (hi - lo) * (i + 1) / 24)])[0], *P.px([(x1, lo + (hi - lo) * i / 24)])[0]], fill=int(34 * (1 - i / 24))) for i in range(24)]; g.paste((120, 130, 134), None, t); D.paste(g, None, m)
def rrect(a0, a1, b0, b1): return [(a0, b0), (a1, b0), (a1, b1), (a0, b1)]
def lampu(P, p, amber=None, r=.03, on=.55):
    """clear lens: chrome inside, two bright bowls, fine ribs"""
    P.poly(besar(p, .012), (.03, .03, .03), .5, r=r); m = P.poly(p, (.62, .65, .68), .08, .55, r=r); a = np.array(p); x0, x1, y0, y1 = a[:, 0].min(), a[:, 0].max(), a[:, 1].min(), a[:, 1].max(); h = y1 - y0; s = np.sign(x0 + x1) or 1
    for c in ((x0 + x1) / 2 - s * (x1 - x0) * .20,): P.bulat(c, (y0 + y1) / 2, h * .42, (.86, .88, .88), rough=.08, metal=.5, glow=on * .35); P.bulat(c, (y0 + y1) / 2, h * .22, (1, .98, .92), rough=.05, glow=on)
    for u in np.arange(x0 + .02, x1, .022): P.garis([(u, y0 + .012), (u, y1 - .012)], .003, (.45, .48, .50), .1, .4, .55)
    if amber: P.poly(amber, (.86, .34, .04), .12, r=r * .7)
def ekor(P, p, bagi=(.62, .80), r=.03, on=.32):
    a = np.array(p); s = np.sign(a[:, 0].mean()) or 1; x0, x1 = sorted((abs(a[:, 0]).min(), abs(a[:, 0]).max())); y0, y1 = a[:, 1].min(), a[:, 1].max(); P.poly(besar(p, .012), (.02, .02, .02), .5, r=r); P.poly(p, (.52, .015, .012), .10, r=r, glow=on)
    u = lambda t: x0 + (x1 - x0) * t; q = lambda a_, b_, c, d: [(s * a_, c), (s * b_, c), (s * b_, d), (s * a_, d)]; P.poly(q(u(.06), u(.30), y0 + .02, y0 + (y1 - y0) * .5), (.80, .80, .80), .1, .2, r=.012); P.poly(q(u(.34), u(.94), y0 + .02, y0 + (y1 - y0) * .42), (.78, .26, .03), .1, r=.012, glow=on * .3)
    for v in np.arange(y0 + .015, y1, .018): P.garis([(s * x0, v), (s * x1, v)], .003, (.25, .01, .01), .15, 0, .4)
def cermin(I, p, t, f, c):
    """the back of the car is laid on mirrored, so its letters are drawn mirrored"""
    w, h = [int(v) + 8 for v in f.getbbox(t)[2:]]; m = Image.new("L", (w, h)); ImageDraw.Draw(m).text((2, 2), t, font=f, fill=255); I.paste(Image.new(I.mode, (w, h), c), (int(p[0]), int(p[1])), m.transpose(Image.FLIP_LEFT_RIGHT))
def lukis(nama):
    J = JENIS[nama]; I = [Image.new("RGB", (N * Q, N * Q), (120, 120, 120)), Image.new("RGB", (N * Q, N * Q), (60, 90, 0)), Image.new("L", (N * Q, N * Q), 0)]; S, F, B, T = (Papan(I, k) for k in ("sisi", "depan", "belakang", "atas")); blk = (.022, .022, .024)
    zk, w = J["wz"], J["wy"]; zl = J["lampz"]; zb = J["bemper"]; HX = J["lx"]
    # ---- side
    for y in w: S.bulat(y, zk, J["wr"] + .085, (.02, .02, .02), rough=.9)
    S.poly([(-HL, .10), (HL, .10), (HL, J["sil"]), (-HL, J["sil"])], blk, .8)
    if J["strip"]: S.poly(rrect(w[0] + .50, w[1] - .50, *J["strip"]), blk, .6, r=.01); S.poly(rrect(-HL, w[0] - .50, *J["strip"]), blk, .6, r=.01); S.poly(rrect(w[1] + .50, HL, *J["strip"]), blk, .6, r=.01)
    for g in J["celah"]: S.garis(g, .011)
    S.garis([(-HL, zb), (w[0] - .47, zb)], .010); S.garis([(w[1] + .47, J["bemperb"]), (HL, J["bemperb"])], .010)
    for p in J["kacas"]: kaca(S, p, .045, J.get("kursi", ()), chrome=J.get("krom", 0))
    for y, z in J["gagang"]: S.poly(rrect(y - .11, y + .11, z - .035, z + .035), (.02, .02, .02), .5, cover=.75, r=.03); S.poly(rrect(y - .10, y + .10, z - .008, z + .026), (.70, .72, .74) if J.get("krom") else blk, .2, .8 if J.get("krom") else 0, r=.012)
    y0 = J["depany"]; S.poly([(-HL, zl[0] + .01), (y0, zl[0] + .02), (y0 - .04, zl[1] - .01), (-HL, zl[1])], (.62, .65, .68), .08, .5, r=.02); S.poly([(y0 - .13, zl[0] + .02), (y0 - .01, zl[0] + .03), (y0 - .05, zl[1] - .02), (y0 - .15, zl[1] - .015)], (.86, .34, .04), .12, r=.015); ze = J["ekorz"]; y1 = J["belakangy"]; S.poly([(y1, ze[0] + .01), (HL, ze[0]), (HL, ze[1]), (y1 + .03, ze[1] - .01)], (.52, .015, .012), .1, r=.02, glow=.25); S.garis([(J["bbm"] - .08, .86), (J["bbm"] + .08, .86), (J["bbm"] + .08, 1.0), (J["bbm"] - .08, 1.0), (J["bbm"] - .08, .86)], .006)
    # ---- front
    F.poly(rrect(-1.2, 1.2, .10, J["sil"] - .02), blk, .8); F.poly(rrect(-.62, .62, zb - .19, zb - .07), blk, .7, r=.03); [F.garis([(-.60, z), (.60, z)], .008, (.10, .10, .10), .6) for z in (zb - .155, zb - .125, zb - .095)]; F.garis([(-1.2, zb), (1.2, zb)], .012); F.poly(rrect(-.24, .24, zb - .10, zb + .03), (.05, .05, .05), .6)
    if J.get("bundar"):      # round lamps in chrome rings, small amber one below, thin upright bars
        for s in (-1, 1):
            c, z, r = s * sum(HX) / 2, sum(zl) / 2, .115; F.bulat(c, z, r + .022, (.78, .80, .82), rough=.10, metal=.95); F.bulat(c, z, r, (.60, .63, .66), rough=.06, metal=.5, glow=.18); F.bulat(c, z, r * .55, (1, .97, .90), rough=.05, glow=.42); [F.garis([(c + u, z - (r * r - u * u) ** .5 * .96), (c + u, z + (r * r - u * u) ** .5 * .96)], .003, (.42, .45, .48), .1, .4, .5) for u in np.arange(-.10, .11, .02)]; F.bulat(c, z - .19, .042, (.86, .34, .04), rough=.12, glow=.1)
    else:
      for s in (-1, 1): lampu(F, [(s * HX[0], zl[0]), (s * HX[1], zl[0] + .005), (s * HX[1], zl[1] - .015), (s * HX[0], zl[1])], [(s * (HX[1] - .10), zl[0] + .012), (s * (HX[1] - .015), zl[0] + .016), (s * (HX[1] - .015), zl[1] - .03), (s * (HX[1] - .09), zl[1] - .02)]); F.bulat(s * .80, zb - .13, .045, (.75, .78, .78), rough=.08, metal=.4)
    g = J["gril"]; F.poly(besar([(-g[0], g[1]), (g[0], g[1]), (g[0] + .03, g[2]), (-g[0] - .03, g[2])], .028), (.74, .76, .78), .12, .95, r=.03); F.poly([(-g[0], g[1]), (g[0], g[1]), (g[0] + .03, g[2]), (-g[0] - .03, g[2])], (.012, .012, .014), .7, r=.02)
    [F.garis([(-g[0], z), (g[0], z)], .010, (.60, .62, .64), .2, .9, 1) for z in np.linspace(g[1], g[2], J.get("bilah", 4) + 2)[1:-1]]; [F.garis([(x, g[1]), (x * 1.06, g[2])], .012, (.66, .68, .70), .15, .95, 1) for x in np.linspace(-g[0], g[0], J.get("tegak", 0) + 2)[1:-1] if J.get("tegak")]; F.bulat(0, (g[1] + g[2]) / 2, .055, (.80, .82, .84), rough=.12, metal=.95); F.bulat(0, (g[1] + g[2]) / 2, .040, (.10, .10, .12), rough=.2)
    if J.get("kacad"):
        k = J["kacad"]; seats = [(rrect(s * .42 - .20, s * .42 + .20, k[0][1] - .1, k[0][1] + .30), 90) for s in (-1, 1)] + [(rrect(s * .42 - .11, s * .42 + .11, k[0][1] + .28, k[0][1] + .44), 110) for s in (-1, 1)]; kaca(F, k, .06, seats, .024); zc = k[2][1]; F.poly(rrect(-.13, .13, zc - .10, zc - .035), (.03, .03, .03), .4, r=.015); F.poly([(k[0][0], k[0][1]), (k[1][0], k[1][1]), (k[1][0], k[1][1] + .035), (k[0][0], k[0][1] + .035)], blk, .7)
        [F.garis([(x, k[0][1] + .03), (x + .52, k[0][1] + .10)], .012, (.02, .02, .02), .6, 0, 1) for x in (-.62, .02)]
    # ---- back
    bb = J["bemperb"]; B.poly(rrect(-1.2, 1.2, .10, J["sil"]), blk, .8); B.garis([(-1.2, bb), (1.2, bb)], .012); B.poly(rrect(-.9, .9, bb - .10, bb - .045), blk, .6, r=.015); ez = J["ekorx"]
    for s in (-1, 1): ekor(B, [(s * ez[0], ze[0]), (s * ez[1], ze[0] + .005), (s * ez[1], ze[1] - .012), (s * ez[0], ze[1])]); B.bulat(s * .55, .30, .035, (.35, .34, .33), rough=.3, metal=.8)
    p = J["plat"]; B.poly(rrect(-.34, .34, p - .10, p + .11), (.03, .03, .03), .6, cover=.8, r=.03); B.garis(J["bagasi"], .011); B.poly(rrect(-.09, .09, p + .14, p + .185), (.70, .72, .74), .15, .9, r=.01)
    try: f = ImageFont.truetype("C:/Windows/Fonts/ariali.ttf", int(.075 * B.k()))
    except OSError: f = None
    for i, c in ((0, (205, 208, 212)), (1, (40, 240, 255))): cermin(I[i], B.px([(.42 if ez[0] > .45 else .1, p + .20)])[0], J["merk"], f, c)
    if J.get("kacab"):
        k = J["kacab"]; kaca(B, k, .06, [(rrect(s * .42 - .11, s * .42 + .11, k[0][1] + .02, k[0][1] + .2), 90) for s in (-1, 1)], .024); [B.garis([(k[0][0] * .93, z), (k[1][0] * .93, z)], .003, (.16, .09, .05), .1, 0, .7) for z in np.arange(k[0][1] + .05, k[2][1] - .04, .03)]; B.poly(rrect(-.14, .14, k[2][1] - .06, k[2][1] - .02), (.45, .02, .02), .2, glow=.15)
    # ---- top
    for g in J["atasg"]: T.garis(g, .010)
    if J.get("polisi"):
        W = (.86, .86, .84); S2 = Papan(I, "sisi")
        for p_ in J["pintu"]: pass
        f = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", int(.20 * S.k()))
        for i, c in ((0, (18, 22, 40)), (1, (70, 0, 255))): ImageDraw.Draw(I[i]).text(S.px([(.05, .80)])[0], "POLICE", font=f, fill=c, anchor="mm")
    for i, k in enumerate("dpg"): I[i].resize((N, N), Image.LANCZOS).save(OUT + nama + "_" + k + ".png")
if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True); [lukis(k) for k in (sys.argv[1:] or JENIS)]; print("ok")
