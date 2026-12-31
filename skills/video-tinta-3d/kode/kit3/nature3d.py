"""nature3d: real 3D trees, grass and hills in the manner of Rick's R08/R03/R23: deep grooved bark, clumps of single leaves, thin grass blades,
lit by one sun. Meshes are numpy-built and instanced. Call after stage2d.start()."""
import bpy, math, numpy as np, stage2d as S2
from mathutils import Vector as V
rng = np.random.default_rng(5); TB = rng.random((64, 64, 64)).astype(np.float32)


def noise(p):
    i = np.floor(p).astype(int); f = p - i; f = f * f * (3 - 2 * f); r = 0
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1): r = r + TB[(i[..., 0] + a) & 63, (i[..., 1] + b) & 63, (i[..., 2] + c) & 63] * (f[..., 0] if a else 1 - f[..., 0]) * (f[..., 1] if b else 1 - f[..., 1]) * (f[..., 2] if c else 1 - f[..., 2])
    return r


def fbm(p, o=4):
    s, a, n = 0, .5, 0
    for k in range(o): s = s + a * noise(p * 2 ** k + 11.3 * k); n += a; a *= .5
    return s / n


def mesh(name, v, faces, colr, mat, smooth=True):
    """v (n,3); faces = list of (m,k) index arrays; colr (n,3) linear"""
    me = bpy.data.meshes.new(name); me.vertices.add(len(v)); me.vertices.foreach_set("co", np.asarray(v, np.float32).ravel()); cnt = np.concatenate([np.full(len(f), f.shape[1]) for f in faces]); idx = np.concatenate([f.ravel() for f in faces])
    me.loops.add(len(idx)); me.loops.foreach_set("vertex_index", idx.astype(np.int32)); me.polygons.add(len(cnt)); me.polygons.foreach_set("loop_start", np.concatenate([[0], np.cumsum(cnt)[:-1]]).astype(np.int32)); me.polygons.foreach_set("loop_total", cnt.astype(np.int32))
    me.update(calc_edges=True); a = me.color_attributes.new("c", "FLOAT_COLOR", "POINT"); a.data.foreach_set("color", np.concatenate([np.clip(colr, 0, 1), np.ones((len(v), 1))], 1).astype(np.float32).ravel())
    if smooth: me.polygons.foreach_set("use_smooth", np.ones(len(cnt), bool))
    me.materials.append(mat); return me


def put(me, name="o", loc=(0, 0, 0), rot=(0, 0, 0), s=1.0):
    o = bpy.data.objects.new(name, me); S2.col.objects.link(o); o.location = loc; o.rotation_euler = rot; o.scale = (s, s, s) if np.isscalar(s) else s; return o


