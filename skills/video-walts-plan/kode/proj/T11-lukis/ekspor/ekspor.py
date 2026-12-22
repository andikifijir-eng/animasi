"""runs ruang.py + adegan.py of T11 unchanged on the bpy stand-in and writes geometry, materials, lights and the motion of every frame for three.js.
python3 ekspor.py F0 F1   -> ../public/data.json, geo.bin, gerak.bin, t/*"""
import subprocess, os; os.environ["OPENCV_IO_ENABLE_OPENEXR"] = "1"
import sys, os, json, math, glob, shutil, time, numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__)); ST = (os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + "/../../..").replace("\\", "/") + "/rick-match/stories/"); T10 = ST + "T11-lukis"; KIT = (os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + "/../../..").replace("\\", "/") + "/rick-match/")
F0, F1 = int(sys.argv[1]), int(sys.argv[2]); DAFTAR = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else None; sys.argv = ["x", "--"]; sys.dont_write_bytecode = True
sys.path[:0] = [HERE, T10, KIT + "kit3", KIT, ST + "T08-heavy-box"]
OUT = HERE + "/../public/"; os.makedirs(OUT + "t", exist_ok=True)
import bpy, mathutils; from mathutils import Vector as V, Matrix as MX
import stage2d as S2, nature3d as N3, room3d as R3, mesh3d, walk3d, nyata
PL = R3.PL; MT = bpy.data.materials
def spec(name, **k):
    m = MT.get(name) or MT.new(name)
    if m.spec is None: m.spec = k
    return m
nyata.real = lambda name, t, size, mul=(1, 1, 1), bump=.35, rough=0.0, rot=0.0, metal=0.0, coat=0.0, spec_=.4, sat=1.0, spec=.4: globals()["spec"](name, k="real", tex=t, size=size, mul=list(mul), bump=bump, rough=rough, rot=rot, metal=metal, coat=coat, spec=spec, sat=sat)
LK = dict(bata=("bata", 2.5, 1.0), dplas=("dinding", 2.3, .92), trimb=("panel", 2.4, (.10, .30, .26)), lantai=("lantai", 3.3, .95), batang=("gelap", 1.3, 1.15), langitan=("langit", 3.0, .75), oak=("kayu", 1.9, 1.05), dkw=("gelap", 1.6, .95), wht=("cat", 1.5, (1.45, 1.30, 1.02)), kardus=("kardus", 1.7, .95), kardusd=("kardus", 1.7, .62), steel=("logam", 1.2, .42), peg=("dinding", 3.4, (.72, .52, .34)),
    rumput=("rumput", 3.4, 1.0), padang=("rumput", 4.2, 1.0), bukit=("rumput", 12, (.72, .86, .80)), bukit2=("rumput", 14, (.74, .90, .82)), aspal=("aspal", 4.0, .92), trotoar=("trotoar", 2.8, 1.05), kerb=("trotoar", 2.0, .82), trap=("trotoar", 2.2, 1.0), batuk=("trotoar", 1.8, .80), sidb=("siding", 2.6, (.30, .60, .70)), sidk=("siding", 2.6, (.98, .80, .42)), sidp=("siding", 2.6, (.96, .84, .72)), gentR=("genteng", 3.0, (.92, .44, .30)), gentG=("genteng", 3.0, (.40, .50, .64)), bataL=("bata", 2.6, 1.0), pondasi=("bata", 1.9, .86),
    seng=("seng", 2.7, (.52, .70, .76)), sengs=("seng", 2.7, (.44, .60, .68)), beton=("beton", 4.4, (.72, .70, .66)), petik=("kayu", 1.7, 1.25), selm=("kain", .9, (1.05, .66, .70)), bantal=("kain", .7, (.86, .98, 1.18)), uangk=("kain", .6, (.52, .86, .52)), keset=("kain", .6, (.70, .48, .28)))
_real = nyata.real
def lukis(name, t, size, mul=(1, 1, 1), bump=.35, rough=0.0, rot=0.0, metal=0.0, coat=0.0, spec=.4, sat=1.0):
    if name in LK: a, z, m = LK[name]; m = (m,) * 3 if not isinstance(m, tuple) else m; return _real(name, "lk_" + a, z, m, .5, .34 if a != "lantai" else .08, rot if a == "seng" else 0, 0, 0, spec=.3)
    if name.startswith("pt"): return _real(name, "lk_cat", 1.3, tuple(q * .92 for q in mul), .35, 0, 0, 0, 0, spec=.4)
    return _real(name, t, size, mul, bump, rough, rot, metal, coat, spec=spec, sat=sat)
