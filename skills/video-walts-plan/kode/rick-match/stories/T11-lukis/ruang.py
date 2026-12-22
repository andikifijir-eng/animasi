"""T11 sets: the bike workshop (x 0), the parcel depot (x 12), the street with a house, a truck and trees (x 19..60, open air), and far away (y 260) the meadow INSIDE the picture on the TV, where a bike box and a TV stand as tall as houses.
All real 3D with photo materials, cast shadows, daylight; no ink line on any set or prop (TINTA_ATAU_3D.md). Clean white light, lively colours (user on T10)."""
import os, sys, math, random, bpy, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(1, HERE + "/../T08-heavy-box")
import stage2d as S2, nature3d as N3, room3d as R3, sets3d as Z
from mathutils import Vector as V, Matrix as MX
from stage2d import area, world
from nyata import real, model, scatter, pohon, semak
Z.LINE[0] = 0
Mesh, P_ = Z.Mesh, R3.paint; sin, cos, pi, rad = math.sin, math.cos, math.pi, math.radians
H = 5.4; YB, YF = 5.0, -6.2; DOOR = (-5.2, -.8, 4.0); TZ = 1.05; DX = 12.0; JX = 34.0; PW = V((0, 260, 0)); CV = (.95, 2.1, 2.95)      # conveyor top, y0, y1
ROOMS = [dict(n="bengkel", box=(-6, -6.2, 0, 6, 5, 5.4), c=(0, -.6, 1.9)), dict(n="depot", box=(6, -6.2, 0, 18, 5, 5.4), c=(12, -.6, 1.9)), dict(n="jalan", box=(-60, -90, 0, 130, 110, 80), c=(33, -2.6, 2.4), out=1), dict(n="dunia", box=(-90, 170, 0, 90, 350, 80), c=(0, 250, 3), out=1)]
ROOM = {}
def pm(n, rough=.5, glow=0.0, spec=.35): return R3.pic("P" + n, n, rough, glow, None, spec, 0)
def dec(n, rough=.7, glow=0.0):
    """a print on cardboard or metal: only the drawn part is there"""
    m = R3.pic("D" + n, n, rough, glow, None, .25, 0)
    if getattr(m, "spec", None): m.spec["alpha"] = 1
    return m
def skym(n):
    m = R3.pic("K" + n, n, 1, 1, None, 0, 0)
    if getattr(m, "spec", None): m.spec["k"] = "sky"
    return m
def front(name, w, h, m, y=0.0, z0=0.0, x0=None): x0 = -w / 2 if x0 is None else x0; return S2.quad(name, [(x0, y, z0), (x0 + w, y, z0), (x0 + w, y, z0 + h), (x0, y, z0 + h)], m)
seg = lambda M, a, b, r, m, nu=12: Z.seg(M, a, b, r, m, nu, False)
def block(M, x0, x1, y0, y1, z0, z1, m): M.block((x0, x1), (y0, y1), (z0, z1), m, 0)
def prism(M, P, y0, y1, m, cap=None):
    """outline P in the x-z plane pushed along y"""
    n = len(P); a = [(x, y0, z) for x, z in P]; b = [(x, y1, z) for x, z in P]; c = np.mean(P, 0); M.add(a + b, [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)], m)
    for y, q in ((y0, a), (y1, b)): M.add(q + [(c[0], y, c[1])], [(i, (i + 1) % n, n, n) for i in range(n)], cap or m)
def torus(M, R, r, m, at=(0, 0, 0), bend=0.0, sq=1.0, nu=56, nv=10, wob=0.0):
    """ring in the x-z plane; bend = how far it is warped like a crisp"""
    u = np.linspace(0, 2 * pi, nu, endpoint=False); v = np.linspace(0, 2 * pi, nv, endpoint=False); U, W = np.meshgrid(u, v, indexing="ij"); q = R * (1 + wob * np.cos(3 * U + .6)) + r * np.cos(W); P = np.stack([q * np.cos(U) * sq, r * np.sin(W) + bend * np.cos(2 * U), q * np.sin(U)], -1).reshape(-1, 3) + np.array(at); i = (np.arange(nu)[:, None] * nv + np.arange(nv)).ravel(); j = (np.arange(nu)[:, None] * nv + (np.arange(nv) + 1) % nv).ravel(); k = ((np.arange(nu)[:, None] + 1) % nu * nv + np.arange(nv)).ravel(); l = ((np.arange(nu)[:, None] + 1) % nu * nv + (np.arange(nv) + 1) % nv).ravel(); M.add(P, np.stack([i, k, l, j], 1), m, smooth=True)


# ------------------------------------------------------------------ materials: the photo's own colours
oak = lambda: real("oak", "wood_table_001", 1.7, (6.0, 5.2, 4.2), .4, .0, sat=.62)
dkw = lambda: real("dkw", "wood_table_001", 1.5, (3.0, 2.6, 2.2), .4, .1, sat=.6)
wht = lambda: real("wht", "beige_wall_001", 1.4, (2.2, 2.35, 2.55), .2, -.25)
steel = lambda: real("steel", "corrugated_iron", 2.4, (.42, .44, .46), .2, -.25, 0, .75)
card_ = lambda: real("kardus", "kardus_t11", 1.6, (1.12, 1.10, 1.06), .35, .0)
cardin = lambda: real("kardusd", "kardus_t11", 1.6, (.80, .76, .72), .35, .0)
tape = lambda: P_("tape", (.52, .33, .15), .22, .5)
blk = lambda: P_("blk", (.016, .016, .018), .45)
chrome = lambda: P_("chr", (.40, .42, .44), .24, .95)
def paintm(n, c, rough=.28): return real("pt" + n, "painted_plaster_wall", 3.0, tuple(q * 2.3 for q in c), .10, rough - .75, 0, .15, 0, .55)
def area_(name, loc, at, size, power, colr=(1, .97, .92), **k):
    o = area(name, loc, at, size, power, colr); o.data.x = k if hasattr(o.data, "kind") else None; return o
def sun(name, at, frm, e, colr=(1, .95, .86), ang=.42, dist=46, size=.55):
    """far lamp with parallel-looking light; e = brightness on the ground"""
    d = V(frm).normalized(); return area_(name, V(at) + d * dist, at, size, e * dist * dist * 2.66, colr, ang=ang, far=dist * 2.1, near=dist * .35, sun=1)


# ------------------------------------------------------------------ rooms
def shell(ox, back, side, trim, floor, left=False, right=False, ceil=None, fsize=3.0):
    M = Mesh(); a, b = ox - 6, ox + 6; y0, y1, dz = DOOR; ceil = ceil or real("langitan", "brown_planks_05", 2.4, (.92, .88, .80), .8, .1)
    block(M, a, b, YB, YB + .2, 0, H, back); block(M, a, b, YF - .2, YF, 0, H, side)
    for x, op in (((a, a + .15), left), ((b - .15, b), right)):
        if op:
            block(M, *x, YF, y0, 0, H, side); block(M, *x, y1, YB, 0, H, side); block(M, *x, y0, y1, dz, H, side); q = (x[0] - (.03 if x[0] > ox else 0), x[1] + (.03 if x[0] < ox else 0))
            for y in (y0 + .09, y1 - .09): block(M, *q, y - .09, y + .09, 0, dz, trim)
            block(M, *q, y0, y1, dz - .02, dz + .16, trim)
        else: block(M, *x, YF, YB, 0, H, side)
    block(M, a + .15, b - .15, YB - .05, YB, 0, .20, trim); block(M, a, b, YF, YB, H, H + .1, ceil); block(M, a, b, YF, YB, -.1, 0, floor); return M
def pane(M, x, z, w, h, png, glow=.95, fr=None):
    y = YB; f = fr or wht(); block(M, x - w / 2 - .12, x + w / 2 + .12, y - .12, y, z - .12, z + h + .12, f); g = front("win%g" % x, w, h, pm(png, .9, glow), y - .125, z, x - w / 2)
    for q in (1 / 3, 2 / 3): block(M, x - w / 2 + w * q - .03, x - w / 2 + w * q + .03, y - .17, y - .12, z, z + h, f)
    block(M, x - w / 2, x + w / 2, y - .17, y - .12, z + h * .5 - .03, z + h * .5 + .03, f); block(M, x - w / 2 - .22, x + w / 2 + .22, y - .32, y, z - .20, z - .10, f); return g
def lampu(M, x, y, z=4.1, c=(.02, .22, .24)):
    """enamel lamp on a cable"""
    seg(M, (x, y, z + .3), (x, y, H), .012, blk()); M.tube([(.05, .30), (.10, .26), (.20, .16), (.36, 0), (.37, -.02)], P_("enm%g" % c[0], c, .25, .7), (x, y, z), 28); M.ball(.10, P_("bulb", (1, .93, .78), .5, glow=7.0), (x, y, z + .02), 14)
def tools(M, x0, z0):
    r = P_("tred", (.55, .03, .02), .3, .5); s = chrome(); y = YB - .13
    block(M, x0, x0 + 3.5, y, YB, z0, z0 + 1.55, real("peg", "beige_wall_001", 1.2, (1.9, 1.35, .72), .2, 0))
    for i in range(5): l = .85 - .1 * i; x = x0 + .25 + i * .2; seg(M, (x, y - .04, z0 + .25 + .1 * i), (x, y - .04, z0 + .25 + .1 * i + l), .022, s); torus(M, .05, .02, s, (x, y - .04, z0 + .25 + .1 * i + l + .05), nu=16, nv=6); torus(M, .04, .018, s, (x, y - .04, z0 + .22 + .1 * i), nu=14, nv=6)
    for i in range(3): x = x0 + 1.45 + i * .22; seg(M, (x, y - .05, z0 + .3), (x, y - .05, z0 + .62), .045, (r, P_("tyel", (.75, .42, .02), .3, .5), P_("tblu", (.02, .16, .5), .3, .5))[i]); seg(M, (x, y - .05, z0 + .62), (x, y - .05, z0 + 1.15), .016, s)
    x = x0 + 2.45; seg(M, (x, y - .05, z0 + .2), (x, y - .05, z0 + 1.15), .035, oak()); block(M, x - .22, x + .2, y - .11, y + .01, z0 + 1.05, z0 + 1.25, steel()); torus(M, .26, .028, blk(), (x0 + 3.05, y - .04, z0 + .85), nu=30); torus(M, .20, .02, s, (x0 + 3.05, y - .06, z0 + .85), nu=30)