def lit(name, trans=0.0, rough=0.9, metal=0.0, spec=0.2, haze=(26, 150, 0.72), hazec=(0.66, 0.82, 0.98), vary=0.0, base=None, glow=0.0):
    """colour attribute under real light; optional leaf translucency, distance haze"""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; L = nt.links.new; N.clear()
    if base is None: a = N.new("ShaderNodeVertexColor"); a.layer_name = "c"; c = a.outputs["Color"]
    else: a = N.new("ShaderNodeRGB"); a.outputs[0].default_value = tuple(base) + (1,); c = a.outputs[0]
    if vary:
        oi = N.new("ShaderNodeObjectInfo"); mr = N.new("ShaderNodeMapRange"); mr.inputs["To Min"].default_value = 1 - vary; mr.inputs["To Max"].default_value = 1 + vary; L(oi.outputs["Random"], mr.inputs["Value"]); h = N.new("ShaderNodeHueSaturation"); L(mr.outputs[0], h.inputs["Value"]); L(c, h.inputs["Color"]); c = h.outputs[0]
    b = N.new("ShaderNodeBsdfPrincipled"); L(c, b.inputs["Base Color"]); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal; b.inputs["Specular IOR Level"].default_value = spec; s = b.outputs[0]
    if glow: L(c, b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = glow
    if trans: t = N.new("ShaderNodeBsdfTranslucent"); L(c, t.inputs["Color"]); x = N.new("ShaderNodeMixShader"); x.inputs[0].default_value = trans; L(s, x.inputs[1]); L(t.outputs[0], x.inputs[2]); s = x.outputs[0]
    if haze:
        cd = N.new("ShaderNodeCameraData"); r = N.new("ShaderNodeMapRange"); r.inputs["From Min"].default_value, r.inputs["From Max"].default_value, r.inputs["To Max"].default_value = haze; L(cd.outputs["View Z Depth"], r.inputs["Value"])
        e = N.new("ShaderNodeEmission"); e.inputs["Color"].default_value = tuple(hazec) + (1,); x = N.new("ShaderNodeMixShader"); L(r.outputs[0], x.inputs[0]); L(s, x.inputs[1]); L(e.outputs[0], x.inputs[2]); s = x.outputs[0]
    o = N.new("ShaderNodeOutputMaterial"); L(s, o.inputs["Surface"]); return m


def sun(frm, power=4.6, color=(1, .93, .80), deg=0.9):
    l = bpy.data.lights.new("sun", "SUN"); l.energy = power; l.color = color; l.angle = math.radians(deg); o = bpy.data.objects.new("sun", l); S2.col.objects.link(o); o.rotation_mode = "QUATERNION"; o.rotation_quaternion = (-V(frm)).to_track_quat("-Z", "Y"); return o


# ------------------------------------------------------------------ grass
def blades(name, n, size, h, w, mat, seed=0, dark=(.045, .15, .012), mid=(.24, .50, .030), tip=(.60, .86, .10), lean=.5, tuft=9):
    """square tile of tapered, bending blades in loose tufts"""
    r = np.random.default_rng(seed); nt = max(1, n // tuft); tc = r.random((nt, 2)) * size; k = r.integers(0, nt, n); b = tc[k] + r.normal(0, size * .035, (n, 2)); H = r.uniform(*h, n) * r.uniform(.75, 1.15, nt)[k]; a = r.uniform(0, 6.283, n); f = r.uniform(0, 6.283, n); be = H * r.uniform(.12, lean, n); ww = r.uniform(*w, n)
    sx, sy = np.cos(f), np.sin(f); dx, dy = np.cos(a), np.sin(a); P, C = [], []; jit = r.uniform(.72, 1.25, (n, 1)); dry = (r.random((n, 1)) < .06)
    cs = [np.array(q, float) for q in (dark, mid, tip)]
    for t, wt, sg in ((0, 1, -1), (0, 1, 1), (.4, .85, -1), (.4, .85, 1), (.75, .5, -1), (.75, .5, 1), (1, 0, 0)):
        off = be * t ** 2; P.append(np.stack([b[:, 0] - size / 2 + dx * off + sx * ww * wt * sg, b[:, 1] - size / 2 + dy * off + sy * ww * wt * sg, H * (t - .12 * t ** 3)], 1)); c = cs[0] + (cs[1] - cs[0]) * min(1, t / .4) if t <= .4 else cs[1] + (cs[2] - cs[1]) * (t - .4) / .6; C.append(np.where(dry, c * [2.0, 1.15, 1.0], c) * jit)
    i = np.arange(n); I = lambda *q: np.stack([i + n * j for j in q], 1); return mesh(name, np.concatenate(P), [I(0, 1, 3, 2), I(2, 3, 5, 4), I(4, 5, 6)], np.concatenate(C), mat)


def lawn(x0, x1, y0, y1, step, tiles, keep=lambda x, y: 1.0, seed=3):
    """scatter tiles; keep(x, y) -> height factor (0 = none)"""
    r = np.random.default_rng(seed); n = 0
    for y in np.arange(y0, y1, step):
        for x in np.arange(x0, x1, step):
            px, py = x + r.uniform(-.2, .2) * step, y + r.uniform(-.2, .2) * step; k = keep(px, py)
            if k <= 0: continue
            k *= .55 + 1.1 * float(np.clip((noise(np.array([[px * .75 + 9, py * .75 + 9, 3.0]]))[0] - .25) * 1.7, 0, 1))
            put(tiles[r.integers(len(tiles))], "g", (px, py, 0), (0, 0, r.integers(4) * 1.5708 + r.uniform(-.2, .2)), (1.12, 1.12, k * r.uniform(.8, 1.15))); n += 1
    return n


def ground(mat, x=70, y0=-14, y1=62, base=(.11, .27, .022), alt=(.26, .48, .045)):
    nx, ny = 240, 240; X, Y = np.meshgrid(np.linspace(-x, x, nx), np.linspace(0, 1, ny) ** 1.8 * (y1 - y0) + y0); p = np.stack([X * .35, Y * .35, X * 0], -1); k = np.clip((fbm(p) - .35) * 3, 0, 1)[..., None]; k2 = np.clip((fbm(p * 5 + 9) - .4) * 3, 0, 1)[..., None]
    c = np.array(base) * (1 - k) + np.array(alt) * k; c = c * (.75 + .5 * k2); i = np.arange((ny - 1) * nx).reshape(ny - 1, nx)[:, :-1].ravel(); return put(mesh("ground", np.stack([X, Y, X * 0], -1).reshape(-1, 3), [np.stack([i, i + 1, i + nx + 1, i + nx], 1)], c.reshape(-1, 3), mat), "ground")


def hills(mat, y0=44, y1=210, x=150, top=30, seed=2.0, fields=.22, dry=0.0):
    """rolling country after R03 t61: a quiet valley of muted fields, then soft folded hills in deep green, one behind the other, paler with distance"""
    nx, ny = 900, 560; X, Y = np.meshgrid(np.linspace(-x, x, nx), y0 + (y1 - y0) * np.linspace(0, 1, ny) ** 1.25); t = (Y - y0) / (y1 - y0); O = X * 0; F = lambda a, b, z, o: fbm(np.stack([X * a, Y * b, O + z], -1), o)
    wx, wy = (F(.020, .020, 4, 3) - .5) * 34, (F(.020, .020, 9, 3) - .5) * 34; G = lambda a, z, o: fbm(np.stack([(X + wx) * a + seed, (Y + wy) * a, O + z], -1), o)
    r = 1 - np.abs(2 * G(.021, seed, 4) - 1); r = np.clip((r - .35) / .65, 0, 1) ** 1.7; gul = 1 - np.abs(2 * G(.075, 1.5, 3) - 1); fine = G(.30, 6, 3); up = np.clip((t - fields * .7) / .62, 0, 1); up = up * up * (3 - 2 * up)
    Z = 2.6 * np.clip(t / fields, 0, 1) ** 1.2 + up * top * (.20 + .95 * r) - up * 5.5 * (1 - gul) ** 1.2 * (.35 + r) + (fine - .5) * .9 * np.clip(t * 4, 0, 1) - 1.0
    gx, gy = np.gradient(Z, axis=1) / (2 * x / nx), np.gradient(Z, axis=0) / np.maximum(np.gradient(Y, axis=0), 1e-3); steep = np.clip(np.hypot(gx, gy) * .95, 0, 1)
    g = np.clip((G(.05, 7, 5) - .36) * 2.6, 0, 1)[..., None]; c = np.array([.030, .105, .016]) * (1 - g) + np.array([.165, .345, .040]) * g; c = c * (1 - .45 * steep[..., None]) * (.70 + .60 * fine[..., None]); ht = np.clip((Z - top * .62) / (top * .4), 0, 1)[..., None]; c = c * (1 - .35 * ht) + np.array([.13, .17, .085]) * .35 * ht
    if dry: c = c * (1 - dry) + (np.array([.22, .20, .085]) * (.6 + .8 * g)) * dry; cl = (np.clip((steep - .55) * 4, 0, 1) * dry)[..., None]; c = c * (1 - cl) + np.array([.52, .46, .36]) * (.75 + .5 * fine[..., None]) * cl
    # fields: long muted strips, thin hedges, no bright stripes
    u, v = X * .95 + Y * .22, (Y - y0) / 6.5 + .5 * np.sin(X * .045) + 1.1 * (F(.03, .03, 2, 2) - .5); row = np.floor(v).astype(int); wd_ = 10.0 + 7.0 * ((row * 7919) % 5) / 4; q = u / wd_ + row * .37; cell = np.floor(q).astype(int); pal = np.array([[.30, .27, .10], [.13, .28, .035], [.19, .33, .05], [.075, .20, .025], [.24, .21, .085], [.16, .30, .04]]); fc = pal[(cell * 31 + row * 17) % 6] * (.82 + .36 * fine[..., None])
    ed = np.minimum(np.minimum(q % 1, 1 - q % 1) * wd_, np.minimum(v % 1, 1 - v % 1) * 6.5); fc = fc * (1 - .72 * np.exp(-(ed / .45) ** 2))[..., None]; fm = (np.clip((fields - t + (r - .4) * .10) * 14, 0, 1) * (1 - dry))[..., None]; c = c * (1 - fm) + fc * fm
    w = np.clip((G(.055, 3, 5) - .50) * 14, 0, 1) * (1 - fm[..., 0] * .85); tr = noise(np.stack([X * 1.15, Y * .95, O], -1)); w3 = w[..., None] * .85; c = c * (1 - w3) + (np.array([.012, .050, .010]) * (1 - tr[..., None]) + np.array([.045, .125, .022]) * tr[..., None]) * w3; Z = Z + w * (.5 + 1.2 * tr) * (1 - .6 * t)
    i = np.arange((ny - 1) * nx).reshape(ny - 1, nx)[:, :-1].ravel(); return put(mesh("hills", np.stack([X, Y, Z], -1).reshape(-1, 3), [np.stack([i, i + 1, i + nx + 1, i + nx], 1)], c.reshape(-1, 3), mat), "hills")


# ------------------------------------------------------------------ tree
def curve(P, n):
    """Catmull-Rom through points"""
    P = np.array(P, float); Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); t = np.linspace(0, len(P) - 1 - 1e-6, n); i = t.astype(int); f = (t - i)[:, None]; a, b, c, d = Q[i], Q[i + 1], Q[i + 2], Q[i + 3]
    return .5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f ** 2 + (3 * b - a - 3 * c + d) * f ** 3)


