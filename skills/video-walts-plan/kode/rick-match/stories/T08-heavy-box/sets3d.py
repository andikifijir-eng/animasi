"""T08 sets, all real 3D: desert-town theatre (stage + house), theatre at home, office, village at night, fort gate, work table, cut through the stage.
Back of every set toward +y, camera toward -y. Figures are ~2.9 m tall."""
import math, random, bpy, numpy as np, stage2d as S2, nature3d as N3, room3d as R3, mesh3d
from mathutils import Vector as V
from stage2d import area, world, quad
from gerak import glow
PL = R3.PL; P_ = R3.paint
LINE = [.5]      # ink rule (TINTA_ATAU_3D.md): thick lines only on figures and held things (the box = 1), thin on furniture, none on buildings (0)
class Mesh(mesh3d.Mesh):
    def block(s, x, y, z, m, line=1.0): return super().block(x, y, z, m, line * LINE[0])
    def tube(s, *a, **k):
        if not LINE[0]: k["hull"] = False
        return super().tube(*a, **k)
cos, sin, pi = math.cos, math.sin, math.pi
GAIN = .62
LAMPS = []      # (object, light, energy, phase): hanging lanterns that can sway and flicker
def plaster(n, c, k=.30, size=2.2): return PL.tex_mat(n, "beige_wall_001", c, contrast=k, size=size, proj="BOX", rough=.9, bump=.35, use_var=False, rand=0)
def planks(n, c, size=2.4, rough=.6, rot=0.0, k=.6): return PL.tex_mat(n, "weathered_planks", c, contrast=k, size=size, proj="BOX", rough=rough, bump=.35, tex_rot=rot, use_var=False, rand=0)
def stone(n, c, size=1.6, k=.6): return PL.tex_mat(n, "castle_brick_01", c, contrast=k, size=size, proj="BOX", rough=.9, bump=.5, use_var=False, rand=0)
def gold(): return P_("gold", (.62, .36, .07), .28, .7)
def brass(): return P_("brass", (.50, .27, .06), .3, .7)
def iron(): return P_("iron", (.10, .105, .12), .4, .6)
def vous(): return P_("vr", (.42, .06, .035), .7), P_("vc", (.74, .58, .36), .7)
def velv(): return P_("velvg", (.012, .16, .105), .85, .12), P_("velvg2", (.40, .030, .035), .85, .12)
def point(name, loc, k, c=(1, .72, .40), r=.12):
    l = bpy.data.lights.new(name, "POINT"); l.energy = k; l.color = c; l.shadow_soft_size = r; o = bpy.data.objects.new(name, l); S2.col.objects.link(o); o.location = loc; return o


def boards(x0, x1, y0, y1, cols, seed=1, w=.34, z=0.0):
    rnd = random.Random(seed); ms = [R3.wood("fb%s%d" % (cols[0][1:], i), c, 1.7, .42, rot=1.5708, coat=.25, contrast=.55) for i, c in enumerate(cols)]; M = Mesh(); M.block((x0, x1), (y0, y1), (z - .12, z - .03), P_("gap", (.03, .015, .012)), 0); y = y0
    while y < y1 - .01:
        x = x0 - rnd.uniform(0, 2.5)
        while x < x1:
            l = rnd.uniform(2.0, 3.8); a, b = max(x, x0), min(x + l, x1); x += l
            if b > a + .02: M.block((a + .004, b - .004), (y + .004, min(y1, y + w) - .004), (z - .04, z), ms[rnd.randrange(len(ms))], 0)
        y += w
    return M.done("boards")


def drape(name, x0, x1, y, z0, z1, m, n=9, amp=.13, pinch=None, seed=0, trim=None, scallop=0.0):
    """heavy hanging cloth with deep rounded folds; pinch = (height, x to which the cloth is gathered, strength)"""
    nx, nz = n * 14, 26; u = np.linspace(0, 1, nx); v = np.linspace(0, 1, nz); U, W = np.meshgrid(u, v); ph = U * n * 2 * pi + .7 * np.sin(5 * U + seed); X = x0 + (x1 - x0) * U
    Z = z0 + (z1 - z0) * W - scallop * np.abs(np.sin(pi * U * max(1, round((x1 - x0) / 1.5)))) * (1 - W); Y = y + amp * np.sin(ph) * (.75 + .25 * (1 - W)) + .25 * amp * np.sin(2.3 * ph + 1)
    if pinch: zc, xc, k = pinch; X = X + (xc - X) * np.where(Z > zc, np.exp(-((Z - zc) / .95) ** 2), np.clip(1 - (zc - Z) / (zc - z0) * .55, 0, 1)) * k
    M = Mesh(); vv = np.stack([X, Y, Z], -1).reshape(-1, 3); i = (np.arange(nz - 1)[:, None] * nx + np.arange(nx - 1)).ravel(); M.add(vv, np.stack([i, i + 1, i + nx + 1, i + nx], 1), m, smooth=True)
    if trim:
        e = vv.reshape(nz, nx, 3)
        for k0, k1 in ((0, 1), (2, 3)) if nz else (): a, b = e[k0] + [0, -.014, 0], e[k0] * .45 + e[k1] * .55 + [0, -.014, 0]; j = np.arange(nx - 1); M.add(np.concatenate([a, b]), np.stack([j, j + 1, j + 1 + nx, j + nx], 1), trim, smooth=True)
    return M.done(name)


