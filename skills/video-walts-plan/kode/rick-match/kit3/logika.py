"""LOGIC GATE (user rule 2026-12-21: no face on the table, nothing out of place). Runs without rendering, for every story that has STEP(t) and CAM.
blender -b --factory-startup -P kit3/logika.py -- STORY_DIR [--dt .1] [--t0 0 --t1 68]
The story gives LOGIKA = dict(end, actors={name: (fig, seat function t->(x,y) or None when not on stage, radius, look)}, table=(cx,cy,a,b,top) or None, props=[(name, obj)], stacks=[(name, empty)], free=f(name,t)->True when a thing may be in the air)
Finds: figure away from its place, head too low or inside the table, the same person twice in view, a forgotten thing at the scene centre, things through or above the table, camera inside a thing, one thing covering the picture."""
import math, sys, os, runpy, collections
A = sys.argv[sys.argv.index("--") + 1:]; D = os.path.abspath(A[0]); g_ = lambda k, d: type(d)(A[A.index("--" + k) + 1]) if "--" + k in A else d
dt, t0, t1 = g_("dt", .1), g_("t0", 0.0), g_("t1", 0.0); sys.argv = ["x", "--", "--dir", "x"]; M = runpy.run_path(D + "/adegan.py", run_name="logika")
import bpy
from mathutils import Vector as V
from bpy_extras.object_utils import world_to_camera_view as w2c
L = M["LOGIKA"]; sc = bpy.context.scene; sc.render.resolution_x, sc.render.resolution_y = 1080, 1920; P = collections.OrderedDict(); sc.camera = M["CAM"].c
def bad(kind, who, t, x=""): P.setdefault((kind, who), []).append((t, x))
def corners(o): return [o.matrix_world @ V(c) for c in o.bound_box]
tb = L.get("table"); inT = lambda p, k=0.0: tb and ((p.x - tb[0]) / (tb[2] - k)) ** 2 + ((p.y - tb[1]) / (tb[3] - k)) ** 2 < 1; rim = L.get("rim", 0)
def poly(o): b = [V(c) for c in o.bound_box]; w = [o.matrix_world @ V((x, y, 0)) for x, y in ((b[0].x, b[0].y), (b[6].x, b[0].y), (b[6].x, b[6].y), (b[0].x, b[6].y))]; return [V((p.x, p.y)) for p in w]
def cut(P_, Q_):      # separating axis: how deep two flat cards overlap
    m = 9
    for R_ in (P_, Q_):
        for i in (0, 1): a = (R_[i + 1] - R_[i]).normalized(); p = [x.dot(a) for x in P_]; q = [x.dot(a) for x in Q_]; m = min(m, min(max(p), max(q)) - max(min(p), min(q)))
    return m
vis = lambda o: not o.hide_render; static = None; figs = {}
for n, (f, *_ ) in L["actors"].items():
    for o in [f.B, *f.B.children_recursive]: figs[o.name] = n