def rodad(M, x, y, z, r=.42, side=0):
    """old wheel hanging flat on a wall (side: on the right wall)"""
    A = Mesh(); torus(A, r, .032, blk(), nu=40); torus(A, r - .045, .012, chrome(), nu=40, nv=6); [seg(A, (0, 0, 0), (cos(a) * (r - .05), 0, sin(a) * (r - .05)), .0045, chrome(), 4) for a in np.linspace(0, 2 * pi, 18, endpoint=False)]; A.tube([(.035, -.04), (.035, .04)], steel(), nu=12, axis="y"); o = A.done("roda%g" % (x + z), (x, y, z)); o.rotation_euler = (0, 0, pi / 2 if side else 0); return o
def hias():
    """more to look at: posts and beams, shelves full of parts, wheels with their shadows, bunting, scraps on the floor"""
    r = random.Random(21); M = Mesh(); col = [(.62, .10, .05), (.05, .25, .30), (.72, .42, .06), (.10, .28, .12), (.70, .62, .46), (.30, .16, .09), (.12, .20, .42)]; cp = lambda: paintm("hs%d" % (r.randrange(7)), col[0]) if 0 else (lambda i: paintm("hs%d" % i, col[i]))(r.randrange(7))
    for x in (-1.56, 1.78): block(M, x - .13, x + .13, YB - .24, YB - .02, 0, H, dkw()); prism(M, [(x - .13, H - .95), (x - .13, H - .75), (x - .85, H - .02), (x - 1.05, H - .02)], YB - .22, YB - .06, dkw()); prism(M, [(x + .13, H - .75), (x + .13, H - .95), (x + 1.05, H - .02), (x + .85, H - .02)], YB - .22, YB - .06, dkw())
    for y in (-1.2, 1.3, 3.8): block(M, -5.9, 5.9, y - .14, y + .14, H - .34, H - .001, dkw())
    def isi(x0, x1, y, z, hmax):
        x = x0
        while x < x1 - .12:
            k = r.randrange(7); w = r.uniform(.13, .22)
            if k in (0, 1): R_ = w * .55; h = min(hmax, r.uniform(.20, .32)); M.tube([(R_, 0), (R_ * 1.03, .02), (R_ * 1.03, h - .02), (R_ * .96, h)], cp(), (x + R_, y, z), 20); M.tube([(R_ * 1.05, h * .30), (R_ * 1.05, h * .68)], paintm("lbl", (.78, .70, .52)), (x + R_, y, z), 20); x += 2 * R_ + .05
            elif k == 2: R_ = .075; M.tube([(R_, 0), (R_, .15), (R_ * .8, .18), (R_ * .8, .20)], P_("jar", (.42, .50, .46), .12, .7), (x + R_, y, z), 18); M.tube([(R_ * .9, .19), (R_ * .9, .225)], cp(), (x + R_, y, z), 18); x += 2 * R_ + .04
            elif k in (3, 4): h = min(hmax, r.uniform(.14, .34)); w = r.uniform(.24, .46); w = min(w, x1 - x); block(M, x, x + w, y - .14, y + .14, z, z + h, r.choice((card_, cp, oak, card_))()); block(M, x + w * .3, x + w * .7, y - .146, y - .14, z + h * .3, z + h * .65, paintm("lbl", (.78, .70, .52))); x += w + .03
            elif k == 5: [torus(M, .13, .022, blk(), (x + .15, y - .06 + i * .05, z + .152), nu=26, nv=8) for i in range(3)]; x += .34
            else: M.ball(.15, cp(), (x + .16, y, z + .07), 20); block(M, x + .02, x + .30, y - .19, y - .10, z + .02, z + .05, blk()); x += .36
    def papan(x0, x1, z, d=.36, y=YB): block(M, x0, x1, y - d, y, z - .05, z, oak()); [prism(M, [(q - .025, z - .05), (q + .025, z - .05), (q + .025, z - .30), (q - .025, z - .30)], y - .05, y - .01, dkw()) or seg(M, (q, y - .04, z - .28), (q, y - d + .05, z - .06), .018, steel()) for q in (x0 + .18, (x0 + x1) / 2, x1 - .18)]
    papan(-5.5, -1.78, 3.62); isi(-5.4, -1.85, YB - .20, 3.62, .30); papan(1.98, 5.75, 4.38); isi(2.05, 5.6, YB - .20, 4.38, .5); isi(-4.45, -2.7, 4.35, 1.26, .34); isi(-5.45, -1.75, 4.3, .40, .3) if 0 else None
    papan(-1.35, 1.6, 4.72, .26); isi(-1.3, 1.5, YB - .14, 4.72, .22)
    rodad(M, -1.08, YB - .30, 3.55, .40); rodad(M, 5.80, 3.6, 3.7, .50, 1); rodad(M, 5.80, 2.2, 3.2, .50, 1); rodad(M, 5.80, .7, 3.9, .44, 1)
    y = YB - .5; P = lambda u: (-5.8 + 11.6 * u, 3.45, 5.02 - .34 * (1 - (2 * ((u * 3) % 1) - 1) ** 2))      # bunting
    [seg(M, P(i / 36), P((i + .999) / 36), .015, paintm("tali", (.20, .13, .08)), 6) for i in range(36)]
    for i in range(1, 36):
        if i % 12: x, y, z = P(i / 36); m = paintm("fl%d" % (i % 4), ((.62, .10, .06), (.78, .66, .42), (.06, .32, .32), (.74, .42, .06))[i % 4]); M.add([(x - .11, y, z), (x + .11, y, z), (x + .01, y - .03, z - .25)], [(0, 1, 2, 2)], m)
    for i in range(70):      # shavings and scraps
        x, y = r.uniform(-4, 5), r.uniform(-1.2, 3.4); a = r.uniform(0, 3.14); l, w = r.uniform(.03, .10), r.uniform(.012, .035); c, s_ = cos(a), sin(a); M.add([(x + c * p - s_ * q, y + s_ * p + c * q, .006 + (.02 if p > 0 else 0)) for p, q in ((-l, -w), (l, -w), (l, w), (-l, w))], [(0, 1, 2, 3)], r.choice((oak, card_, card_, lambda: paintm("lbl", (.78, .70, .52))))())
    [torus(M, .26 - .01 * i, .022, paintm("tali", (.62, .46, .26)), (0, 0, 0), nu=30, nv=6) for i in range(0)]
    M.done("hias")
def bengkel():
    old = set(bpy.data.objects); rnd = random.Random(2); trim = real("trimb", "brown_planks_05", 2.0, (.34, .95, .98), .4, -.1)
    M = shell(0, real("bata", "brick_4", 2.3, (1.35, 1.22, 1.12), .9, .05), real("dplas", "painted_plaster_wall", 3.0, (1.75, 1.72, 1.52), .7), trim, real("lantai", "herringbone_parquet", 2.6, (1.30, 1.10, .92), .3, .08), right=True); M.done("bengkel"); M = Mesh()
    block(M, -5.85, 5.85, YB - .10, YB, .2, 1.45, trim); block(M, -5.85, 5.85, YB - .14, YB, 1.42, 1.54, wht()); W1 = pane(M, .15, 2.0, 2.3, 2.3, "view"); W2 = front("winN", 2.3, 2.3, pm("viewn", .9, .9), YB - .128, 2.0, .15 - 1.15); W2.hide_render = True
    # work bench, tools, wheels on the wall, sign
    block(M, -5.6, -1.6, 3.7, 4.85, 1.12, 1.26, oak())
    for x in (-5.5, -3.65, -1.8): block(M, x, x + .12, 3.78, 3.9, 0, 1.12, dkw()); block(M, x, x + .12, 4.65, 4.77, 0, 1.12, dkw())
    block(M, -5.5, -1.7, 3.85, 4.75, .32, .40, dkw())
    for i, (x, c) in enumerate(((-5.2, (.60, .05, .03)), (-4.3, (.03, .28, .42)), (-3.2, (.75, .45, .05)), (-2.4, (.08, .34, .16)))): block(M, x, x + .72, 3.95, 4.6, .40, .85, paintm("tb%d" % i, c)); block(M, x + .25, x + .47, 3.92, 3.95, .62, .70, blk())
    M.tube([(.16, 0), (.17, .03), (.17, .36), (.15, .38)], P_("canr", (.65, .05, .03), .25, .5), (-5.1, 4.3, 1.26), 24); M.tube([(.13, 0), (.13, .28)], P_("cany", (.80, .50, .03), .25, .5), (-4.72, 4.45, 1.26), 24); block(M, -2.5, -2.1, 3.62, 4.0, 1.26, 1.52, steel()); seg(M, (-2.3, 3.45, 1.40), (-2.3, 3.7, 1.40), .05, steel()); block(M, -2.52, -2.08, 3.44, 3.52, 1.28, 1.66, steel()); seg(M, (-2.5, 3.40, 1.4), (-2.1, 3.40, 1.4), .018, chrome())
    tools(M, -5.5, 1.86); front("sign", 3.9, 1.17, pm("sign", .45, .05), YB - .10, 3.98, -5.75); block(M, -5.79, -1.81, YB - .09, YB, 3.94, 5.19, dkw()); lampu(M, -3.4, 1.6); lampu(M, 2.9, 1.6); front("post", .95, 1.27, pm("post", .7), YB - .02, 3.4, 4.6)
    # desk with the telephone
    block(M, -5.6, -3.3, .15, 1.15, TZ - .09, TZ, oak())
    for x in (-5.52, -3.5): block(M, x, x + .12, .22, .34, 0, TZ - .09, dkw()); block(M, x, x + .12, .96, 1.08, 0, TZ - .09, dkw())
    block(M, -5.5, -4.6, .25, 1.05, .35, TZ - .09, dkw()); block(M, -5.42, -4.68, .20, .25, .55, .88, oak()); M.ball(.035, chrome(), (-5.05, .18, .72), 10)
    for i in range(9): a = rnd.uniform(-.12, .12); q = R3.C8 * np.array([.42, .56, .016]) - np.array([.21, .28, 0]); r = np.array([[cos(a), sin(a), 0], [-sin(a), cos(a), 0], [0, 0, 1]]); M.add(q @ r + np.array([-5.2, .62, TZ + i * .018]), R3.Q6, P_("ppr", (.80, .78, .70), .8))
    M.tube([(.075, 0), (.08, .17)], P_("mugy", (.80, .42, .02), .3), (-3.55, .9, TZ), 20)
    model(S2.col, "painted_wooden_stool", (-2.6, 2.9, 0), 1.0, .4); model(S2.col, "wooden_crate_01", (5.2, 4.3, 0), .8, .3); M.done("bengkelb")
    L = dict(b_key=area_("b_key", (-3.9, -4.6, 5.0), (.3, 1.6, 1.2), .16, 720, (1, .91, .78)), b_fill=area_("b_fill", (4.6, -4.4, 4.0), (0, 1.6, 1.4), 2.8, 400, (.80, .88, 1)), b_wall=area_("b_wall", (.5, 2.5, 5.0), (.4, 5, 2.6), 2.0, 520, (1, .90, .74)), b_rim=area_("b_rim", (4.4, 4.2, 4.7), (0, 1, 1.6), .5, 260, (1, .80, .50)))
    hias()
    # telephone
    T = Mesh(); f = P_("tel", (.62, .03, .02), .14, .7); prism(T, [(-.22, 0), (.22, 0), (.20, .10), (.12, .19), (-.12, .19), (-.20, .10)], -.17, .15, f); T.tube([(.11, 0), (.11, .015)], P_("dial", (.82, .80, .72), .35), (0, -.175, .10), 24, axis="y")
    for x in (-.13, .13): block(T, x - .03, x + .03, -.05, .05, .17, .24, f)
    tel = T.done("tel", (-4.25, .55, TZ)); T = Mesh(); T.tube([(.05, -.22), (.05, .22)], f, (0, 0, .10), 14, axis="x"); [T.ball(.08, f, (x, 0, .06), 14) for x in (-.23, .23)]; hs = T.done("hset", (-4.25, .55, TZ + .20)); B = Mesh(); block(B, -.66, .66, -.05, 0, -.52, .52, dkw()); bd = B.done("bdf", (2.08, YB - .25, 2.75)); BD = {}
    for n in (10, 9, 8, 7, 6, 5, 4, 3): q = front("bd%d" % n, 1.24, .965, pm("bd%d" % n, .6, .12), -.055, -.482); q.parent = bd; q.hide_render = n != 10; BD[n] = q
    ROOM["bengkel"] = [o for o in bpy.data.objects if o not in old and o.type == "MESH" and o not in BD.values() and o is not W1 and o is not W2]; return L, dict(tel=tel, hset=hs, bd=BD, day=W1, nite=W2)


