"""rig2d: one ink figure that can act. Cards (body, head, hat, swappable faces, held things) + ink arms and legs with real joints.
Nothing is keyframed: the render loop calls fig.act(t, **pose) for every frame. Rules: GERAK_RICK.md.
pose: lean (deg, about the feet) bend (deg, at the hip) dz (px, hop) sq (squash 1=none) head (deg) turn (-1..1, the face slides in the head) nod (px, + = down) hat (px up) face
      l, r = hand targets in art px (picture left / right arm), li, ri = angle of the held thing"""
import bpy, json, math, os, numpy as np, stage2d as S2
from mathutils import Vector as V
from walk3d import Walker, capsule, ink
HIP, NECK, SH = (600, 1480), (600, 930), {"l": (470, 1058), "r": (740, 1058)}; G = 2040; ARM = 172
LOW = {"blink", "happy", "laugh", "shock", "grit", "wince", "deadpan", "gulp", "sad", "sleep", "relief", "talk1", "talk2", "talk3", "awe"}
WHO = {"king": ("r_king_body", "r_king_head", "r_crown", 0, False), "kingw": ("r_king_short", "r_king_head", "r_crown", 0, True), "sol": ("r_sol_short", "r_head", "r_helmet", 78, True), "srv": ("r_srv_body", "r_head", "r_turban", 78, True)}
TINT = (1, 1, 1)      # colour laid over every new figure (night, dusk)
YAW = 0.0      # radians: turns every new standing figure toward a camera that stands to the side
GRIP = {"r_sceptre": (600, 600), "r_spear": (600, 1290), "r_shield": (815, 1370)}; BOX = None
REST = {"l": (385, 1335), "r": (815, 1335)}


def snap(t, keys, d=.2, over=1.2):
    """pose to pose: quick move with a small overshoot, then hold. keys = [(time, value), ...]"""
    v = np.array(keys[0][1], float)
    for tk, vk in keys[1:]:
        if t >= tk: u = min(1.0, (t - tk) / d) - 1; v = v + (np.array(vk, float) - v) * (1 + (over + 1) * u ** 3 + over * u ** 2)
    return v if v.ndim else float(v)


def pick(t, keys):
    r = keys[0][1]
    for tk, v in keys[1:]: r = v if t >= tk else r
    return r


def blink(t, face, seed=0, every=2.6):
    """lids shut for 0.1 s now and then"""
    q = (t + seed * 1.37) / every; return "blink" if (q % 1) * every < .1 and face not in ("wince", "love", "awe", "shock") else face


def life(t, seed=0, k=1.0):
    s = lambda f, p: math.sin(6.2832 * f * t + seed * 2.1 + p); return dict(head=k * (1.5 * s(.47, 0) + .8 * s(1.13, 1)), turn=k * (.16 * s(.39, 2) + .08 * s(.97, .5)), bend=k * .7 * s(.43, 1.6), sq=1 + .007 * k * s(.62, .3))


class Legs(Walker):
    def __init__(s, name, k, start, d, S, T, off, flip, B, parts, swing, lift=.27):
        s.k, s.d, s.S, s.T, s.off, s.start, s.swing = k, V(d).normalized(), S, T, off, V(start), swing; s.side = abs(s.d.x) > .5; s.log = []; s.l = .5 * 590 * k; s.r = 24 * k; s.f = 78 * k; s.sp = 0.0 if s.side else math.radians(42); s.lift = lift * 590 * k; s.flip = flip; s.B = B; s.parts = parts
        m = ink(); s.legs = [[capsule(name + "leg", s.l, s.r, m), capsule(name + "shin", s.l, s.r, m), capsule(name + "foot", s.f, s.r * .95, m)] for _ in (0, 1)]


