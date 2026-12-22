"""walk3d: ink figures that really step. A planted foot never moves on the ground; the other leg kicks back, bends and swings through.
Gait read from Rick's R19 t22-24 (cowboy) and R06 t44 (monk): about 0.4 s a step, body leaning into the walk, bobbing, arms against legs."""
import bpy, math, numpy as np, stage2d as S2
from mathutils import Vector as V, Quaternion
HIP, NECK, SH_N, SH_F = (600, 1480), (600, 930), (470, 1055), (756, 1055); GROUND = 2040; STANCE = .58


def capsule(name, L, r, m):
    n = 14; P = []; F = []; rings = [(-r * math.cos(a), r * math.sin(a)) for a in np.linspace(.12, math.pi / 2, 5)] + [(L + r * math.sin(a), r * math.cos(a)) for a in np.linspace(0, math.pi / 2 - .12, 5)]
    for z, q in rings: P += [(q * math.cos(2 * math.pi * i / n), q * math.sin(2 * math.pi * i / n), z) for i in range(n)]
    for k in range(len(rings) - 1): F += [(k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i) for i in range(n)]
    F += [tuple(range(n))[::-1], tuple((len(rings) - 1) * n + i for i in range(n))]; me = bpy.data.meshes.new(name); me.from_pydata(P, [], F); me.materials.append(m); o = bpy.data.objects.new(name, me); S2.col.objects.link(o); o.rotation_mode = "QUATERNION"; return o


def ink():
    m = bpy.data.materials.get("ink") or bpy.data.materials.new("ink"); m.use_nodes = True; N = m.node_tree.nodes; N.clear(); e = N.new("ShaderNodeEmission"); e.inputs[0].default_value = (.024, .0116, .0160, 1); o = N.new("ShaderNodeOutputMaterial"); m.node_tree.links.new(e.outputs[0], o.inputs[0]); return m


def foot_path(t, T, S, off, L, f, fl, r, lift):
    """(ankle d, ankle z, pitch) of one foot at time t; d along the walk; pitch > 0 = heel up. Also says what is locked."""
    c = t / (2 * T) + off; k = math.floor(c); ph = c - k; a = .58 * S; v = S / T; land = lambda j: v * (j - off) * 2 * T + a; d0 = land(k); ROLL = .40; TH = math.radians(52); HEEL = math.radians(-20)
    off_pose = lambda th: (d0 + f - f * math.cos(th), r + fl * math.sin(th))          # toe stays put while the heel rolls up
    if ph < .07: return d0, r, HEEL * (1 - ph / .07), "heel"
    if ph < ROLL: return d0, r, 0.0, "flat"
    if ph < STANCE: th = TH * ((ph - ROLL) / (STANCE - ROLL)) ** 1.5; return (*off_pose(th), th, "toe")
    u = (ph - STANCE) / (1 - STANCE); x0, z0 = off_pose(TH); x1 = land(k + 1); e = u * u * (3 - 2 * u); z = z0 + (r - z0) * e + lift * math.sin(math.pi * u ** .72); p = TH * (1 + .55 * math.sin(math.pi * min(1, u * 1.6))) * (1 - e) + HEEL * e; return x0 + (x1 - x0) * e, z, p, "air"


