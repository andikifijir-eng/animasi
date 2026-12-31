"""shared part of tembus.py and atasi.py: does any part of a body cut through a thing, a table, a chair or another person? Every triangle against every triangle (FCL), on the real shapes of every step.
tembus.py PROJECT STORY T0 T1 [step=.1] [from=.02 metres]      e.g. T30-kursi T30-chair 0 20
Line: body part x thing, shot, from-to, how many looks, worst size of the cut (longest distance between points of the cut) and when"""
import sys, os, runpy, collections, numpy as np, fcl
PRJ, STO, T0, T1 = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); DT = float(sys.argv[5]) if len(sys.argv) > 5 else .1; MIN = float(sys.argv[6]) if len(sys.argv) > 6 else .02
_E = "D:/stick3d/proj/%s/ekspor/ekspor.py" % PRJ; _S = "D:/stick3d/cartoon-kit/rick-match/stories/" + STO; sys.argv = ["x", "0", "1"]; __file__ = _E; exec(compile(open(_E, encoding="utf8").read().split("\nimport ruang as R")[0], _E, "exec")); sys.argv = ["x", "--"]
sys.path.insert(0, _S); os.environ["TANPA"] = "1"; G = runpy.run_path(_S + "/adegan.py", run_name="logika"); R = G["R"]
def tri(F):
    if isinstance(F, np.ndarray): F = np.asarray(F); return np.concatenate([F[:, [0, a, a + 1]] for a in range(1, F.shape[1] - 1)])
    return np.array([(f[0], f[a], f[a + 1]) for f in F for a in range(1, len(f) - 1)])
def bvh(V, F):
    ok = np.linalg.norm(np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]), axis=1) > 1e-10; F = F[ok]
    if not len(F): return None
    m = fcl.BVHModel(); m.beginModel(len(V), len(F)); m.addSubModel(V, F); m.endModel(); return m
_c = {}
def benda(o):
    """(collision object, low corner, high corner) of a moving thing at this moment"""
    M = np.asarray(o.np(), float); n = np.linalg.norm(M[:3, :3], axis=0); S = n * ((-1, 1, 1) if np.linalg.det(M[:3, :3]) < 0 else (1, 1, 1)); k = (id(o.data), *np.round(S, 2))
    if k not in _c: V_ = np.asarray(o.data.P, float) * np.round(S, 2); _c[k] = (bvh(V_, tri(o.data.F)), V_.min(0), V_.max(0))
    m, a, b = _c[k]
    if m is None: return None
    Q = M[:3, :3] / S; c = Q @ ((a + b) / 2) + M[:3, 3]; h = np.abs(Q) @ ((b - a) / 2); return fcl.CollisionObject(m, fcl.Transform(Q, M[:3, 3])), c - h, c + h
def potong(a, b):
    if a is None or b is None or (a[1] > b[2]).any() or (b[1] > a[2]).any(): return 0, None
    r = fcl.CollisionResult(); fcl.collide(a[0], b[0], fcl.CollisionRequest(num_max_contacts=400, enable_contact=True), r)
    if not r.contacts: return 0, None
    p = np.array([c.pos for c in r.contacts]); return float(np.linalg.norm(p.max(0) - p.min(0))), p.mean(0)
def bagian_(o):
    """body parts that matter: hands, lower and upper arms, head with all that sits on it, body"""
    Z = []; ink = lambda x: x.data.materials[0].name == "garis3"
    for q in "lr":
        Z += [("hand " + q, x) for L in o.tg[q].values() for x in L] + [("forearm " + q, x) for x in o.lb[q]] + [("upper arm " + q, x) for x in o.la[q]]
    Z += [("head", x) for x in ([o.wj] if o.wj else []) + list(o.K)] + [("body", x) for x in o.bdn + o.pgl]
    L, ada = [], set()
    for n, x in Z:
        if not ink(x) and len(x.data.P) and len(x.data.F) and id(x) not in ada: ada.add(id(x)); L.append((n, x))
    return L
BG = {o.n: bagian_(o) for o in G["ORG"]}; KAMAR = {}
def kamar(ro):      # the still things of a room, only the parts near people
    if ro not in KAMAR:
        c = next(q for q in R.ROOMS if q["n"] == ro)["c"]; L = []
        for o in R.ROOM[ro]:
            if getattr(o, "data", None) is None or getattr(o.data, "F", None) is None or not len(o.data.F): continue
            if o.name.startswith(("debu", "sinar")): continue
            M = np.asarray(o.np(), float); V_ = np.asarray(o.data.P, float) @ M[:3, :3].T + M[:3, 3]; F = tri(o.data.F); lo, hi = V_[F].min(1), V_[F].max(1); q = (np.abs((lo + hi)[:, 0] / 2 - c[0]) < 6) & (np.abs((lo + hi)[:, 1] / 2 - c[1]) < 9) & (hi[:, 2] > .25) & (lo[:, 2] < 3.4); F = F[q]
            if len(F): u, i = np.unique(F, return_inverse=True); V2 = V_[u]; m = bvh(V2, i.reshape(F.shape)); m and L.append((o.name, (fcl.CollisionObject(m), V2.min(0), V2.max(0))))
        KAMAR[ro] = L
    return KAMAR[ro]
