"""light and lens that play along (user, 29 Dec 2026). Every shot has a mood; lamps glide to it (never jump, never flash), the lens grade follows.
suasana(LIGHT, SH, MOOD, END) -> kali(t) = {lamp group: factor}, fx(t) = [exposure, colour strength, warm, edge shade, colour fringe]"""
import math, bisect
G = dict(key="key", fill="fill", wal="wal", wall="wal", ton="wal", dpn="dpn", rim="rim", blk="rim", lgt="lgt", lap="lap", dlm="lap")
#        key  fill  wal  dpn  rim  lgt  lap    exp   sat  warm edge fringe
SU = dict(
    N=((1.0, 1.0, 1.0, 1.0, 1.35, 1.0, 1.0), (1.0, 1.0, .05, 1.0, 0.0)),
    T=((1.35, .58, .52, .60, 2.6, .60, 1.6), (1.06, .98, -.22, 1.9, .25)),      # tension
    S=((1.70, .46, .34, .42, 2.3, .40, 1.2), (1.06, 1.04, .22, 2.3, .15)),      # a pool of light on one thing
    R=((1.00, .52, .40, .46, 3.2, .45, 2.6), (1.12, .95, -.50, 2.1, .35)),      # secret
    M=((1.10, 1.05, 1.22, 1.05, 2.0, 1.15, 1.0), (1.0, 1.08, .40, .8, 0.0)),      # triumph
    K=((.86, .82, .66, .70, 1.5, .70, 1.0), (1.05, .78, -.42, 1.8, .10)))      # loss
s5 = lambda u: (lambda u: u * u * u * (u * (6 * u - 15) + 10))(min(1., max(0., u)))
class Suasana:
    def __init__(s, mood):
        """mood = [(time of the shot, letter)]; between two moods the lamps glide for .8 s"""
        s.m = sorted(mood); s.t = [q[0] for q in s.m]
    def di(s, t):
        i = max(0, bisect.bisect_right(s.t, t + 1e-6) - 1); a = SU[s.m[i][1]]; b = SU[s.m[max(0, i - 1)][1]]; u = s5((t - s.t[i] + .10) / .80) if i else 1.; f = lambda x, y: [y_ + (x_ - y_) * u for x_, y_ in zip(x, y)]; return f(a[0], b[0]), f(a[1], b[1])
    def kali(s, nama, t):
        k = G.get(nama.split("_")[-1]); v = 1.0 if k is None else s.di(t)[0][("key", "fill", "wal", "dpn", "rim", "lgt", "lap").index(k)]; f = sum(map(ord, nama)); return v * (1 + (.10 if k in ("rim", "wal") else .035) * math.sin(.9 * t + f) * math.sin(.37 * t + 2 * f))      # lamps breathe slowly
    def fx(s, t, hits=()):
        q = list(s.di(t)[1])
        for a, x in hits:
            if 0 <= t - a < .7: q[4] += 45 * x * math.exp(-(t - a) / .16) * s5((t - a) / .05); q[3] += 14 * x * math.exp(-(t - a) / .25)
        return q
def sinar(K, Mesh, nama, L, a=.10, ayun=0.0):
    """soft visible beams: L = [(lamp point, end point, width at lamp, width at end, colour)]"""
    m = K.spek("sinar_" + nama, k="sinar", A=[[*map(float, q[0]), q[2]] for q in L], B=[[*map(float, q[1]), q[3]] for q in L], C=[list(q[4]) for q in L], a=a, ayun=ayun, avg=[0, 0, 0]); M = Mesh()
    for i, q in enumerate(L):
        for j in range(8): M.add([q[0], q[0], q[1], q[1]], [(0, 1, 2, 3)], m, [(2 * i, j / 8), (2 * i + 1, j / 8), (2 * i + 1, (j + 1) / 8), (2 * i, (j + 1) / 8)])
    P = M; o = P.done("sinar_" + nama); o.visible_shadow = False; return o
def debu(K, Mesh, nama, box, n=130, a=.30, c=(1, .93, .80), sd=3):
    """dust that floats in the light"""
    import random; r = random.Random(sd); m = K.spek("debu_" + nama, k="debu", a=a, C=list(c), avg=[0, 0, 0]); M = Mesh()
    for i in range(n): p = tuple(r.uniform(box[k], box[k + 3]) for k in range(3)); e = 1e-3; M.add([p, (p[0] + e, *p[1:]), (p[0] + e, p[1], p[2] + e), (p[0], p[1], p[2] + e)], [(0, 1, 2, 3)], m, [(2 * i, 0), (2 * i + 1, 0), (2 * i + 1, 1), (2 * i, 1)])
    o = M.done("debu_" + nama); o.visible_shadow = False; return o