nyata.real = lukis
def tex_mat(name, tex, color, contrast=.8, size=1.0, proj="UV", rough=.75, bump=.3, metal=0.0, coat=0.0, spec=.4, **k): h = color.lstrip("#"); c = [((int(h[i:i + 2], 16) / 255 + .055) / 1.055) ** 2.4 for i in (0, 2, 4)]; return globals()["spec"](name, k="real", tex=tex, size=size, mul=[1, 1, 1], tint=c, bump=bump, rough=rough - .5, rot=0, metal=metal, coat=0, spec=spec, sat=.0)
PL.tex_mat = tex_mat
N3.lit = lambda name, trans=0, rough=.9, metal=0, spec=.2, haze=None, hazec=None, vary=0, base=None, glow=0.0: globals()["spec"](name, k="flat", base=list(base or (.5, .5, .5)), rough=rough, metal=metal, spec=spec, glow=glow)
def paint(name, c, rough=.5, spec=.35, glow=0.0):
    if not glow and name not in ("chr", "blk", "tape", "jar", "ink", "koin", "telm", "telr", "tel", "telw"): return MT.get(name) or _real(name, "lk_cat", .9, tuple(q * 2.0 for q in c), .35, rough - .6, 0, 0, 0, spec=.4)
    return MT.get(name) or N3.lit(name, base=c, rough=rough, metal=0, spec=spec, glow=glow)
R3.paint = paint
R3.pic = lambda name, png, rough=.5, glow=0.0, rep=None, spec=.35, bump=0.0: globals()["spec"](name, k="pic", png=png, rough=rough, glow=glow, spec=spec, bump=bump)
S2.mat = lambda name, png, emit=.72, lit=.42, rep=None, tint=(1, 1, 1): spec(name, k="card", png=png, emit=emit, lit=lit)
walk3d.ink = lambda: spec("ink", k="ink")
def contact(name, x, y, rx, ry, k=.62, up=False): o = S2.quad(name, [(x - rx, y - ry, .03), (x + rx, y - ry, .03), (x + rx, y + ry, .03), (x - rx, y + ry, .03)], spec("contact", k="contact", kk=k)); o.visible_shadow = False
S2.contact = contact
def nmesh(name, v, faces, colr, mat, smooth=True): me = bpy.data.meshes.new(name); me.P = np.asarray(v, float); me.F = np.concatenate([np.asarray(f, int) for f in faces]); me.SM = np.full(len(me.F), smooth); me.materials.append(mat); return me
N3.mesh = nmesh
def done(s, name, loc=None):
    me = bpy.data.meshes.new(name); me.P = np.concatenate(s.v); me.F = np.concatenate(s.f); me.FM = np.array(s.m); me.SM = np.array(s.sm, bool); me.UV = np.concatenate(s.uv).reshape(len(me.F), 4, 2); me.materials.extend(s.mats); o = bpy.data.objects.new(name, me)
    if loc is not None: o.location = loc
    return o
mesh3d.Mesh.done = done


# ------------------------------------------------------------------ scanned models (glTF); three exist only as .blend, a similar one stands in
AMB = HERE + "/ambil.npz"; AM = np.load(AMB) if os.path.exists(AMB) else None
SWAP = dict(drawer_cabinet="GothicCabinet_01", vintage_cabinet_01="GothicCabinet_01"); _g = {}
def gltf(name):
    if name in _g: return _g[name]
    p = (glob.glob(KIT + "assets/" + name + "/*.gltf") + glob.glob(KIT + "assets/dl_ph_models/" + name + "/*.gltf"))[0]; J = json.load(open(p)); d = os.path.dirname(p) + "/"; B = [open(d + b["uri"], "rb").read() for b in J["buffers"]]; TY = {5126: ("f4", 4), 5125: ("u4", 4), 5123: ("u2", 2), 5121: ("u1", 1)}; NC = dict(SCALAR=1, VEC2=2, VEC3=3, VEC4=4)
    def acc(i):
        a = J["accessors"][i]; v = J["bufferViews"][a["bufferView"]]; t, sz = TY[a["componentType"]]; n = NC[a["type"]]; o = v.get("byteOffset", 0) + a.get("byteOffset", 0); st = v.get("byteStride", sz * n); raw = np.frombuffer(B[v["buffer"]], np.uint8, st * (a["count"] - 1) + sz * n, o); return np.stack([raw[k * st:k * st + sz * n] for k in range(a["count"])]).copy().view(t).reshape(-1, n) if st != sz * n else raw.view(t).reshape(-1, n)
    im = lambda k: d + J["images"][J["textures"][k["index"]]["source"]]["uri"] if k else None; ms = []; C = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float); mats = []
    for i, m in enumerate(J["materials"]): q = m.get("pbrMetallicRoughness", {}); mats.append(spec("gltf_%s_%d" % (name, i), k="gltf", base=im(q.get("baseColorTexture")), arm=im(q.get("metallicRoughnessTexture")), nor=im(m.get("normalTexture")), alpha=None, metal=q.get("metallicFactor", 1), rough=q.get("roughnessFactor", 1), emis=im(m.get("emissiveTexture")), col=q.get("baseColorFactor", [1, 1, 1, 1])))
    if name == "grass_bermuda_01": mats[0].spec.update(alpha=HERE + "/rumput_alpha.png", col=[2.3, 2.7, 1.5, 1])
    if name == "island_tree_02": mats[1].spec.update(col=[1.5, 1.9, 1.0, 1])
    def walk(i, W):
        n = J["nodes"][i]; M = np.eye(4)
        if "matrix" in n: M = np.array(n["matrix"], float).reshape(4, 4).T
        else:
            x, y, z, w = n.get("rotation", (0, 0, 0, 1)); M[:3, :3] = np.array(mathutils.Quaternion((w, x, y, z)).to_matrix().m) * np.array(n.get("scale", (1, 1, 1))); M[:3, 3] = n.get("translation", (0, 0, 0))
        W = W @ M
        if "mesh" in n and "LOD" not in n.get("name", "").upper().replace("LOD0", ""):
            for q in J["meshes"][n["mesh"]]["primitives"]:
                A = q["attributes"]; P = acc(A["POSITION"]).astype(float) @ W[:3, :3].T + W[:3, 3]; N = acc(A["NORMAL"]).astype(float) @ np.linalg.inv(W[:3, :3]); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9; me = bpy.data.meshes.new(name); me.P = P @ C.T; me.F = acc(q["indices"]).astype(int).reshape(-1, 3); me.VN = N @ C.T; u = acc(A["TEXCOORD_0"]).astype(float); me.UV = np.stack([u[:, 0], 1 - u[:, 1]], 1)[me.F]; me.materials.append(mats[q.get("material", 0)]); ms.append(me)
        for c in n.get("children", []): walk(c, W)
    for r in J["scenes"][J.get("scene", 0)]["nodes"]: walk(r, np.eye(4))
    P = np.concatenate([m.P for m in ms]); _g[name] = (ms, P.min(0), P.max(0)); return _g[name]
