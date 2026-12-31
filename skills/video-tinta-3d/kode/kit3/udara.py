# air of the rooms: soft lamp beams and floating dust (drawn by src/mesin.js, kinds "sinar" and "debu"). exec'd at the end of tempat.py
def _spekU(n, **k): m = bpy.data.materials.get(n) or bpy.data.materials.new(n); m.spec = k; return m
def _sinar(n, L, a, ayun=0.0):
    m = _spekU("sinar_" + n, k="sinar", A=[[*map(float, q[0]), q[2]] for q in L], B=[[*map(float, q[1]), q[3]] for q in L], C=[list(q[4]) for q in L], a=a, ayun=ayun, avg=[0, 0, 0]); M = Mesh()
    for i, (p, e, *_) in enumerate(L):
        p, e = np.array(p, float), np.array(e, float)
        for j in range(8): u, v = j / 8, (j + 1) / 8; x = np.array((.05, 0, 0)); M.add([tuple(p + (e - p) * u), tuple(p + (e - p) * u + x), tuple(p + (e - p) * v + x), tuple(p + (e - p) * v)], [(0, 1, 2, 3)], m, [(2 * i, u), (2 * i + 1, u), (2 * i + 1, v), (2 * i, v)])
    o = M.done("sinar_" + n); o.visible_shadow = False; return o
def _debu(n, box, jml, a, c=(1, .93, .80), sd=3):
    r = random.Random(sd); m = _spekU("debu_" + n, k="debu", a=a, C=list(c), avg=[0, 0, 0]); M = Mesh(); e = 2e-3
    for i in range(jml): p = tuple(r.uniform(box[k], box[k + 3]) for k in range(3)); M.add([p, (p[0] + e, *p[1:]), (p[0] + e, p[1], p[2] + e), (p[0], p[1], p[2] + e)], [(0, 1, 2, 3)], m, [(2 * i, 0), (2 * i + 1, 0), (2 * i + 1, 1), (2 * i, 1)])
    o = M.done("debu_" + n); o.visible_shadow = False; return o
_W, _B, _U = (1, .90, .72), (.40, .62, 1), (.70, .42, 1)
UDARA = dict(      # room: beams (lamp, end, widths, colour), strength, sway, dust box from the middle, amount
    kelas29=([((-8.3, y, 4.7), (-4.6, y - .5, .5), .55, .95, (1, .95, .84)) for y in (-2.6, .2, 3.0)], .15, 0, (-4, -5.5, .9, 4, 3, 3.8), 200),
    hall30=([((x, y, 5.6), (x * .8, y - .4, .9), .10, .85, _W) for x, y in ((-7.5, 2.5), (7.5, 2.5), (-2.5, 12.5), (7.5, -7.5), (-7.5, -7.5), (0, 1.0))], .16, .06, (-4, -4, .9, 4, 6, 4.2), 220),
    villa31=([((-3.9, -3.9 + 1.6 * i, 3.4), (.4, -3.0 + 1.6 * i, .2), .34, .60, _W) for i in range(2)], .15, 0, (-3, -3, .7, 3, 3, 3.4), 170), hotel31=([((0, -.3, 3.3), (0, .3, .8), .30, 1.3, _W)], .10, 0, (-3, -3, .7, 3, 3, 3.6), 150), bank31=([((q, w, 4.0), (q, w + .3, .7), .16, .9, _W) for q, w in ((-2.6, -2.8), (2.6, -2.8), (0, 1.6))], .11, 0, (-4, -4, .8, 4, 4, 4), 150),
    arena32=([((s * a, 4.6, 6.0), (s * b, .4, .4), .09, .62, c) for s in (-1, 1) for a, b, c in ((1.6, .7, _B), (3.6, 1.9, _U), (5.8, 3.6, _B))] + [((-3.0, -2.6, 5.9), (-.3, 1.0, 1.0), .09, .55, (1, .92, .80))], .24, .55, (-4, -3, .8, 4, 5, 4.6), 240), cctv32=([((-1.7, .6, 3.7), (-1.0, .4, .6), .10, .55, (.72, .92, 1))], .10, 0, (-2, -1.5, .7, 2, 2, 3), 90), rumah32=([((0, -.8, 3.0), (0, .2, .9), .12, .9, _W)], .10, 0, (-2.5, -2.5, .7, 2.5, 2.5, 3.2), 110), kafe32=([((-3.6, 0.6, 3.2), (.2, 1.0, .5), .30, .55, _W)], .12, 0, (-3, -3, .7, 3, 3, 3.2), 120))
if "_allsets0" not in globals(): _allsets0 = allsets
def allsets():
    L = _allsets0()
    for r in ROOMS:
        q = UDARA.get(r["n"])
        if not q or r["n"] not in ROOM: continue
        cx = r["c"][0]; G = lambda p: (p[0] + cx, p[1], p[2]); B, a, ay, b, n = q; b = (b[0] + cx, b[1], b[2], b[3] + cx, b[4], b[5]); ROOM[r["n"]] = list(ROOM[r["n"]]) + [_sinar(r["n"], [(G(p), G(e), w0, w1, c) for p, e, w0, w1, c in B], a, ay), _debu(r["n"], b, n, .55)]
    return L