def arch(M, x0, x1, z0, z1, cx, a, spring, R, y, d, wall, trim=None, rim=.26, n=34):
    """wall piece with a horseshoe (R > a) or round (R = a) opening, depth d toward +y, striped arch stones in front"""
    zc = spring + math.sqrt(max(0, R * R - a * a)); t0 = math.acos(min(1, a / R)); s = np.linspace(pi + t0, -t0, n)
    c1, c2 = math.atan2(z1 - zc, x0 - cx), math.atan2(z1 - zc, x1 - cx); ang = np.array(sorted(set(list(s) + [c1, c2]), reverse=True)); arc = np.stack([cx + R * np.cos(ang), zc + R * np.sin(ang)], 1)
    I = np.concatenate([[(cx - a, z0)], [(cx - a, spring)], arc, [(cx + a, spring)], [(cx + a, z0)]]); O = []
    for px, pz in I:
        dx, dz = px - cx, pz - zc
        if pz <= zc: O.append((x0 if dx < 0 else x1, pz)); continue
        k = min((x1 - cx) / dx if dx > 1e-6 else 1e9, (x0 - cx) / dx if dx < -1e-6 else 1e9, (z1 - zc) / dz if dz > 1e-6 else 1e9); O.append((cx + dx * k, zc + dz * k))
    O = np.array(O); m = len(I); f = lambda P, yy: np.stack([P[:, 0], np.full(len(P), float(yy)), P[:, 1]], 1); j = np.arange(m - 1); q = np.stack([j, j + 1, j + 1 + m, j + m], 1)
    uv = lambda P: P / 2.4; fu = np.concatenate([uv(O), uv(I)])[q.ravel()]; M.add(np.concatenate([f(O, y), f(I, y)]), q, wall, fu); M.add(np.concatenate([f(I, y), f(I, y + d)]), q, wall)
    if trim:
        nn = 2 * (n // 4) + 1; e = np.linspace(s[0], s[-1], nn + 1)
        for i in range(nn):
            t = np.linspace(e[i] - .012, e[i + 1] + .012, 3); P = np.concatenate([np.stack([cx + r * np.cos(t), zc + r * np.sin(t)], 1) for r in (R, R + rim)]); mt = trim[i % len(trim)]; M.add(f(P, y - .05), [(0, 1, 4, 3), (1, 2, 5, 4)], mt); L = P[[0, 1, 2, 5, 4, 3, 0]]; jj = np.arange(6); M.add(np.concatenate([f(L, y - .05), f(L, y + .01)]), np.stack([jj, jj + 1, jj + 8, jj + 7], 1), mt)


def column(M, x, y, h, r, m, cap, z=0.0): M.tube([(r * 1.5, 0), (r * 1.5, .10), (r * 1.15, .16), (r * 1.15, .24), (r, .28)], cap, (x, y, z), 28); M.tube([(r, .28), (r * .94, h - .42)], m, (x, y, z), 28); M.tube([(r * 1.1, h - .42), (r * 1.1, h - .36), (r, h - .33), (r * 1.55, h - .10), (r * 1.7, h - .08), (r * 1.7, h)], cap, (x, y, z), 28)


def lantern(x, y, z, ztop, k=34, c=(1, .70, .36)):
    """pierced brass lamp on a chain; the glass glows and lights the room. Origin at the ceiling so it can sway"""
    g = brass(); M = Mesh(); L = ztop - z; at = (0, 0, -L); M.tube([(.015, -L + .30), (.015, 0)], iron(), hull=False, nu=8); M.tube([(.02, .34), (.10, .28), (.17, .20), (.20, .16), (.20, .13)], g, at); M.tube([(.15, -.16), (.18, .13)], P_("glass", c, .4, glow=2.6), at, hull=False); M.tube([(.02, -.30), (.09, -.22), (.17, -.17), (.17, -.15)], g, at)
    for i in range(8): a = i * pi / 4; M.block((.175 * cos(a) - .012, .175 * cos(a) + .012), (.175 * sin(a) - .012, .175 * sin(a) + .012), (-L - .16, -L + .14), g, 0)
    o = M.done("lantern", (x, y, ztop)); o.visible_shadow = False; p = point("lan", (0, 0, -L), k, c, .16); p.parent = o; LAMPS.append((o, p.data, k, x * 1.7 + y)); return o
def sway(t, amp=2.0, dim=1.0, f=.55):
    for o, l, k, ph in LAMPS: o.rotation_euler = (math.radians(amp * .5) * sin(6.283 * f * t + ph), math.radians(amp) * sin(6.283 * f * t + ph * .3), 0); l.energy = k * dim * (1 + .05 * sin(17 * t + ph) + .04 * sin(29 * t + ph * 2))


def seg(M, a, b, r, m, nu=14, hull=True):
    """round bar between two points"""
    a, b = V(a), V(b); Q = np.array(V((0, 0, 1)).rotation_difference(b - a).to_matrix()); L = (b - a).length; th = np.linspace(0, 2 * pi, nu, endpoint=False); i = np.arange(nu); j = (i + 1) % nu; f = np.stack([i, j, j + nu, i + nu], 1)
    for rr, mm, fl in [(r, m, 0)] + ([(r + .008, mesh3d.hullmat(), 1)] if hull else []): v = np.concatenate([np.stack([rr * np.cos(th), rr * np.sin(th), th * 0 + z], 1) for z in (-r * .4, L + r * .4)]) @ Q.T + np.array(a); M.add(v, f[:, ::-1] if fl else f, mm, smooth=True)
def wire(M, P, r, m, n=12, hull=True):
    C = [V(c) for c in N3.curve(P, max(n, 12 * len(P)))]
    for a, b in zip(C, C[1:]):
        if (b - a).length > 1e-4: seg(M, a, b, r, m, 10, hull)


def box(size=(.72, .50, .42)):
    """THE box: little wooden chest with brass corners and one handle on the lid. Foot at its origin"""
    w, d, h = size[0] / 2, size[1] / 2, size[2]; LINE[0] = 1.0; wd, wl, br, hl = R3.wood("boxw", "#b06a32", 1.1, .38, coat=.4, contrast=.8), R3.wood("boxl", "#c98444", 1.1, .38, coat=.4, contrast=.7), P_("boxbr", (.34, .165, .035), .38, .45), P_("hole", (.01, .008, .01)); M = Mesh(); e = 2.8
    M.block((-w, w), (-d, d), (.0, h * .70), wd, e); M.block((-w - .02, w + .02), (-d - .02, d + .02), (h * .70, h), wl, e); M.block((-w - .015, w + .015), (-d - .015, d + .015), (0, .045), wl, e * .7)
    for x in (-w, w - .07): [M.block((x - .012, x + .082), (-d - .032, -d - .018), z, br, 1.4) for z in ((.0, .10), (h * .70 - .08, h * .70), (h * .72, h + .012))]
    M.block((-.07, .07), (-d - .05, -d - .02), (h * .50, h * .84), br, 1.8); M.tube([(.020, -.01), (.020, .012)], hl, (0, -d - .052, h * .67), 14, "y", hull=False); M.block((-.008, .008), (-d - .066, -d - .052), (h * .56, h * .67), hl, 0)
    for x in (-.20, .20): M.block((x - .035, x + .035), (-.035, .035), (h, h + .05), br, 1.4)
    P = [(-.20, .04), (-.20, .11)] + [(.20 * cos(a), .11 + .09 * sin(a) ** .8) for a in np.linspace(pi, 0, 13)[1:-1]] + [(.20, .11), (.20, .04)]
    for a, b in zip(P, P[1:]): seg(M, (a[0], 0, h + a[1]), (b[0], 0, h + b[1]), .026, iron() if abs(a[0] + b[0]) > .27 else R3.wood("grip", "#5a2c16", .6, .4))
    LINE[0] = .5; return M.done("box")


# ------------------------------------------------------------------ the stage
def footlights(x0, x1, y, n=7, k=2.4):
    M = Mesh(); tin = brass(); r = .15
    for i in range(n):
        x = x0 + (x1 - x0) * (i + .5) / n; a = np.linspace(0, pi, 13); P = np.concatenate([[(x, y - .10, .02)], np.stack([x + r * np.cos(a), y - .10 - .05 * np.sin(a), .02 + 1.25 * r * np.sin(a)], 1)]); M.add(P, [(0, j, j + 1, j + 1) for j in range(1, 13)], tin); Q = P.copy(); Q[1:, 0] += .012 * np.cos(a); Q[1:, 2] += .014 * np.sin(a); Q[:, 1] += .006; M.add(Q, [(0, j, j + 1, j + 1) for j in range(1, 13)], R3.ink()); M.tube([(.05, 0), (.05, .06), (.02, .08)], tin, (x, y, 0), 14); M.ball(.035, P_("flm", (1, .72, .30), glow=7), (x, y, .12), 12)
    M.block((x0, x1), (y - .20, y + .10), (-.03, .02), R3.wood("trough", "#5a2c18", 1.2, .5), 1.2); M.block((x0 - 2.4, x1 + 2.4), (y - .26, y - .20), (-1.5, .0), R3.wood("front", "#7a3a20", 1.5, .45), 1.4); [M.block((x - .50, x + .50), (y - .29, y - .26), (-1.2, -.22), R3.wood("front2", "#944a28", 1.3, .4), 1.6) for x in np.arange(x0 - 1.7, x1 + 2, 1.24)]; M.block((x0 - 2.4, x1 + 2.4), (y - .31, y - .2), (-.12, -.02), gold(), 1); M.block((-5, 5), (y - 4, y - .2), (-1.6, -1.5), R3.wood("pit", "#4a2818", 1.5, .6), 0); M.done("foot")
    for i in range(n): glow("fg%d" % i, x0 + (x1 - x0) * (i + .5) / n, y - .16, .20, .34, .55, (1, .62, .25))
    l = area("footl", ((x0 + x1) / 2, y + .05, .10), ((x0 + x1) / 2, 2.2, 1.6), 1, k * n, (1, .70, .38)); l.data.shape = "RECTANGLE"; l.data.size = x1 - x0; l.data.size_y = .12; return l


def stage(home=False, key=300, spot=150):
    key, spot = key * GAIN, spot * .42
    """returns the lights by name. Boards end at y=-1.9 (footlights); cloth at y=2.7"""
    world((.30, .30, .46), .22); L = {}; tr = gold()
    if home: cl, cl2 = P_("velvb", (.030, .085, .30), .85, .12), P_("velvb2", (.05, .13, .42), .85, .12); boards(-4.6, 4.6, -1.9, 3.2, ("#8a5a34", "#7a4c2a", "#96663c"), 4)
    else: cl, cl2 = velv(); boards(-4.6, 4.6, -1.9, 3.2, ("#865030", "#774326", "#925d38", "#6c3c20"), 2)
    drape("back", -4.6, 4.6, 2.7, 0.02, 5.4, cl, 22, .12, seed=1, trim=tr); drape("val", -4.2, 4.2, .9, 3.75, 5.3, cl2, 16, .08, seed=3, trim=tr, scallop=.42)
    for s in (-1, 1): drape("leg%d" % s, *sorted((s * 1.75, s * 4.3)), 1.15, .02, 5.3, cl2, 7, .13, (1.55, s * 2.95, .62), 2 + s, tr)
    M = Mesh()
    if home: mr, wp = P_("marb", (.62, .60, .58), .3, .5), R3.pic("dam", "wp_dam", .8, rep=(2, 1.5)); [column(M, s * 2.35, -.6, 3.3, .17, mr, tr) for s in (-1, 1)]; arch(M, -3.2, 3.2, 0, 6.2, 0, 2.05, 3.2, 2.05, -.35, .3, wp, (tr, mr), .22)
    else:
        z = R3.pic("zel", "zell", .35, spec=.5); arch(M, -3.4, 3.4, 0, 6.4, 0, 2.02, 2.75, 2.22, -.35, .3, plaster("stw", "#e8d2a6"), vous(), .34, 46)
        for s in (-1, 1): column(M, s * 2.20, -.62, 2.75, .13, P_("marb", (.62, .56, .46), .3, .5), tr); [M.pic((x, -.365, zz), (x + .6, -.365, zz), (x + .6, -.365, zz + .6), (x, -.365, zz + .6), z) for x in ((2.36, 2.96) if s > 0 else (-2.96, -3.56)) for zz in (.1, .7)]; lantern(s * 1.42, .35, 2.95, 5.2, 26)
        r = quad("rug", [(-1.9, -.95, .012), (1.9, -.95, .012), (1.9, 1.15, .012), (-1.9, 1.15, .012)], R3.pic("rug", "rug", .95, spec=.05))
        for i, c in enumerate(((0, 1), (0, 0), (1, 0), (1, 1))): r.data.uv_layers[0].data[i].uv = c
    M.done("pros"); L["foot"] = footlights(-2.0, 2.0, -1.72); L["key"] = area("key", (-3.0, -4.6, 5.6), (0, 0, .9), .9, key, (1, .84, .60)); L["fill"] = area("fill", (4.2, -6, 3), (0, 0, 1.2), 3.5, 60, (.60, .68, 1)); L["spot"] = area("spot", (.5, -1.5, 5.6), (0, -.1, .2), .5, spot, (1, .86, .62)); L["spot"].data.spread = math.radians(40); L["rim"] = area("rim", (2.4, 2.2, 4.4), (0, 0, 1.4), .8, 70, (.55, .75, 1)); return L


def side_table(x, y):
    M = Mesh(); cl = P_("tcl", (.30, .035, .24), .8, .1); M.tube([(.52, 0), (.46, .9), (.50, 1.16), (.50, 1.19)], cl, (x, y, 0), 36); M.tube([(.505, 1.06), (.515, 1.10), (.505, 1.12)], gold(), (x, y, 0), 36, hull=False); M.tube([(.16, 1.19), (.05, 1.24), (.03, 1.45), (.07, 1.5), (.13, 1.52), (.10, 1.60)], brass(), (x - .1, y, 0)); M.tube([(.045, 1.58), (.04, 1.86)], P_("wax", (.82, .76, .62), .5), (x - .1, y, 0), 16); M.ball(.04, P_("flm", (1, .72, .30), glow=7), (x - .1, y, 1.91), 12); M.tube([(.10, 1.19), (.13, 1.30), (.06, 1.40), (.05, 1.48)], P_("vial", (.05, .25, .35), .15, .7), (x + .22, y - .1, 0)); M.done("stable"); point("cand", (x - .1, y - .05, 1.98), 14)


# ------------------------------------------------------------------ the house: rows of people, boxes behind them
ROWS = ((1.2, .0), (2.45, .42), (3.7, .84))
def house(home=False, warm=1.0):
    world((.30, .28, .42), .24); L = {}; tr = gold(); mb = P_("marb", (.62, .56, .46), .3, .5)
    if home: wl, w2, rd, se = R3.pic("dam", "wp_dam", .8, rep=(2, 1.5)), P_("ivory", (.70, .64, .54), .5), P_("velvr", (.10, .03, .16), .85, .1), P_("seat", (.05, .11, .36), .8, .12); t2, R_, top = (tr, w2), 1.0, tr
    else: wl, w2, rd, se = plaster("stw", "#e2c694"), plaster("stw2", "#c8935a"), P_("dk", (.10, .030, .040), .9, .05), R3.wood("bench", "#8a4a24", 1.4, .45); t2, R_, top = vous(), 1.10, R3.wood("benchr", "#a8602f", 1.4, .4)
    M = Mesh(); fl = R3.wood("hfl", "#6a3c22", 1.5, .6)
    for y, z in ROWS: M.block((-5, 5), (y - .62, y + .64), (-1.2, z), fl, 1); M.block((-5, 5), (y - .50, y - .40), (z, z + .86), se, 1.6); M.block((-5, 5), (y - .54, y - .36), (z + .86, z + .95), top, 1.4); [M.block((x - .03, x + .03), (y - .53, y - .37), (z, z + .9), tr if home else se, 1) for x in np.arange(-4.4, 4.5, 1.1)]
    M.block((-5, 5), (4.34, 5.1), (-1.2, .84), fl, 0); W = 1.9
    for z0, z1 in ((.84, 4.15), (4.15, 7.6)):
        for i in range(-2, 3):
            cx = i * W; a = .66; arch(M, cx - W / 2, cx + W / 2, z0, z1, cx, a, z0 + 1.75, a * R_, 5.05, .30, wl, t2, .17, 26); M.block((cx - a, cx + a), (4.96, 5.08), (z0 + .82, z0 + .92), t2[0], 1.2); [M.tube([(.035, 0), (.05, .2), (.025, .42), (.045, .8)], w2, (x, 5.02, z0 + .02), 10, hull=False) for x in np.linspace(cx - a + .1, cx + a - .1, 7)]; column(M, cx + W / 2, 4.93, z1 - z0 - .26, .085, mb, tr, z0)
        M.block((-5, 5), (4.80, 5.08), (z1 - .26, z1), w2, 1.4); M.block((-5, 5), (4.76, 5.0), (z1 - .07, z1), tr, .8)
    M.block((-5, 5), (6.4, 6.5), (-1, 8), rd, 0); M.done("house")
    for s in (-1, 1): drape("hd%d" % s, *sorted((s * 2.2, s * 3.6)), 4.6, .8, 7, se if home else velv()[1], 4, .10, (2.6, s * 3.1, .5), s, tr)
    if home: chandelier(0, 3.5, 4.6, 7.4)
    else: [lantern(x, y, z, 7.4, 30 * warm) for x, y, z in ((-1.25, 3.1, 3.75), (1.25, 3.1, 3.75), (0, 4.2, 4.25))]
    L["back"] = [point("boxl", (x, 5.75, 2.9), 10 * warm, (1, .62, .30)) for x in (-1.9, 0, 1.9)]
    L["key"] = area("key", (-2.6, -2.4, 4.6), (0, 2.2, 1.5), 1.2, 250 * warm, (1, .82, .58)); L["low"] = area("low", (.8, -2.0, .2), (0, 2.0, 1.8), 1.6, 50 * warm, (1, .66, .36)); L["fill"] = area("fill", (4, -3, 3.4), (0, 2.4, 1.6), 3, 55, (.6, .68, 1)); return L


def chandelier(x, y, z, ztop):
    M = Mesh(); g = gold(); M.tube([(.02, .5), (.02, ztop - z)], g, hull=False, nu=8); M.tube([(.05, -.35), (.14, -.2), (.08, 0), (.16, .15), (.05, .5)], g)
    for i in range(10): a = i * .6283; P = [(r * cos(a), r * sin(a), h) for r, h in ((.08, .05), (.35, -.14), (.62, -.05), (.68, .10))]; wire(M, P, .014, g, 5); p = (P[-1][0], P[-1][1], 0); M.tube([(.06, .10), (.06, .13)], g, p, 12); M.tube([(.025, .13), (.025, .32)], P_("wax", (.82, .76, .62), .5), p, 10); M.ball(.035, P_("flm", (1, .72, .30), glow=7), (p[0], p[1], .37), 10)
    o = M.done("chand", (x, y, z)); point("chl", (x, y, z + .2), 70, (1, .80, .52), .5); return o


# ------------------------------------------------------------------ office at dusk
def office():
    world((.50, .36, .42), .20); wl = plaster("ofw", "#c9a06a"); dk = R3.wood("dark8", "#5a2e1a", 1.4, .5); wax = P_("wax", (.82, .76, .62), .5); boards(-4, 4, -5, 2.0, ("#7a4a2c", "#6a3e24", "#86553a"), 6); M = Mesh(); arch(M, .35, 2.75, 1.0, 4.4, 1.55, .72, 1.95, .78, 2.0, .35, wl, vous(), .18)
    for x, z in (((-4, .35), (0, 4.4)), ((2.75, 4), (0, 4.4)), ((.35, 2.75), (0, 1.0))): M.block(x, (2.0, 2.2), z, wl, 0)
    M.block((.80, 2.3), (1.86, 2.2), (1.0, 1.10), dk, 1.2); M.block((-4, 4), (1.95, 2.0), (0, .22), dk, 1); M.block((-4, 4), (-5, 2.2), (4.4, 4.6), wl, 0); [M.block((x - .12, x + .12), (-5, 2), (4.1, 4.4), dk, 1.2) for x in (-2.6, -.2, 2.2)]; [M.tube([(.022, 1.1), (.022, 2.9)], iron(), (x, 2.12, 0), 10) for x in (1.18, 1.55, 1.92)]
    M.block((-2.42, -.02), (1.90, 2.0), (1.30, 3.02), dk, 1.6); M.front((-2.34, -.10), 1.89, (1.38, 2.94), R3.pic("map", "map", .8, spec=.1)); M.done("of")
    M = Mesh(); M.block((-1.25, 1.25), (-.30, .55), (.98, 1.08), dk, 2); M.block((-1.15, 1.15), (-.22, .47), (.10, .98), R3.wood("desk8", "#7a4426", 1.4, .4, coat=.4), 1.4); [M.block((x0, x0 + .66), (-.25, -.22), (.2, .88), dk, 1.4) for x0 in (-1.08, -.33, .42)]; pp = P_("paper", (.80, .72, .56), .8); [M.block((-.95 + i * .012, -.45 + i * .012), (-.1, .30), (1.08 + i * .012, 1.09 + i * .012), pp, .6) for i in range(7)]; M.tube([(.07, 1.08), (.08, 1.16), (.04, 1.2)], iron(), (.62, .05, 0), 16); M.tube([(.14, 1.08), (.05, 1.12), (.03, 1.42), (.06, 1.46)], brass(), (1.0, .2, 0), 18); M.tube([(.03, 1.46), (.028, 1.66)], wax, (1.0, .2, 0), 12); M.ball(.036, P_("flm", (1, .72, .30), glow=7), (1.0, .2, 1.70), 10); M.done("desk")
    quad("dusk", [(-6, 9, -2), (9, 9, -2), (9, 9, 8), (-6, 9, 8)], R3.pic("dsk", "out_sky_dusk2", 1, glow=1.0)); M = Mesh(); mud = P_("mudd", (.16, .07, .07), .9); rnd = random.Random(4); [M.block((x, x + 1.1), (6, 7), (-1, rnd.uniform(1.3, 2.5)), mud, 0) for x in np.arange(-1, 6, 1.05)]; M.tube([(.5, 0), (.5, 3.2), (.6, 3.25), (.6, 3.4), (.3, 3.5), (.02, 4.1)], mud, (3.1, 6.6, 0), 20); M.done("town")
    return dict(key=area("key", (-2.6, -4, 3.8), (0, .3, 1.5), 1.1, 150, (1, .80, .56)), win=area("win", (1.9, 3.6, 2.6), (-.3, -.6, .9), 1.0, 170, (1, .42, .16)), fill=area("fill", (4, -5, 3), (0, 0, 1.4), 3, 45, (.62, .62, 1)), cand=point("cand", (1.0, .05, 1.78), 12))


# ------------------------------------------------------------------ outdoors
def palm(x, y, h, s=1.0, seed=0):
    rnd = random.Random(seed); tx = x + .06 * h; N3.limb("palmt", [(x, y, -.05), (x + .03 * h, y, h * .35), (x + .055 * h, y, h * .7), (tx, y, h)], .17 * s, .10 * s, N3.lit("pbark", rough=.9, haze=None), nu=60, seed=seed, tan=(.36, .23, .13), dark=(.05, .03, .02)); vs, fs, cs = [], [], []; n = 0
    for i in range(19):
        a = i * 2.399 + rnd.random() * .3; up = rnd.uniform(.15, 1.0); Lr = s * rnd.uniform(1.5, 2.0); d = np.array([cos(a), sin(a), 0]); sd = np.array([-sin(a), cos(a), 0])
        for j in range(28):
            u = (j + 1) / 29; p = np.array([tx, y, h]) + d * Lr * u + np.array([0, 0, 1]) * s * (up * 1.5 * u - 2.3 * u * u * (1 - .35 * up)); ll = s * .46 * sin(pi * min(1, u * .92 + .08)) ** .7
            for q in (-1, 1): e = p + sd * q * ll + d * ll * .55 - np.array([0, 0, .30 * ll]); w = d * .035 * s; vs += [p - w, p + w, e]; fs.append((n, n + 1, n + 2)); n += 3; g = rnd.uniform(.7, 1.25); cs += [(.10 * g, .22 * g, .03 * g)] * 2 + [(.28 * g, .42 * g, .07 * g)]
    N3.put(N3.mesh("fr", np.array(vs), [np.array(fs)], np.array(cs), N3.lit("pleaf", trans=.3, rough=.5, spec=.35, haze=None), False), "fronds")


def mudhouse(M, x0, x1, y0, y1, h, m, dk, dome=False, door=True, win=()):
    cx = (x0 + x1) / 2; a = .42
    if door: arch(M, x0, x1, 0, h, cx, a, 1.55, a * 1.12, y0, .25, m, None, n=22); M.block((x0 + .02, x1 - .02), (y0 + .25, y1), (0, h - .02), dk, 0); M.block((x0, x0 + .02), (y0, y1), (0, h), m, 0); M.block((x1 - .02, x1), (y0, y1), (0, h), m, 0)
    else: M.block((x0, x1), (y0, y1), (0, h), m, 0)
    M.block((x0 - .05, x1 + .05), (y0 - .05, y1), (h, h + .16), m, .6); [M.tube([(.045, 0), (.045, .32)], R3.wood("beam", "#5a3820", .8, .8), (x, y0 + .06, h - .28), 10, "y") for x in np.arange(x0 + .25, x1 - .1, .42)]
    for x in win: M.block((x - .16, x + .16), (y0 - .012, y0 + .02), (h * .68 - .24, h * .68 + .24), P_("winl", (1, .52, .16), .5, glow=1.7), 1)
    if dome: r = min(x1 - x0, y1 - y0) * .42; M.tube([(r * 1.04, 0), (r * 1.04, .16)] + [(r * cos(t), .16 + r * sin(t)) for t in np.linspace(0, 1.5, 12)] + [(.03, .18 + r), (.03, .5 + r)], m, (cx, (y0 + y1) / 2, h + .12), 36)


def village():
    """night: moon, a stone step in the middle of a small square, mud houses round it"""
    LINE[0] = 0
    world((.10, .14, .42), .30); S2.quad("sky", [(-30, 40, -8), (30, 40, -8), (30, 40, 52), (-30, 40, 52)], R3.pic("skn", "skyn", 1, glow=1.0)).visible_shadow = False; m, m2, dk = plaster("mud", "#c08a58", .4), plaster("mud2", "#d4b088", .35), P_("indark", (.02, .012, .02), .9); quad("gr", [(-30, -9, 0), (30, -9, 0), (30, 40, 0), (-30, 40, 0)], PL.tex_mat("sand", "dirt_floor", "#b98d5a", contrast=.5, size=2.5, proj="BOX", rough=.95, bump=.5, use_var=False, rand=0)); M = Mesh()
    mudhouse(M, -4.6, -1.75, 2.2, 5, 3.3, m, dk, win=(-4.1, -2.2)); mudhouse(M, -1.2, 1.5, 4.6, 7.5, 3.0, m2, dk, True, win=(-.8, 1.1)); mudhouse(M, 2.0, 5.0, 2.6, 6, 3.9, m, dk, win=(2.5, 4.4)); mudhouse(M, -3.6, -.6, 8, 11, 4.9, m, dk, False, False, (-2.6, -1.4)); mudhouse(M, 1.2, 3.6, 9, 11, 5.4, m2, dk, True, False, (2.0,)); M.tube([(.66, 0), (.64, .40), (.60, .42)], stone("stp", "#a8845c"), (0, 1.6, 0), 36)
    M.done("vil"); LINE[0] = .5; palm(-2.3, 6.3, 5.6, 1.1, 3); palm(3.9, 8.0, 6.4, 1.2, 5); return dict(sun=N3.sun((.45, .35, .8), 1.1, (.50, .62, 1.0), .6), fill=area("fill", (-4, -6, 4), (0, 1, 1.4), 3, 60, (.45, .55, 1)), fire=point("fire", (0, 1.1, 2.6), 60, (1, .50, .18), .2))


def gate():
    """harbour fort in full sun"""
    LINE[0] = 0
    world((.62, .76, 1.0), .60); S2.quad("sky", [(-60, 80, -18), (60, 80, -18), (60, 80, 102), (-60, 80, 102)], R3.pic("skd", "skyday", 1, glow=1.0)).visible_shadow = False; st = stone("fort", "#e2be84", 2.6, .5); quad("gr", [(-40, -12, 0), (40, -12, 0), (40, 80, 0), (-40, 80, 0)], PL.tex_mat("pave", "cobblestone_05", "#d8b684", contrast=.5, size=3.2, proj="BOX", rough=.95, bump=.6, use_var=False, rand=0)); M = Mesh()
    arch(M, -3.0, 3.0, 0, 6.2, 0, 1.15, 2.7, 1.28, 8.0, 1.6, st, vous(), .38, 40); [M.block((x + .08, x + .62), (7.9, 8.5), (6.2, 6.85), st, 1) for x in np.arange(-3.0, 3.0, .86)]; M.block((-3.05, 3.05), (7.86, 8.1), (5.75, 5.95), stone("fort2", "#cfa468", 2.6, .5), 1.2); M.block((-3, 3), (8.0, 9.6), (6.1, 6.2), st, 0)
    for s in (-1, 1):
        x = s * 4.1; M.tube([(1.35, 0), (1.15, 7.2), (1.32, 7.3), (1.32, 7.75)], st, (x, 8.4, 0), 40); [M.block((x + 1.18 * cos(a) - .2, x + 1.18 * cos(a) + .2), (8.4 + 1.18 * sin(a) - .2, 8.4 + 1.18 * sin(a) + .2), (7.75, 8.3), st, 1) for a in np.arange(0, 6.28, .785)]; M.block(sorted((s * 5.2, s * 20)), (8.6, 9.6), (0, 4.6), st, 0); [M.block((xx, xx + .55), (8.5, 9.1), (4.6, 5.2), st, 1) for xx in (np.arange(5.4, 14, .95) if s > 0 else np.arange(-14, -5.4, .95))]; M.tube([(.04, 0), (.04, 2.5)], iron(), (x, 8.4, 7.7), 10); [M.block((x + .05 + k * .42, x + .47 + k * .42), (8.38, 8.40), (9.3, 10.1), P_("fl%d" % k, c, .8), .6) for k, c in enumerate(((.03, .07, .30), (.75, .72, .66), (.55, .03, .04)))]
    M.block((-1.15, 1.15), (9.7, 9.9), (0, 4.4), P_("indark2", (.10, .06, .05), .9), 0); M.done("fort"); LINE[0] = .5; [palm(*a) for a in ((-3.4, 5.6, 5.4, 1.15, 1), (3.7, 6.4, 6.0, 1.25, 2), (6.4, 12, 8.6, 1.5, 4), (-7, 12, 8.2, 1.5, 6))]; return dict(sun=N3.sun((-.50, -.66, .62), 4.4, (1, .92, .76), .8))


def sack(M, x, y, z, top): wire(M, [(x, y, top), (x + .03, y, top - 1), (x - .02, y, z + 1), (x, y, z + .5)], .03, P_("rope", (.42, .28, .13), .9)); M.tube([(.05, 0), (.17, .12), (.18, .34), (.07, .48), (.05, .52)], P_("sack", (.36, .25, .14), .95, .05), (x, y, z), 20)
def crate(M, x, y, z, w=.84, h=.64, d=.7): c, dk = R3.wood("crt", "#9a6638", 1.2, .7), R3.wood("dark8", "#5a2e1a", 1.4, .5); M.block((x - w / 2, x + w / 2), (y, y + d), (z, z + h), c, 2); [M.block((x - w / 2, x + w / 2), (y - .03, y), q, dk, 1) for q in ((z + .05, z + .15), (z + h - .15, z + h - .05))]


def bench():
    """behind the scenes: work table for the box"""
    world((.28, .26, .42), .20); dk = R3.wood("dark8", "#5a2e1a", 1.4, .5); M = Mesh(); M.block((-4, 4), (1.9, 2.1), (-.1, 5), planks("bsw", "#7a5030", 2.4, .75, 1.5708, .5), 0); [M.block((x - .02, x + .02), (1.87, 1.9), (0, 5), dk, .6) for x in np.arange(-4, 4, .5)]; M.block((-1.9, 1.9), (-.55, .62), (.90, 1.02), R3.wood("oak8", "#b87840", 1.4, .4, coat=.3), 2); M.block((-1.8, 1.8), (-.48, .55), (.72, .90), dk, 1.4); [M.block((x - .08, x + .08), (-.45, -.29), (0, .72), dk, 1.4) for x in (-1.7, 1.7)]; M.block((-1.9, 1.9), (1.45, 1.88), (3.02, 3.10), dk, 1.4); rnd = random.Random(8)
    for i, x in enumerate(np.arange(-1.7, 1.8, .34)): c = ((.05, .25, .35), (.45, .08, .05), (.45, .30, .07), (.10, .30, .12))[i % 4]; h = rnd.uniform(.25, .5); M.tube([(.11, 0), (.12, h * .6), (.045, h * .8), (.05, h)], P_("bot%d" % (i % 4), c, .18, .7), (x, 1.62, 3.10), 18)
    [crate(M, s, 1.15, j * .66) for s, n in ((-1.5, 3), (1.35, 2)) for j in range(n)]; [sack(M, x, 1.66, 1.98, 5) for x in (-.75, .85)]; M.done("bench"); boards(-4, 4, -4, 1.9, ("#6a3e24", "#5c341c"), 6); lantern(.95, .75, 2.65, 5, 34); return dict(key=area("key", (-2.2, -3.2, 3.9), (0, 0, 1.3), .9, 130, (1, .82, .58)), fill=area("fill", (3.4, -4, 2.6), (0, 0, 1.3), 2.5, 35, (.6, .68, 1)))


# ------------------------------------------------------------------ the stage cut open
MAG = (0.0, .25); FZ = -.16; SW = (4.55, .62, 1.42)      # magnet x, y; underside of the boards; switch
def section():
    """stage (z 0) over the dark room with the electromagnet; behind the side cloth at x 2.7: the wings with the switch. Cut face at y=-.35"""
    world((.20, .20, .40), .24); C = -.35; boards(-5, 2.75, C, 2.6, ("#a86a3c", "#98592f", "#b67a48", "#8c5028"), 2); boards(2.75, 7.5, C, 2.6, ("#6a4028", "#5c3520"), 5); cut = R3.wood("cut", "#d8a060", .9, .6, contrast=.5); dk = R3.wood("dark8", "#5a2e1a", 1.4, .5); M = Mesh(); X0 = (-5, 7.5)
    [M.block((x + .006, x + .334), (C - .03, C), (-.05, .004), cut, 1.1) for x in np.arange(-4.9, 7.4, .34)]; M.block(X0, (C - .05, C + .10), (-.30, -.05), dk, 1.8); [M.block((x - .09, x + .09), (C + .10, 2.6), (-.34, -.10), dk, 1.2) for x in (-2.4, -.9, .9, 2.4, 3.9)]; [M.block((x - .12, x + .12), (1.2, 1.44), (-3.3, -.3), dk, 1.6) for x in (-2.4, 2.4)]
    M.block(X0, (2.2, 2.5), (-3.5, -.12), stone("under", "#8c86a0", 1.5, .65), 0); M.block(X0, (C, 2.3), (-3.6, -3.3), stone("under2", "#6c6680", 1.5, .6), 0); [M.block(X0, (C - .05 - i * .005, C + .05), z, P_("e%d" % i, c, .95), 1.2) for i, (z, c) in enumerate((((-3.75, -3.3), (.26, .12, .06)), ((-4.6, -3.75), (.16, .07, .05)), ((-7, -4.6), (.10, .05, .06))))]; rnd = random.Random(3); [M.ball(rnd.uniform(.05, .16), P_("peb", (.30, .24, .22), .9), (rnd.uniform(-3, 6), C - .06, rnd.uniform(-5.4, -3.9)), 12) for _ in range(34)]
    # electromagnet: iron core, two copper coils, on a timber stand right under the box
    x, y = MAG; cu = P_("cop", (.62, .23, .07), .3, .7); ir = iron(); bob = R3.wood("bob", "#7a3a1c", .8, .4); M.block((x - .62, x + .62), (y - .24, y + .24), (-1.72, -1.48), ir, 2)
    for s in (-1, 1):
        at = (x + s * .36, y, 0); M.tube([(.13, -1.5), (.13, FZ - .16)], ir, at, 28); M.tube([(.20, FZ - .19), (.20, FZ - .155)], ir, at, 28); [M.tube([(.30, z), (.30, z + .05)], bob, at, 32) for z in (-1.46, -.50)]; P = []
        for i in range(15): z = -1.41 + i * .0607; P += [(.235, z), (.265, z + .03)]
        M.tube(P + [(.235, -.50)], cu, at, 36); M.block((x + s * .5 - .08, x + s * .5 + .08), (y - .2, y + .2), (-3.3, -1.72), dk, 1.6)
    M.block((x - .75, x + .75), (y - .28, y + .28), (-1.82, -1.72), dk, 1.6)
    for i in range(4): bx = -1.95 + i * .30; M.tube([(.12, -2.66), (.12, -2.12)], P_("jar", (.12, .42, .46), .15, .7), (bx, .5, 0), 20); M.tube([(.04, -2.12), (.04, -2.0)], cu, (bx, .5, 0), 12)
    crate(M, -1.5, .25, -3.3, 1.35, .64, .53); crate(M, 1.55, 1.2, -3.3, .9, .7); crate(M, 1.9, 1.35, -2.6, .7, .55); crate(M, 3.6, 1.3, -3.3, 1.0, .8); M.tube([(.34, 0), (.42, .45), (.34, .9)], R3.wood("crt", "#9a6638", 1.2, .7), (3.0, 1.0, -3.3), 28); [M.tube([(r, z), (r, z + .07)], iron(), (3.0, 1.0, -3.3), 28) for r, z in ((.40, .16), (.40, .66))]
    wr, wb = P_("wred", (.50, .03, .03), .45), P_("wyel", (.50, .28, .06), .45); sx, sy = SW[0], SW[1]
    wire(M, [(-.96, .45, -1.98), (-.75, .2, -2.2), (-.5, .1, -1.75), (-.45, .02, -1.44)], .024, wr); wire(M, [(.45, .02, -1.44), (.75, -.02, -1.95), (1.4, 0, -2.15), (2.1, .05, -1.7), (2.9, .1, -1.1), (3.7, .2, -.75), (4.4, .4, -.5), (sx - .08, .52, -.1), (sx - .08, sy + .06, .6), (sx - .08, sy + .04, 1.02)], .030, wr, 14); wire(M, [(-1.95, .45, -1.98), (-1.2, -.05, -2.75), (.6, -.1, -2.85), (2.2, 0, -2.35), (3.4, .1, -1.45), (4.5, .4, -.85), (sx + .10, .52, -.1), (sx + .10, sy + .06, .6), (sx + .10, sy + .04, 1.02)], .024, wb, 14)
    # wings: post with the switch board
    M.block((2.75, 7.5), (2.3, 2.5), (0, 6), planks("bsw", "#7a5030", 2.4, .75, 1.5708, .5), 0); M.block((sx - .13, sx + .13), (sy + .10, sy + .30), (0, 6), dk, 1.6); M.block((sx - .30, sx + .30), (sy, sy + .10), (SW[2] - .42, SW[2] + .42), R3.wood("swb", "#b87840", 1.0, .4, coat=.3), 2); [M.block((sx + s * .10 - .04, sx + s * .10 + .04), (sy - .06, sy), z, brass(), 1.6) for s in (-1, 1) for z in ((SW[2] - .34, SW[2] - .22), (SW[2] + .12, SW[2] + .24))]
    [sack(M, xx, 2.1, 1.9, 6) for xx in (3.25, 6.2)]; crate(M, 6.1, 1.3, 0); M.done("sect"); drape("bk", -5, 2.6, 2.4, .02, 6, velv()[0], 18, .12, seed=1, trim=gold())
    M = Mesh(); z_ = np.linspace(.02, 6, 20); yy = np.linspace(C, 2.4, 90); Y, Z = np.meshgrid(yy, z_); X = 2.72 + .09 * np.sin(Y * 15); i = (np.arange(19)[:, None] * 90 + np.arange(89)).ravel(); M.add(np.stack([X, Y, Z], -1).reshape(-1, 3), np.stack([i, i + 1, i + 91, i + 90], 1), velv()[1], smooth=True); M.block((2.64, 2.80), (C - .03, C), (.02, 6), velv()[1], 2); M.done("sidecl")
    K = Mesh(); K.block((-.14, .14), (-.05, -.01), (-.02, .05), brass(), 1.6); [K.block((s * .10 - .022, s * .10 + .022), (-.05, -.01), (0, .44), brass(), 1.6) for s in (-1, 1)]; K.block((-.14, .14), (-.06, 0), (.40, .48), brass(), 1.6); K.tube([(.035, .46), (.045, .62), (.03, .70)], P_("knob", (.45, .03, .03), .3, .5), (0, -.03, 0), 16); lev = K.done("lever", (sx, sy - .03, SW[2] - .28))
    lantern(-1.55, .9, -1.15, -.34, 30); lantern(1.75, .75, -1.05, -.34, 34); lantern(5.5, .9, 2.75, 6, 30)
    return dict(key=area("key", (-2.4, -4.4, 5.2), (0, 0, .9), 1, 270, (1, .84, .60)), und=area("und", (-1.8, -4.2, -.6), (0, .6, -1.6), 1.2, 110, (.70, .72, 1)), wing=area("wing", (3.0, -4.2, 4.0), (4.8, .6, 1.2), 1, 110, (1, .80, .56)), mag=point("magl", (0, -.25, -1.0), 0, (.35, .65, 1), .3), lever=lev)