def limb(name, P, r0, r1, mat, nu=200, flare=0.0, seed=0.0, tan=(.50, .345, .22), dark=(.022, .010, .006), dz=.026):
    L = np.linalg.norm(np.diff(np.array(P, float), axis=0), axis=1).sum(); nv = max(12, int(L / dz)); C = curve(P, nv); T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; s = np.linspace(0, L, nv)
    U = np.zeros_like(T); u = np.cross(T[0], [0.13, 1, 0.07]); 
    for k in range(nv): u = u - T[k] * (u @ T[k]); u /= np.linalg.norm(u); U[k] = u
    W = np.cross(T, U); th = np.linspace(0, 2 * np.pi, nu, endpoint=False); R = (r0 + (r1 - r0) * (s / L) ** .8) * np.clip((L - s) / (3 * r1), .03, 1) ** .5; ct, st = np.cos(th), np.sin(th); S, TH = np.meshgrid(s, th, indexing="ij")
    q = R[:, None] * 10.5 + 1.2; q = np.maximum(q, 2.6); wob = np.stack([ct[None] * 1.6 + seed, st[None] * 1.6 + 0 * S, S * 1.1], -1) if 0 else np.stack([np.broadcast_to(ct, S.shape) * 1.6 + seed, np.broadcast_to(st, S.shape) * 1.6, S * 1.3], -1); w = (fbm(wob, 3) - .5) * 2.4
    # Rick's bark (R08 t11): broad parallel ridges running the whole limb, gently waving, a few of them joining; short dark nicks across
    qc = r0 * 7.2 + 1.5; NG = max(9, int(round(r0 * 2 * np.pi / .135))); bend = (noise(np.stack([np.cos(TH) * 1.9 + 20 + seed, np.sin(TH) * 1.9 + 20, S * 1.15], -1)) - .5) * 2.3 + (noise(np.stack([np.cos(TH) * 4.5 + 33, np.sin(TH) * 4.5 + 33 + seed, S * 2.4], -1)) - .5) * .55; ph = TH * NG / (2 * np.pi) + bend; dist = np.abs(ph - np.floor(ph) - .5); gid = np.floor(ph) % NG
    deep = np.clip(1.5 * noise(np.stack([gid * 3.7 + seed, S * .9, S * 0 + 5], -1)) + .25, .30, 1); g1 = np.exp(-(dist / .17) ** 2.6) * deep; nick = noise(np.stack([gid * 5.3 + 2, S * 9.0, S * 0 + seed], -1)); cr = np.clip((nick - .90) * 14, 0, 1) * (dist > .2); g = np.clip(g1 + cr * .7, 0, 1)
    fl = 1 + flare * np.exp(-S / .42) * (1 + .38 * np.cos(5 * TH + 1.3) + .2 * np.cos(9 * TH)) if flare else 1; rr = R[:, None] * fl * (1 + .10 * (fbm(wob * .9 + 5, 3) - .5)) - np.minimum(.105, R[:, None] * .20) * g
    v = C[:, None] + (U[:, None] * ct[None, :, None] + W[:, None] * st[None, :, None]) * rr[..., None]; tone = (.72 + .56 * fbm(np.stack([np.cos(TH) * qc * 3, np.sin(TH) * qc * 3 + 9, S * 2.6], -1), 3))[..., None]; c = (np.array(tan) * (1 - g[..., None]) + np.array(dark) * g[..., None]) * tone
    i = (np.arange(nv - 1)[:, None] * nu + np.arange(nu)[None]).ravel(); j = (np.arange(nv - 1)[:, None] * nu + (np.arange(nu)[None] + 1) % nu).ravel(); return put(mesh(name, v.reshape(-1, 3), [np.stack([i, j, j + nu, i + nu], 1)], c.reshape(-1, 3), mat), name), C