meshes = [o for o in sc.objects if o.type == "MESH"]; t = t0; n = 0; last = {}; cover = collections.OrderedDict()
while t <= (t1 or L["end"]):
    M["STEP"](t); n += 1
    for o in meshes:
        h_ = o.hide_render or o.name.startswith("gl"); o.hide_viewport = h_ if o.hide_viewport != h_ else h_
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); seen = collections.defaultdict(list); cam = sc.camera; eye = cam.matrix_world.translation
    for name, (f, seat, rad, look) in L["actors"].items():
        sp = seat(t); hv = [o for o in f.heads.values() if vis(o)] if getattr(f, "heads", None) else [o for o in f.H.children if o.type == "MESH" and vis(o)]
        if not hv: continue
        c = sum(corners(hv[0]), V()) / 8; u = w2c(sc, cam, c); insee = u.z > 0 and -.2 < u.x < 1.2 and -.2 < u.y < 1.2
        if insee and (not tb or sp is not None): seen[look].append(name)
        if sp is None:
            if insee: bad("should not be on stage", name, t, "at %.1f %.1f %.1f" % tuple(c))
            continue
        q = f.B.matrix_world.translation
        if (V((q.x, q.y)) - V(sp[:2])).length > rad: bad("away from its place", name, t, "at %.2f %.2f, place %.2f %.2f" % (q.x, q.y, sp[0], sp[1]))
        if tb and c.z < tb[4] + .35 and inT(c): bad("HEAD IN OR ON THE TABLE", name, t, "z %.2f" % c.z)
    for k, v in seen.items():
        if len(v) > 1: bad("same person twice in view", k, t, "+".join(v))
    flat = []
    for nm, o in L["props"]:
        if not vis(o): last.pop(nm, None); continue
        c = corners(o); z = min(p.z for p in c); m = sum(c, V()) / 8; mv = (m - last[nm]).length if nm in last else 1; last[nm] = m
        if tb and any(inT(p) for p in c) and z < tb[4] - .012: bad("through the table", nm, t, "z %.3f" % z)
        if max(p.z for p in c) < tb[4] + .09 and abs(o.matrix_world.to_3x3().col[2].normalized().z) > .97:
            q4 = poly(o); flat.append((nm, q4, m.z))
            if any(not inT(p, rim) for p in q4): bad("card under the wooden rim", nm, t)
        if z > tb[4] + .03 and mv < .004 and not L["free"](nm, t): bad("floats and does not move", nm, t, "z %.2f" % z)
    S = []
    for nm, e in L["stacks"]:
        ch = [o for o in e.children if vis(o)]
        if not ch or L.get("loose", lambda n, t: False)(nm, t): continue
        z = min(p.z for o in ch for p in corners(o)); q = [o.matrix_world.translation for o in ch]; S.append((nm, q))
        if abs(z - tb[4]) > .03: bad("stack not on the table", nm, t, "z %.3f, top %.3f" % (z, tb[4]))
        if any(not inT(p, rim + L.get("chip", .18) / 2) for p in q): bad("stack hangs over the edge", nm, t)
    for i, (a, qa) in enumerate(S):
        for b, qb in S[i + 1:]:
            if any((x - y).length < L.get("chip", .18) for x in qa[::3] for y in qb[::3]): bad("stacks inside each other", a + "+" + b, t)
    for i, (a, pa, za) in enumerate(flat):
        for b, pb, zb in flat[i + 1:]:
            if abs(za - zb) < .0075 and cut(pa, pb) > .002: bad("two cards cut each other", a + "+" + b, t, "%.3f deep" % cut(pa, pb))
        for nm, q in S:
            for c in q[::4]:
                w = V((c.x, c.y)); e0, e1 = pa[1] - pa[0], pa[3] - pa[0]; u, v = (w - pa[0]).dot(e0.normalized()), (w - pa[0]).dot(e1.normalized()); dx, dy = max(-u, 0, u - e0.length), max(-v, 0, v - e1.length)
                if c.z < za + .02 and math.hypot(dx, dy) < L.get("chip", .18) / 2: bad("chips inside a card", a + "+" + nm, t); break
    if tb:
        for name, (f, seat, rad_, look) in L["actors"].items():
            for k in "lr":
                o = f.arm[k][2]
                if o.hide_render or seat(t) is None: continue
                p = o.matrix_world.translation
                if inT(p, -.02) and tb[4] - .30 < p.z < tb[4] + .055: bad("hand inside the table", name + " " + k, t, "z %.2f" % p.z)
    fr = [cam.matrix_world @ p for p in cam.data.view_frame(scene=sc)]; hit = collections.Counter(); near = 9.0; nn = ""
    for i in range(9):
        for j in range(16):
            x, y = (i + .5) / 9, (j + .5) / 16; p = fr[1].lerp(fr[0], x).lerp(fr[2].lerp(fr[3], x), y) if 0 else fr[2].lerp(fr[3], x).lerp(fr[1].lerp(fr[0], x), y); d = (p - eye).normalized(); ok, loc, nr, ix, o, mx = sc.ray_cast(dg, eye, d)
            if ok: hit[figs.get(o.name, o.name)] += 1; e = (loc - eye).length; (near, nn) = (e, o.name) if e < near else (near, nn)
    if near < .07 and not L.get("close", lambda t: False)(t): bad("camera touches a thing", nn, t, "%.3f m" % near)
    if hit:
        a, k = hit.most_common(1)[0]; cover[round(t, 2)] = (a, k / 144, hit)
        if k / 144 > (.985 if a in L["actors"] else .86) and not L.get("close", lambda t: False)(t): bad("one thing covers the picture", a, t, "%d %%" % (k / 1.44))
    t = round(t + dt, 4)
print("LOGIKA: %d moments checked, %d kinds of fault" % (n, len(P)))
for (k, w), v in P.items():
    ts = [a for a, _ in v]; run = []
    for a in ts:
        if run and a - run[-1][1] <= dt * 1.6: run[-1][1] = a
        else: run.append([a, a])
    print("FAULT %-28s %-14s %s  (%s)" % (k, w, " ".join("%.1f-%.1f" % tuple(r) for r in run[:9]), v[0][1]))
if not P: print("LOGIKA PASS")