N3daun = lambda *a: None      # the exporter draws leaf cards
def tanaman(k, x, y, z, s, r, n=1, sx=1.0):
    """leaf clump cards: k = picture, s = size"""
    for _ in range(n): N3daun(k, (x, y, z), s, r.uniform(0, 6.28), r.uniform(-.35, .35), sx)
def pot(M, x, y, z, w, r, k=("dn_b0", "dn_b1")):
    """flower box"""
    block(M, x - w / 2, x + w / 2, y - .13, y + .10, z, z + .22, paintm("potk", (.30, .13, .06))); [tanaman(r.choice(k), x - w / 2 + w * (i + .5) / 4, y - .10 - .03 * (i % 2), z + .30 + .05 * r.random(), .46, r) for i in range(4)]
def hiasluar():
    """gardens, curtains, flower boxes, things on the pavement; all by hand"""
    r = random.Random(33); M = Mesh(); kr = paintm("gordn", (.80, .74, .60)); kr2 = paintm("gordn2", (.62, .16, .10))
    for hx_, hy, w, p, c in ((30.2, 5.0, 7.6, 29.6, kr), (41.6, 6.4, 7.4, 41.0, kr2), (53.4, 5.6, 7.8, 53, kr)):
        x0, x1 = hx_ - w / 2, hx_ + w / 2
        for q in [q for q in np.arange(x0 + 1.25, x1 - .9, 2.35) if abs(q - p) > 1.5]:
            pot(M, q, hy - .16, 1.22, 1.30, r)
            for s in (-1, 1): prism(M, [(q + s * .56, 1.58), (q + s * .56, 3.28), (q + s * .06, 3.28), (q + s * .30, 2.5), (q + s * .42, 1.58)][::1 if s < 0 else -1], hy - .098, hy - .092, c)
        for s in (-1, 1):      # baskets under the porch roof
            a = p + s * 1.28; seg(M, (a, hy - 1.7, 3.72), (a, hy - 1.7, 3.25), .012, blk()); M.tube([(.10, 0), (.20, .16), (.21, .20)], paintm("potk", (.30, .13, .06)), (a, hy - 1.7, 3.02), 18); [tanaman(k, a + d, hy - 1.72, 3.28 + e, .52, r) for k, d, e in (("dn_b0", -.10, .02), ("dn_b1", .12, 0), ("dn_m0", 0, -.14))]
        block(M, p + .95, p + 1.35, hy - 1.75, hy - 1.35, .34, .66, paintm("potk", (.30, .13, .06))); [tanaman("dn_m%d" % (i % 2), p + 1.15 + .1 * r.normalvariate(0, 1), hy - 1.60, .85 + .22 * i, .62 - .1 * i, r) for i in range(4)]
        [seg(M, (x0 + .30 + i * .0, hy - .06, .5), (x0 + .30, hy - .06, 4.6), .05, wht()) for i in range(1)]      # rain pipe
    for x0, x1 in ((23.5, 27.8), (31.3, 35.9), (45.7, 50.1)):      # flowers along the fence
        for x in np.arange(x0, x1, .34):
            if r.random() < .72: tanaman(r.choice(("dn_b0", "dn_b1", "dn_m0", "dn_g1", "dn_b0")), x, 2.30 + .16 * r.random(), .20 + .12 * r.random(), .56, r)
    for i in range(46):      # fallen leaves
        x, y = r.uniform(27, 56), r.uniform(-.0, 1.7); a = r.uniform(0, 6.28); c, s = cos(a) * .055, sin(a) * .055; z = .089; M.add([(x - c, y - s, z), (x + s * .5, y - c * .5, z + .012), (x + c, y + s, z), (x - s * .5, y + c * .5, z + .012)], [(0, 1, 2, 3)], paintm("gugur%d" % (i % 3), ((.55, .30, .05), (.42, .42, .08), (.60, .18, .04))[i % 3]))
    for x, y in ((27.2, 3.2), (39.0, 3.6), (47.4, 3.4)): M.ball(.24, real("batuk", "x", 1), (x, y, .06), 14); M.ball(.17, real("batuk", "x", 1), (x + .32, y - .10, .04), 12)
    for i in range(5): x = 29.6 + .16 * ((i % 2) * 2 - 1) * 0; block(M, 28.95, 30.25, 1.82 + i * .24, 2.01 + i * .24, -.02, .095, real("batuk", "x", 1)) if i < 5 else None
    [torus(M, .30 - .012 * (i % 3), .03, paintm("slang", (.10, .34, .14)), (0, 0, 0), nu=36, nv=8) for i in range(0)]
    M.done("hiasluar")
def hiasgudang():
    """beams, chains, posters, cones, a trolley, spills, a clock"""
    r = random.Random(44); M = Mesh(); x = DX; yl = paintm("dyl", (.98, .62, .03)); rd = paintm("kerucut", (.86, .20, .03)); ob = lambda: paintm("kr", (.92, .88, .78))
    for y in (-1.6, 1.1, 3.6): block(M, x - 5.9, x + 5.9, y - .10, y + .10, H - .42, H - .34, paintm("baja", (.10, .16, .22))); block(M, x - 5.9, x + 5.9, y - .10, y + .10, H - .08, H - .002, paintm("baja", (.10, .16, .22))); [seg(M, (x - 5.8 + i * .9, y, H - .36), (x - 5.8 + i * .9 + .45, y, H - .06), .028, paintm("baja", (.10, .16, .22)), 6) or seg(M, (x - 5.8 + i * .9 + .45, y, H - .06), (x - 5.8 + (i + 1) * .9, y, H - .36), .028, paintm("baja", (.10, .16, .22)), 6) for i in range(13)]
    def kerucut(a, b, s=1.0): block(M, a - .20 * s, a + .20 * s, b - .20 * s, b + .20 * s, 0, .04, rd); M.tube([(.15 * s, .04), (.115 * s, .22 * s)], rd, (a, b, 0), 22); M.tube([(.115 * s, .22 * s), (.082 * s, .36 * s)], ob(), (a, b, 0), 22); M.tube([(.082 * s, .36 * s), (.030 * s, .60 * s), (.01, .61 * s)], rd, (a, b, 0), 22)
    kerucut(x + 5.2, 1.9); kerucut(x + 4.75, 2.5, .9); kerucut(x - 5.3, 1.2)
    for a, b, k, w, h in ((3.05, 2.62, "frag", .84, .60), (-.55, 1.72, "post", .60, .80), (5.35, 2.35, "ret0", .46, .64)): front("pg%g" % a, w, h, pm(k, .8), YB - .172 if k == "frag" else YB - .07, b, x + a); block(M, x + a - .04, x + a + w + .04, YB - .168 if k == "frag" else YB - .066, YB - .02, b - .04, b + h + .04, dkw())
    cx, cz = x + 1.35, 4.28; M.tube([(.36, -.06), (.40, -.04), (.40, .06), (.36, .08)], paintm("jamr", (.12, .16, .20)), (cx, YB - .16, cz), 34, axis="y"); M.tube([(.34, -.09), (.34, .11)], paintm("jamw", (.88, .84, .72)), (cx, YB - .16, cz), 34, axis="y"); [block(M, cx + .28 * sin(a) - .012, cx + .28 * sin(a) + .012, YB - .285, YB - .273, cz + .28 * cos(a) - .03, cz + .28 * cos(a) + .03, blk()) for a in np.arange(0, 6.2, pi / 6)]; seg(M, (cx, YB - .29, cz), (cx + .10, YB - .29, cz + .16), .014, blk()); seg(M, (cx, YB - .29, cz), (cx - .22, YB - .29, cz + .10), .010, blk())
    for a, l in ((-3.9, 1.0), (.2, .75), (4.95, .8)): [torus(M, .055, .014, steel(), (x + a, 2.9, H - .40 - i * .085), nu=12, nv=6) for i in range(int(l / .085))]; block(M, x + a - .05, x + a + .05, 2.86, 2.94, H - .55 - l, H - .42 - l, yl)
    t = x - 4.5      # hand truck against the shelf
    for q in (-.24, .24): seg(M, (t + q, 3.10, .22), (t + q, 3.52, 1.62), .025, rd); M.tube([(.17, -.03), (.19, -.02), (.19, .02), (.17, .03)], blk(), (t + q * 1.35, 3.14, .19), 20, axis="x")
    for z in (.5, .9, 1.3): u = (z - .22) / 1.4; seg(M, (t - .24, 3.10 + .42 * u, z), (t + .24, 3.10 + .42 * u, z), .018, rd)
    block(M, t - .26, t + .26, 2.78, 3.12, .05, .09, steel())
    for i in range(60): a, b = r.uniform(-5.4, 5.4), r.uniform(-1.2, 3.4); q = r.uniform(0, 3.14); l, w = r.uniform(.03, .11), r.uniform(.012, .04); c, s = cos(q), sin(q); M.add([(x + a + c * p - s * v, b + s * p + c * v, .006 + (.02 if p > 0 else 0)) for p, v in ((-l, -w), (l, -w), (l, w), (-l, w))], [(0, 1, 2, 3)], r.choice((card_, card_, ob, tape))())
    M.done("hiasgudang")
