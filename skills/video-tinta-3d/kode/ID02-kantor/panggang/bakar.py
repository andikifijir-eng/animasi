# blender -b -P bakar.py -- DIR SET SIZE SPP variant...   light of a room -> uv, picture, per-corner values
import bpy, sys, json, numpy as np, time
D, SET, SIZE, SPP, *VAR = sys.argv[sys.argv.index("--") + 1:]; SIZE, SPP = int(SIZE), int(SPP); T0 = time.time(); log = lambda *a: print("LOG", round(time.time() - T0), *a, flush=True)
M = json.load(open(f"{D}/{SET}.json")); P = np.fromfile(f"{D}/{SET}.f32", "<f4").reshape(-1, 3); P = np.stack([P[:, 0], -P[:, 2], P[:, 1]], 1)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.engine = "CYCLES"; pr = bpy.context.preferences.addons["cycles"].preferences; pr.compute_device_type = "OPTIX"; pr.get_devices(); [setattr(d, "use", d.type == "OPTIX") for d in pr.devices]; sc.cycles.device = "GPU"; sc.cycles.samples = SPP; sc.cycles.use_denoising = False; sc.cycles.max_bounces = 7; sc.cycles.diffuse_bounces = 6; sc.cycles.sample_clamp_indirect = 6; sc.cycles.caustics_reflective = sc.cycles.caustics_refractive = False
MT = {}
def bahan(m):
    k = json.dumps([m["c"], m["e"], m["ec"]]); 
    if k in MT: return MT[k]
    q = bpy.data.materials.new("m"); q.use_nodes = True; N = q.node_tree.nodes; N.clear(); o = N.new("ShaderNodeOutputMaterial")
    if m["e"] > 0: s = N.new("ShaderNodeEmission"); s.inputs[0].default_value = (*m["ec"], 1); s.inputs[1].default_value = m["e"]
    else: s = N.new("ShaderNodeBsdfDiffuse"); s.inputs[0].default_value = (*m["c"], 1)
    q.node_tree.links.new(s.outputs[0], o.inputs[0]); MT[k] = q; return q
def objek(nm, L):      # welded mesh with the triangle order kept; returns object, corner -> loop index (or -1)
    pts, mi, mats, off = [], [], [], 0; ids = []
    for i, (m, a) in enumerate(L):
        q = bahan(m); 
        if q not in mats: mats.append(q)
        n = m["n"] // 3; mi += [np.full(n, mats.index(q), "i4")]; pts.append(P[a:a + m["n"]]); 
    p = np.concatenate(pts); mi = np.concatenate(mi); grp = np.concatenate([np.full(m["n"], i) for i, (m, a) in enumerate(L)]); key = np.round(p * 20000).astype("i8"); _, u, inv = np.unique(np.concatenate([key, grp[:, None]], 1), axis=0, return_index=True, return_inverse=True); inv = inv.reshape(-1, 3); ok = (inv[:, 0] != inv[:, 1]) & (inv[:, 1] != inv[:, 2]) & (inv[:, 0] != inv[:, 2]); F = inv[ok]; me = bpy.data.meshes.new(nm); me.vertices.add(len(u)); me.vertices.foreach_set("co", p[u].astype("f4").ravel()); me.loops.add(F.size); me.loops.foreach_set("vertex_index", F.ravel().astype("i4")); me.polygons.add(len(F)); me.polygons.foreach_set("loop_start", np.arange(0, F.size, 3, dtype="i4")); [me.materials.append(q) for q in mats]; me.polygons.foreach_set("material_index", mi[ok]); me.update(calc_edges=True); o = bpy.data.objects.new(nm, me); sc.collection.objects.link(o); lp = np.full(inv.shape, -1); lp[ok] = np.arange(F.size).reshape(-1, 3); return o, lp.ravel(), inv.ravel()
G = {"peta": [], "titik": [], "halang": [], "lampu": []}; a = 0
for m in M: G[m["k"]].append((m, a)); a += m["n"]
A, la, _ = objek("peta", G["peta"]); B = objek("titik", G["titik"]) if G["titik"] else None; [objek(k, G[k]) for k in ("halang", "lampu") if G[k]]; log("mesh", len(A.data.polygons), len(B[0].data.polygons) if B else 0)
def pilih(o): bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active = o
A.data.uv_layers.new(name="L"); pilih(A); bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.smart_project(angle_limit=1.2, island_margin=1.2 / SIZE, margin_method="ADD", area_weight=0, scale_to_bounds=False, correct_aspect=True); bpy.ops.object.mode_set(mode="OBJECT"); uv = np.zeros(len(A.data.loops) * 2, "f4"); A.data.uv_layers["L"].data.foreach_get("uv", uv); uv = uv.reshape(-1, 2); log("uv", uv.min(), uv.max())
out = np.zeros((len(la), 2)); out[la >= 0] = uv[la[la >= 0]]; (np.clip(out, 0, 1) * 65535).round().astype("<u2").tofile(f"{D}/out/{SET}.uv")
img = bpy.data.images.new("lm", SIZE, SIZE, float_buffer=True, alpha=False); 
for q in {id(m): m for m in A.data.materials}.values(): n = q.node_tree.nodes.new("ShaderNodeTexImage"); n.image = img; q.node_tree.nodes.active = n
W = bpy.data.worlds.new("w"); sc.world = W; W.use_nodes = True; bg = W.node_tree.nodes["Background"]; bk = sc.render.bake; bk.use_pass_direct = bk.use_pass_indirect = True; bk.use_pass_color = False; bk.margin = 6; bk.margin_type = "EXTEND"; RT = {}
em = [(q, q.node_tree.nodes["Emission"].inputs[1]) for q in MT.values() if "Emission" in q.node_tree.nodes]; e0 = [s.default_value for _, s in em]
CH = dict(siang=((.93, .97, 1.0), 2.4, 3.0), malam=((.10, .16, .32), .30, 3.0))
if B:
    at = B[0].data.color_attributes.new("lv", "FLOAT_COLOR", "POINT"); B[0].data.color_attributes.active_color = at
for v in VAR:
    c, k, l = CH[v]; bg.inputs[0].default_value = (*c, 1); bg.inputs[1].default_value = k; [setattr(s, "default_value", e * l) for (_, s), e in zip(em, e0)]
    pilih(A); bpy.ops.object.bake(type="DIFFUSE", target="IMAGE_TEXTURES", use_clear=True, margin=6); X = np.zeros(SIZE * SIZE * 4, "f4"); img.pixels.foreach_get(X); X = X.reshape(SIZE, SIZE, 4)[..., :3].copy(); log("peta", v, X.mean())
    if B: pilih(B[0]); sc.cycles.samples = SPP * 3; bpy.ops.object.bake(type="DIFFUSE", target="VERTEX_COLORS", use_clear=True); sc.cycles.samples = SPP; Y = np.zeros(len(at.data) * 4, "f4"); at.data.foreach_get("color", Y); Y = Y.reshape(-1, 4)[:, :3]; log("titik", v, Y.mean())
    np.save(f"{D}/out/{SET}_{v}.npy", X.astype("f2")); np.save(f"{D}/out/{SET}_{v}_v.npy", Y[B[2]].astype("f2") if B else np.zeros((0, 3), "f2"))
log("selesai")
