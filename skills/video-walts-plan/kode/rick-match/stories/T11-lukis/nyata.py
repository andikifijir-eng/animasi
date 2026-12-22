"""real photographed materials and scanned models (Poly Haven, CC0): the photo's OWN colours, not a grey pattern tinted with one flat colour (that is what looked like a cartoon)"""
import os, glob, math, bpy
from mathutils import Vector as V, Matrix as MX
KIT = (os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + "/../../..").replace("\\", "/") + "/rick-match/assets/"); PH = (os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + "/../../..").replace("\\", "/") + "/polyhaven/")


def files(t):
    a = KIT + t
    if os.path.exists(a + "/Diffuse.jpg"): return a + "/Diffuse.jpg", a + "/Rough.jpg", a + "/Displacement.jpg"
    f = lambda k: (glob.glob(PH + "textures/%s/*_%s_*" % (t, k)) + [None])[0]
    return f("diff"), f("rough"), f("disp")


def real(name, t, size, mul=(1, 1, 1), bump=.35, rough=0.0, rot=0.0, metal=0.0, coat=0.0, spec=.4, sat=1.0):
    """box-projected photo material; size = metres per picture, mul = exposure per channel, rough = added to the roughness photo"""
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; b = N["Principled BSDF"]; co = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping"); L.new(co.outputs["Object"], mp.inputs[0]); mp.inputs["Scale"].default_value = (1 / size,) * 3
    if rot: mp.inputs["Rotation"].default_value = (rot, rot, rot) if rot < 0 else (0, rot, 0)
    d, r, h = files(t)
    def im(p, data):
        n = N.new("ShaderNodeTexImage"); n.image = bpy.data.images.load(p, check_existing=True); n.projection = "BOX"; n.projection_blend = .15; L.new(mp.outputs[0], n.inputs[0])
        if data: n.image.colorspace_settings.name = "Non-Color"
        return n
    hs = N.new("ShaderNodeHueSaturation"); hs.inputs["Saturation"].default_value = sat; L.new(im(d, 0).outputs[0], hs.inputs["Color"]); x = N.new("ShaderNodeVectorMath"); x.operation = "MULTIPLY"; x.inputs[1].default_value = mul; L.new(hs.outputs[0], x.inputs[0])
    ns = N.new("ShaderNodeTexNoise"); ns.inputs["Scale"].default_value = .7; ns.inputs["Detail"].default_value = 6; L.new(co.outputs["Object"], ns.inputs["Vector"]); mr = N.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = .3; mr.inputs["From Max"].default_value = .7; mr.inputs["To Min"].default_value = .72; mr.inputs["To Max"].default_value = 1.12; L.new(ns.outputs[0], mr.inputs[0])      # large soft stains: no wall is one even colour
    y = N.new("ShaderNodeVectorMath"); y.operation = "SCALE"; L.new(x.outputs[0], y.inputs[0]); L.new(mr.outputs[0], y.inputs["Scale"]); L.new(y.outputs[0], b.inputs["Base Color"])
    if r: a = N.new("ShaderNodeMath"); a.use_clamp = True; a.inputs[1].default_value = rough; L.new(im(r, 1).outputs[0], a.inputs[0]); L.new(a.outputs[0], b.inputs["Roughness"])
    if h and bump: q = N.new("ShaderNodeBump"); q.inputs["Strength"].default_value = min(1, bump); q.inputs["Distance"].default_value = .02 * size; L.new(im(h, 1).outputs[0], q.inputs["Height"]); L.new(q.outputs[0], b.inputs["Normal"])
    b.inputs["Metallic"].default_value = metal; b.inputs["Specular IOR Level"].default_value = spec; b.inputs["Coat Weight"].default_value = coat; b.inputs["Coat Roughness"].default_value = .2; return m


_m = {}
def model(col, name, loc, height, rz=0.0, axis=2):
    """scanned model standing at loc (its foot in the middle), scaled so that its size along axis is height"""
    if name not in _m:
        old = set(bpy.data.objects); g = glob.glob(KIT + name + "/*.gltf") + glob.glob(KIT + "dl_ph_models/" + name + "/*.gltf"); bl = glob.glob(PH + "models/%s/*.blend" % name)
        if g: bpy.ops.import_scene.gltf(filepath=g[0])
        else:
            with bpy.data.libraries.load(bl[0]) as (a, b): b.objects = a.objects
            [bpy.context.scene.collection.objects.link(o) for o in b.objects if o and not o.users_collection]
        bpy.context.view_layer.update(); new = [o for o in bpy.data.objects if o not in old]; ms = [(o.data, o.matrix_world.copy()) for o in new if o.type == "MESH" and not o.name.startswith("wdg_") and "LOD" not in o.name.upper().replace("LOD0", "")]
        P = [w @ V(c) for d, w in ms for c in [v.co for v in d.vertices]]; lo = V([min(p[i] for p in P) for i in range(3)]); hi = V([max(p[i] for p in P) for i in range(3)]); _m[name] = (ms, lo, hi); [bpy.data.objects.remove(o) for o in new]
    ms, lo, hi = _m[name]; s = height / (hi - lo)[axis]; T = MX.Translation(V(loc)) @ MX.Rotation(rz, 4, "Z") @ MX.Scale(s, 4) @ MX.Translation(-V(((lo.x + hi.x) / 2, (lo.y + hi.y) / 2, lo.z))); R = []
    for d, w in ms: o = bpy.data.objects.new("m_" + name, d); col.objects.link(o); o.matrix_world = T @ w; R.append(o)
    return R


def scatter(col, name, pts, size, seed=0): return []      # many small plants; only the three.js export draws them
def pohon(col, name, loc, height, rz=0.0, keep=.25): return model(col, name, loc, height, rz)
def semak(col, name, pts, seed=0): return []