def rack(M, x0, x1, y, lv, rnd, n=0):
    or_, bl = paintm("rko", (.95, .30, .03)), paintm("rkb", (.04, .20, .55))
    for x in np.linspace(x0, x1, 3):
        for q in (y, y + 1.0): block(M, x - .05, x + .05, q - .05, q + .05, 0, lv[-1] + 1.2, bl)
        for z in np.arange(.4, lv[-1] + .9, .6): seg(M, (x, y, z), (x, y + 1.0, z + .5), .015, bl, 6)
    for z in lv:
        for q in (y - .03, y + 1.0): block(M, x0, x1, q - .03, q + .03, z - .14, z, or_)
        block(M, x0, x1, y, y + 1.0, z - .03, z, steel()); x = x0 + .1
        while x < x1 - .5: w, h = rnd.uniform(.45, .95), rnd.uniform(.42, .92); w = min(w, x1 - .08 - x); block(M, x, x + w, y + .06, y + .06 + rnd.uniform(.6, .85), z, z + h, card_()); block(M, x + w / 2 - .04, x + w / 2 + .04, y + .052, y + .06, z, z + h, tape()); x += w + rnd.uniform(.03, .16)
def depot():
    old = set(bpy.data.objects); rnd = random.Random(6); x = DX; yl = paintm("dyl", (.98, .62, .03)); M = shell(x, real("seng", "corrugated_iron", 3.0, (1.12, 1.22, 1.30), 1.0, .0), real("sengs", "corrugated_iron", 3.0, (1.0, 1.10, 1.20), 1.0, .0), yl, real("beton", "beton_t11", 5.0, (.62, .64, .66), .35, -.05), left=True, right=True); M.done("depot"); M = Mesh()
    block(M, x - 5.85, x + 5.85, YB - .06, YB, .2, 1.3, paintm("dpb", (.05, .30, .56)))
    for k in range(-5, 7, 2): block(M, x + k - .09, x + k + .09, YB - .16, YB, 0, H, steel())
    rack(M, x - 5.5, x - .9, 3.75, (.42, 1.72, 3.02), rnd); front("load", 2.4, .69, pm("load", .5, .15), YB - .20, 3.9, x + 2.2); block(M, x + 2.2, x + 4.6, YB - .195, YB - .16, 3.9, 4.59, blk())
    for z0, z1 in ((-1.4, -1.28), (.95, 1.07)): S2.quad("ln%g" % z0, [(x - 5.8, z0, .004), (x + 5.8, z0, .004), (x + 5.8, z1, .004), (x - 5.8, z1, .004)], yl)
    y0, y1 = CV[1], CV[2]      # conveyor
    for q in (y0, y1): block(M, x - 5.4, x + 2.6, q - .05, q + .05, CV[0] - .16, CV[0] + .03, paintm("cvb", (.04, .22, .55)))
    for a in np.arange(x - 5.3, x + 2.6, .21): M.tube([(.075, .06 - y1), (.075, -y0 - .06)], chrome(), (a, 0, CV[0] - .075), 12, axis="y")
    for a in np.linspace(x - 5.2, x + 2.4, 5):
        for q in (y0, y1): block(M, a - .05, a + .05, q - .05, q + .05, 0, CV[0] - .16, steel())
    def pallet(px, py, n):
        for i in range(5): block(M, px - .8, px + .8, py - .62 + i * .27, py - .62 + i * .27 + .17, .16, .21, oak())
        for i in (-.7, 0, .62): block(M, px + i, px + i + .1, py - .6, py + .6, 0, .16, oak())
        z = .21
        for k in range(n):
            h = rnd.uniform(.5, .66)
            for a, b in ((-.78, -.02), (.02, .78)): block(M, px + a, px + b, py - .56, py + .56, z, z + h, card_()); block(M, px + (a + b) / 2 - .04, px + (a + b) / 2 + .04, py - .568, py - .56, z, z + h, tape())
            z += h + .004
    pallet(x + 4.9, 4.0, 4); pallet(x + 3.2, 4.2, 2)
    for a in (-3, 1.4, 4.6): lampu(M, x + a, .9, 4.25, (.72, .40, .02))
    for a in (-5.6, 5.6): block(M, x + a - .1, x + a + .1, 3.0, 3.2, 0, 1.0, yl)
    hiasgudang()
    M.done("depotb"); q = front("haz", 4.4, .35, pm("haz", .5), 0, 0); q.location = (x + 5.80, -3.0, 4.02); q.rotation_euler = (0, 0, -pi / 2)
    L = dict(d_key=area_("d_key", (x - 3.8, -4.6, 5.0), (x + .3, 1.4, 1.2), .16, 480, (1, .97, .92)), d_fill=area_("d_fill", (x + 4.6, -4.4, 4.0), (x, 1.6, 1.4), 2.8, 430, (.84, .92, 1)), d_wall=area_("d_wall", (x, 1.6, 5.1), (x, 5, 2.2), 2.4, 300, (.95, .98, 1)), d_door=area_("d_door", (x + 5.5, -3.0, 3.4), (x - 1, .5, .6), 1.4, 260, (1, .97, .9)))
    ROOM["depot"] = [o for o in bpy.data.objects if o not in old]; return L


# ------------------------------------------------------------------ open air
def dome(name, png, c, r, z=-3.0):
    n, k = 72, 18; P, UV_, F = [], [], []
    for j in range(k + 1):
        e = -.06 + (pi / 2 + .06) * j / k
        for i in range(n + 1): a = 2 * pi * i / n; P.append((c[0] + r * cos(e) * cos(a), c[1] + r * cos(e) * sin(a), z + r * sin(e))); UV_.append((i / n, j / k))
    for j in range(k):
        for i in range(n): a = j * (n + 1) + i; F.append((a, a + 1, a + n + 2, a + n + 1))
    M = Mesh(); M.add(P, F, skym(png), [UV_[i] for f in F for i in f]); o = M.done(name); o.visible_shadow = False; return o
def hills(M, c, r0, r1, top, m, seed=1, n=120, k=9, flat=()):
    """ring of rounded hills round the scene"""
    r = random.Random(seed); W = [(r.randint(2, 11), r.uniform(0, 6.28), r.uniform(.4, 1)) for _ in range(7)]; P, F = [], []
    for j in range(k + 1):
        for i in range(n):
            a = 2 * pi * i / n; h = sum(w * sin(f * a + p + j * .22) for f, p, w in W) / 4 + .9; d = min([1] + [abs((math.degrees(a) - q + 180) % 360 - 180) / w for q, w in flat]); s = sin(pi * min(1, j / k * 1.05) * .62) ** 1.6; R_ = r0 + (r1 - r0) * j / k; P.append((c[0] + R_ * cos(a), c[1] + R_ * sin(a), -.3 + top * max(.05, h) * s * min(1, d)))
    for j in range(k):
        for i in range(n): a, b = j * n + i, j * n + (i + 1) % n; F.append((a, b, b + n, a + n))
    M.add(P, F, m, smooth=True)
def disc(M, c, r, z, m, n=64): M.add([(c[0], c[1], z)] + [(c[0] + r * cos(2 * pi * i / n), c[1] + r * sin(2 * pi * i / n), z) for i in range(n)], [(0, 1 + i, 1 + (i + 1) % n, 1 + (i + 1) % n) for i in range(n)], m)
glass = lambda: P_("glass", (.05, .085, .11), .06, .9)
def window(M, x, y, z, w, h, sh=None):
    block(M, x - w / 2 - .12, x + w / 2 + .12, y - .08, y + .02, z - .12, z + h + .12, wht()); block(M, x - w / 2, x + w / 2, y - .09, y - .07, z, z + h, glass()); block(M, x - .03, x + .03, y - .12, y - .07, z, z + h, wht()); block(M, x - w / 2, x + w / 2, y - .12, y - .07, z + h * .5 - .03, z + h * .5 + .03, wht()); block(M, x - w / 2 - .2, x + w / 2 + .2, y - .22, y, z - .2, z - .1, wht())
    if sh:
        for s in (-1, 1): a = x + s * (w / 2 + .36); block(M, a - .21, a + .21, y - .06, y + .01, z - .08, z + h + .08, sh)