def png8(p):      # EXR picture -> PNG a browser can read
    if not (isinstance(p, str) and p.endswith(".exr")): return p
    q = HERE + "/exr/" + os.path.basename(p)[:-4] + ".png"
    if not os.path.exists(q): os.makedirs(HERE + "/exr", exist_ok=True); subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p, "-frames:v", "1", "-pix_fmt", "rgb24", q], check=True)
    return q
def dariblend(name):
    if name in _g: return _g[name]
    n = [{k: png8(v) for k, v in q.items()} for q in json.loads(str(AM["m_" + name]))]; ms = []
    for i, q in enumerate(n):
        if not q["base"]: continue      # window glass: left out, so one sees through
        k = "m_%s_%d" % (name, i); me = bpy.data.meshes.new(name); me.P = AM[k + "P"]; me.F = AM[k + "F"].astype(int); me.VN = None; me.UV = AM[k + "U"]; me.CN = AM[k + "N"]; me.materials.append(spec("gltf_%s_%d" % (name, i), k="gltf", base=q["base"], arm=None, rgh=q["rough"], nor=q["nor"], alpha=q.get("alpha"), metal=q["metal"], rough=1, emis=None, col=[1, 1, 1, 1])); ms.append(me)
    P = np.concatenate([m.P for m in ms]); _g[name] = (ms, P.min(0), P.max(0)); return _g[name]
