"""paint pictures of the racing cars: colour fields, panel lines, bolts, vents, number, road dirt. python3 f1_tex.py OUTDIR"""
import sys, random, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from f1_3d import ATLAS
N, Q = 2048, 2
class P_:
    def __init__(s, I, r): s.I = I; (s.a0, s.a1, s.b0, s.b1), (s.x0, s.y0, s.x1, s.y1) = ATLAS[r]; s.D = ImageDraw.Draw(I)
    def px(s, p): return [((s.x0 + (a - s.a0) / (s.a1 - s.a0) * (s.x1 - s.x0)) * N * Q, (1 - (s.y0 + (b - s.b0) / (s.b1 - s.b0) * (s.y1 - s.y0))) * N * Q) for a, b in p]
    k = property(lambda s: (s.x1 - s.x0) / (s.a1 - s.a0) * N * Q)
    def poly(s, p, c): s.D.polygon(s.px(p), fill=c)
    def garis(s, p, w=.006, c=(8, 14, 12)): s.D.line(s.px(p), fill=c, width=max(1, int(w * s.k)), joint="curve")
    def baut(s, a, b, c=(150, 155, 150)): (x, y), = s.px([(a, b)]); r = .006 * s.k; s.D.ellipse((x - r, y - r, x + r, y + r), fill=c)
    def teks(s, a, b, t, h, c, rot=0, f="ariblk.ttf", kx=1, ky=1):
        ft = ImageFont.truetype("C:/Windows/Fonts/" + f, int(h * s.k)); w = int(ft.getlength(t)) + 40; z = Image.new("L", (w, int(h * s.k * 1.6)), 0); ImageDraw.Draw(z).text((20, 0), t, font=ft, fill=255); bb = z.getbbox(); z = z.crop(bb); z = z.resize((max(1, int(z.width * kx)), int(z.height * ky * (s.y1 - s.y0) / (s.b1 - s.b0) / ((s.x1 - s.x0) / (s.a1 - s.a0)))))
        if rot: z = z.transpose(Image.TRANSVERSE)      # read from the front of the car
        (x, y), = s.px([(a, b)]); s.I.paste(c, (int(x - z.width / 2), int(y - z.height / 2)), z)
kurva = lambda P, n=60: [tuple(q) for q in np.stack([np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(P)), np.array(P)[:, i]) for i in (0, 1)], 1)]
def halus(P):
    P = np.array(P, float)
    for _ in range(4): P = np.concatenate([[P[0]], np.stack([P[:-1] * .75 + P[1:] * .25, P[:-1] * .25 + P[1:] * .75], 1).reshape(-1, 2), [P[-1]]])
    return [tuple(q) for q in P]
def nomor(out, no):
    z = Image.new("RGBA", (512, 512), (0, 0, 0, 0)); f = ImageFont.truetype("C:/Windows/Fonts/ariblk.ttf", 300); ImageDraw.Draw(z).text((256, 256), no, font=f, fill=(238, 240, 236, 255), anchor="mm"); z.save(out)
def lukis(out, dasar, dua, strip, no, warna3=None, kotor=1.0):
    I = Image.new("RGB", (N * Q, N * Q), dasar); S, T = P_(I, "sisi"), P_(I, "atas"); r = random.Random(4)
    # second colour: low along the side, sweeping up to the tail and over the nose tip
    S.poly([(-2.8, 0)] + halus([(-2.8, .36), (-2.2, .33), (-1.4, .30), (-.6, .25), (.2, .27), (.7, .36), (1.0, .56), (1.3, 1.2)]) + [(2.3, 1.2), (2.3, 0)], dua); S.garis(halus([(-2.8, .36), (-2.2, .33), (-1.4, .30), (-.6, .25), (.2, .27), (.7, .36), (1.0, .56), (1.3, 1.2)]), .026, strip)
    T.poly([(-2.8, -1.2), (-2.28, -1.2), (-2.36, 0), (-2.28, 1.2), (-2.8, 1.2)], dua); T.garis([(-2.28, -1.2), (-2.36, 0), (-2.28, 1.2)], .030, strip); T.poly([(1.0, -1.2), (1.18, 0), (1.0, 1.2), (2.3, 1.2), (2.3, -1.2)], dua); T.garis([(1.0, -1.2), (1.18, 0), (1.0, 1.2)], .030, strip)
    if warna3: S.poly([(-2.8, 0), (-1.25, 0), (-1.02, 1.2), (-2.8, 1.2)], warna3); T.poly([(-2.8, -1.2), (-1.1, -1.2), (-1.1, 1.2), (-2.8, 1.2)], warna3); S.garis([(-1.25, 0), (-1.02, 1.2)], .035, strip); T.garis([(-1.1, -1.2), (-1.1, 1.2)], .035, strip)
    # panel joints with bolts, louvres, hatch, fuel cap
    for a in (-1.98, -.98, .20, 1.22): S.garis([(a, .15), (a + .02, .75)]); T.garis([(a + .01, -.5), (a + .01, .5)]); [S.baut(a + .03, z) for z in np.arange(.20, .70, .07)]; [T.baut(a + .035, x) for x in np.arange(-.45, .5, .075)]
    for i in range(6): S.garis([(.42 + .055 * i, .40), (.40 + .055 * i, .47)], .018, (6, 8, 8))
    S.garis([(-.42, .515), (1.2, .33)], .005); T.garis([(-.40, -.34), (1.1, -.22)], .005); T.garis([(-.40, .34), (1.1, .22)], .005); T.garis([(.30, 0), (1.5, 0)], .004)
    for s in (-1, 1): [T.garis([(.35 + .06 * i, s * .50), (.35 + .06 * i, s * .68)], .020, (6, 8, 8)) for i in range(7)]
    # number: nose from above, both sides of the cover
    nomor(out[:-4] + "_no.png", no)
    # light wear: dirt low and behind the wheels, rubber specks, wiped streaks
    A = np.asarray(I.resize((N, N), Image.LANCZOS)).astype(np.float32); g = np.random.default_rng(3); n = np.asarray(Image.fromarray((g.random((160, 160)) * 255).astype(np.uint8)).resize((N, N), Image.BICUBIC)).astype(np.float32) / 255; y = np.linspace(1, 0, N)[:, None]; z = np.clip((y - .60) / .40, 0, 1) * 1.2; low = np.where(y > .60, np.clip(1 - z / .30, 0, 1), 0) * .6; k = np.clip(low + .10 * (n - .3), 0, .7)[..., None] * kotor; A = A * (1 - k) + np.array([74, 66, 54.]) * k * .75 + A * k * .25; A *= (1 + .05 * (n - .5))[..., None]
    for _ in range(int(900 * kotor)): x, yy, q = int(g.uniform(0, N)), int(g.uniform(0, N)), int(g.uniform(1, 3)); A[yy:yy + q, x:x + q] *= g.uniform(.25, .7)
    Image.fromarray(A.clip(0, 255).astype(np.uint8)).save(out)
if __name__ == "__main__":
    o = sys.argv[1] + "/"; lukis(o + "f1a.png", (0, 118, 62), (12, 60, 150), (232, 234, 228), "32"); lukis(o + "f1b.png", (0, 128, 84), (20, 86, 170), (226, 60, 40), "19", (238, 194, 30)); lukis(o + "f1c.png", (190, 16, 20), (28, 28, 32), (236, 236, 230), "27"); lukis(o + "f1d.png", (18, 40, 110), (232, 232, 228), (238, 194, 30), "5"); print("ok")