def house(x, y, w, d, wall, roof, dr, h=4.7, porch=None, chim=1, sh=None):
    """gabled house, front toward the street; porch = x of the front door"""
    M = Mesh(); x0, x1 = x - w / 2, x + w / 2; block(M, x0 - .06, x1 + .06, y - .06, y + d, 0, .5, real("pondasi", "red_brick_03", 1.8, (1.1, 1.05, 1.0), .8)); block(M, x0, x1, y, y + d, .5, h, wall); rz = h + d * .40; ym = y + d / 2
    for a in (x0, x1): M.add([(a, y, h), (a, y + d, h), (a, ym, rz), (a, ym, rz)], [(0, 1, 2, 3)], wall)
    for s in (-1, 1):      # roof planes with thickness
        ya = ym + s * (d / 2 + .5); za = h - .5 * (rz - h) / (d / 2); q = [(x0 - .45, ya, za), (x1 + .45, ya, za), (x1 + .45, ym, rz), (x0 - .45, ym, rz)]; M.add(q + [(a, b, c + .16) for a, b, c in q], [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (0, 3, 7, 4)], roof); block(M, x0 - .45, x1 + .45, min(ya, ya - s * .06), max(ya, ya - s * .06), za - .06, za + .17, wht())
    if chim: block(M, x1 - 1.7, x1 - .9, ym + .5, ym + 1.2, h + .8, rz + 1.0, real("pondasi", "red_brick_03", 1.8)); block(M, x1 - 1.78, x1 - .82, ym + .42, ym + 1.28, rz + .95, rz + 1.12, wht())
    for a in (x0, x1): block(M, a - .09, a + .09, y - .05, y + .12, .5, h, wht())
    dxs = porch if porch is not None else x; W_ = [q for q in np.arange(x0 + 1.25, x1 - .9, 2.35) if abs(q - dxs) > 1.5]
    for q in W_: window(M, q, y, 1.55, 1.15, 1.75, sh)
    M.done("rumah%g" % x); M = Mesh()
    if porch is not None:
        p = porch; block(M, p - 1.9, p + 1.9, y - 1.9, y, 0, .34, real("trap", "marble_01", 2.2, (1.1, 1.08, 1.04), .3, -.1)); block(M, p - 1.1, p + 1.1, y - 2.35, y - 1.9, 0, .17, real("trap", "marble_01", 2.2))
        for a in (-1.72, 1.72): block(M, p + a - .11, p + a + .11, y - 1.8, y - 1.58, .34, 3.75, wht()); block(M, p + a - .17, p + a + .17, y - 1.86, y - 1.52, .34, .6, wht())
        block(M, p - 2.0, p + 2.0, y - 2.0, y, 3.72, 3.98, wht()); q = [(p - 2.2, y - 2.25, 3.95), (p + 2.2, y - 2.25, 3.95), (p + 2.2, y + .05, 4.75), (p - 2.2, y + .05, 4.75)]; M.add(q + [(a, b, c + .12) for a, b, c in q], [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (0, 3, 7, 4)], roof)
        block(M, p - .78, p + .78, y - .10, y, .34, 3.35, wht()); block(M, p - .62, p + .62, y - .14, y - .08, .36, 3.2, dr)
        for a, b in ((-.48, -.06), (.06, .48)):
            for u, v in ((.62, 1.35), (1.55, 2.95)): block(M, p + a, p + b, y - .17, y - .13, u, v, dr)
        M.ball(.05, P_("knob", (.75, .48, .12), .2, .9), (p + .53, y - .2, 1.75), 14); block(M, p - .65, p + .65, y - 1.35, y - .45, .34, .37, real("keset", "hessian_230", .8, (1.0, .72, .45), .8)); M.done("teras%g" % x)
def pagar(x0, x1, y):
    M = Mesh(); n = int((x1 - x0) / .30)
    for z in (.42, .98): block(M, x0, x1, y, y + .06, z, z + .11, wht())
    for i in range(n + 1): a = x0 + i * (x1 - x0) / n; prism(M, [(a - .085, .06), (a + .085, .06), (a + .085, 1.22), (a, 1.36), (a - .085, 1.22)], y - .045, y, wht())
    M.done("pagar%g" % x0)
def truk(n, body, cab, png, stripe):
    """box truck, back end open to the left (-x); its floor is 1.05 above the street"""
    M = Mesh(); y0, y1 = -3.3, -.45; f = 1.05; X0, X1 = 38.4, 44.6
    block(M, X0, X1, y0, y1, f - .10, f, steel()); block(M, X0, X1, y0, y0 + .07, f, 4.5, body); block(M, X0, X1, y1 - .07, y1, f, 4.5, body); block(M, X0, X1, y0, y1, 4.43, 4.52, body); block(M, X1 - .07, X1, y0, y1, f, 4.5, body); block(M, X0, X1, y0 - .02, y1 + .02, f - .30, f - .08, stripe)
    for y in (y0 - .012, y1 - .06): block(M, X0 - .03, X0 + .10, y, y + .08, f - .1, 4.55, steel())
    block(M, X0 - .03, X0 + .10, y0, y1, 4.42, 4.55, steel()); block(M, X0 - .06, X0, y0 + .1, y1 - .1, f - .42, f - .16, blk())
    for y in (y0 + .2, y1 - .35): block(M, X0 - .08, X0 - .03, y, y + .22, f - .36, f - .22, P_("tail", (.85, .02, .01), .25, .5, .5))
    for i in range(1, 6): block(M, X0 + i * 1.03, X0 + i * 1.03 + .05, y0 - .012, y0, f, 4.45, body)
    prism(M, [(X1 + .1, .62), (X1 + 2.65, .62), (X1 + 2.65, 1.75), (X1 + 2.45, 1.95), (X1 + 1.75, 3.45), (X1 + .1, 3.5)], y0 + .12, y1 - .12, cab); prism(M, [(X1 + .75, 2.05), (X1 + 2.2, 2.05), (X1 + 1.66, 3.22), (X1 + .75, 3.22)], y0 + .10, y0 + .13, glass()); M.add([(X1 + 2.42, y0 + .3, 2.08), (X1 + 2.42, y1 - .3, 2.08), (X1 + 1.83, y1 - .3, 3.33), (X1 + 1.83, y0 + .3, 3.33)], [(0, 1, 2, 3)], glass()); block(M, X1 + .1, X1 + 2.75, y0 + .06, y1 - .06, .5, .78, blk()); block(M, X1 + .72, X1 + .75, y0 + .10, y0 + .12, .9, 3.2, blk())
    for x in (X0 + 1.25, X1 + 1.55):
        for y in (y0 + .34, y1 - .02): M.tube([(.60, 0), (.62, .05), (.62, .27), (.60, .32)], blk(), (x, y, .62), 36, axis="y"); M.tube([(.34, -.012), (.34, .33)], chrome(), (x, y, .62), 24, axis="y")
    o = M.done("truk" + n); s = front("logo" + n, 4.6, 1.78, dec(png, .4), y0 - .016, 2.05, X0 + .85); return [o, s]
def tanjakan():
    M = Mesh(); a, b = V((38.45, 0, 1.06)), V((35.2, 0, .03)); m = steel()
    M.add([(a.x, -2.9, a.z), (b.x, -2.9, b.z), (b.x, -.85, b.z), (a.x, -.85, a.z), (a.x, -2.9, a.z - .08), (b.x, -2.9, b.z - .03), (b.x, -.85, b.z - .03), (a.x, -.85, a.z - .08)], [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (3, 2, 6, 7)], m)
    for i in range(1, 15): p = a.lerp(b, i / 15); block(M, p.x - .02, p.x + .02, -2.85, -.9, p.z, p.z + .025, chrome())
    for y in (-2.9, -.85): M.add([(a.x, y, a.z + .09), (b.x, y, b.z + .09), (b.x, y, b.z), (a.x, y, a.z)], [(0, 1, 2, 3)], paintm("dyl", (.98, .62, .03)))
    return M.done("tanjakan")
GR_ = lambda: real("rumput", "leafy_grass", 3.2, (.62, 1.02, .40), .8, .1)
def jalan():
    old = set(bpy.data.objects); r = random.Random(4); M = Mesh(); c = (36, 10)
    disc(M, c, 86, -.06, GR_()); hills(M, c, 46, 84, 9, real("bukit", "leafy_grass", 11, (.50, .86, .42), .6), 3, flat=((200, 60),)); block(M, 19.2, 90, -12.4, -4.1 + 3.0, -.05, -.012, real("aspal", "aspal_t11", 3.6, (1.15, 1.15, 1.18), .6))      # street
    for x in np.arange(20, 88, 3.4): block(M, x, x + 1.8, -6.85, -6.68, -.012, -.006, P_("cat", (.86, .84, .78), .6))
    kb = real("kerb", "marble_01", 1.6, (.92, .92, .90), .4); block(M, 19.2, 90, -.30, -.10, -.05, .10, kb); block(M, 19.2, 90, -.10, 1.75, -.05, .085, real("trotoar", "marble_01", 2.4, (1.16, 1.18, 1.20), .5)); block(M, 28.5, 30.7, 1.75, 3.0, -.05, .07, real("trotoar", "marble_01", 2.4))
    M.done("tanah"); sd = lambda n, c_: real("sid" + n, "brown_planks_05", 2.6, c_, .8, .0); rf = real("gentR", "clay_roof_tiles_02", 2.4, (.95, .90, .88), 1, .1); rg = real("gentG", "clay_roof_tiles_02", 2.4, (.62, 1.0, 1.7), 1, .1, sat=.25)
    house(30.2, 5.0, 7.6, 6.0, sd("b", (.52, .92, 1.18)), rg, paintm("pinM", (.80, .06, .04)), porch=29.6, sh=paintm("shN", (.06, .16, .30))); house(41.6, 6.4, 7.4, 6.0, real("bataL", "brick_4", 2.2, (1.25, 1.12, 1.05), .9), rf, paintm("pinH", (.04, .32, .22)), porch=41.0); house(53.4, 5.6, 7.8, 6.0, sd("k", (1.55, 1.26, .55)), rg, paintm("pinM", (.80, .06, .04)), porch=53, sh=paintm("shH", (.05, .30, .18))); house(20.8, 9.5, 6.0, 5.6, sd("p", (1.5, 1.42, 1.3)), rf, paintm("pinH", (.04, .32, .22)), chim=0); house(34, 27, 8, 6, sd("k", (1.55, 1.26, .55)), rf, dkw()); house(49, 26, 8, 6, sd("p", (1.5, 1.42, 1.3)), rg, dkw()); house(20, 28, 8, 6, sd("b", (.52, .92, 1.18)), rf, dkw())
    pagar(23.4, 27.9, 1.95); pagar(31.2, 36.0, 1.95); pagar(45.6, 50.2, 1.95)
    pohon(S2.col, "island_tree_02", (35.6, 6.6, 0), 8.2, .4, .55); pohon(S2.col, "island_tree_02", (24.0, 5.6, 0), 7.2, 2.2, .55)
    for x, y, h in ((47.2, 13, 9), (27, 19, 10), (40, 21, 9), (57, 17, 10), (14, 22, 10), (66, 12, 9), (43, 32, 11)): pohon(S2.col, "island_tree_02", (x, y, 0), h, x, .14)
    semak(S2.col, "shrub_02", ((26.9, 4.3, 1.2), (27.9, 4.35, 1.0), (31.95, 4.3, 1.1), (32.9, 4.3, 1.3), (33.6, 4.4, 1.0), (38.5, 5.7, 1.2), (39.4, 5.6, 1.0), (43.6, 5.7, 1.2), (44.6, 5.7, 1.1), (50.4, 4.9, 1.2), (22.4, 8.7, 1.3))); semak(S2.col, "shrub_03", [(x, 4.25 + .25 * sin(9 * x), .5 + .2 * sin(5 * x)) for x in np.arange(26.4, 34.0, .42) if not 27.8 < x < 31.5], 1)
    pts = []
    while len(pts) < 15000:
        x, y = r.uniform(19.5, 46), r.uniform(1.85, 4.9)
        if not 28.3 < x < 30.9: pts.append((x, y, -.03))
    scatter(S2.col, "grass_bermuda_01", pts, 2.0, 1); M = Mesh(); W_ = P_("bekas", (.05, .13, .32), .35, .3); M.tube([(.05, 0), (.05, 1.35)], wht(), (32.0, 1.35, 0), 14); block(M, 31.75, 32.25, 1.12, 1.58, 1.35, 1.72, W_); block(M, 32.25, 32.29, 1.3, 1.34, 1.5, 1.95, P_("tred", (.55, .03, .02), .3, .5)); model(S2.col, "street_lamp_01", (37.2, .35, 0), 5.6, 0); M.done("kotakpos")
    hiasluar()
    dome("langit", "sky1", c, 88); L = dict(j_sun=sun("j_sun", (34, 1.5, 0), (-.62, -.95, 1.05), 4.6), j_fill=area_("j_fill", (44, -20, 13), (33, 2, 1), 5, 3600, (.78, .88, 1), far=60, near=3), j_rim=area_("j_rim", (46, 22, 17), (33, 1, 2), 3, 5200, (1, .95, .86), far=60, near=6))
    ROOM["jalan"] = [o for o in bpy.data.objects if o not in old]; old = set(bpy.data.objects); T1 = truk("S", paintm("vw", (.92, .94, .95)), paintm("vg", (.05, .52, .22)), "log2", paintm("vg", (.05, .52, .22))); T2 = truk("G", paintm("vk", (.030, .026, .045), .18), paintm("vk", (.03, .026, .045), .18), "log3", P_("vgold", (.72, .46, .10), .22, .9)); return L, dict(t1=T1, t2=T2, ramp=tanjakan())