class Fig:
    def __init__(s, name, who, k, loc, faces, held=None, walk=None, flip=False, emit=.72, lit=.17, seed=0, depth=None, shadow=True):
        global BOX
        if BOX is None: BOX = json.load(open(os.path.join(S2.ART, "rig.json")))
        body, hd, hat, s.low, legged = WHO[who]; s.k, s.seed, s.loc, s.flip, s.yaw = k, seed, V(loc), flip, YAW; s.em = (emit, lit); e = lambda n, p=None: s._e(name + n, p)
        s.B = e("_B"); s.B.scale.x = -1 if flip else 1; s.H = e("_H", s.B); s.F = e("_F", s.H); s.T = e("_T", s.H); s.name = name; s.objs = [s.B, s.H, s.F, s.T]
        s.body = s._c(body, HIP, 0, s.B); s._c(hd, NECK, -.012, s.H); s._c(hat, NECK, -.024, s.T); s.faces = {f: s._c("r_f_" + f, NECK, -.018, s.F) for f in dict.fromkeys(list(faces) + ["blink"])}; s.H.location = ((NECK[0] - HIP[0]) * k, 0, (HIP[1] - NECK[1]) * k)
        m = ink(); s.arm = {}; s.item = {}; s.dep = dict(l=-.052, r=-.052) | (depth or {})
        for q in "lr":
            s.arm[q] = [capsule(name + q + "a", ARM * k, 21 * k, m), capsule(name + q + "b", ARM * k, 21 * k, m), capsule(name + q + "h", .001 * k, 45 * k, m)]
            for o in s.arm[q]: o.parent = s.B
            f_ = capsule(name + q + 'f', 74 * k, 15 * k, m); f_.parent = s.B; f_.hide_render = True; s.arm[q].append(f_)
            if held and q in held: s.item[q] = s._c(held[q], GRIP[held[q]], 0, s.B)
        s.legs = None
        if legged:
            w = dict(d=(0, -1, 0), S=.62, T=.42, off=0.0, swing=(7, 26)) | (walk or {}); s.P = {n: e("_" + n) for n in ("head", "near", "far", "body")}; s.legs = Legs(name, k, loc, w["d"], w["S"], w["T"], w["off"], flip, s.B, s.P, w["swing"])
        if shadow: S2.contact(name + "_sh", 0, 0, 300 * k, 120 * k, .62); s.sh = bpy.data.objects[name + "_sh"]
        else: s.sh = None

    def _e(s, n, p): o = bpy.data.objects.new(n, None); S2.col.objects.link(o); o.parent = p; return o

    def _c(s, png, pv, y, par):
        x, t, w, h = BOX[png]; k = s.k; key = "R%s_%g%s" % (png, s.em[0], "" if TINT == (1, 1, 1) else "t%g" % sum(TINT)); m = bpy.data.materials.get(key) or S2.mat(key, png, emit=s.em[0], lit=s.em[1], tint=TINT); a, b, c, d = (x - pv[0]) * k, (x + w - pv[0]) * k, (pv[1] - t - h) * k, (pv[1] - t) * k
        o = S2.quad(s.name + png, [(a, 0, c), (b, 0, c), (b, 0, d), (a, 0, d)], m); o.parent = par; o.location.y = y; return o

    def local(s, p, y=0.0): return V(((p[0] - HIP[0]) * s.k, y, (HIP[1] - p[1]) * s.k))

    def world(s, p, y=0.0):
        """where an art-px point of the body stands in the scene now"""
        a = s.local(p, y); a.x *= -1 if s.flip else 1; a.rotate(s.B.rotation_euler); return s.B.location + a

    def reach(s, w):
        """hand target (art px) that puts the hand on scene point w"""
        a = V(w) - s.B.location; e = s.B.rotation_euler.to_matrix().inverted(); a = e @ a; a.x *= -1 if s.flip else 1; return (HIP[0] + a.x / s.k, HIP[1] - a.z / s.k)

    def act(s, t, walk=None, lean=0, bend=0, dz=0, sq=1.0, head=0, turn=0, nod=0, hat=0, face=None, l=None, r=None, li=0, ri=0, alive=1.0, point=None, hatr=0, at=None, settle=0.0, sit=0):
        k = s.k; n = life(t, s.seed, alive); lean_, bend, head, turn, sq = lean, bend + n["bend"], head + n["head"], turn + n["turn"], sq * n["sq"]; sw = dict(l=0.0, r=0.0); base = V(at) if at is not None else s.loc; hip = (G - HIP[1]) * k
        if walk is not None:
            s.legs.pose(walk); a = s.B.rotation_euler[1]; head += math.degrees(s.P["head"].rotation_euler[1]); sw = dict(l=s.P["near"].rotation_euler[1], r=s.P["far"].rotation_euler[1]); s.B.rotation_euler[1] = a + math.radians(lean_ + bend); s.B.location.z += dz * k; g = s.legs.start + s.legs.d * (s.legs.S / s.legs.T * walk)
            if settle > 0:      # after a stop the back foot steps up beside the front one
                old = [[(o.location.copy(), o.rotation_quaternion.copy()) for o in q] for q in s.legs.legs]; z1 = g.z + hip - 14 * k + dz * k; s.B.location.z += (z1 - s.B.location.z) * settle; s.stand(g, dz)
                for q, w in zip(s.legs.legs, old):
                    for o, (p0, r0) in zip(q, w): o.location = p0.lerp(o.location, settle); o.rotation_quaternion = r0.slerp(o.rotation_quaternion, settle)
        else:
            a = math.radians(lean_); up = V((math.sin(a), 0, math.cos(a))) * (hip - (0 if s.legs is None else 14 * k) + dz * k); s.B.location = base + up; s.B.rotation_euler = (0, math.radians(lean_ + bend), s.yaw); g = base
            if s.legs: s.stand(base, dz, sit)
        s.B.scale = (-1 if s.flip else 1, 1, sq); s.H.rotation_euler = (0, math.radians(head), 0); s.H.location.z = (HIP[1] - NECK[1] - nod * .4) * k; f = face or next(iter(s.faces)); lowy = s.low if f in LOW else 0
        s.F.location = (turn * 46 * k, 0, -(nod + lowy) * k); s.T.location = (turn * 12 * k, 0, (hat - nod * .25) * k); s.T.rotation_euler = (0, math.radians(hatr), 0)
        for n_, o in s.faces.items(): o.hide_render = n_ != f      # face="none": seen from behind
        for q, tgt, ang in (("l", l, li), ("r", r, ri)):
            if tgt is None: a = sw[q]; vx, vy = REST[q][0] - SH[q][0], REST[q][1] - SH[q][1]; tgt = (SH[q][0] + vx * math.cos(a) - vy * math.sin(a), SH[q][1] + vx * math.sin(a) + vy * math.cos(a))
            h = s._arm(q, tgt); f_ = s.arm[q][3]; f_.hide_render = point is None or q != 'r'; f_.location = h + V((0, 0, 30 * k))
            if point is not None: f_.rotation_quaternion = V((0, 0, 1)).rotation_difference(V((math.sin(math.radians(point)), 0, math.cos(math.radians(point)))))
            if q in s.item: o = s.item[q]; o.location = (h.x, s.dep[q] + .012, h.z); o.rotation_euler = (0, math.radians(ang) - s.B.rotation_euler[1], 0)
        if s.sh: s.sh.location = (g.x + .06, g.y, g.z)

    def _arm(s, q, tgt):
        k = s.k; y = s.dep[q]; S = s.local(SH[q], y); T = s.local(tgt, y); d = T - S; L = ARM * k; D = min(max(d.length, .25 * L), 1.985 * L); u = d.normalized(); hh = math.sqrt(max(0, L * L - D * D / 4)); sg = -1 if q == "l" else 1
        p = V((-u.z, 0, u.x)) * sg if u.z < .30 else V((u.z, 0, -u.x)) * sg      # elbow points outward, hand low or hand high
        E = S + u * D / 2 + p * hh; T = S + u * D; a, b, h = s.arm[q][:3]
        for o, at, di in ((a, S, E - S), (b, E, T - E)): o.location = at; o.rotation_quaternion = V((0, 0, 1)).rotation_difference(di)
        h.location = T; return T

    def stand(s, base, dz, sit=0):
        k = s.k; W = s.legs
        for q, (th, sh, fo) in enumerate(W.legs):
            sg = -1 if q == 0 else 1; H = V(s.world((600 + sg * 66, HIP[1] + 10), .07)); A = base + V((sg * 82 * k, .07, W.r + max(0, dz) * k * .8))
            if sit: H.y -= .10; A = base + V((sg * 150 * k, -.50, W.r))      # on the ground, legs out to the front
            h = A - H; L = min(h.length, 1.995 * W.l); u = h.normalized(); fw = V((sg * .5, 0, 1)) if sit else V((sg * .06, 1, 0)); fw -= u * fw.dot(u); fw.normalize(); kn = H + u * L / 2 + fw * math.sqrt(max(0, W.l ** 2 - L * L / 4))
            for o, at, di in ((th, H, kn - H), (sh, kn, A - kn), (fo, A, V((sg * .75, -.65, 0)))): o.location = at; o.rotation_quaternion = V((0, 0, 1)).rotation_difference(di)


