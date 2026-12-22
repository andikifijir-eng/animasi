"""logic gate for T11 (no rendering): camera inside things, heads and bodies inside solid boxes, same look twice, feet off the ground, still things in the air. python3 dbg/logika11.py [dt]"""
import sys, os, collections, numpy as np
H = os.path.dirname(os.path.abspath(__file__)) + "/.."; KIT = (os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + "/../../../..").replace("\\", "/") + "/rick-match/"); dt = float(sys.argv[1]) if len(sys.argv) > 1 else .1
E = (os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + "/../../../..").replace("\\", "/") + "/proj/T11-lukis/ekspor"); src = open(E + "/ekspor.py", encoding="utf8").read(); src = src[:src.index("# ------------------------------------------------------------------ motion of every frame")]
sys.argv = ["ekspor.py", "1", "1"]; __file__ = E + "/ekspor.py"; exec(compile(src, __file__, "exec"), globals())
BAD = collections.OrderedDict(); bad = lambda k, w, t, x="": BAD.setdefault((k, w), []).append((round(t, 2), x))
ALL = [o for o in bpy.data.objects.all if o.type == "MESH" and len(o.data.P)]; BB = {o.name: (o.data.P.min(0), o.data.P.max(0)) for o in ALL}
fig = {o.name for f in A.STAGE for o in [f.sh, *f.B.children_recursive, *sum(f.legs.legs, [])]}
SOL = [k.all for k in (A.K1, A.KS, A.KT, A.KB, A.KP, *A.KRV)]; solid = [q for k in SOL for q in k[:1]] + [o for o, _ in A.PILE] + A.RM_ + A.FL + A.FR + [A.BG, A.PT_, A.SH, A.TV.all[0]]
def inside(o, p, m=.0): L = np.linalg.inv(o.np()) @ np.array([*p, 1.0]); a, b = BB[o.name]; return all(a[i] + m < L[i] < b[i] - m for i in range(3)), L
OK = {("bod", "s3"), }; t = 0; n = 0; last = {}
while t < 70.2:
    A.STEP(t); n += 1; e = A.CAM.c.location; look = collections.defaultdict(list)
    for o in ALL:
        if o.hide_render or o.name in fig: continue
        a, b = BB[o.name]
        if max(b - a) < 8 and inside(o, e, -.05)[0]: bad("camera in a thing", o.name, t)
    if e.y < 150 and e.x < 18 and not (-6.1 < e.y < 4.9 and .05 < e.z < 5.3): bad('camera behind a wall', '', t, '%.2f %.2f %.2f' % tuple(e))
    for f in A.STAGE:
        if f.on[0] <= t < f.on[1] and np.linalg.norm(np.array(f.B.location)[:2] - np.array([e.x, e.y])) < .75 and -.2 < e.z - f.loc.z < 3.15: bad('camera through a figure', f.name, t)
        if not (f.on[0] <= t < f.on[1]): continue
        v = [o for o in f.B.children_recursive if o.type == "MESH" and not o.hide_render]
        if not v: continue
        look[f.who].append(f.name); q = f.B.location
        for z in (.35, .8, 1.3, 1.85, 2.3):
            for dx in (-.28, 0, .28):
                for o in solid:
                    if not o.hide_render and inside(o, (q.x + dx, q.y, f.loc.z + z), .03)[0]: bad("body in a thing", f.name + " > " + o.name, t, "%.2f %.2f %.2f" % (dx, q.y, z))
    for k, v in look.items():
        if len(v) > 1: bad("same look twice", k, t, "+".join(v))
    for o in solid:
        if o.hide_render: last.pop(o.name, None); continue
        W_ = o.np(); a, b = BB[o.name]; c = [(W_ @ np.array([x, y, z, 1]))[:3] for x in (a[0], b[0]) for y in (a[1], b[1]) for z in (a[2], b[2])]; z = min(q[2] for q in c); m = np.mean(c, 0); mv = np.linalg.norm(m - last.get(o.name, m + 1)); last[o.name] = m
        if z < -.06: bad("under the floor", o.name, t, "%.2f" % z)
        if z > .2 and mv < .001: bad("hangs still", o.name, t, "%.2f" % z)
    t += dt
print("LOGIKA11 %d moments, %d kinds" % (n, len(BAD)))
for (k, w), v in BAD.items(): print("%-20s %-28s %.1f-%.1f n%d  %s" % (k, w, v[0][0], v[-1][0], len(v), v[0][1]))
if not BAD: print("LOGIKA PASS")