def dunia():
    """inside the picture on the TV: a bright meadow, hills, a lake; the box and the television are as tall as houses"""
    old = set(bpy.data.objects); M = Mesh(); c = PW; g = real("padang", "leafy_grass", 4.5, (.60, 1.12, .36), .8, .1); disc(M, c, 90, 0, g); hills(M, c, 36, 88, 17, real("bukit2", "leafy_grass", 13, (.48, .94, .42), .6), 8, flat=((250, 50),)); M.done("padang"); r = random.Random(9); pts = []
    while len(pts) < 16000:
        a, d = r.uniform(0, 6.28), 13.5 * math.sqrt(r.random()); pts.append((c.x + d * cos(a), c.y - 5 + d * sin(a), 0))
    scatter(S2.col, "grass_bermuda_01", pts, 2.4, 2)
    for x, y, h in ((-19, 14, 12), (21, 17, 13), (-29, 26, 14), (31, 8, 11), (8, 33, 14), (-10, 30, 12)): pohon(S2.col, "island_tree_02", (c.x + x, c.y + y, 0), h, x, .14)
    dome("langit2", "sky2", c, 89); L = dict(w_sun=sun("w_sun", c + V((0, 0, 2)), (-.70, -.95, .95), 4.8, (1, .94, .82), .46, 60, .7), w_fill=area_("w_fill", c + V((16, -24, 12)), c + V((0, 0, 3)), 5, 4600, (.78, .88, 1), far=70, near=4), w_rim=area_("w_rim", c + V((14, 20, 18)), c + V((0, 0, 3)), 3, 5200, (1, .93, .80), far=70, near=6)); ROOM["dunia"] = [o for o in bpy.data.objects if o not in old]; return L


# ------------------------------------------------------------------ things that move
BW, BD_, BH = 3.10, .96, 2.02      # the bike box
E_ = lambda n, p=None: _emp(n, p)
def _emp(n, p):
    o = bpy.data.objects.new(n, None); S2.col.objects.link(o); o.parent = p; return o
def kid(o, p): o.parent = p; return o
class Kotak:
    """bike box, foot at the middle of its bottom, print toward -y. front panel falls open, lid turns up"""
    def __init__(s, n, png="tvp", strips=0, both=False):
        c, i, t = card_(), cardin(), .022; w, d, h = BW / 2, BD_ / 2, BH; s.root = _emp(n, None); M = Mesh(); block(M, -w, w, -d, d, 0, t, c); block(M, -w, w, d - t, d, t, h, c); block(M, -w, -w + t, -d, d - t, t, h, c); block(M, w - t, w, -d, d - t, t, h, c); block(M, -w + t, w - t, d - t - .004, d - t, t, h, i)
        for q in (-w - .002, w - .002): block(M, q, q + .004, -.13, .13, h * .66, h * .66 + .09, blk())
        s.body = kid(M.done(n + "b"), s.root); s.fr = _emp(n + "fr", s.root); s.fr.location = (0, -d, 0); M = Mesh(); block(M, -w, w, 0, t, 0, h, c); block(M, -w + .01, w - .01, t, t + .003, .01, h - .01, i); block(M, -.055, .055, -.003, 0, h - .30, h, tape()); s.fp = kid(M.done(n + "f"), s.fr)
        s.pr = []; pw, ph = 2.72, 1.632
        if png and not strips: s.pr = [kid(front(n + "p", pw, ph, dec(png), -.004, .16), s.fr)]
        for k in range(strips): u0, u1 = k / strips, (k + 1) / strips; q = front(n + "p%d" % k, pw / strips, ph, dec(png), -.004, .16, -pw / 2 + k * pw / strips); [setattr(l, "uv", (u0 + (u1 - u0) * l.uv[0], l.uv[1])) for l in q.data.uv_layers[0].data]; s.pr.append(kid(q, s.fr))
        s.tag = [kid(front(n + "t", .42, .28, dec("labl"), -.005, .05, -w + .08), s.fr)] if png == "plain" else []; [kid(front(n + "a", .30, .26, dec("arro"), -.005, h - .36, q), s.fr) for q in (w - .40, -w + .10)]
        s.lid = _emp(n + "li", s.root); s.lid.location = (0, d, h); M = Mesh(); block(M, -w, w, -2 * d, 0, 0, t, c); block(M, -.055, .055, -2 * d, 0, t, t + .003, tape()); s.lp = kid(M.done(n + "l"), s.lid); s.all = [s.body, s.fp, s.lp, *s.pr, *[o for o in s.fr.children if o.type == "MESH" and o is not s.fp and o not in s.pr]]; s.all = list(dict.fromkeys(s.all))
    def show(s, on): [setattr(o, "hide_render", not on) for o in s.all]; return on
    def put(s, loc, rz=0.0, rx=0.0, ry=0.0, k=1.0, open_=0.0, lid=0.0): s.root.location = loc; s.root.rotation_euler = (rx, ry, rz); s.root.scale = (k,) * 3; s.fr.rotation_euler = (rad(88) * open_, 0, 0); s.lid.rotation_euler = (-rad(105) * lid, 0, 0)
_km = {}
def tiruan(n, loc, rz=0.0, png="tvp", k=1.0):
    """still copy of the box in one piece, for the pile"""
    if png not in _km:
        w, d, h = BW / 2, BD_ / 2, BH; M = Mesh(); block(M, -w, w, -d, d, 0, h, card_()); block(M, -.055, .055, -d - .003, d + .003, h - .30, h + .003, tape()); M.pic((-1.36, -d - .004, .16), (1.36, -d - .004, .16), (1.36, -d - .004, 1.792), (-1.36, -d - .004, 1.792), dec(png))
        for q in (w - .40, -w + .10): M.pic((q, -d - .005, h - .36), (q + .3, -d - .005, h - .36), (q + .3, -d - .005, h - .10), (q, -d - .005, h - .10), dec("arro"))
        for q in (-w - .002, w - .002): block(M, q, q + .004, -.13, .13, h * .66, h * .66 + .09, blk())
        o = M.done("km" + png); _km[png] = o.data; o.name = n
    else: o = bpy.data.objects.new(n, _km[png]); S2.col.objects.link(o)
    o.location = loc; o.rotation_euler = (0, 0, rz); o.scale = (k,) * 3; return o
def remuk(n, seed, amt=.22, png=None):
    """crushed box: every face a grid of small squares pushed about, one corner beaten in"""
    r = np.random.default_rng(seed); M = Mesh(); w, d, h = BW / 2, BD_ / 2, BH; K = r.normal(0, 1, (6, 3)); Fq = r.uniform(1.5, 5, (6, 3)); cx = r.choice([-1, 1])
    def warp(P): q = P / np.array([w, d, h]); s = sum(np.outer(np.sin(q @ Fq[i] + i), K[i]) for i in range(6)) / 6; cn = np.clip((q[:, 0] * cx + q[:, 2] - 1.05), 0, 1)[:, None]; return P + amt * s * np.array([1, .8, 1]) * (.35 + q[:, 2:3]) - cn * np.array([cx * .55, 0, .85]) * amt * 4 + np.array([0, 0, 0])
    for o, u, v, nu, nv, sd in (((-w, -d, 0), (2 * w, 0, 0), (0, 0, h), 16, 10, 0), ((-w, d, 0), (2 * w, 0, 0), (0, 0, h), 16, 10, 0), ((-w, -d, 0), (0, 2 * d, 0), (0, 0, h), 4, 10, 0), ((w, -d, 0), (0, 2 * d, 0), (0, 0, h), 4, 10, 0), ((-w, -d, h), (2 * w, 0, 0), (0, 2 * d, 0), 16, 4, 0), ((-w, -d, 0), (2 * w, 0, 0), (0, 2 * d, 0), 16, 4, 0)):
        a, b = np.meshgrid(np.linspace(0, 1, nu + 1), np.linspace(0, 1, nv + 1), indexing="ij"); P = np.array(o) + a.ravel()[:, None] * np.array(u) + b.ravel()[:, None] * np.array(v); i = (np.arange(nu)[:, None] * (nv + 1) + np.arange(nv)).ravel(); P = warp(P); P[:, 2] = np.maximum(P[:, 2], 0); F = np.stack([i, i + nv + 1, i + nv + 2, i + 1], 1); M.add(P, F, card_())
        if png and o == (-w, -d, 0) and u[0] > 0 and v[2] > 0: uv = np.stack([a.ravel(), b.ravel()], 1); M.add(P + np.array([0, -.006, 0]), F, dec(png), uv[F.ravel()])
    return M.done(n)