def puffs(n, colr=(.62, .50, .34)):
    """soft dust balls; set .location, .scale and .color[3] (strength) every frame"""
    m = bpy.data.materials.new("puff"); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; L = nt.links.new; N.clear(); u = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping"); mp.inputs["Location"].default_value = (-1, -1, 0); mp.inputs["Scale"].default_value = (2, 2, 0); L(u.outputs["UV"], mp.inputs[0])
    g = N.new("ShaderNodeTexGradient"); g.gradient_type = "SPHERICAL"; L(mp.outputs[0], g.inputs[0]); nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 2.2; oi = N.new("ShaderNodeObjectInfo"); va = N.new("ShaderNodeVectorMath"); L(u.outputs["UV"], va.inputs[0]); sc = N.new("ShaderNodeMath"); sc.operation = "MULTIPLY"; sc.inputs[1].default_value = 50; L(oi.outputs["Random"], sc.inputs[0]); L(sc.outputs[0], va.inputs[1]); L(va.outputs[0], nz.inputs["Vector"])
    r = N.new("ShaderNodeMapRange"); r.interpolation_type = "SMOOTHSTEP"; r.inputs["From Max"].default_value = .8; L(g.outputs["Fac"], r.inputs["Value"]); a = N.new("ShaderNodeMath"); a.operation = "MULTIPLY"; L(r.outputs[0], a.inputs[0]); L(nz.outputs["Fac"], a.inputs[1]); b = N.new("ShaderNodeMath"); b.operation = "MULTIPLY"; L(a.outputs[0], b.inputs[0]); L(oi.outputs["Alpha"], b.inputs[1])
    e = N.new("ShaderNodeEmission"); e.inputs["Color"].default_value = tuple(colr) + (1,); t = N.new("ShaderNodeBsdfTransparent"); x = N.new("ShaderNodeMixShader"); L(b.outputs[0], x.inputs[0]); L(t.outputs[0], x.inputs[1]); L(e.outputs[0], x.inputs[2]); o = N.new("ShaderNodeOutputMaterial"); L(x.outputs[0], o.inputs["Surface"]); R = []
    for i in range(n): q = S2.quad("puff%d" % i, [(-1, 0, -1), (1, 0, -1), (1, 0, 1), (-1, 0, 1)], m); q.visible_shadow = False; q.color = (1, 1, 1, 0); q.hide_render = True; R.append(q)
    return R


