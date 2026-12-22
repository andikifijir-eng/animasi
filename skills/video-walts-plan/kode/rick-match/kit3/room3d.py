"""room3d: real rooms for the Rick look. Geometry with textures, one sun or lamp direction, cast shadows; thin ink lines on the edges of furniture (2-3 px), the thick outline stays
on the figures only. Reference: R02_t36 R10_t33 R12_t14 R24_t11. All sizes in metres (figures are 2.9 m tall, so furniture is about 1.65 x life size)."""
import bpy, math, sys, os, numpy as np, stage2d as S2, nature3d as N3
from mathutils import Matrix as MX
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import props_lib as PL
EDGE = .0065; _ink = None


def ink():
    global _ink
    if _ink is None: _ink = N3.lit("edge", base=(.022, .012, .016), rough=.8, spec=.1, haze=None)
    return _ink


def paint(name, c, rough=.5, spec=.35, glow=0.0): return bpy.data.materials.get(name) or N3.lit(name, base=c, rough=rough, spec=spec, haze=None, glow=glow)
def wood(name, hexc, size=1.2, rough=.5, tex="rough_wood", rot=0.0, coat=.15, contrast=.75): return PL.tex_mat(name, tex, hexc, contrast=contrast, size=size, proj="BOX", rough=rough, bump=.25, tex_rot=rot, coat=coat, use_var=False, rand=0)