class Sepeda:
    """bike, foot at z 0, looking to +x. fold = the front half turns back over the pedals; the wheels are parts of their own"""
    R_, HB, HF = .56, (-.86, 0, .60), (.90, 0, .60)
    def __init__(s, n, c, bend=0.0, spok=1.0, basket=False):
        p = paintm("sp" + n[:3], c, .22); ch, bk = chrome(), blk(); sd = P_("sadel", (.20, .075, .025), .5); s.root = _emp(n, None); s.B = V((-.12, 0, .52)); st, hd, ht = V((-.36, 0, 1.36)), V((.62, 0, 1.40)), V((.70, 0, 1.12)); B = s.B
        M = Mesh(); o = lambda q: V(q) - B; hb, hf = V(s.HB), V(s.HF); jt = B.lerp(st, .84)
        for y in (-.05, .05): e = V((0, y, 0)); seg(M, o(hb + e), o(B + e * .6), .022, p); seg(M, o(hb + e), o(jt + e * .5), .018, p)
        seg(M, o(B), o(st), .036, p); seg(M, o(st), o(st + (st - B).normalized() * .12), .024, ch); t = st + (st - B).normalized() * .15; M.add((R3.C8 - .5) * np.array([.50, .20, .09]) * np.array([1, 1, 1]) + np.array(o(t + V((-.04, 0, .03)))), R3.Q6, sd); M.ball(.10, sd, o(t + V((-.24, 0, .045))), 14); M.ball(.055, sd, o(t + V((.21, 0, .05))), 12)
        M.tube([(.17, -.012), (.17, .012)], ch, tuple(V((0, -.075, 0))), 28, axis="y"); torus(M, .165, .012, bk, (0, -.075, 0), nu=28, nv=6); seg(M, o(hb + V((0, -.075, .06))), V((0, -.075, .165)), .009, bk, 6); seg(M, o(hb + V((0, -.075, -.06))), V((0, -.075, -.165)), .009, bk, 6); s.A = kid(M.done(n + "A"), s.root); s.A.location = B
        M = Mesh(); seg(M, V((0, 0, 0)), o(ht), .042, p); seg(M, o(jt), o(hd + V((-.02, 0, -.06))), .034, p); seg(M, o(ht - V((.02, 0, .05))), o(hd + V((-.01, 0, .06))), .046, p); seg(M, o(hd), o(hd + V((-.035, 0, .22))), .024, ch); C = o(hd + V((-.035, 0, .22)))
        for q in (-1, 1): seg(M, C, C + V((.06, q * .20, .06)), .02, ch); seg(M, C + V((.06, q * .20, .06)), C + V((-.10, q * .40, .04)), .02, ch); seg(M, C + V((-.10, q * .40, .04)), C + V((-.24, q * .44, .02)), .03, sd); seg(M, o(hf + V((0, q * .06, 0))), o(ht + V((.02, q * .06, -.05))), .02, p)
        M.ball(.05, ch, C + V((.03, -.14, .09)), 12); M.ball(.07, P_("lamps", (1, .95, .8), .2, .6, 1.2), C + V((.16, 0, -.14)), 14); s.F = kid(M.done(n + "F"), s.root); s.F.location = B; s.W = []
        for k, (h, bd) in enumerate(((s.HB, bend * .5), (s.HF, bend))): q = roda(n + "w%d" % k, bd, spok if k else 1.0); q.parent = s.root; q.location = h; s.W.append(q)
        M = Mesh(); seg(M, (0, -.09, 0), (.0, -.10, -.27), .02, ch)
        block(M, -.075, .075, -.25, -.10, -.315, -.255, bk); block(M, -.055, .055, -.262, -.25, -.303, -.267, P_("pantul", (1, .30, .02), .2, .6, 1.0)); seg(M, (0, .06, 0), (0, .10, .27), .02, ch); block(M, -.07, .07, .10, .25, .26, .30, bk); s.C = kid(M.done(n + "C"), s.root); s.C.location = B; s.all = [s.A, s.F, s.C, *s.W]
    def show(s, on): [setattr(o, "hide_render", not on) for o in s.all]; return on
    def put(s, loc, rz=0.0, rx=0.0, ry=0.0, k=1.0, fold=0.0, spin=0.0, crank=0.0):
        s.root.location = loc; s.root.rotation_euler = (rx, ry, rz); s.root.scale = (k,) * 3; s.F.rotation_euler = (0, -fold, 0); d = V(s.HF) - s.B; c, q = cos(fold), sin(fold); s.W[1].location = s.B + V((d.x * c - d.z * q, 0, d.x * q + d.z * c)); s.W[0].rotation_euler = (0, spin, 0); s.W[1].rotation_euler = (0, spin, 0); s.C.rotation_euler = (0, crank, 0)
def roda(n, bend=0.0, spok=1.0, R=.56):
    M = Mesh(); torus(M, R - .035, .038, P_("ban", (.022, .022, .024), .7, .25), (0, 0, 0), bend, 1 - abs(bend) * .5, wob=.10 * abs(bend)); torus(M, R - .085, .020, chrome(), (0, 0, 0), bend, 1 - abs(bend) * .5, nv=8, wob=.10 * abs(bend)); M.tube([(.05, -.06), (.05, .06)], chrome(), (0, 0, 0), 14, axis="y"); r = random.Random(3)
    for i in range(22):
        a = 2 * pi * i / 22; e = V(((R - .09) * cos(a) * (1 - abs(bend) * .5), bend * cos(2 * a), (R - .09) * sin(a))); s = V((.04 * cos(a + .9), .045 * (1 if i % 2 else -1), .04 * sin(a + .9)))
        if r.random() < spok: seg(M, s, e, .0055, chrome(), 5)
        else: b = V((r.uniform(-.2, .2), r.uniform(-.34, -.10), r.uniform(-.2, .2))); m_ = s.lerp(e, .5); seg(M, s, m_, .0055, chrome(), 5); seg(M, m_, m_ + b * .8, .0055, chrome(), 5)
    return M.done(n)
def bungkus():
    """the bike in far too much bubble wrap, tape round it, only the bars and a wheel show"""
    M = Mesh(); nu, nv = 60, 30; u = np.linspace(0, 2 * pi, nu, endpoint=False); v = np.linspace(-pi / 2, pi / 2, nv + 1); U, W = np.meshgrid(u, v, indexing="ij"); k = 1 + .055 * np.sin(5 * U + 2 * W) + .05 * np.sin(3 * W + 4 * U + 1) + .03 * np.sin(11 * U) * np.cos(W); se = lambda c, e: np.sign(c) * np.abs(c) ** e; P = np.stack([1.62 * k * se(np.cos(W), .7) * se(np.cos(U), .8), .80 * k * se(np.cos(W), .7) * se(np.sin(U), .8), 1.12 + 1.10 * k * se(np.sin(W), .8)], -1).reshape(-1, 3); i, j = np.meshgrid(np.arange(nu), np.arange(nv), indexing="ij"); a = (i * (nv + 1) + j).ravel(); b = ((i + 1) % nu * (nv + 1) + j).ravel(); M.add(P, np.stack([a, b, b + 1, a + 1], 1), real("gelembung", "gelembung_t11", 1.3, (.92, .98, 1.06), 2.4, -.15, 0, 0, 0, .7), smooth=True)
    for x in (-.8, .1, .95):
        t = np.linspace(0, 2 * pi, 61); f = (1 - (abs(x) / 1.72) ** 2.6) ** .42; Q = np.stack([np.full(61, x), .86 * f * se(np.cos(t), .75), 1.12 + 1.17 * f * se(np.sin(t), .75)], 1); n = 61; M.add(np.concatenate([Q - np.array([.09, 0, 0]), Q + np.array([.09, 0, 0])]), [(q, q + 1, q + 1 + n, q + n) for q in range(60)], tape())
    return M.done("bungkus")
def peti():
    """the tougher box: thick boards, steel bands, bolts and a padlock"""
    M = Mesh(); w, d, h = 1.66, .44, 2.14; pw = real("petik", "brown_planks_05", 1.7, (1.35, .98, .62), 1.0); st = steel()
    for i in range(7): z = i * h / 7; block(M, -w, w, -d, -d + .07, z + .006, z + h / 7 - .006, pw); block(M, -w, w, d - .07, d, z + .006, z + h / 7 - .006, pw)
    for x in (-w, w - .07): block(M, x, x + .07, -d, d, 0, h, pw)
    block(M, -w - .03, w + .03, -d - .03, d + .03, h, h + .08, pw); block(M, -w, w, -d, d, 0, .05, pw)
    for x in (-1.52, -.52, .48, 1.48): block(M, x - .07, x + .07, -d - .025, -d, 0, h + .02, st); block(M, x - .07, x + .07, -d - .045, d + .045, h + .08, h + .10, st); [M.ball(.032, chrome(), (x, -d - .03, z), 10) for z in np.linspace(.18, h - .16, 6)]
    block(M, -.20, .20, -d - .13, -d - .02, .82, 1.16, P_("gembok", (.72, .44, .06), .25, .85)); torus(M, .13, .032, chrome(), (0, -d - .07, 1.18), nu=24); M.ball(.035, blk(), (0, -d - .13, 1.0), 10); return M.done("peti")
def lubang():
    """torn hole in boards: splinters pointing at the camera round a dark gap"""
    M = Mesh(); r = random.Random(5); pw = real("petik", "brown_planks_05", 1.7); block(M, -.30, .30, 0, .006, -.16, .16, P_("gelap", (.01, .008, .006), .9))
    for i in range(16): a = 2 * pi * i / 16; c = V((.27 * cos(a), 0, .14 * sin(a))); t = V((-sin(a), 0, cos(a))) * .07; o = V((cos(a) * r.uniform(.05, .22), -r.uniform(.16, .36), sin(a) * r.uniform(.05, .22))); M.add([c - t, c + t, c + o, c + o, c - t + V((0, .02, 0)), c + t + V((0, .02, 0))], [(0, 1, 2, 3), (5, 4, 2, 3), (0, 4, 2, 2), (1, 5, 2, 2)], pw)
    return M.done("lubang")