def model(col, name, loc, height, rz=0.0, axis=2):
    if AM is not None and "m_" + name in AM.files:
        ms, lo, hi = dariblend(name); s = height / (hi - lo)[axis]; T = MX.Translation(V(loc)) @ MX.Rotation(rz, 4, "Z") @ MX.Scale(s, 4) @ MX.Translation(-V(((lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, lo[2]))); R = []
        for d in ms: o = bpy.data.objects.new("m_" + name, d); o.matrix_world = T; R.append(o)
        return R
    if name == "vintage_grandfather_clock_01":
        M = mesh3d.Mesh(); w = height * .11; wd = nyata.real("dkt", "lacquered_cherry_wood", 1.3, (2.0, 1.7, 1.5), .5, .22); M.block((-w * 1.25, w * 1.25), (-w * .8, w * .8), (0, height * .2), wd, 0); M.block((-w * .85, w * .85), (-w * .6, w * .6), (height * .2, height * .72), wd, 0); M.block((-w * 1.2, w * 1.2), (-w * .8, w * .8), (height * .72, height), wd, 0); M.tube([(w * .85, w * .8), (w * .85, w * .84)], R3.paint("cface", (.8, .76, .62), .5), (0, 0, height * .86), 40, axis="y"); return [M.done("clock3", loc)]
    ms, lo, hi = gltf(SWAP.get(name, name)); s = height / (hi - lo)[axis]; T = MX.Translation(V(loc)) @ MX.Rotation(rz, 4, "Z") @ MX.Scale(s, 4) @ MX.Translation(-V(((lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, lo[2]))); R = []
    for d in ms: o = bpy.data.objects.new("m_" + name, d); o.matrix_world = T; R.append(o)
    return R
nyata.model = model
INST = {}      # small and big plants, drawn many times from one shape: (name, part, keep) -> list of 4x4
def tipis(me, keep, big):      # a tree with fewer but bigger leaves
    import scipy.sparse as sp; from scipy.sparse.csgraph import connected_components as cc; n = len(me.P); F = me.F; g = sp.coo_matrix((np.ones(len(F) * 2), (np.r_[F[:, 0], F[:, 1]], np.r_[F[:, 1], F[:, 2]])), (n, n)); k, lb = cc(g, False); on = np.random.default_rng(5).random(k) < keep; q = on[lb[F[:, 0]]]; c = np.stack([np.bincount(lb, me.P[:, i], k) for i in range(3)], 1) / np.bincount(lb, minlength=k)[:, None]; o = bpy.data.meshes.new(me.name + "t"); o.P = c[lb] + (me.P - c[lb]) * big; o.F = F[q]; o.UV = me.UV[q]; o.VN = me.VN; o.materials.extend(me.materials); return o
_th = {}
def bagian(name, keep):
    if (name, keep) not in _th:
        ms, lo, hi = gltf(name); _th[name, keep] = ([tipis(m, keep if len(m.F) > 5e4 else 1, (1 / keep) ** .52 if len(m.F) > 5e4 else 1) for m in ms] if keep < 1 else ms, lo, hi); print("tipis", name, keep, [(m.materials[0].name, len(m.F)) for m in _th[name, keep][0]])
    return _th[name, keep]
def tambah(me, M): INST.setdefault(id(me), (me, []))[1].append(M)
def pohon(col, name, loc, height, rz=0.0, keep=.25):
    ms, lo, hi = bagian(name, keep); s = height / (hi - lo)[2]; T = MX.Translation(V(loc) - V((0, 0, height * .045))) @ MX.Rotation(rz, 4, "Z") @ MX.Scale(s, 4) @ MX.Translation(-V(((lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, lo[2]))); [tambah(m, np.array(T.m)) for m in ms]; return []
def taruh(m, x, y, z, s, a):
    lo, hi = m.P.min(0), m.P.max(0); return np.array((MX.Translation(V((x, y, z))) @ MX.Rotation(a, 4, "Z") @ MX.Scale(s, 4) @ MX.Translation(-V(((lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, lo[2])))).m)
def scatter(col, name, pts, size, seed=0):
    import random; r = random.Random(seed); ms = gltf(name)[0]
    for x, y, z in pts: m = r.choice(ms); tambah(m, taruh(m, x, y, z, size * r.uniform(.7, 1.35), r.uniform(0, 6.28)))
    return []
def semak(col, name, pts, seed=0):
    ms = dariblend(name)[0]
    for i, (x, y, h) in enumerate(pts): m = ms[(i * 3 + seed) % len(ms)]; tambah(m, taruh(m, x, y, 0, h / (m.P[:, 2].max() - m.P[:, 2].min()), i * 2.4 + seed))
    return []
# painted plants: cards with leaves on them, all turned to the camera side, so every scene has the same brush
_kd = {}
def kartu(png, w=1.0, h=1.0, foot=False, nrm=(0, -1, 0)):
    if png not in _kd: m = R3.pic("D" + png, png, .9, 0, None, .1, 0); m.spec["alpha"] = 1; me = bpy.data.meshes.new(png); z = 0 if foot else -h / 2; me.P = np.array([(-w / 2, 0, z), (w / 2, 0, z), (w / 2, 0, z + h), (-w / 2, 0, z + h)], float); me.F = np.array([[0, 1, 2], [0, 2, 3]]); me.UV = np.array([(0, 0), (1, 0), (1, 1), (0, 1)], float)[me.F]; n = np.array(nrm, float); me.VN = np.tile(n / np.linalg.norm(n), (4, 1)); me.materials.append(m); _kd[png] = me
    return _kd[png]
def daun(png, loc, s, roll=0.0, yaw=0.0, sx=1.0): tambah(kartu(png), np.array((MX.Translation(V(loc)) @ MX.Rotation(yaw, 4, "Z") @ MX.Rotation(roll, 4, "Y") @ MX.Diagonal(V((s * sx, s, s, 1)))).m))
def pohon(col, name, loc, height, rz=0.0, keep=.25):
    """trunk with boughs, crown of leaf cards: dark at the back and below, bright toward the sun (up, left)"""
    import random; r = random.Random(int(loc[0] * 7 + loc[1] * 3)); h = height; x, y, z = loc; M = mesh3d.Mesh(); m = nyata.real("batang", "x", 1); b = h * .032; near = height < 8.5 and y < 12; top = V((x + h * .02, y, z + h * .50)); jl = [(V((x, y, z - .1)), top, b * 1.25, b * .8)] + [(V((x, y, z + h * q)), V((x + a * h * .24, y + c * h * .12, z + h * e)), b * .7, b * .3) for q, a, c, e in ((.30, -1, .3, .60), (.36, 1, -.2, .62), (.45, -.5, -.6, .78), (.48, .5, .5, .80))]
    for p, q, ra, rb in jl: d = q - p; k = 9; u = d.normalized(); e1 = u.cross(V((0, 1, 0))).normalized(); e2 = u.cross(e1); P = [tuple(c + (e1 * math.cos(6.283 * i / k) + e2 * math.sin(6.283 * i / k)) * rr) for c, rr in ((p, ra), (p.lerp(q, .5) + V((h * .008, 0, 0)), (ra + rb) / 2), (q, rb)) for i in range(k)]; M.add(P, [(j * k + i, j * k + (i + 1) % k, (j + 1) * k + (i + 1) % k, (j + 1) * k + i) for j in (0, 1) for i in range(k)], m, smooth=True)
    M.done("batang%g" % x); B = [(0, 0, .74, .25)] + [(math.cos(a) * .20, math.sin(a) * .13, .62 + .08 * math.sin(a * 2 + x), .17) for a in np.arange(0, 6.2, 1.05)] + [(-.10, -.05, .86, .14), (.12, .04, .84, .15)]; n = 11 if near else 7
    for i, (bx, by, bz, br) in enumerate(B):
        for _ in range(n):
            a, e = r.uniform(0, 6.28), math.asin(r.uniform(-.8, 1)); d = V((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e) * .7, math.sin(e))); q = d * br * r.uniform(.45, 1); t = (q.z + (bz - .70)) / .30 - q.x / .5 + r.uniform(-.25, .25); k = "t" if t > .52 else "m" if t > -.12 else "g"; daun("dn_%s%d" % (k, r.randrange(2)), (x + h * (bx + q.x), y + h * (by + q.y), z + h * (bz + q.z)), h * r.uniform(.17, .25) * (1 if near else 1.25), r.uniform(-.7, .7), r.uniform(-.3, .3))
    return []
def scatter(col, name, pts, size, seed=0):
    import random; r = random.Random(seed)
    for x, y, z in pts[::2]: s = size * r.uniform(.085, .15); tambah(kartu("dn_r%d" % r.randrange(3), 1.42, 1, True, (0, -.45, .9)), np.array((MX.Translation(V((x, y, z - .01))) @ MX.Rotation(r.uniform(-.5, .5), 4, "Z") @ MX.Diagonal(V((s * r.choice((-1, 1)), abs(s), s, 1)))).m))
    return []
def semak(col, name, pts, seed=0):
    import random; r = random.Random(seed + 3)
    for x, y, h in pts:
        for i in range(12 if h > .8 else 5): a = r.uniform(0, 3.14); q = r.random() ** .5; dx, dz = math.cos(a) * q * h * .46, .12 * h + math.sin(a) * q * h * .72; k = r.choice(("dn_t0", "dn_t1", "dn_m0")) if dz > .55 * h and dx < .2 * h else r.choice(("dn_m0", "dn_m1", "dn_b0" if seed else "dn_b1")) if dz > .3 * h else r.choice(("dn_g0", "dn_g1")); daun(k, (x + dx, y - .16 * q * h + r.uniform(-.1, .1), dz), h * r.uniform(.46, .62), r.uniform(-.6, .6), r.uniform(-.3, .3))
    return []
nyata.pohon, nyata.scatter, nyata.semak = pohon, scatter, semak
import ruang as R
R.N3daun = daun
WL = []
def word(s, size, m, ext=.25, name=None, align="CENTER", font="georgiab.ttf"):
    WL.append((s, size, ext, align, font)); k = "w%d" % (len(WL) - 1)
    if AM is not None: me = bpy.data.meshes.new(name or s[:12]); me.P = AM[k + "P"]; me.F = AM[k + "F"].astype(int); me.materials.append(m); return bpy.data.objects.new((name or s[:12]) + "_", me)
    M = mesh3d.Mesh(); M.block((-size, size), (-ext, ext), (0, size * .7), m, 0); return M.done(name or s[:12])
R.word = word
import importlib.util; t0 = time.time(); _s = importlib.util.spec_from_file_location("adegan", os.environ.get("ADEGAN", T10 + "/adegan.py")); A = importlib.util.module_from_spec(_s); _s.loader.exec_module(A); json.dump(WL, open(HERE + "/kata.json", "w")); print("scene ready %.1fs, %d objects" % (time.time() - t0, len(bpy.data.objects.all)))


# ------------------------------------------------------------------ motion of every frame
OB = [o for o in bpy.data.objects.all if o.type == "MESH"]; LT = [(r, k, o) for r, q in A.LIGHT.items() for k, o in q.items()]; PT = [o for o in bpy.data.objects.all if o.type == "LIGHT" and o not in [x[2] for x in LT]]; FRS = DAFTAR or list(range(F0, F1 + 1)); NF = len(FRS)
W = np.zeros((NF, len(OB), 4, 4), np.float32); VIS = np.zeros((NF, len(OB)), bool); LE = np.zeros((NF, len(LT) + len(PT)), np.float32); CAMR = np.zeros((NF, 3, 7), np.float32); DOF = np.zeros((NF, 2), np.float32); LP = np.zeros((NF, len(PT), 3), np.float32)
def pose(t): A.CAM.set(t); c = A.CAM.c; return [*c.location, *c.rotation_quaternion]
for i in range(NF):
    t = (FRS[i] - 1) / 30; A.STEP(t); m = A.CAM.c; mid = [*m.location, *m.rotation_quaternion]; dz = mid[2] - A.CAM.pose(t)[0].z
    for j, o in enumerate(OB):
        VIS[i, j] = not o.hide_render
        if VIS[i, j] or i == 0: W[i, j] = o.np()
    LE[i] = [0 if o.hide_render else o.data.energy for o in [x[2] for x in LT] + PT]
    if PT: LP[i] = [o.np()[:3, 3] for o in PT]
    blur = not any(a <= t < b for a, b in A.NOBLUR); h = .29 / 30 if blur else 0
    for k, d in enumerate((-h, 0, h)): q = pose(t + d); q[2] += dz; CAMR[i, k] = q
    e, l, _ = A.CAM.pose(t); d = max(.25, (V(l) - V(e)).length); DOF[i] = d, 4.2 * max(1, 1.7 / d) ** 2
print("motion %.1fs" % (time.time() - t0))


# ------------------------------------------------------------------ geometry: still things joined per room and material, moving things on their own
def soup(me):
    """triangles with corner position, normal, uv, material"""
    F = me.F; mats = me.FM if me.FM is not None else np.array([p.material_index for p in me.polygons]) if me._pol else np.zeros(len(F), int); lay = [q.uv for q in me.uv_layers[0].data] if len(me.uv_layers) else None; T, U, M, S = [], [], [], []
    if isinstance(F, np.ndarray):
        n = F.shape[1]; uv = me.UV if me.UV is not None else np.zeros((len(F), n, 2)); sm = me.SM if me.SM is not None else np.zeros(len(F), bool)
        for a in range(1, n - 1): T.append(F[:, [0, a, a + 1]]); U.append(uv[:, [0, a, a + 1]]); M.append(mats); S.append(sm)
        T, U, M, S = map(np.concatenate, (T, U, M, S))
    else:
        k = 0; sm = me.name.endswith(("a", "b", "h", "f", "leg", "shin", "foot")) and len(F) > 50
        for i, f in enumerate(F):
            for a in range(1, len(f) - 1): T.append((f[0], f[a], f[a + 1])); U.append([lay[k], lay[k + a], lay[k + a + 1]] if lay else [(0, 0)] * 3); M.append(mats[i]); S.append(sm)
            k += len(f)
        T, U, M, S = np.array(T), np.array([[tuple(x) for x in q] for q in U], float), np.array(M), np.array(S)
    P = me.P[T]; n = np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]); ar = np.linalg.norm(n, axis=1); ok = ar > 1e-12; T, U, M, S, P, n = T[ok], U[ok], M[ok], S[ok], P[ok], n[ok]
    if getattr(me, "CN", None) is not None: N = me.CN[ok]
    elif getattr(me, "VN", None) is not None: N = me.VN[T]
    else:
        N = np.repeat((n / np.linalg.norm(n, axis=1, keepdims=True))[:, None], 3, 1)
        if S.any():
            vn = np.zeros_like(me.P); un = n / np.linalg.norm(n, axis=1, keepdims=True)
            for c in range(3):      # weighted by the corner angle, as Blender does (highlights land in the same place)
                e1, e2 = P[:, (c + 1) % 3] - P[:, c], P[:, (c + 2) % 3] - P[:, c]; w = np.arccos(np.clip((e1 * e2).sum(1) / (np.linalg.norm(e1, axis=1) * np.linalg.norm(e2, axis=1) + 1e-12), -1, 1)); np.add.at(vn, T[S][:, c], (un * w[:, None])[S])
            vn /= np.linalg.norm(vn, axis=1, keepdims=True) + 1e-12; N[S] = vn[T[S]]
    q = np.zeros(len(T), bool) | S | (np.linalg.norm(U[:, 0] - U[:, 1], axis=1) + np.linalg.norm(U[:, 1] - U[:, 2], axis=1) < .5)
    if isinstance(F, np.ndarray) and F.shape[1] == 4: g = F[:, 2] == F[:, 3]; g = np.concatenate([g, g])[ok]; q |= g
    else: q[:] = True
    if me.name.startswith("rm") or "selimut" in me.name: q[:] = True      # crushed faces are many small squares: no edge light on each
    U = np.where(q[:, None, None] & np.isin(M, [i for i, m in enumerate(me.materials) if m.spec and m.spec["k"] == "real"])[:, None, None], .5, U)
    return P, N, U, M
room = lambda x, y, z=1: next((i for i, q in enumerate(R.ROOMS) if q["box"][0] - .16 <= x <= q["box"][3] + .16 and q["box"][1] - .21 <= y <= q["box"][4] + .21), 2); parts = {}; dyn = []; use = np.flatnonzero(VIS.any(0)); cache = {}
for j in use:
    o = OB[j]; w = W[VIS[:, j], j]; still = np.abs(w - w[0]).max() < 1e-6; me = o.data
    if id(me) not in cache: cache[id(me)] = soup(me)
    P, N, U, M = cache[id(me)]; sh = bool(o.visible_shadow)
    for m in np.unique(M):
        q = M == m; mt = me.materials[m]
        if mt.name == "hullc": print("skip ink hull", o.name); continue
        assert mt.spec, mt.name
        if still:
            X = w[0].astype(float); Pw = P[q] @ X[:3, :3].T + X[:3, 3]; Nw = N[q] @ np.linalg.inv(X[:3, :3]); Nw /= np.linalg.norm(Nw, axis=-1, keepdims=True) + 1e-12
            if np.linalg.det(X[:3, :3]) < 0: Pw, Nw, a, b, u = Pw[:, ::-1], Nw[:, ::-1], P[q][:, ::-1], N[q][:, ::-1], U[q][:, ::-1]
            else: a, b, u = P[q], N[q], U[q]
            c = Pw.reshape(-1, 3).mean(0); parts.setdefault((mt.name, room(c[0], c[1]), VIS[:, j].tobytes(), sh), []).append((Pw, Nw, u, a, b))
        else: c = w[0][:3, 3]; dyn.append((mt.name, room(c[0], c[1]), j, sh, (P[q], N[q], U[q], P[q], N[q])))
blob = []; off = 0; items = []
def put(name, rm, vis, sh, L, d):
    global off
    c = [np.concatenate([l[k].reshape(-1, 2 if k == 2 else 3) for l in L]).astype(np.float32) for k in range(5)]; n = len(c[0]); items.append(dict(m=name, room=rm, vis=vis, sh=sh, off=off, n=n, dyn=d)); a = np.concatenate([x.ravel() for x in c]); blob.append(a); off += len(a)
vt = {}
def vid(b): return vt.setdefault(b, len(vt))
for (n, r, v, s), L in parts.items(): put(n, r, vid(v), s, L, -1)
dj = sorted({d[2] for d in dyn}); ix = {j: i for i, j in enumerate(dj)}
for n, r, j, s, g in dyn: put(n, r, vid(VIS[:, j].tobytes()), s, [g], ix[j])
def perruang():
    """copies of one shape can stand in several rooms: one item per room, or they hide with the first one"""
    for me, L in INST.values():
        g = {}
        for m in L: a = np.array(m); g.setdefault(room(a[0, 3], a[1, 3]), []).append(a)
        for q in g.values(): yield me, q
for me, L in perruang():
    if not VIS[:, OB.index(next(o for o in R.ROOM[R.ROOMS[room(np.array(L)[0][:3, 3][0], np.array(L)[0][:3, 3][1])]["n"]] if o.type == "MESH"))].any(): continue
    P, N, U, M = soup(me); L = np.array(L); c = L[0][:3, 3]; a = [P, N, U, P, N]; put(me.materials[0].name, room(c[0], c[1]), vid(VIS[:, OB.index(next(o for o in R.ROOM[R.ROOMS[room(c[0], c[1])]['n']] if o.type == 'MESH'))].tobytes()), not me.name.startswith('dn_r'), [a], -1); items[-1].update(inst=len(L), ioff=off); blob.append(L.transpose(0, 2, 1).astype(np.float32).ravel()); off += 16 * len(L)
np.concatenate(blob).tofile(OUT + "geo.bin"); dm = W[:, dj].transpose(0, 1, 3, 2); np.concatenate([CAMR.ravel(), DOF.ravel(), LE.ravel(), LP.ravel(), dm.ravel()]).astype(np.float32).tofile(OUT + "gerak.bin")


# ------------------------------------------------------------------ pictures
ART = T10 + "/art/"; MA = {}; lin = lambda a: np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4)
def mean(im): return lin(im[..., :3][..., ::-1].reshape(-1, 3) / 255.0).mean(0)
def img(p, name):
    if (not os.path.exists(OUT + "t/" + name) or os.path.getmtime(p) > os.path.getmtime(OUT + "t/" + name)) and os.path.abspath(p) != os.path.abspath(OUT + "t/" + name): shutil.copy(p, OUT + "t/" + name)
    return "t/" + name
