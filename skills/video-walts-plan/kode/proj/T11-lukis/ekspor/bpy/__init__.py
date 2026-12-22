"""stand-in for Blender's bpy: keeps objects, meshes and lights in plain Python so the T10 scene files run unchanged, without opening Blender"""
import numpy as np, math
from mathutils import Vector, Matrix, Quaternion, Euler
class Any:
    def __init__(s, *a, **k): s.__dict__.update(k)
    def __getattr__(s, n):
        if n.startswith("__"): raise AttributeError(n)
        v = Any(); s.__dict__[n] = v; return v
    def __call__(s, *a, **k): return Any()
    def __getitem__(s, i): return s.__dict__.setdefault("_i", {}).setdefault(i, Any())
    def __setitem__(s, i, v): pass
    def __iter__(s): return iter(())
    def __len__(s): return 0
class Layer(Any): pass
class L_: __slots__ = ("uv", "vertex_index", "index")
class Poly:
    __slots__ = ("index", "loop_indices", "material_index", "use_smooth")
class Vert:
    __slots__ = ("co",)
class MeshD:
    def __init__(s, name): s.name = name; s.P = np.zeros((0, 3)); s.F = []; s.FM = None; s.SM = None; s.UV = None; s.N = None; s.materials = MatList(); s._pol = None; s._lay = None; s.uv_layers = UVs(s)
    def from_pydata(s, v, e, f): s.P = np.array([tuple(q) for q in v], float); s.F = [tuple(int(i) for i in q) for q in f]
    @property
    def vertices(s):
        R = []
        for p in s.P: v = Vert(); v.co = Vector(p); R.append(v)
        return R
    @property
    def loops(s):
        R = []
        for f in s.F:
            for i in f: q = L_(); q.vertex_index = i; R.append(q)
        for i, q in enumerate(R): q.index = i
        return LoopList(R)
    @property
    def polygons(s):
        if s._pol is None:
            s._pol = []; k = 0
            for i, f in enumerate(s.F): p = Poly(); p.index = i; p.loop_indices = range(k, k + len(f)); p.material_index = 0; p.use_smooth = False; k += len(f); s._pol.append(p)
        return s._pol
    def transform(s, m): m = np.array(m.m); s.P = s.P @ m[:3, :3].T + m[:3, 3]
    def update(s, **k): pass
class LoopList(list):
    def __init__(s, r):
        super().__init__(r); [setattr(q, "uv", None) for q in r]
class Loop2: pass
class MatList(list): pass
class UVs(list):
    def __init__(s, me): super().__init__(); s.me = me
    def new(s, **k): q = Any(); q.data = [Any(uv=(0.0, 0.0)) for f in s.me.F for _ in f]; s.append(q); return q
class Obj:
    def __init__(s, name, data):
        s.name, s.data = name, data; s._p = None; s.children = []; s._l = Vector(); s._e = Euler(); s._q = Quaternion(); s._s = Vector((1, 1, 1)); s.rotation_mode = "XYZ"; s.hide_render = False; s.visible_shadow = True; s._w = None; s.modifiers = Any()
        s.type = "EMPTY" if data is None else "MESH" if isinstance(data, MeshD) else data.kind
    location = property(lambda s: s._l, lambda s, v: setattr(s, "_l", Vector(v)))
    rotation_euler = property(lambda s: s._e, lambda s, v: setattr(s, "_e", Euler(v)))
    rotation_quaternion = property(lambda s: s._q, lambda s, v: setattr(s, "_q", Quaternion(tuple(v))))
    scale = property(lambda s: s._s, lambda s, v: setattr(s, "_s", Vector(v)))
    def _sp(s, p): s._p = p; p is not None and p.children.append(s)
    parent = property(lambda s: s._p, _sp)
    @property
    def children_recursive(s): return [q for c in s.children for q in (c, *c.children_recursive)]
    @property
    def bound_box(s): a, b = s.data.P.min(0), s.data.P.max(0); return [(x, y, z) for x in (a[0], b[0]) for y in (a[1], b[1]) for z in (a[2], b[2])]
    def np(s):
        if s._w is not None: m = s._w
        else:
            m = np.eye(4); r = (s._q if s.rotation_mode == "QUATERNION" else s._e).to_matrix().m; m[:3, :3] = np.array(r) * np.array(s._s.v); m[:3, 3] = s._l.v
        return s._p.np() @ m if s._p is not None else m
    matrix_world = property(lambda s: Matrix(s.np().tolist()), lambda s, m: setattr(s, "_w", np.array(m.m if isinstance(m, Matrix) else m, float)))
    def animation_data_clear(s): pass
    def keyframe_insert(s, *a, **k): pass
class Coll(dict):
    def __init__(s, mk): super().__init__(); s.mk = mk; s.all = []
    def new(s, name, *a): o = s.mk(name, *a); s[name] = o; s.all.append(o); return o
    def __iter__(s): return iter(s.all)
    def remove(s, o): o in s.all and s.all.remove(o)
class Mat:
    def __init__(s, name): s.name = name; s.node_tree = Any(); s.spec = None
class Light:
    kind = "LIGHT"
    def __init__(s, name, type): s.name, s.type = name, type; s.energy = 0; s.color = (1, 1, 1); s.size = 1; s.shadow_soft_size = .1
class Cam:
    kind = "CAMERA"
    def __init__(s, name): s.name = name; s.lens = 36; s.dof = Any()
class D: pass
data = D(); data.objects = Coll(Obj); data.meshes = Coll(MeshD); data.materials = Coll(Mat); data.lights = Coll(Light); data.cameras = Coll(Cam); data.images = Any(); data.worlds = Any(); data.fonts = Any(); data.curves = Any(); data.libraries = Any()
context = Any(); ops = Any(); types = Any()