class Walker:
    def __init__(s, name, kind, k, start, d, S=.56, T=.40, off=0.0, head=None, flip=False, emit=.70, lit=.17, lift=.27, swing=(20, 24), lag=0.0):
        s.k, s.d, s.S, s.T, s.off, s.start, s.swing = k, V(d).normalized(), S, T, off, V(start), swing; s.side = abs(s.d.x) > .5; s.log = []; s.l = .5 * 590 * k; s.r = 24 * k; s.f = 78 * k; s.sp = 0.0 if abs(V(d).normalized().x) > .5 else math.radians(42); s.lift = lift * 590 * k; s.flip = flip
        s.B = bpy.data.objects.new(name + "_B", None); S2.col.objects.link(s.B); s.B.scale.x = -1 if flip else 1; s.parts = {}
        for key, png, pv, dy in (("far", "w_%s_far" % kind, SH_F, .012), ("body", "w_%s_body" % kind, HIP, 0), ("head", head, NECK, -.012), ("near", "w_%s_near" % kind, SH_N, -.024)):
            m = bpy.data.materials.get("M" + png) or S2.mat("M" + png, png, emit=emit, lit=lit); x0, x1, z0, z1 = -pv[0] * k, (1200 - pv[0]) * k, (pv[1] + 100 - 2220) * k, (pv[1] + 100) * k
            o = S2.quad(name + key, [(x0, 0, z0), (x1, 0, z0), (x1, 0, z1), (x0, 0, z1)], m); o.parent = s.B; o.location = ((pv[0] - HIP[0]) * k, dy, (HIP[1] - pv[1]) * k); s.parts[key] = o
        m = ink(); s.legs = [[capsule(name + "leg", s.l, s.r, m), capsule(name + "shin", s.l, s.r, m), capsule(name + "foot", s.f, s.r * .95, m)] for _ in (0, 1)]

    def pose(s, t, fr=None):
        w = 2 * math.pi * (t / (2 * s.T) + s.off); D = s.S / s.T * t; G = s.start; hz = (548 - 20 + 20 * -math.cos(2 * w - .5)) * s.k; feet = [foot_path(t, s.T, s.S, s.off + q * .5, 2 * s.l, s.f * math.cos(s.sp), s.f, s.r, s.lift) for q in (0, 1)]
        for a, z, p, st in feet:
            if st != "air": hz = min(hz, z + math.sqrt(max(1e-6, (1.994 * s.l) ** 2 - (a - D) ** 2)))
        base = G + s.d * D; lr = V((0, .045, 0)) if s.side else V((88 * s.k, 0, 0)); back = V((0, .05 + .045 + 1.6 * s.r if s.side else .05, 0)); up = V((0, 0, 1)); keys = []
        for q, (a, z, p, st) in enumerate(feet):
            o = base + lr * (1 if q else -1) + back; sg = 1 if q else -1; out = V((sg, 0, 0)) * math.sin(s.sp); H = o + up * hz; A = G + s.d * a + lr * sg + back + up * z + out * s.f * (1 - math.cos(max(p, 0))); h = A - H; L = min(h.length, 1.999 * s.l); u = h.normalized(); fw = s.d - u * s.d.dot(u); fw.normalize(); kn = H + u * (L / 2) + fw * math.sqrt(max(0, s.l ** 2 - (L / 2) ** 2)); A2 = H + u * L
            toe = (s.d * math.cos(s.sp) + out) * math.cos(p) - up * math.sin(p)
            for ob, at, di in zip(s.legs[q], (H, kn, A2), (kn - H, A2 - kn, toe)): ob.location = at; ob.rotation_quaternion = V((0, 0, 1)).rotation_difference(di); keys += [(ob, "location"), (ob, "rotation_quaternion")]
            s.log.append((t, q, st, a, (A2 - A).length, (a + s.f * math.cos(s.sp) * math.cos(p)), z - s.f * math.sin(p)))
        s.B.location = base + up * hz; fs = -1 if s.flip else 1; dirx = s.d.x if s.side else 0; sw = math.sin(w); ry = math.radians
        s.B.rotation_euler[1] = ry(5.5 * dirx + 1.6 * math.sin(2 * w + .4) * (dirx or 0) + (0 if s.side else 3.6 * sw)); P = s.parts; P["head"].rotation_euler[1] = ry(fs * ((-3.5 * dirx) + 2.6 * math.sin(2 * w - .9) if s.side else -4.5 * math.sin(w - .7)))
        P["near"].rotation_euler[1] = ry(fs * s.swing[0] * sw * (1 if s.side else .28)); P["far"].rotation_euler[1] = ry(-fs * s.swing[1] * sw * (1 if s.side else .35)); P["body"].location.z = 0
        keys += [(s.B, "location"), (s.B, "rotation_euler")] + [(P[q], "rotation_euler") for q in ("head", "near", "far")]
        if fr is not None:
            for ob, c in keys: ob.keyframe_insert(c, frame=fr)

    def slip(s):
        """largest movement on the ground of the locked point (heel or toe) within one stance, and largest leg over-reach, in metres"""
        worst, gap = 0, max(r[4] for r in s.log); run = {}
        for t, q, st, a, g, toe, tz in s.log:
            key = {"heel": ("a", a), "flat": ("a", a), "toe": ("t", toe)}.get(st)
            if key is None: run[q] = None; continue
            if run.get(q) and run[q][0] == key[0]: worst = max(worst, abs(run[q][1] - key[1]))
            run[q] = key
        return worst, gap