class Wind:
    """grass tiles sheared by a travelling gust, leaf clumps rocking. step(t) once per frame"""
    def __init__(s, grass, leaves, amp=.16, leaf=.035):
        from mathutils import Matrix
        s.M = Matrix; p = bpy.data.objects.new("wind", None); S2.col.objects.link(p); s.g = list(grass); s.l = [(o, o.location.copy(), o.rotation_euler.copy()) for o in leaves]; s.amp, s.leaf = amp, leaf
        for o in s.g: o.parent = p

    def step(s, t):
        for o in s.g:
            x, y = o.location.x, o.location.y; a = s.amp * (.35 + .65 * math.sin(1.15 * x + .55 * y - 3.1 * t) + .25 * math.sin(2.7 * x - 1.3 * y - 6.3 * t)); m = s.M.Identity(4); m[0][2] = a; m[1][2] = .35 * a; o.matrix_parent_inverse = m
        for o, c, r in s.l: g = .6 + .4 * math.sin(.5 * c.x - 2.2 * t); ph = c.x * 1.9 + c.z * 1.1 + c.y; o.location = c + V((s.leaf * g * math.sin(2.6 * t + ph), 0, .6 * s.leaf * math.sin(3.3 * t + ph * 1.7))); o.rotation_euler = (r.x + .02 * math.sin(2.9 * t + ph), r.y + .035 * g * math.sin(2.6 * t + ph + .6), r.z)