def forklift():
    """points to -y, forks in front; body and lift apart"""
    y, k, s = paintm("fky", (.98, .52, .02), .3), blk(), steel(); M = Mesh(); prism_y = lambda P, x0, x1, m: M.add([(x0, a, b) for a, b in P] + [(x1, a, b) for a, b in P] + [(x0, *np.mean(P, 0)), (x1, *np.mean(P, 0))], [(i, (i + 1) % len(P), (i + 1) % len(P) + len(P), i + len(P)) for i in range(len(P))] + [(i, (i + 1) % len(P), 2 * len(P), 2 * len(P)) for i in range(len(P))] + [(i + len(P), (i + 1) % len(P) + len(P), 2 * len(P) + 1, 2 * len(P) + 1) for i in range(len(P))], m)
    prism_y([(-1.05, .42), (1.35, .42), (1.62, .75), (1.62, 1.35), (1.35, 1.62), (.45, 1.62), (.30, 1.05), (-1.05, .95)], -.78, .78, y); prism_y([(.52, 1.62), (1.30, 1.62), (1.18, 1.78), (.52, 1.84)], -.45, .45, k); block(M, -.40, .40, .30, .48, 1.55, 2.3, k); block(M, -.42, .42, -.30, .32, .95, 1.42, k); block(M, -.79, .79, -1.07, -1.02, .55, .82, k)
    for a in (-.70, .70): seg(M, (a, -.92, .95), (a, -.62, 3.35), .045, k); seg(M, (a, 1.28, 1.55), (a, .95, 3.35), .045, k); seg(M, (a, -.62, 3.35), (a, .95, 3.35), .045, k)
    for q in np.linspace(-.62, .95, 7): seg(M, (-.70, q, 3.35), (.70, q, 3.35), .030, k)
    for a in (-.80, .56):
        for q, R in ((-.62, .42), (.98, .36)): M.tube([(R - .04, 0), (R, .04), (R, .20), (R - .04, .24)], k, (a, q, R), 28, axis="x"); M.tube([(R * .5, -.01), (R * .5, .25)], y, (a, q, R), 20, axis="x")
    seg(M, (0, -.75, .95), (0, -.55, 1.62), .035, k); [seg(M, (.22 * cos(p), -.52 + .06 * sin(p), 1.66 + .20 * sin(p)), (.22 * cos(p + .35), -.52 + .06 * sin(p + .35), 1.66 + .20 * sin(p + .35)), .022, k, 6) for p in np.arange(0, 6.28, .35)]; M.ball(.10, P_("suar", (1, .42, .03), .3, .6, 2.5), (0, .2, 3.46), 14)
    for a in (-.55, .55): M.ball(.10, P_("lamps", (1, .95, .8), .2, .6, 1.2), (a, -1.06, .82), 12)
    b = M.done("fkb"); M = Mesh()
    for a in (-.42, .42): block(M, a - .06, a + .06, -1.30, -1.12, .10, 3.6, s)
    for z in (.5, 1.9, 3.5): block(M, -.42, .42, -1.26, -1.16, z, z + .10, s)
    m = M.done("fkm"); M = Mesh(); block(M, -.62, .62, -1.38, -1.28, .02, .62, k)
    for a in (-.45, .45): block(M, a - .09, a + .09, -3.0, -1.30, 0, .07, chrome()); block(M, a - .09, a + .09, -1.42, -1.32, 0, .80, s)
    f = M.done("fkf"); return b, m, f


class TVb:
    """television as tall as a house: frame, glass that shows the meadow, foot; the glass can break into pieces"""
    W, H_ = 16.0, 9.2
    def __init__(s):
        s.root = _emp("tvb", None); M = Mesh(); w, h = s.W / 2, s.H_; k = P_("tvk", (.022, .023, .026), .22, .6); z0 = 1.05
        for a, b, c, d in ((-w, w, z0, z0 + .26), (-w, w, z0 + h - .26, z0 + h), (-w, -w + .26, z0, z0 + h), (w - .26, w, z0, z0 + h)): block(M, a, b, -.28, .28, c, d, k)
        block(M, -w + .1, w - .1, .06, .30, z0 + .1, z0 + h - .1, k); block(M, -1.1, 1.1, -.12, .22, .3, z0 + .1, k); block(M, -4.2, 4.2, -1.3, 1.3, 0, .32, k); s.fr = kid(M.done("tvfr"), s.root); s.br = kid(front("tvbr", s.W - .4, h - .4, P_("tvd", (.010, .011, .014), .12, .7), .04, z0 + .2), s.root); nx, nz, r = 9, 6, random.Random(12); G = [[((i + (r.uniform(-.33, .33) if 0 < i < nx else 0)) / nx, (j + (r.uniform(-.33, .33) if 0 < j < nz else 0)) / nz) for j in range(nz + 1)] for i in range(nx + 1)]; s.sh = []; Wd, Hh = s.W - .5, h - .5; m = pm("tvin", .08, .55, .9)
        for i in range(nx):
            for j in range(nz):
                q = [G[i][j], G[i + 1][j], G[i + 1][j + 1], G[i][j + 1]]; c = np.mean(q, 0); P = [((a - c[0]) * Wd, 0, (b - c[1]) * Hh) for a, b in q]; o = S2.quad("sh%d_%d" % (i, j), P, m); [setattr(l, "uv", tuple(a)) for l, a in zip(o.data.uv_layers[0].data, q)]; o.parent = s.root; at = V(((c[0] - .5) * Wd, -.06, z0 + .25 + c[1] * Hh)); o.location = at; s.sh.append((o, at, V((r.uniform(-5, 5) + (c[0] - .5) * 7, r.uniform(-11, -3), r.uniform(1, 8))), V([r.uniform(-9, 9) for _ in range(3)])))
        s.all = [s.fr, s.br] + [q[0] for q in s.sh]
    def show(s, on): [setattr(o, "hide_render", not on) for o in s.all]; return on
    def put(s, loc, rx=0.0, ry=0.0, k=1.0): s.root.location = loc; s.root.rotation_euler = (rx, ry, 0); s.root.scale = (k,) * 3
    def pecah(s, u, floor=0.0):
        """u = seconds since the glass broke (below 0: whole)"""
        for o, at, v, w in s.sh:
            if u <= 0: o.location = at; o.rotation_euler = (0, 0, 0); continue
            z = at.z + v.z * u - 9 * u * u; lim = floor + .05; un = u
            if z < lim: un = (v.z + math.sqrt(max(0, v.z ** 2 + 36 * (at.z - lim)))) / 18; z = lim
            o.location = (at.x + v.x * un, at.y + v.y * un, z); o.rotation_euler = tuple(a * un for a in w) if un == u else (pi / 2, w.y * un * .1, w.z * un)
def rol():
    M = Mesh(); M.tube([(.105, -.26), (.115, -.25), (.115, .25), (.105, .26)], P_("tinta", (.012, .012, .016), .15, .6), (0, 0, 0), 28, axis="z"); c = chrome(); seg(M, (0, 0, .26), (0, 0, .33), .018, c); seg(M, (0, 0, .33), (0, -.16, .33), .018, c); seg(M, (0, -.16, .33), (0, -.16, 0), .018, c); seg(M, (0, -.16, 0), (0, -.24, 0), .018, c); seg(M, (0, -.24, 0), (0, -.62, 0), .045, P_("tred", (.55, .03, .02), .3, .5)); return M.done("rol")
def koin():
    M = Mesh(); g = P_("koin", (.62, .27, .10), .25, .9); M.tube([(.135, 0), (.15, .008), (.15, .030), (.135, .038)], g, (0, 0, 0), 36, axis="y"); torus(M, .115, .010, g, (0, -.004, 0), nu=36, nv=6); M.tube([(.05, -.012), (.05, 0)], g, (0, 0, 0), 5, axis="y"); o = M.done("koin"); o.sisi = [front("koina", .30, .30, dec("koin", .35), -.045, -.15), front("koinb", .30, .30, dec("koin", .35), .045, -.15)]; [kid(q, o) for q in o.sisi]; return o
def hp():
    M = Mesh(); block(M, -.20, .20, -.02, .02, -.36, .36, blk()); block(M, .02, .15, .02, .035, .15, .31, P_("lensa", (.03, .04, .06), .08, .9)); s = front("layar", .37, .66, pm("shot", .3, .55), -.021, -.33); o = M.done("hp"); s.parent = o; return o, s
def palu(): M = Mesh(); seg(M, (0, 0, -.55), (0, 0, .10), .032, oak()); block(M, -.17, .12, -.055, .055, .05, .17, steel()); block(M, -.20, -.17, -.065, .065, .04, .18, steel()); return M.done("palu")
def selimut():
    """a baby blanket over the top of the box"""
    M = Mesh(); m = real("selimut", "velour_velvet", 1.0, (2.0, 2.0, 2.0), .5); m = real("selm", "rough_linen", .9, (1.75, 1.05, 1.18), .9); n = 26; w = BW / 2 - .35; d = BD_ / 2; P = []
    for i in range(n + 1):
        x = -w + 2 * w * i / n; f = .05 * sin(i * 1.3); prof = [(-d - .05 - f, BH - .62 + .05 * sin(i * .9)), (-d - .035 - f * .6, BH - .30), (-d - .03, BH - .02), (-d + .05, BH + .045), (0, BH + .06), (d - .05, BH + .045), (d + .03, BH - .02), (d + .04 + f * .6, BH - .4)]; P += [(x, a, b) for a, b in prof]
    k = 8; F = [(i * k + j, (i + 1) * k + j, (i + 1) * k + j + 1, i * k + j + 1) for i in range(n) for j in range(k - 1)]; M.add(P, F, m, smooth=True); return M.done("selimut")
def bantal(): M = Mesh(); u = np.linspace(-1, 1, 15); U, W = np.meshgrid(u, u, indexing="ij"); z = .17 * np.sqrt(np.clip((1 - U ** 4) * (1 - W ** 4), 0, 1)); i = (np.arange(14)[:, None] * 15 + np.arange(14)).ravel(); F = np.stack([i, i + 15, i + 16, i + 1], 1); m = real("bantal", "rough_linen", .7, (1.9, 1.95, 2.1), .7); [M.add(np.stack([U * .62, W * .40, s * z + .17], -1).reshape(-1, 3), F, m, smooth=True) for s in (1, -1)]; return M.done("bantal")
def uang():
    M = Mesh(); g_, w = real("uangk", "rough_linen", .6, (.62, .95, .58), .4), P_("cshw", (.75, .70, .55), .7)
    for i in range(4): a = (i * 37 % 7 - 3) * .012; block(M, -.27 + a, .27 + a, -.13, .13, i * .07, i * .07 + .06, g_); block(M, -.05 + a, .05 + a, -.133, .133, i * .07 - .001, i * .07 + .062, w)
    return M.done("uang")
def meteran():
    """measuring line between two tops: 1 m long, scaled"""
    M = Mesh(); block(M, 0, 1, -.05, .05, -.05, .05, P_("garis", (.95, .04, .02), .4, .4, .6)); return M.done("garis")
def allsets(): world((.5, .55, .62), .3); b, d, (j, jp), w = bengkel(), depot(), jalan(), dunia(); return b, d, (j, jp), w