def clump(name, mat, core, seed, leaves=1000, size=.15, loose=1.0):
    """one ragged mass of foliage of radius about 1, after R08 t04: small dark heart, sprays of single leaves on twigs of uneven length, gaps between them"""
    r = np.random.default_rng(seed); nu, nv = 40, 26; th, ph = np.meshgrid(np.linspace(0, 2 * np.pi, nu, endpoint=False), np.linspace(.02, np.pi - .02, nv)); D = np.stack([np.sin(ph) * np.cos(th), np.sin(ph) * np.sin(th), np.cos(ph)], -1); rad = lambda d: .60 + .85 * (fbm(d * 1.5 + seed * 3 + 8, 4) - .30)
    v = (D * (rad(D) * .66)[..., None] * [1, 1, .78]).reshape(-1, 3); k = fbm(D * 9 + seed, 2).reshape(-1, 1); c = np.array([.006, .022, .004]) * (1 - k) + np.array([.030, .075, .010]) * k; a = (np.arange(nv - 1)[:, None] * nu + np.arange(nu)).ravel(); b = (np.arange(nv - 1)[:, None] * nu + (np.arange(nu) + 1) % nu).ravel(); hm = mesh(name + "h", v, [np.stack([a, a + nu, b + nu, b], 1)], c, core)
    ns = max(30, leaves // 22); sd = r.normal(size=(ns, 3)); sd /= np.linalg.norm(sd, axis=1)[:, None]; ln = rad(sd) * r.choice([.86, 1.02, 1.22, 1.45], ns, p=[.30, .38, .24, .08]) * (1 + .12 * (loose - 1)); bend = r.normal(0, .30, (ns, 3)); k = r.integers(0, ns, leaves); q = r.uniform(.42, 1.0, leaves) ** .75
    o = (sd[k] + bend[k] * (q[:, None] ** 2)) * (ln[k] * q)[:, None] + r.normal(0, .060, (leaves, 3)); o[:, 2] = o[:, 2] * .80 - .10 * q ** 3; d = o / (np.linalg.norm(o, axis=1)[:, None] + 1e-6); n = d * .7 + np.array([0, 0, .55]) + r.normal(0, .55, (leaves, 3)); n /= np.linalg.norm(n, axis=1)[:, None]; t = np.cross(n, r.normal(size=(leaves, 3))) + sd[k] * .5; t[:, 2] -= .30; t -= n * (t * n).sum(1)[:, None]; t /= np.linalg.norm(t, axis=1)[:, None]; w = np.cross(n, t); z = (r.uniform(.55, 1.25, leaves) * size)[:, None]
    P = [o + t * z * a + w * z * b + n * z * e for a, b, e in ((0, 0, 0), (.25, .36, .10), (.65, .38, .12), (1.05, 0, -.06), (.65, -.38, .12), (.25, -.36, .10))]; g = r.random((leaves, 1)) ** 1.8; c = np.array([.085, .205, .018]) * (1 - g) + np.array([.47, .66, .058]) * g; c = c * (.70 + .76 * r.random((ns, 1))[k]) * np.clip(.30 + .85 * np.linalg.norm(o, axis=1)[:, None], .4, 1.1); i = np.arange(leaves); I = lambda *q: np.stack([i + leaves * j for j in q], 1)
    return hm, mesh(name + "l", np.concatenate(P), [I(0, 1, 2, 3), I(0, 3, 4, 5)], np.tile(c, (6, 1)), mat, smooth=False)


def tree(at, boughs, trunk, r0=.60, r1=.30, crown=((0, .2, 7.4), (4.4, 3.0, 2.3), 60), seed=1, mats=None, s=1.0, rot=0.0, detail=1.0, low=4.9):
    """boughs: list of (points, r0, r1); returns the bough curves in world space"""
    bark, leaf, core = mats; E = bpy.data.objects.new("tree", None); S2.col.objects.link(E); r = np.random.default_rng(seed); CL = [clump("cl%d%d" % (seed, k), leaf, core, seed * 10 + k, int(2600 * max(.45, detail)), .105 if detail > .6 else .17) for k in range(6)]; parts = []; curves = []
    o, _ = limb("trunk", trunk, r0, r1, bark, nu=int(420 * detail), flare=1.0, seed=seed, dz=.02 / detail); parts.append(o); at_ = []
    for k, (P, a, b) in enumerate(boughs):
        o, C = limb("bough%d" % k, P, a, b, bark, nu=int(170 * detail), seed=seed + k * 1.7, dz=.024 / detail); parts.append(o); curves.append(C); m = len(C)
        for t in (.62, .78, .92, 1.0): at_.append((C[min(m - 1, int(t * m))] + (0 if t == 1 else r.normal(0, .28, 3) + [0, 0, .32]), r.uniform(.5, .85)))
        for t in (.66, .84, .97) if detail > .6 else (.8,): at_.append((C[min(m - 1, int(t * m))] + r.normal(0, .42, 3) + [0, 0, .48], r.uniform(.34, .62)))      # smaller masses break up the round outline
    (cx, cy, cz), (ax, ay, az), n = crown
    while n:
        d = r.normal(size=3); d /= np.linalg.norm(d); q = np.array([cx, cy, cz]) + d * np.array([ax, ay, az]) * r.uniform(.40, 1.06)
        if q[2] > low + r.uniform(0, .5): at_.append((q, r.uniform(.50, 1.15))); n -= 1; more = r.random() < .6
        else: more = False
        if more:
            at_.append((q + d * r.uniform(.5, .9) + r.normal(0, .2, 3), r.uniform(.30, .55)))
    for q, z in at_:
        e = r.uniform(0, 6.28, 3) * [.12, .12, 1]
        sz = z * r.uniform(.80, 1.28, 3) * [1.08, 1.08, .88]
        for me in CL[r.integers(6)]: parts.append(put(me, "leaf", q, e, sz))
    for o in parts: o.parent = E
    E.location = at; E.scale = (s, s, s); E.rotation_euler[2] = rot; c, n_ = math.cos(rot), math.sin(rot); M = np.array([[c, -n_, 0], [n_, c, 0], [0, 0, 1]]); return [C @ M.T * s + np.array(at) for C in curves]


def shade(frm, spots, leaf, core, h=7.0, seed=90):
    """leaf clumps out of frame whose shadows fall on the ground spots (x, y, size): dappled light on the grass"""
    r = np.random.default_rng(seed); CL = [clump("sh%d" % k, leaf, core, seed + k, 260, .20) for k in range(2)]; d = np.array(frm, float); d /= d[2]
    for x, y, z in spots:
        c = np.array([x, y, 0]) + d * h
        for me in CL[r.integers(2)]: put(me, "shade", c, (0, 0, r.uniform(0, 6)), z)