for it in items:
    n = it["m"]
    if n in MA: continue
    s = dict(MT[n].spec); k = s["k"]
    if k == "real":
        d, r, h = nyata.files(s["tex"]); I = cv2.imread(d); s["map"] = img(d, s["tex"] + "_d.jpg"); s["mul"] = (np.array(s["tint"]) / max(.02, mean(I) @ np.array([.2126, .7152, .0722]))).tolist() if "tint" in s else s["mul"]; f = OUT + "t/" + s["tex"] + "_rh.jpg"
        if not os.path.exists(f): z = I.shape[1::-1]; g = lambda p, x: cv2.resize(cv2.imread(p, 0), z) if p else np.full(z[::-1], x, np.uint8); a, b = g(r, 200), g(h, 128); cv2.imwrite(f, cv2.merge([b, a, np.zeros_like(a)]), [cv2.IMWRITE_JPEG_QUALITY, 95])
        s["rh"] = "t/" + s["tex"] + "_rh.jpg"; s["avg"] = (mean(I) * np.array(s["mul"]) * .92).clip(0, .95).tolist()
    elif k in ("pic", "card"): I = cv2.imread(ART + s["png"] + ".png", -1); s["map"] = img(ART + s["png"] + ".png", s["png"] + ".png"); s["avg"] = mean(I).tolist()
    elif k == "gltf":
        if s.get("rgh"):
            f = OUT + "t/" + os.path.basename(s["rgh"])[:-4] + "_arm.jpg"; a = cv2.imread(s["rgh"], 0); b = cv2.imread(s["metal"], 0) if isinstance(s["metal"], str) else np.full_like(a, 255 * (s["metal"] or 0)); cv2.imwrite(f, cv2.merge([cv2.resize(b, a.shape[::-1]), a, a]), [cv2.IMWRITE_JPEG_QUALITY, 95]); s["arm"] = f; s["metal"] = 1
        if s.get("alpha") and s["alpha"] != "OPAQUE":      # leaf shape goes into the picture itself
            f = OUT + "t/" + os.path.basename(s["base"])[:-4] + "_a.png"; b = cv2.imread(s["base"]); a = cv2.imread(s["alpha"], 0); a = cv2.resize(a, b.shape[1::-1]); e = cv2.erode((a > 100).astype(np.uint8), np.ones((3, 3))); w = cv2.GaussianBlur(e.astype(np.float32), (0, 0), 9)[..., None] + 1e-4; fill = cv2.GaussianBlur(b.astype(np.float32) * e[..., None], (0, 0), 9) / w; b = np.where(a[..., None] > 100, b, fill.clip(0, 255)).astype(np.uint8); cv2.imwrite(f, np.dstack([b, a])); s["base"] = f; s["cut"] = 1
        for q in ("base", "arm", "nor", "emis"):
            if s[q]: s[q] = img(s[q], os.path.basename(s[q]))
        s["avg"] = mean(cv2.imread(OUT + s["base"])).tolist() if s["base"] else s["col"][:3]
    elif k == "sky": I = cv2.imread(ART + s["png"] + ".png"); cv2.imwrite(OUT + "t/" + s["png"] + ".jpg", I, [cv2.IMWRITE_JPEG_QUALITY, 96]); s["map"] = "t/" + s["png"] + ".jpg"; s["avg"] = mean(I).tolist()
    elif k == "flat": s["avg"] = list(s["base"])
    MA[n] = s
