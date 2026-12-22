"""small stand-in for Blender's mathutils: only what the T10 scene uses"""
import math


class Vector:
    __slots__ = ("v",)
    def __init__(s, v=(0, 0, 0)): s.v = [float(q) for q in v]
    def __iter__(s): return iter(s.v)
    def __len__(s): return len(s.v)
    def __getitem__(s, i): return s.v[i]
    def __setitem__(s, i, q): s.v[i] = float(q)
    def __repr__(s): return "V(%s)" % s.v
    x = property(lambda s: s.v[0], lambda s, q: s.v.__setitem__(0, float(q)))
    y = property(lambda s: s.v[1], lambda s, q: s.v.__setitem__(1, float(q)))
    z = property(lambda s: s.v[2], lambda s, q: s.v.__setitem__(2, float(q)))
    def copy(s): return Vector(s.v)
    def __add__(s, o): return Vector([a + b for a, b in zip(s.v, o)])
    __radd__ = __add__
    def __sub__(s, o): return Vector([a - b for a, b in zip(s.v, o)])
    def __rsub__(s, o): return Vector([b - a for a, b in zip(s.v, o)])
    def __iadd__(s, o): return s + o
    def __isub__(s, o): return s - o
    def __mul__(s, k): return Vector([a * k for a in s.v])
    __rmul__ = __mul__
    def __truediv__(s, k): return Vector([a / k for a in s.v])
    def __neg__(s): return s * -1
    def dot(s, o): return sum(a * b for a, b in zip(s.v, o))
    def cross(s, o): a, b, c = s.v; d, e, f = o; return Vector((b * f - c * e, c * d - a * f, a * e - b * d))
    @property
    def length(s): return math.sqrt(s.dot(s))
    def normalized(s): n = s.length; return s / n if n > 1e-12 else Vector((0, 0, 0))
    def normalize(s): s.v = s.normalized().v
    def lerp(s, o, u): return Vector([a + (b - a) * u for a, b in zip(s.v, o)])
    def rotate(s, r): s.v = (r.to_matrix() @ s).v
    def rotation_difference(s, o):
        a, b = s.normalized(), Vector(o).normalized(); d = a.dot(b)
        if d > 1 - 1e-9: return Quaternion()
        if d < -1 + 1e-9: c = a.cross(Vector((1, 0, 0))); c = c if c.length > 1e-4 else a.cross(Vector((0, 1, 0))); return Quaternion(c, math.pi)
        c = a.cross(b); q = Quaternion((1 + d, *c)); q.normalize(); return q
    def to_track_quat(s, track="-Z", up="Y"):
        z = -s.normalized(); x = Vector((0, 0, 1)).cross(z); x = x.normalized() if x.length > 1e-6 else Vector((1, 0, 0)); y = z.cross(x)
        return Matrix([[x[i], y[i], z[i]] for i in range(3)]).to_quaternion()


