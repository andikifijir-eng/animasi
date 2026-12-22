"""mesh3d: collect blocks, turned parts, spheres and pictures into ONE mesh (so a prop can be hidden, moved and squashed like a card). Ink lines on the edges come with the blocks."""
import bpy, numpy as np, math, stage2d as S2, room3d as R3, nature3d as N3
UVQ = np.array([(0, 0), (1, 0), (1, 1), (0, 1)], float)


class Mesh:
    def __init__(s): s.v, s.f, s.m, s.uv, s.c, s.mats, s.n, s.sm = [], [], [], [], [], [], 0, []
    def _mi(s, m):
        if m not in s.mats: s.mats.append(m)
        return s.mats.index(m)
    def add(s, v, f, m, uv=None, c=(1, 1, 1), smooth=False):
        v = np.asarray(v, float); f = np.asarray(f, int); s.v.append(v); s.f.append(f + s.n); s.n += len(v); s.m += [s._mi(m)] * len(f); s.uv.append(np.tile(UVQ, (len(f), 1)) if uv is None else np.asarray(uv, float).reshape(-1, 2)); s.c.append(np.broadcast_to(np.asarray(c, float), (len(v), 3)) if np.ndim(c) == 1 else np.asarray(c)); s.sm += [smooth] * len(f); return s
    def block(s, x, y, z, m, line=1.0):
        a = np.array([x[0], y[0], z[0]], float); d = np.array([x[1] - x[0], y[1] - y[0], z[1] - z[0]], float); s.add(a + R3.C8 * d, R3.Q6, m)
        if line: s.edges(x, y, z, R3.EDGE * .5 * line)
        return s
    def edges(s, x, y, z, t):
        (x0, x1), (y0, y1), (z0, z1) = x, y, z; ink = R3.ink()
        def bar(a, b): s.add(np.array(a) + R3.C8 * (np.array(b) - np.array(a)), R3.Q6, ink)
        for u in (y0, y1):
            for w in (z0, z1): bar((x0 - t, u - t, w - t), (x1 + t, u + t, w + t))
        for u in (x0, x1):
            for w in (z0, z1): bar((u - t, y0 - t, w - t), (u + t, y1 + t, w + t))
            for w in (y0, y1): bar((u - t, w - t, z0 - t), (u + t, w + t, z1 + t))
    def pic(s, a, b, c, d, m, uv=None): return s.add([a, b, c, d], [(0, 1, 2, 3)], m, uv)
    def front(s, x, y, z, m): return s.pic((x[0], y, z[0]), (x[1], y, z[0]), (x[1], y, z[1]), (x[0], y, z[1]), m)
    def tube(s, prof, m, at=(0, 0, 0), nu=32, axis="z", c=(1, 1, 1), hull=True):
        """turned part; prof = [(radius, height)]"""
        P = np.array([(0, prof[0][1])] + list(prof) + [(0, prof[-1][1])], float); th = np.linspace(0, 2 * np.pi, nu, endpoint=False); n = len(P)
        def ring(P): v = np.stack([P[:, :1] * np.cos(th), P[:, :1] * np.sin(th), np.repeat(P[:, 1:], nu, 1)], -1).reshape(-1, 3); return (v[:, [0, 2, 1]] * np.array([1, -1, 1]) if axis == "y" else v[:, [2, 0, 1]] if axis == "x" else v) + np.array(at)
        a = (np.arange(n - 1)[:, None] * nu + np.arange(nu)).ravel(); b = (np.arange(n - 1)[:, None] * nu + (np.arange(nu) + 1) % nu).ravel(); f = np.stack([a, b, b + nu, a + nu], 1); s.add(ring(P), f, m, None, c, True)
        if hull: t = R3.EDGE * .8; Q = P.copy(); Q[1:-1, 0] += t; Q[:2, 1] -= t; Q[-2:, 1] += t; s.add(ring(Q), f[:, ::-1], hullmat())
        return s
    def ball(s, r, m, at=(0, 0, 0), nu=24, pic=False):
        th = np.linspace(0, 2 * np.pi, nu, endpoint=False); ph = np.linspace(-np.pi / 2, np.pi / 2, nu // 2 + 1); v = np.stack([r * np.cos(ph)[:, None] * np.cos(th), r * np.cos(ph)[:, None] * np.sin(th), np.repeat(r * np.sin(ph)[:, None], nu, 1)], -1).reshape(-1, 3); n = len(ph); a = (np.arange(n - 1)[:, None] * nu + np.arange(nu)).ravel(); b = (np.arange(n - 1)[:, None] * nu + (np.arange(nu) + 1) % nu).ravel(); f = np.stack([a, b, b + nu, a + nu], 1)
        uv = v[f.ravel()][:, [0, 2]] / (2.08 * r) + .5 if pic else None; return s.add(v + np.array(at), f, m, uv, smooth=True)
    def done(s, name, loc=None):
        v = np.concatenate(s.v); f = np.concatenate(s.f); me = N3.mesh(name, v, [f], np.concatenate(s.c), s.mats[0], False); me.materials.clear(); [me.materials.append(m) for m in s.mats]; me.polygons.foreach_set("material_index", np.array(s.m, np.int32)); me.polygons.foreach_set("use_smooth", np.array(s.sm, bool)); u = me.uv_layers.new(); u.data.foreach_set("uv", np.concatenate(s.uv).astype(np.float32).ravel()); me.update(); o = bpy.data.objects.new(name, me); S2.col.objects.link(o)
        if loc is not None: o.location = loc
        return o


def hullmat():
    """ink silhouette seen by the camera only: inside one mesh it would otherwise shut the light out"""
    m = bpy.data.materials.get("hullc")
    if not m:
        m = bpy.data.materials.new("hullc"); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; L = nt.links.new; N.clear(); g = N.new("ShaderNodeNewGeometry"); lp = N.new("ShaderNodeLightPath"); a = N.new("ShaderNodeMath"); a.operation = "SUBTRACT"; a.use_clamp = True; L(lp.outputs["Is Camera Ray"], a.inputs[0]); L(g.outputs["Backfacing"], a.inputs[1])
        e = N.new("ShaderNodeEmission"); e.inputs["Color"].default_value = (.022, .012, .016, 1); tr = N.new("ShaderNodeBsdfTransparent"); x = N.new("ShaderNodeMixShader"); L(a.outputs[0], x.inputs[0]); L(tr.outputs[0], x.inputs[1]); L(e.outputs[0], x.inputs[2]); o = N.new("ShaderNodeOutputMaterial"); L(x.outputs[0], o.inputs[0])
    return m


class Group:
    """everything made inside `with Group(deg, pivot, move)` hangs on one empty: a room turned against the stage, so its corner is seen while the actors stay where they are"""
    def __init__(s, deg=0, pivot=(0, 0), move=(0, 0)): s.d, s.p, s.mv = math.radians(deg), pivot, move
    def __enter__(s): s.old = set(bpy.data.objects); return s
    def __exit__(s, *e):
        from mathutils import Matrix as M
        r = bpy.data.objects.new("grp", None); S2.col.objects.link(r); px, py = s.p; r.matrix_world = M.Translation((px + s.mv[0], py + s.mv[1], 0)) @ M.Rotation(s.d, 4, "Z") @ M.Translation((-px, -py, 0))
        for o in list(bpy.data.objects):
            if o not in s.old and o is not r and o.parent is None and o.type != "CAMERA": o.parent = r
        s.root = r; return False