RN = {q["n"]: i for i, q in enumerate(R.ROOMS)}; ls = [dict(room=RN[r], name=k, type="area", **(getattr(o.data, "x", None) or {}), pos=list(o.location), dir=list((o.rotation_quaternion.to_matrix() @ V((0, 0, -1)))), size=o.data.size, col=list(o.data.color)) for r, k, o in LT] + [dict(room=room(o.np()[0, 3], o.np()[1, 3]), name=o.name, type="point", size=o.data.shadow_soft_size, col=list(o.data.color)) for o in PT]
vb = [np.frombuffer(b, bool).astype(int).tolist() for b in vt]
json.dump(dict(f0=F0, nf=NF, items=items, mats=MA, lights=ls, npt=len(PT), ndyn=len(dj), vis=["".join(map(str, b)) for b in vb], lens=A.CAM.c.data.lens, rooms=R.ROOMS, hb=[A.HB((FRS[i] - 1) / 30) for i in range(NF)] if hasattr(A, "HB") else None), open(OUT + "data.json", "w"))
print("items", len(items), "tri", sum(i["n"] for i in items) // 3, "dyn", len(dj), "MB", off * 4 / 1e6, "mats", len(MA), "%.1fs" % (time.time() - t0)); print([m for m in MA if MA[m]["k"] == "flat" and m.startswith(("flg", "ceil"))])
