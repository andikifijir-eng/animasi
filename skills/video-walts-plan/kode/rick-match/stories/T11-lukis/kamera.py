"""T09 flying camera (KAMERA_HIDUP.md): a list of views; between two views the camera FLIES (fast start and soft stop), inside a view it keeps drifting.
view = dict(t=when the new framing stands, d=length of the flight, e=eye, l=aim, e2, l2=where the drift goes, roll, roll2, up=lift of the flight path). e/l may be functions of t (follow a thing)."""
import math, bpy
from mathutils import Vector as V, Quaternion as Q
from stage2d import camera
def s5(u): u = min(1.0, max(0.0, u)); return u * u * u * (u * (6 * u - 15) + 10)
def at(p, t): return V(p(t)) if callable(p) else V(p)
class Kamera:
    def __init__(s, views, end):
        s.v = views; s.c = camera((0, -5, 1), (0, 0, 1), 36)
        s.c.data.clip_start = .004
        for a, b in zip(views, views[1:] + [dict(t=end, d=0)]): a["t1"] = b["t"] - b.get("d", .35) * .5; assert b is None or b["t"] > a["t"], b
    def view(s, v, t):
        T0, T1 = v["t"] - v.get("d", .35), max(v["t1"], v["t"] + .1); u = (t - T0) / (T1 - T0); u = min(1.25, max(0.0, u)); e, l = at(v["e"], t), at(v["l"], t)
        if "e2" in v: e = e.lerp(at(v["e2"], t), u)
        if "l2" in v: l = l.lerp(at(v["l2"], t), u)
        r = v.get("roll", 0.0); return e, l, r + (v.get("roll2", r) - r) * u
    def pose(s, t):
        e, l, r = s.view(s.v[0], t)
        for v in s.v[1:]:
            d = v.get("d", .35); u = (t - (v["t"] - d)) / d if d else (1.0 if t >= v["t"] else 0.0)
            if u <= 0: break
            e1, l1, r1 = s.view(v, t)
            if u >= 1: e, l, r = e1, l1, r1; continue
            w = s5(u); g0, g1 = (e - l).length, (e1 - l1).length; L = l.lerp(l1, s5(min(1, u * 1.12))); D = (e - l).normalized().lerp((e1 - l1).normalized(), w); n = D.length; D = D / n if n > 1e-3 else V((0, -1, 0)); G = math.exp(math.log(max(g0, .02)) * (1 - w) + math.log(max(g1, .02)) * w)
            E = e.lerp(e1, w).lerp(L + D * G, .5); E.z += v.get("up", 0.0) * math.sin(math.pi * w); E.y -= v.get("dip", 0.0) * math.sin(math.pi * w); e, l, r = E, L, r + (r1 - r) * w
        return e, l, r
    def set(s, t):
        e, l, r = s.pose(t); s.c.location = e; s.c.rotation_quaternion = (l - e).to_track_quat("-Z", "Y") @ Q((0, 0, 1), math.radians(r)); return e
