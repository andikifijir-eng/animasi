"""run ONCE in Blender (no rendering): letters of the fine-print world and the models that exist only as .blend -> ambil.npz
blender -b --factory-startup -P ambil.py"""
import bpy, json, os, math, glob, numpy as np
from mathutils import Matrix as MX
H = os.path.dirname(os.path.abspath(__file__)); PH = (os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + "/../../..").replace("\\", "/") + "/polyhaven/models/"); D = {}; F = {}
for i, (s, size, ext, align, font) in enumerate(json.load(open(H + "/kata.json"))):      # same steps as ruang.word
    if font not in F: F[font] = bpy.data.fonts.load("C:/Windows/Fonts/" + font)
    c = bpy.data.curves.new("w", "FONT"); c.body = s; c.font = F[font]; c.size = size; c.extrude = ext; c.bevel_depth = min(.02, size * .01); c.bevel_resolution = 1; c.align_x = align; c.resolution_u = 5; o = bpy.data.objects.new("w", c); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o)
    me.transform(MX.Rotation(math.pi / 2, 4, "X")); z = min(v.co.z for v in me.vertices); me.transform(MX.Translation((0, 0, -z))); me.calc_loop_triangles(); P = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get("co", P); T = np.empty(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get("vertices", T); D["w%dP" % i], D["w%dF" % i] = P.reshape(-1, 3), T.reshape(-1, 3)
def tex(m):      # by file name: these plants use their own shader groups
    T = [bpy.path.abspath(n.image.filepath).replace("\\", "/") for n in m.node_tree.nodes if n.type == "TEX_IMAGE" and n.image]
    f = lambda *k: next((t for t in T if any(q in os.path.basename(t) for q in k)), None)
    return dict(base=f("_diff"), rough=f("_rough", "_arm"), nor=f("_nor"), alpha=f("_alpha"), metal=0)
for name in ("shrub_01", "shrub_02", "shrub_03"):
    old = set(bpy.data.objects); p = glob.glob(PH + name + "/*.blend")[0]
    with bpy.data.libraries.load(p) as (a, b): b.objects = a.objects
    [bpy.context.scene.collection.objects.link(o) for o in b.objects if o and not o.users_collection]; bpy.context.view_layer.update(); J = []
    for o in [o for o in bpy.data.objects if o not in old and o.type == "MESH" and not o.name.startswith("wdg_") and "LOD" not in o.name.upper().replace("LOD0", "")]:
        me = o.data; me.calc_loop_triangles(); w = np.array(o.matrix_world); P = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get("co", P); P = P.reshape(-1, 3) @ w[:3, :3].T + w[:3, 3]; n = len(me.loop_triangles); T, L, M = np.empty(n * 3, np.int32), np.empty(n * 3, np.int32), np.empty(n, np.int32); me.loop_triangles.foreach_get("vertices", T); me.loop_triangles.foreach_get("loops", L); me.loop_triangles.foreach_get("material_index", M); T, L = T.reshape(-1, 3), L.reshape(-1, 3)
        U = np.empty(len(me.loops) * 2, np.float32); me.uv_layers.active.data.foreach_get("uv", U); N = np.empty(len(me.loops) * 3, np.float32); me.corner_normals.foreach_get("vector", N); N = N.reshape(-1, 3) @ np.linalg.inv(w[:3, :3]); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9
        for m in np.unique(M): q = M == m; k = "m_%s_%d" % (name, len(J)); D[k + "P"], D[k + "F"], D[k + "U"], D[k + "N"] = P.astype(np.float32), T[q], U.reshape(-1, 2)[L[q]], N[L[q]].astype(np.float32); J.append(tex(me.materials[m]))
    D["m_" + name] = np.array(json.dumps(J)); print(name, J)
np.savez(H + "/ambil.npz", **D); print("AMBIL selesai", len(D))