def pic(name, png, rough=.5, glow=0.0, rep=None, spec=.35, bump=0.0):
    """a picture glued on a real surface: reacts to light, can glow a little"""
    k = bpy.data.materials.get(name)
    if k: return k
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; L = nt.links.new; b = N["Principled BSDF"]; t = N.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(os.path.join(S2.ART, png + ".png"), check_existing=True)
    if rep: u = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (rep[0], rep[1], 1); L(u.outputs["UV"], mp.inputs[0]); L(mp.outputs[0], t.inputs[0])
    L(t.outputs["Color"], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = rough; b.inputs["Specular IOR Level"].default_value = spec
    if glow: L(t.outputs["Color"], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = glow
    if bump: w = N.new("ShaderNodeRGBToBW"); L(t.outputs["Color"], w.inputs[0]); q = N.new("ShaderNodeBump"); q.inputs["Strength"].default_value = bump; q.inputs["Distance"].default_value = .01; L(w.outputs[0], q.inputs["Height"]); L(q.outputs[0], b.inputs["Normal"])
    return m


C8 = np.array([(a, b, c) for c in (0, 1) for b in (0, 1) for a in (0, 1)], float); Q6 = np.array([(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)])
def edges_mesh(x, y, z, t):
    """the twelve edges of a block as thin dark bars"""
    (x0, x1), (y0, y1), (z0, z1) = x, y, z; V_, F_ = [], []
    def bar(a, b): F_.append(Q6 + 8 * len(V_)); V_.append(np.array(a) + C8 * (np.array(b) - np.array(a)))
    for u in (y0, y1):
        for w in (z0, z1): bar((x0 - t, u - t, w - t), (x1 + t, u + t, w + t))
    for u in (x0, x1):
        for w in (z0, z1): bar((u - t, y0 - t, w - t), (u + t, y1 + t, w + t))
        for w in (y0, y1): bar((u - t, w - t, z0 - t), (u + t, w + t, z1 + t))
    v = np.concatenate(V_); return N3.mesh("ed", v, F_, np.ones((len(v), 3)), ink(), smooth=False)


def block(name, x, y, z, m, line=1.0, bev=.008):
    """a block with ink on its edges; line=0: none"""
    v = C8 * np.array([x[1] - x[0], y[1] - y[0], z[1] - z[0]]) + np.array([x[0], y[0], z[0]]); o = N3.put(N3.mesh(name, v, [Q6], np.ones((8, 3)), m, smooth=False), name)
    if bev: b = o.modifiers.new("b", "BEVEL"); b.width = bev; b.segments = 2
    if line: e = N3.put(edges_mesh(x, y, z, EDGE * line * .5), name + "_e"); e.visible_shadow = False; e.parent = o
    return o


def panel(name, a, b, c, d, m):
    """four corners, picture upright"""
    return S2.quad(name, [a, b, c, d], m)


def turned(name, prof, nu=28):
    """turned thing; prof = [(radius, height, colour)]; dark rings where the radius or colour jumps. Returns a mesh to be placed many times"""
    P = []
    for i, (r, h, c) in enumerate(prof):
        if i and c != prof[i - 1][2]: P.append((r, h, prof[i - 1][2]))
        P.append((r, h, c))
    P = [(0, P[0][1], P[0][2])] + P + [(0, P[-1][1], P[-1][2])]; th = np.linspace(0, 2 * np.pi, nu, endpoint=False); v = np.concatenate([np.stack([r * np.cos(th), r * np.sin(th), th * 0 + h], 1) for r, h, _ in P]); col = np.concatenate([np.tile(c, (nu, 1)) for _, _, c in P]); n = len(P); a = (np.arange(n - 1)[:, None] * nu + np.arange(nu)).ravel(); b = (np.arange(n - 1)[:, None] * nu + (np.arange(nu) + 1) % nu).ravel()
    m = bpy.data.materials.get("turned") or N3.lit("turned", rough=.28, spec=.5, haze=None); me = N3.mesh(name, v, [np.stack([a, b, b + nu, a + nu], 1)], col, m); return me


def hull(me, t=EDGE * .8):
    """ink silhouette for a turned mesh: the same shape a little bigger, inside out, only its far side is seen"""
    m = bpy.data.materials.get("hull")
    if not m:
        m = bpy.data.materials.new("hull"); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; L = nt.links.new; N.clear(); g = N.new("ShaderNodeNewGeometry"); e = N.new("ShaderNodeEmission"); e.inputs["Color"].default_value = (.022, .012, .016, 1); tr = N.new("ShaderNodeBsdfTransparent"); x = N.new("ShaderNodeMixShader"); L(g.outputs["Backfacing"], x.inputs[0]); L(e.outputs[0], x.inputs[1]); L(tr.outputs[0], x.inputs[2]); o = N.new("ShaderNodeOutputMaterial"); L(x.outputs[0], o.inputs[0])
    q = me.copy(); q.materials.clear(); q.materials.append(m); n = len(q.vertices); co = np.empty(n * 3, np.float32); no = np.empty(n * 3, np.float32); q.vertices.foreach_get("co", co); q.vertices.foreach_get("normal", no); q.vertices.foreach_set("co", co + no * t); q.flip_normals(); q.update(); return q


def both(me, hu, name, loc, rot=0.0, s=1.0):
    o = N3.put(me, name, loc, (0, 0, rot), s); h = N3.put(hu, name + "_h", loc, (0, 0, rot), s); h.visible_shadow = h.visible_diffuse = h.visible_glossy = False; return o


def boxed(name, w, d, h, front, side):
    """carton: picture on the front (-y), plain colour round it, ink edges; mesh to be placed many times, foot at z=0"""
    v = (C8 - np.array([.5, .5, 0])) * np.array([w, d, h]); f = Q6; me = bpy.data.meshes.new(name); me.from_pydata(v.tolist(), [], f.tolist()); me.materials.append(side); me.materials.append(front); uv = me.uv_layers.new(); me.polygons[2].material_index = 1
    for li, c in zip(me.polygons[2].loop_indices, ((0, 0), (1, 0), (1, 1), (0, 1))): uv.data[li].uv = c
    return me, edges_mesh((-w / 2, w / 2), (-d / 2, d / 2), (0, h), EDGE * .4)


def sunlight(frm, power, color, deg=.6): return N3.sun(frm, power, color, deg)