class Matrix:
    def __init__(s, m=None): s.m = [list(map(float, r)) for r in m] if m is not None else [[float(i == j) for j in range(4)] for i in range(4)]
    def __getitem__(s, i): return s.m[i]
    def __iter__(s): return iter(s.m)
    def __len__(s): return len(s.m)
    def copy(s): return Matrix(s.m)
    @staticmethod
    def Identity(n): return Matrix([[float(i == j) for j in range(n)] for i in range(n)])
    @staticmethod
    def Translation(v): m = Matrix(); [m.m[i].__setitem__(3, float(v[i])) for i in range(3)]; return m
    @staticmethod
    def Diagonal(v): v = list(v); return Matrix([[float(v[i]) if i == j else 0.0 for j in range(len(v))] for i in range(len(v))])
    @staticmethod
    def Scale(k, n=4, axis=None): return Matrix([[float(k) if i == j and i < 3 else float(i == j) for j in range(n)] for i in range(n)])
    @staticmethod
    def Rotation(a, n, axis):
        c, q = math.cos(a), math.sin(a); r = {"X": [[1, 0, 0], [0, c, -q], [0, q, c]], "Y": [[c, 0, q], [0, 1, 0], [-q, 0, c]], "Z": [[c, -q, 0], [q, c, 0], [0, 0, 1]]}[axis]
        return Matrix(r) if n == 3 else Matrix([r[0] + [0], r[1] + [0], r[2] + [0], [0, 0, 0, 1]])
    def __matmul__(s, o):
        if isinstance(o, Matrix): n = len(s.m); return Matrix([[sum(s.m[i][k] * o.m[k][j] for k in range(n)) for j in range(n)] for i in range(n)])
        p = list(o) + ([1.0] if len(s.m) == 4 else []); return Vector([sum(a * b for a, b in zip(s.m[i], p)) for i in range(3)])
    def inverted(s):
        import numpy as np; return Matrix(np.linalg.inv(np.array(s.m)).tolist())
    def to_matrix(s): return s
    @property
    def translation(s): return Vector([s.m[i][3] for i in range(3)])
    def to_quaternion(s):
        m = s.m; t = m[0][0] + m[1][1] + m[2][2]
        if t > 0: k = math.sqrt(t + 1) * 2; q = (k / 4, (m[2][1] - m[1][2]) / k, (m[0][2] - m[2][0]) / k, (m[1][0] - m[0][1]) / k)
        elif m[0][0] > m[1][1] and m[0][0] > m[2][2]: k = math.sqrt(1 + m[0][0] - m[1][1] - m[2][2]) * 2; q = ((m[2][1] - m[1][2]) / k, k / 4, (m[0][1] + m[1][0]) / k, (m[0][2] + m[2][0]) / k)
        elif m[1][1] > m[2][2]: k = math.sqrt(1 + m[1][1] - m[0][0] - m[2][2]) * 2; q = ((m[0][2] - m[2][0]) / k, (m[0][1] + m[1][0]) / k, k / 4, (m[1][2] + m[2][1]) / k)
        else: k = math.sqrt(1 + m[2][2] - m[0][0] - m[1][1]) * 2; q = ((m[1][0] - m[0][1]) / k, (m[0][2] + m[2][0]) / k, (m[1][2] + m[2][1]) / k, k / 4)
        return Quaternion(q)


class Quaternion:
    def __init__(s, a=(1, 0, 0, 0), ang=None):
        if ang is None: s.q = [float(x) for x in a]
        else: n = Vector(a).normalized() * math.sin(ang / 2); s.q = [math.cos(ang / 2), *n]
    def __iter__(s): return iter(s.q)
    def __getitem__(s, i): return s.q[i]
    def __len__(s): return 4
    def copy(s): return Quaternion(s.q)
    def slerp(s, o, u):
        a, b = s.q, list(o.q); d = sum(x * y for x, y in zip(a, b))
        if d < 0: b = [-x for x in b]; d = -d
        if d > .9995: q = [x + (y - x) * u for x, y in zip(a, b)]
        else: h = math.acos(d); q = [(x * math.sin((1 - u) * h) + y * math.sin(u * h)) / math.sin(h) for x, y in zip(a, b)]
        r = Quaternion(q); r.normalize(); return r
    def normalize(s): n = math.sqrt(sum(x * x for x in s.q)); s.q = [x / n for x in s.q]
    def __matmul__(s, o):
        if isinstance(o, Vector): return s.to_matrix() @ o
        a, b, c, d = s.q; e, f, g, h = o.q; return Quaternion((a * e - b * f - c * g - d * h, a * f + b * e + c * h - d * g, a * g - b * h + c * e + d * f, a * h + b * g - c * f + d * e))
    def to_matrix(s):
        w, x, y, z = s.q; return Matrix([[1 - 2 * (y * y + z * z), 2 * (x * y - w * z), 2 * (x * z + w * y)], [2 * (x * y + w * z), 1 - 2 * (x * x + z * z), 2 * (y * z - w * x)], [2 * (x * z - w * y), 2 * (y * z + w * x), 1 - 2 * (x * x + y * y)]])


class Euler(Vector):
    __slots__ = ()
    def copy(s): return Euler(s.v)
    def to_matrix(s): R = Matrix.Rotation; return R(s.v[2], 3, "Z") @ R(s.v[1], 3, "Y") @ R(s.v[0], 3, "X")


class noise: pass
