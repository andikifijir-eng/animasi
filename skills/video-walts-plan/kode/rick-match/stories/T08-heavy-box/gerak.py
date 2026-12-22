"""camera path and light halo (from T07/adegan3d.py)"""
import bpy, numpy as np
from stage2d import V, camera, quad

def fly(K, fstop=0.0, focus=None):
    """camera through (t, camera xyz, aim xyz) keys: smooth, never stopping between keys (monotone cubic)"""
    K = np.array(K, float); t, P = K[:, 0], K[:, 1:]; h = np.diff(t)[:, None]; s = np.diff(P, axis=0) / h; m = np.zeros_like(P); m[0], m[-1] = s[0] * .8, s[-1] * .55
    for i in range(1, len(t) - 1): a, b = s[i - 1], s[i]; m[i] = np.where(a * b > 0, 2 * a * b / np.where(a + b == 0, 1, a + b), 0)
    cam = camera((0, -5, 1), (0, 0, 1), 36, fstop or 2.8, 5); cam.data.dof.use_dof = bool(fstop)
    def go(x):
        x = min(max(x, t[0]), t[-1]); i = min(len(t) - 2, int(np.searchsorted(t, x, "right") - 1)); d = t[i + 1] - t[i]; u = (x - t[i]) / d; v = P[i] * (2 * u ** 3 - 3 * u ** 2 + 1) + m[i] * d * (u ** 3 - 2 * u ** 2 + u) + P[i + 1] * (3 * u ** 2 - 2 * u ** 3) + m[i + 1] * d * (u ** 3 - u ** 2)
        p, a = V(v[:3]), V(v[3:]); cam.location = p; cam.rotation_quaternion = (a - p).to_track_quat("-Z", "Y"); q = a if focus is None else V(focus(x) if callable(focus) else focus); cam.data.dof.focus_distance = max(.5, (q - p).dot((a - p).normalized()))
    return go
def glow(name, x, y, z, r, k, c=(1, .50, .14)):
    """soft light halo added over whatever is behind it"""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; L = nt.links.new; N.clear(); u = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping"); mp.inputs["Location"].default_value = (-1, -1, 0); mp.inputs["Scale"].default_value = (2, 2, 0); L(u.outputs["UV"], mp.inputs[0]); g = N.new("ShaderNodeTexGradient"); g.gradient_type = "SPHERICAL"; L(mp.outputs[0], g.inputs[0])
    p = N.new("ShaderNodeMath"); p.operation = "POWER"; p.inputs[1].default_value = 2.4; L(g.outputs["Fac"], p.inputs[0]); q = N.new("ShaderNodeMath"); q.operation = "MULTIPLY"; q.inputs[1].default_value = k; L(p.outputs[0], q.inputs[0]); e = N.new("ShaderNodeEmission"); e.inputs["Color"].default_value = tuple(c) + (1,); L(q.outputs[0], e.inputs["Strength"]); t = N.new("ShaderNodeBsdfTransparent"); a = N.new("ShaderNodeAddShader"); L(e.outputs[0], a.inputs[0]); L(t.outputs[0], a.inputs[1]); o = N.new("ShaderNodeOutputMaterial"); L(a.outputs[0], o.inputs["Surface"])
    ob = quad(name, [(-r, 0, -r), (r, 0, -r), (r, 0, r), (-r, 0, r)], m); ob.location = (x, y, z); ob.visible_shadow = False; ob.visible_diffuse = False; return ob
