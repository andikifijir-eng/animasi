"""T11 'the TV on the box': bike workshop -> parcel depot -> street in ONE joined world, plus the meadow inside the TV picture (two visits). No ink line except on the figures.
Runs on the three.js exporter (proj/T11-lukis/ekspor/ekspor.py). Frame f shows t = (f - 1) / 30. Camera calmer than T10 (user): 25-40 fast moves a minute, new framing every 1.2-2 s, soft starts and stops."""
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.abspath(HERE + "/../../kit3")]
import stage2d as S2, bpy
S2.start(HERE + "/art"); from stage2d import V
import ruang as R, rig2d as RG
from rig2d import snap, pick, blink, NECK
from kamera import Kamera
sin, cos, pi, rad = math.sin, math.cos, math.pi, math.radians; TZ = R.TZ; F = .00142; END = 2106; P = R.PW; DX = R.DX
smooth = lambda u: (lambda u: u * u * (3 - 2 * u))(min(1.0, max(0.0, u)))
clamp = lambda u: min(1.0, max(0.0, u))
def ramp(t, a, b, p=0.0, q=1.0): return p + (q - p) * smooth((t - a) / (b - a))
def keys(t, K):
    v = K[0][1]
    for (a, p), (b, q) in zip(K, K[1:]):
        if t >= a: v = p + (q - p) * smooth((t - a) / (b - a))
    return v
def talk(t, seq=("talk1", "talk3", "talk2", "talk1", "talk2"), d=.085): return seq[int(t / d) % len(seq)]
def fall(t, t0, h=4.0, b=.10):
    """height above the ground of a thing that lands at t0 from height h, with one small bounce"""
    d = math.sqrt(h / 9)
    if t < t0: return 9 * max(0, (d * d - (max(0, t - t0 + d)) ** 2)) if t > t0 - d else h
    u = (t - t0) / .24; return b * 4 * u * (1 - u) if u < 1 else 0.0


# ------------------------------------------------------------------ figures
W = lambda b, h, hd="r_head", low=40: (b, hd, h, low, True)
RG.WHO.update(mak=W("b_mak", "h_gin", "hd_brd"), stp=W("b_stp", "h_afr"), cou=W("b_cou", "h_cap"), co2=W("b_co2", "h_cab", "hd_mus"), but=W("b_but", "h_top"), rob=W("b_rob", "h_cur"), haw=W("b_haw", "h_bal", "hd_mu2"), hop=W("b_hop", "h_bea"), tee=W("b_tee", "h_msb"), rv1=W("b_rv1", "h_bob"), rv2=W("b_rv2", "h_flt"), rv3=W("b_rv3", "h_pmp"))
REST = dict(l=(440, 1290), r=(780, 1290)); BLOK = [(-5.6, -3.3, .15, 1.15, TZ)]
FACES = ["smug", "deadpan", "happy", "talk1", "talk2", "talk3", "stern", "awe", "shock", "gulp", "nervous", "grit", "sad", "angry", "shout", "relief", "love", "laugh", "cool", "sleep", "wince"]
STAGE = []


JARI = 0.0; _9 = 99; SST = [("mA", 60.84, 99), ("c7", 40.15, 40.95), ("sA", 61.4, 61.95)]      # finger straight up: hush, and one wagging finger
#     # hand shapes: figure -> (from, to, which hands, drawing)
TGN = dict(m1=[(0, 2.1, "r", "buka"), (3.0, 3.5, "r", "tunjuk"), (4.6, 5.4, "r", "tunjuk")], s1=[(7.12, 8.5, "lr", "buka")], m2=[(0, _9, "lr", "pegang")], m3=[(0, _9, "r", "pegang")], m4=[(0, _9, "lr", "kepal")], m5=[(0, _9, "r", "buka")], m6=[(0, _9, "l", "pegang")], c1=[(0, 10.75, "lr", "buka")], r2=[(0, 14.05, "lr", "pegang")], dr=[(0, 20.6, "lr", "pegang")], mg=[(23.0, 23.80, "r", "pegang")], bu=[(23.5, _9, "l", "pegang")], b2=[(0, 26.0, "lr", "buka")], c3=[(27.98, 28.3, "l", "buka")],
           s3=[(34.55, 37.0, "lr", "buka")], c4=[(35.9, 36.7, "lr", "buka"), (37.7, 38.75, "r", "buka")], c6=[(0, 42.2, "lr", "pegang")], c7=[(40.15, 40.95, "r", "tunjuk"), (0, 42.2, "lr", "pegang")], mw=[(45.9, 46.75, "l", "tunjuk"), (46.75, 47.5, "r", "tunjuk"), (47.5, 48.1, "lr", "buka")], cA=[(0, 49.42, "lr", "pegang"), (49.42, 49.95, "lr", "buka")], m9=[(0, 55.3, "lr", "kepal"), (55.3, 57.8, "lr", "pegang")], mA=[(60.84, _9, "r", "tunjuk")], sA=[(61.4, 61.95, "r", "tunjuk")], hp=[(0, _9, "lr", "pegang")], hw=[(0, 69.4, "l", "buka")], te=[(69.2, _9, "r", "tunjuk")], rv0=[(64.6, 64.92, "r", "buka"), (0, 64.6, "r", "pegang")], rv1=[(65.03, 65.35, "r", "buka"), (0, 65.03, "r", "pegang")], rv2=[(65.6, 65.92, "r", "buka"), (0, 65.6, "r", "pegang")])


class Tokoh(RG.Fig):
    """figure that turns its drawing to the camera and plays a pose table; on = when it is on stage"""
    def __init__(s, name, who, loc, on, keys_, tall=1.0, seed=0, walk=None, **kw):
        used = {q["f"] for _, q in keys_ if "f" in q} | ({"talk1", "talk2", "talk3"} if any("talk" in q for _, q in keys_) else set())
        super().__init__(name, who, F * tall, loc, [f for f in FACES if f in used] or ["deadpan"], emit=.34, lit=.72, seed=seed, walk=walk); s.K = keys_; s.pit = 0.0; s.C = {}; s.base = V(loc); s.on = on; s.who = who; s.wob = None; s.gl, s.bt = s.pakai()
        for k, d in dict(lean=0, bend=0, dz=0, head=0, turn=0, nod=0, hat=0, pit=0).items(): s.C[k] = [(0, d)] + [(t, q[k]) for t, q in keys_ if k in q]
        for k in "lr": s.C[k] = [(0, REST[k])] + [(t, q[k]) for t, q in keys_ if k in q]
        for k, c in s.C.items(): s.C[k] = [(-1, c[1][1])] + c[2:] if len(c) > 1 and c[1][0] <= on[0] + .001 else c
        s.FK = [(t, q["f"]) for t, q in keys_ if "f" in q] or [(0, "deadpan")]; s.PK = [(0, None)] + [(t, q["pt"]) for t, q in keys_ if "pt" in q]; s.tal = [(t, q["talk"]) for t, q in keys_ if "talk" in q]; STAGE.append(s)
    def act(s, t, **kw):
        super().act(t, **kw); s.B.rotation_euler.x = rad(s.pit)
        f = pick(t, s.FK); jalan = kw.get("walk") is not None and s.legs.side and kw.get("settle", 0) < .5
        for q in "lr":
            b, h = s.arm[q][1], s.arm[q][2]; u = h.location - b.location; k = s.bentuk(t, q, kw.get(q), f); wr = math.atan2(-u.x, -u.z); wr = (pi - .20 if q == "r" else -pi + .20) if k == "tunjuk" and any(n == s.name and a <= t < b for n, a, b in SST) else wr; s.arm[q][3].hide_render = True
            for n, o in s.gl[q].items(): o.hide_render = n != k or s.sembunyi; o.location = (h.location.x, s.dep[q] - .070 - (.36 if k == "pegang" and s.name in ("mg", "bu") else 0), h.location.z); o.rotation_euler = (0, wr, 0)
        for i, o in enumerate(s.bt):
            z = s.legs.legs[i][2]; p = z.location; sg = (1 if s.legs.d.x > 0 else -1) if jalan else (-1 if i == 0 else 1); a = 0.0; o.scale.x = .86 * sg
            if jalan: d = z.rotation_quaternion.to_matrix() @ V((0, 0, 1)); a = max(-.9, min(.9, math.atan2(-d.z, max(.05, d.x * sg)) + JARI)) * sg
            o.location = (p.x, p.y - .10, p.z); o.rotation_euler = (0, a, 0)
    def bentuk(s, t, q, tgt, f):
        """which hand drawing: told by the table TGN, else open when moved and raised, a fist at the hip"""
        for a, b, w, k in TGN.get(s.name, ()):
            if a <= t < b and q in w: return k
        return "buka" if tgt is not None and tgt[1] < 1050 and f in ("awe", "shock", "laugh", "love", "happy", "relief", "shout", "sad", "nervous", "wince", "talk1", "talk2", "talk3") else "kepal"
    def pakai(s):
        w = s.who; s.sembunyi = False; G = {q: {k: s._c("g_" + w + n, (150, 158), 0, s.B) for k, n in (("kepal", ""), ("buka", "_buka"), ("tunjuk", "_tunjuk"), ("pegang", "_pegang"))} for q in "lr"}; S = [s._c("s_" + w, (112, 168), 0, None) for _ in (0, 1)]
        for q in "lr":
            for o in G[q].values(): o.scale = (.86 if q == "l" else -.86, 1, .86)
        for o in S: o.scale = (.86, 1, .86)
        return G, S
    def play(s, t, eye, **over):
        a = V(eye) - s.loc; s.yaw = max(-1.45, min(1.45, math.atan2(a.x, -a.y))) if a.y < 0 or abs(a.x) > abs(a.y) else 0.0
        if "yaw" in over: s.yaw = over.pop("yaw")
        G = {k: snap(t, s.C[k], .26, 1.3) for k in ("lean", "bend", "dz", "head", "turn", "nod", "hat", "l", "r")}; s.pit = snap(t, s.C["pit"], .28, .6); f = pick(t, s.FK)
        if any(a_ <= t < b for a_, b in s.tal): f = talk(t); G["head"] += 3 * sin(11 * t); G["nod"] += 5 * sin(17 * t)
        if s.wob: G = s.wob(t, G)
        G["l"], G["r"] = tuple(G["l"]), tuple(G["r"]); G.update(over); go = lambda: s.act(t, face=f if f == "sleep" else blink(t, f, s.seed), point=pick(t, s.PK), **G); go()
        for _ in (0, 1):      # a hand never sinks into the desk
            up = 0
            for q in "lr":
                p = hand(s, q)
                for x0, x1, y0, y1, z in BLOK:
                    if x0 - .09 < p.x < x1 + .09 and y0 - .09 < p.y < y1 + .09 and z - .45 < p.z < z + .075: n = z + .078 - p.z; up = max(up, n); G[q] = (G[q][0], G[q][1] - n / s.k * 1.05)
            if up > 0: go()
    def show(s, on):
        s.sembunyi = not on
        for o in [s.sh, *s.B.children_recursive, *sum(s.legs.legs, []), *getattr(s, 'bt', [])]:
            if o.type == "MESH": o.hide_render = not on
def hand(f, q):
    a = f.arm[q][2].location.copy(); a.x *= f.B.scale.x; a.z *= f.B.scale.z; a.rotate(f.B.rotation_euler); return f.B.location + a


bL, bO = R.bengkel(); dL = R.depot(); jL, jO = R.jalan(); wL = R.dunia(); R.world((.5, .55, .62), .3)
bL["b_red"] = R.area_("b_red", (-3.5, -.7, 2.3), (-4.4, 1.2, 1.4), .2, 100, (1, .10, .05)); jL["j_flash"] = R.area_("j_flash", (31.35, -1.15, 1.95), (30, 1, 1.1), .12, 230, (.92, .96, 1))
LIGHT = dict(bengkel=bL, depot=dL, jalan=jL, dunia=wL)
A0, A1, B0, B1, C0, C1, D0, D1 = 0, 10.16, 15.84, 18.0, 19.01, 20.02, 29.16, 33.03      # visits to the workshop
KX = V((.35, 1.15, 0)); MX_ = V((-1.72, .62, 0)); LP = lambda x, y, z=.085: (x, y, z)

# --- the workshop
m1 = Tokoh("m1", "mak", MX_, (A0, A1), [(0, dict(f="grit", l=(430, 1000), r=(880, 1010), bend=-5, turn=.6)), (.16, dict(r=(985, 1060), bend=8)), (.50, dict(f="smug", bend=0, l=REST["l"])), (.95, dict(r=(930, 930), head=6)), (1.10, dict(r=(985, 1060), bend=4)), (1.45, dict(r=(930, 930), bend=0)), (1.60, dict(r=(985, 1060), bend=4, f="happy")), (2.1, dict(r=REST["r"], bend=0, head=-4, turn=0)), (3.05, dict(r=(960, 900), f="smug", turn=.7)), (3.5, dict(l=(300, 860), r=(900, 860), f="laugh", dz=24, turn=0)), (3.7, dict(dz=0)), (4.6, dict(l=REST["l"], r=(960, 1000), f="happy", turn=.6)), (5.4, dict(r=REST["r"], f="smug", turn=.8)), (7.1, dict(f="deadpan", head=-4)), (8.75, dict(turn=0, f="smug", head=5, l=(500, 1200), r=(720, 1200))), (9.25, dict(head=-3)), (9.49, dict(talk=9.92, f="smug", head=6)), (9.92, dict(f="cool" if 0 else "smug", hat=10, nod=4))], seed=3)
s1 = Tokoh("s1", "stp", (2.95, .35, 0), (A0, A1), [(0, dict(f="deadpan")), (3.45, dict(f="awe", dz=26)), (3.65, dict(dz=0)), (5.3, dict(f="deadpan", turn=0)), (5.75, dict(turn=.9, head=6, f="awe")), (6.25, dict(turn=-.9, head=-5)), (6.7, dict(turn=.8, f="nervous", nod=-10)), (7.12, dict(talk=8.45, f="stern", turn=0, nod=0, r=(880, 960), l=REST["l"])), (7.55, dict(l=(265, 1000), r=REST["r"], bend=-5, turn=-.4)), (8.0, dict(l=(380, 960), r=(820, 960), bend=0, turn=0)), (8.5, dict(f="stern", l=(420, 1180), r=(780, 1180), turn=-.8))], seed=6)
m2 = Tokoh("m2", "mak", MX_, (B0, B1), [(0, dict(f="grit", r=(960, 1000), l=(560, 1060), turn=.6)), (16.25, dict(r=(985, 850), bend=-6)), (16.6, dict(r=(960, 1150), bend=6)), (16.95, dict(r=(985, 850), bend=-6, f="happy")), (17.25, dict(r=(960, 1080), bend=0, f="smug")), (17.6, dict(r=(975, 980), bend=7))], seed=3)
s2 = Tokoh("s2", "stp", (3.05, .55, 0), (B0, B1), [(0, dict(f="deadpan", turn=-.6)), (16.4, dict(f="awe", bend=5)), (16.95, dict(f="shock", bend=11, l=(330, 940), r=(860, 960))), (17.5, dict(f="wince"))], seed=6)
m3 = Tokoh("m3", "mak", (-1.55, .30, 0), (C0, C1), [(0, dict(f="grit", r=(900, 780), turn=.7, bend=-6)), (19.12, dict(r=(985, 1090), bend=7)), (19.28, dict(r=(900, 780), bend=-6)), (19.40, dict(r=(985, 1090), bend=7)), (19.56, dict(r=(900, 780), bend=-6)), (19.68, dict(r=(985, 1090), bend=7)), (19.80, dict(f="smug", r=(930, 1000), bend=0))], seed=3)
m4 = Tokoh("m4", "mak", (-4.35, 1.75, 0), (D0, 31.0), [(0, dict(f="wince", l=(322, 765), r=(888, 765), turn=0)), (29.5, dict(head=8, bend=4)), (29.8, dict(head=-8, bend=-4)), (30.15, dict(head=7, bend=3, f="shout")), (30.6, dict(head=-6, f="wince"))], seed=3)
m5 = Tokoh("m5", "mak", (-1.35, .30, 0), (31.0, 31.62), [(0, dict(f="smug", r=(860, 960), turn=.4, head=4)), (31.12, dict(r=(870, 860))), (31.28, dict(r=(860, 1000), f="happy", nod=-10))], seed=3)
WK = dict(d=(1, 0, 0), S=.60, T=.30); m6 = Tokoh("m6", "mak", (-1.35, .30, 0), (31.62, D1), [(0, dict(f="happy", turn=.3, head=-3)), (32.6, dict(f="smug", turn=-.4, head=5))], seed=3, walk=WK)
# --- the customer's lawn
r1 = Tokoh("r1", "rob", (29.35, 3.15, .34), (10.16, 12.35), [(0, dict(f="happy", l=(480, 1130), r=(720, 1130))), (10.62, dict(f="shock", dz=50, l=(400, 960), r=(800, 960))), (10.8, dict(dz=0)), (11.45, dict(f="shock", l=(455, 800), r=(745, 800), head=6, dz=30)), (11.62, dict(dz=0)), (12.0, dict(head=-6, f="sad"))], seed=2)
c1 = Tokoh("c1", "cou", (32.45, .55, .085), (10.16, 12.35), [(0, dict(f="happy", l=(330, 860), r=(870, 860), dz=20)), (10.3, dict(l=(300, 1120), r=(900, 1120), bend=-6, dz=0)), (10.75, dict(bend=0, l=REST["l"], r=(870, 900))), (11.3, dict(r=(900, 860), f="smug")), (11.6, dict(r=(840, 880))), (11.9, dict(r=(900, 860)))], seed=9)
r2 = Tokoh("r2", "rob", (34.05, .80, .085), (12.35, 15.84), [(0, dict(f="awe", l=(400, 960), r=(800, 960))), (12.9, dict(f="nervous", head=4)), (13.32, dict(f="shock", head=-4, nod=-8)), (13.7, dict(f="sad", head=6)), (14.12, dict(f="awe", nod=-12, head=0, l=(400, 1000), r=(800, 1000))), (14.42, dict(f="shock", dz=30, nod=0)), (14.55, dict(dz=0)), (14.85, dict(f="cool", turn=0, l=(300, 1130), r=(880, 1120), bend=-8)), (15.25, dict(r=(840, 940), head=-6)), (15.55, dict(head=4))], seed=2)
# --- the depot
c2 = Tokoh("c2", "cou", (12.55, 1.15, 0), (17.3, 19.01), [(0, dict(f="deadpan", turn=.6)), (18.36, dict(f="wince", bend=-6, l=(420, 960), r=(780, 960))), (18.62, dict(f="nervous", bend=0, l=(330, 1010), r=(870, 1010), head=6))], seed=9)
dr = Tokoh("dr", "co2", (19, -2.6, .75), (20.02, 21.89), [(0, dict(f="happy", l=(520, 1180), r=(680, 1180))), (20.58, dict(f="shock", bend=9)), (20.85, dict(bend=0, f="awe", l=(430, 1000), r=(770, 1000))), (21.2, dict(f="happy", r=(860, 880), l=(520, 1180))), (21.45, dict(r=(900, 840))), (21.65, dict(r=(850, 880)))], seed=5)
# --- the expensive company
mg = Tokoh("mg", "mak", (36.95, -4.55, 0), (21.89, 24.59), [(0, dict(f="awe", turn=.7, nod=-6)), (22.75, dict(f="happy", nod=0)), (23.25, dict(r=(975, 1010), bend=5, f="grit")), (23.85, dict(r=REST["r"], bend=0, f="nervous")), (24.2, dict(f="sad", l=(430, 1230), r=(770, 1230), head=-6))], seed=3)
bu = Tokoh("bu", "but", (38.25, -4.55, 0), (21.89, 24.59), [(0, dict(f="smug", l=(480, 1120), r=(720, 1120), turn=-.6)), (22.5, dict(bend=-20, r=(500, 1160), l=(300, 1120), hat=0, f="sleep")), (23.05, dict(bend=0, f="smug", r=REST["r"], l=(255, 1010))), (23.95, dict(l=(420, 900), f="love")), (24.3, dict(f="smug", head=6))], seed=8)
THR = [24.72, 25.02, 25.32, 25.62]
b2 = Tokoh("b2", "but", (39.35, -1.35, 1.05), (24.59, 26.39), [(0, dict(f="laugh"))] + sum([[(a - .14, dict(l=(420, 860), r=(740, 860), bend=7)), (a, dict(l=(255, 1080), r=(560, 1090), bend=-11))] for a in THR], []) + [(26.0, dict(f="smug", bend=0, l=(470, 1130), r=(720, 1130)))], seed=8)
# --- one in four
m7 = Tokoh("m7", "mak", (9.15, .55, 0), (26.39, D0), [(0, dict(f="nervous", turn=.7)), (27.45, dict(f="shock", dz=26, l=(420, 980), r=(780, 980))), (27.6, dict(dz=0)), (28.2, dict(f="sad", l=(455, 800), r=(745, 800), head=8))], seed=3)
c3 = Tokoh("c3", "cou", (12.75, .60, 0), (26.39, D0), [(0, dict(f="happy", turn=-.5)), (27.45, dict(f="awe", dz=14)), (27.6, dict(dz=0)), (28.02, dict(f="grit", l=(255, 1000), bend=-8)), (28.3, dict(f="deadpan", bend=0, l=REST["l"]))], seed=9)
# --- the first box with the TV
HX, HO = (33.05, 2.75, 0), (34.25, 2.85, 0)
s3 = Tokoh("s3", "stp", HX, (33.03, 45.4), [(0, dict(f="nervous", l=(500, 1000), r=(700, 1000))), (34.55, dict(f="wince", l=(528, 722), r=(690, 722), head=6)), (35.6, dict(l=(500, 800), r=(700, 800), f="nervous", head=-4)), (36.0, dict(f="wince", l=(528, 722), r=(690, 722), head=5)), (37.0, dict(f="awe", l=(470, 900), r=(730, 900), head=0)), (40, dict(f="awe", turn=-.7, l=(470, 1000), r=(730, 1000))), (41.98, dict(f="shock", turn=0, dz=40, l=(400, 940), r=(800, 940))), (42.15, dict(dz=0)), (42.37, dict(talk=42.75, turn=.4))], seed=6)
m8 = Tokoh("m8", "mak", HO, (33.03, 45.4), [(0, dict(f="gulp", l=(480, 1060), r=(720, 1060))), (34.9, dict(turn=-.7, f="nervous")), (35.5, dict(turn=.2, f="gulp")), (37.0, dict(f="awe")), (40, dict(turn=-.8, f="awe")), (41.98, dict(f="awe", turn=0, dz=26)), (42.15, dict(dz=0)), (42.4, dict(f="love", l=(330, 860), r=(870, 860), turn=-.4))], seed=3)
c4 = Tokoh("c4", "cou", (36.45, -2.95, 0), (33.03, 39.05), [(0, dict(f="deadpan", l=(330, 1000), r=(690, 1000), turn=-.4)), (35.9, dict(f="grit", l=(300, 900), r=(690, 850), bend=6)), (36.72, dict(f="awe", bend=0, l=(330, 960), r=(740, 960), nod=6)), (37.1, dict(f="shock", nod=10, dz=20)), (37.25, dict(dz=0)), (37.70, dict(f="shout", turn=.8, r=(930, 800), l=REST["l"], nod=0)), (38.0, dict(r=(820, 780))), (38.25, dict(r=(940, 800))), (38.5, dict(r=(820, 780))), (38.75, dict(r=REST["r"], f="happy"))], seed=9)
c5 = Tokoh("c5", "co2", (42.0, -3.95, 0), (37.55, 39.05), [(0, dict(f="deadpan", turn=-.5)), (38.6, dict(f="awe"))], seed=5, walk=dict(d=(-1, 0, 0), S=.74, T=.32))
CW = dict(d=(-1, 0, 0), S=.46, T=.40); Y0 = .80; XB0, XB1, TB0, TB1 = 33.75, 30.1, 39.05, 42.23; SPD = CW["S"] / CW["T"]
XB = lambda t: XB0 - SPD * max(0, min(t, TB1) - TB0); XBE = XB(99); CL, CR = -1.86, 1.86
c6 = Tokoh("c6", "cou", (XB0 + CL, Y0, .085), (39.05, 45.4), [(0, dict(f="nervous", turn=.4)), (40.2, dict(f="relief", head=6)), (41.0, dict(f="nervous", head=-4)), (42.0, dict(f="relief")), (44.0, dict(f="smug", turn=0)), (44.35, dict(f="happy", head=5, r=(700, 790), l=REST["l"]))], seed=9, walk=CW)
c7 = Tokoh("c7", "co2", (XB0 + CR, Y0, .085), (39.05, 45.4), [(0, dict(f="gulp", turn=-.4)), (40.1, dict(f="stern", head=-6)), (41.0, dict(f="relief", head=4)), (44.0, dict(f="smug", turn=0)), (44.35, dict(f="happy", head=-5, r=(930, 850), l=REST["l"]))], seed=5, walk=dict(CW, off=.5))
rc = Tokoh("rc", "rob", (29.6, 3.15, .34), (39.05, 45.4), [(0, dict(f="happy", l=(480, 1080), r=(720, 1080), turn=.6)), (41.5, dict(f="love", l=(400, 900), r=(800, 900))), (43.5, dict(f="laugh", l=(300, 780), r=(900, 780), dz=34)), (43.75, dict(dz=0))], seed=2)
# --- inside the TV
WB, WT = P + V((-4.75, 3.0, 0)), P + V((4.75, 3.6, 0)); mw = Tokoh("mw", "mak", P + V((0, -3.4, 0)), (45.35, 48.92), [(0, dict(f="happy", l=(330, 860), r=(870, 860))), (45.9, dict(l=(265, 1010), r=REST["r"], turn=-.7, f="smug")), (46.75, dict(l=REST["l"], r=(955, 1000), turn=.7)), (47.5, dict(l=(300, 960), r=(900, 960), turn=0, f="happy")), (48.1, dict(f="smug", head=6, l=(480, 1120), r=(720, 1120)))], seed=3)
c8 = Tokoh("c8", "cou", P + V((-2.6, -4.4, 0)), (50.94, 53.58), [(0, dict(f="awe", nod=-14)), (51.6, dict(f="nervous", l=(400, 900), r=(800, 900))), (52.2, dict(f="shock", l=(330, 780), r=(870, 780), nod=-10, dz=20)), (52.62, dict(dz=90, nod=0)), (52.85, dict(dz=0)), (53.05, dict(f="sad", l=(455, 800), r=(745, 800), nod=6))], seed=9)
c9 = Tokoh("c9", "co2", P + V((2.5, -4.9, 0)), (50.94, 53.58), [(0, dict(f="deadpan", nod=-14)), (51.8, dict(f="awe", l=(330, 860), r=(870, 860))), (52.25, dict(f="shock", nod=-10)), (52.62, dict(dz=80, l=(300, 780), r=(900, 780), nod=0)), (52.85, dict(dz=0)), (53.1, dict(f="shock", l=(455, 800), r=(745, 800)))], seed=5)
# --- tossing a bike
cT = 49.42; cA = Tokoh("cA", "cou", (12.1, .35, 0), (48.92, 50.94), [(0, dict(f="sleep", l=(400, 1010), r=(800, 1010), pit=0)), (49.12, dict(l=(265, 1080), r=(640, 1080), f="deadpan")), (49.32, dict(l=(280, 780), r=(700, 760), nod=-8)), (49.62, dict(l=REST["l"], r=REST["r"], nod=0)), (49.95, dict(f="smug", l=(470, 1130), r=(720, 1130), head=5)), (50.3, dict(r=(700, 900), f="sleep", head=-5))], seed=9)
# --- begging, then the picture
m9 = Tokoh("m9", "mak", (9.95, .45, 0), (53.58, 57.76), [(0, dict(f="sad", l=(560, 1010), r=(640, 1010), turn=.7, dz=-20)), (54.0, dict(bend=6, head=5)), (54.5, dict(bend=0, head=-5)), (55.35, dict(f="smug", l=(520, 1080), r=(900, 1010), dz=0, turn=.4)), (55.62, dict(r=(930, 760), l=(620, 800), f="happy", dz=20)), (55.8, dict(dz=0)), (56.8, dict(f="smug", head=6))], seed=3)
cB = Tokoh("cB", "cou", (13.35, .30, 0), (53.58, 57.76), [(0, dict(f="sleep", l=(470, 1130), r=(720, 1130), turn=-.3)), (54.4, dict(f="deadpan", head=5)), (54.9, dict(f="sleep", r=(690, 880), head=-5)), (55.72, dict(f="awe", r=REST["r"], turn=-.5, head=0)), (56.15, dict(f="love", l=(400, 940), r=(800, 940), dz=30)), (56.35, dict(dz=0)), (57.0, dict(head=6))], seed=9)
cC = Tokoh("cC", "co2", (14.45, .60, 0), (53.58, 57.76), [(0, dict(f="deadpan", l=(480, 1140), r=(720, 1140), turn=.3)), (54.2, dict(f="sleep", head=7, nod=8)), (55.80, dict(f="awe", turn=-.6, head=0, nod=0)), (56.30, dict(f="love", l=(400, 940), r=(800, 940), dz=26)), (56.5, dict(dz=0)), (57.1, dict(head=-6))], seed=5)
# --- overnight; never told a soul
mA = Tokoh("mA", "mak", (.05, .95, 0), (57.76, 62.48), [(0, dict(f="sleep", head=9, nod=10, l=(470, 1180), r=(730, 1180))), (58.42, dict(f="awe", head=0, nod=-8, dz=20)), (58.6, dict(dz=0, turn=.6)), (59.75, dict(f="laugh", l=(330, 780), r=(870, 780), dz=70, turn=0, nod=0)), (60.0, dict(dz=0)), (60.2, dict(dz=50)), (60.42, dict(dz=0)), (60.84, dict(f="smug", l=REST["l"], r=(630, 905), pt=0, head=5)), (61.7, dict(head=-5)), (62.0, dict(f="smug", nod=5))], seed=3)
sA = Tokoh("sA", "stp", (1.75, 1.05, 0), (57.76, 62.48), [(0, dict(f="sleep", head=-9, nod=8, l=(470, 1180), r=(730, 1180))), (58.45, dict(f="awe", head=0, nod=-8, dz=16)), (58.65, dict(dz=0)), (59.80, dict(f="laugh", l=(330, 780), r=(870, 780), dz=60, nod=0)), (60.05, dict(dz=0)), (60.25, dict(dz=50)), (60.46, dict(dz=0)), (60.9, dict(f="smug", turn=-.6, l=REST["l"], r=REST["r"])), (61.4, dict(r=(560, 850), turn=0, f="stern")), (61.55, dict(r=(680, 850))), (61.9, dict(r=(840, 1010), f="smug"))], seed=6)
# --- the photo
hp = Tokoh("hp", "hop", (31.75, -1.15, 0), (62.48, 64.28), [(0, dict(f="awe", l=(470, 960), r=(560, 960), turn=-.6)), (62.98, dict(f="shock", nod=-4)), (63.25, dict(f="laugh", turn=0, l=(452, 1060), r=(748, 1060), nod=6)), (63.9, dict(f="smug"))], seed=4)
# --- the copycats
SLP = [64.62, 65.05, 65.62]; RVX = [8.95, 12.25, 15.45]
RV = [Tokoh("rv%d" % i, "rv%d" % (i + 1), (RVX[i] - 1.95 + (.35 if i == 0 else 0), .05, 0), (64.28, 66.59), [(0, dict(f="smug", r=(900, 900), l=(430, 1000), turn=.5, bend=-5)), (a - .02, dict(r=(985, 1050), bend=8, f="grit")), (a + .30, dict(bend=0, f=f, r=(900, 1000), turn=0, head=5)), (a + .7, dict(head=-5))], seed=i + 1) for i, (a, f) in enumerate(zip(SLP, ("laugh", "happy", "smug")))]
# --- the neighbour
NX = 52.35; hw = Tokoh("hw", "haw", (NX + 1.86, 1.0, .085), (66.59, 71), [(0, dict(f="laugh", l=(265, 1000), r=(880, 900), turn=-.4, dz=16)), (66.8, dict(dz=0)), (67.3, dict(f="happy", head=6)), (68.2, dict(f="love", head=-5)), (69.42, dict(f="nervous", turn=-.7, head=0)), (69.7, dict(f="gulp"))], seed=7)
te = Tokoh("te", "tee", (49.55, 2.75, 0), (66.59, 71), [(0, dict(f="awe", dz=-260, turn=.6)), (66.95, dict(dz=0, f="awe", l=(470, 1010), r=(730, 1010))), (67.9, dict(f="stern", turn=.2, head=5, r=(660, 880))), (68.45, dict(f="smug", head=-6, turn=.7)), (69.2, dict(f="awe", dz=20)), (69.4, dict(dz=0, r=(955, 960)))], seed=11)

# ------------------------------------------------------------------ things
MOV = []; reg = lambda *o: [MOV.append(q) for q in o]
def on(o, v=True):
    for q in (o if isinstance(o, (list, tuple)) else [o]): q.hide_render = not v
K1 = R.Kotak("k1"); KS = R.Kotak("ks", strips=14); KT = R.Kotak("kt"); KRV = [R.Kotak("kr%d" % i, n) for i, n in enumerate(("tvr1", "tvr2", "tvp"))]; KB = R.Kotak("kb"); KP = R.Kotak("kp", "plain"); [reg(*k.all) for k in (K1, KS, KT, KB, KP, *KRV)]
SH = R.front("sheet", 2.72, 1.632, R.dec("tvp")); SH2 = [R.front("sheetr%d" % i, 2.72, 1.632, R.dec(n)) for i, n in enumerate(("tvr1", "tvr2", "tvp"))]; reg(SH, *SH2)
S1 = R.Sepeda("s1b", (.02, .42, .46)); S2_ = R.Sepeda("s2b", (.70, .05, .03), .20, .5); S3 = R.Sepeda("s3b", (.05, .25, .62)); S4 = R.Sepeda("s4b", (.02, .42, .46)); [reg(*s.all) for s in (S1, S2_, S3, S4)]
PILE = [(R.tiruan("p0", (4.28, 4.25, 0), 0), 1.42), (R.tiruan("p1", (4.28, 4.25, 2.02), .02), 1.72), (R.tiruan("p2", (.92, 4.18, 0), -.01), 2.02), (R.tiruan("p3", (4.35, 2.75, 0), .05), 2.34)]; reg(*[o for o, _ in PILE])
RM_ = [R.remuk("rm%d" % i, s, a, "plain") for i, (s, a) in enumerate(((3, .20), (5, .24), (8, .20), (11, .26)))]; FL = [R.tiruan("fl%d" % i, (0, 0, 0), 0, "plain") for i in range(4)]; FR = [R.tiruan("fr%d" % i, (0, 0, 0), 0, "plain") for i in range(4)]; reg(*RM_, *FL, *FR)
WH = [R.roda("wh0", .15), R.roda("wh1", .10, .45), R.roda("wh2", .13, .8), R.roda("wh3", .18, .6)]; reg(*WH)
def batang(n, l, r, m): M = R.Mesh(); R.seg(M, (0, 0, -l / 2), (0, 0, l / 2), r, m, 6); return M.done(n)
SPK = [batang("spk%d" % i, .30, .007, R.chrome()) for i in range(7)]; reg(*SPK)
def bilah(n, l): M = R.Mesh(); R.block(M, -l / 2, l / 2, -.03, .03, -.09, .09, R.real("petik", "brown_planks_05", 1.7, (1.35, .98, .62), 1.0)); return M.done(n)
CHIP = [bilah("chip%d" % i, .30 + .09 * (i % 5)) for i in range(16)]; reg(*CHIP)
BG, PT_, HL, HMR = R.bungkus(), R.peti(), [R.lubang(), R.lubang()], R.palu(); FK = R.forklift(); ROL, COIN, CASH, BLK_, PIL = R.rol(), [R.koin() for _ in range(3)], R.uang(), R.selimut(), [R.bantal(), R.bantal()]; HPH, HPS = R.hp(); GAR = R.meteran(); TV = R.TVb(); STM = R.front("cap", .62, .82, R.pm("ret0", .7), 0, 0); reg(BG, PT_, *HL, HMR, *FK, ROL, *COIN, CASH, BLK_, *PIL, HPH, HPS, GAR, *TV.all, STM)
TAPE = R.Mesh(); R.block(TAPE, 0, 1, -.004, .004, -.05, .05, R.tape()); TAPE = TAPE.done("pita"); reg(TAPE); rn = random.Random(4); CR_ = [(V((rn.uniform(-2.5, 1.5), rn.uniform(-2.2, 2.2), rn.uniform(1.5, 5.5))), V([rn.uniform(-9, 9) for _ in range(3)])) for _ in CHIP]


# ------------------------------------------------------------------ camera
v_ = lambda t, d, e=None, l=None, e2=None, l2=None, **k: dict(t=t, d=d, e=e, l=l, **({"e2": e2} if e2 else {}), **({"l2": l2} if l2 else {}), **k)
FC = lambda f, dz=0: V((f.base.x, f.base.y - .05, f.base.z + 1.84 + dz)); fx = lambda t: V((15.0 + 7.2 * (1 - ramp(t, 19.85, 20.62)) ** 1.0 + .10 * ramp(t, 20.66, 20.9), -2.6, 0))
WHL = lambda t: V((31.35 + .75 * (t - 12.2), -.55, .66)); BOXC = lambda t: V((XB(t), Y0, 1.45)); PH_ = V((-4.25, .55, TZ + .22))
VIEWS = [v_(0, 0, (-.45, -3.75, 1.75), (-.42, 1.0, 1.36), (-.60, -3.40, 1.80), (-.52, 1.0, 1.42)), v_(1.92, .75, (1.0, -4.55, 2.75), (1.25, 2.6, 1.55), (.55, -4.85, 2.65), (1.35, 2.6, 1.6)), v_(3.35, .60, (.05, -3.75, 1.85), (.25, 1.0, 1.05), (.35, -3.45, 1.75)), v_(4.78, .60, (1.75, -1.75, 1.80), (.65, 1.1, 1.10), (1.45, -1.85, 1.70)),
         v_(5.72, .60, (2.45, -1.35, 1.95), FC(s1), (2.75, -1.20, 1.95)), v_(6.62, .55, (1.75, -2.70, 1.45), (3.25, 1.6, 1.95), (1.95, -2.45, 1.40), (3.25, 1.6, 2.10)), v_(7.52, .55, (2.05, -1.75, 1.95), (2.80, .4, 1.70), (2.35, -1.55, 1.95)), v_(8.95, .70, (-1.05, -1.25, 1.92), FC(m1), (-1.40, -.95, 1.92)),
         v_(10.16, 0, (31.35, -5.05, 2.10), (31.10, 2.0, 1.42), (31.15, -4.65, 2.05)), v_(11.60, .65, (30.15, -3.25, 2.45), (30.1, 1.4, 1.05), (30.35, -2.95, 2.40)), v_(12.72, .60, lambda t: WHL(t) + V((.25, -1.90, .42)), WHL, lambda t: WHL(t) + V((-.05, -1.75, .35))), v_(13.52, .55, (33.95, -2.05, 1.85), (34.05, .75, 1.60), (34.15, -1.85, 1.85)), v_(14.42, .60, (34.75, -3.95, 1.95), (34.30, 1.0, 1.35), (34.55, -3.65, 1.85)), v_(15.30, .55, (34.75, -2.35, 1.70), (34.35, 1.0, 1.25), (34.55, -2.2, 1.68)),
         v_(15.84, 0, (.45, -3.95, 1.95), (.45, 1.0, 1.32), (.30, -3.65, 1.92)), v_(17.05, .60, (-1.05, -3.25, 1.85), (-.45, 1.0, 1.50), (-.80, -3.0, 1.80)), v_(18.13, .85, (13.35, -3.35, 1.85), (14.15, 1.8, 1.05), (13.6, -3.05, 1.70), up=.2), v_(19.01, 0, (-1.35, -3.15, 1.90), (-.85, .9, 1.42), (-1.15, -2.85, 1.85)),
         v_(20.02, 0, (7.25, -3.35, 1.95), (13.4, -2.55, 1.60), (7.65, -3.25, 1.95)), v_(21.15, .60, (13.2, -5.75, 2.55), (15.0, -2.4, 2.10), (13.45, -5.60, 2.6)), v_(21.89, 0, (36.65, -9.85, 2.15), (38.55, -3.0, 1.95), (36.85, -9.35, 2.1)), v_(23.20, .65, (37.60, -7.10, 1.95), (37.65, -4.5, 1.70), (37.65, -6.85, 1.92)),
         v_(24.59, 0, (34.9, -6.75, 2.0), (37.3, -1.6, 1.65), (35.15, -6.35, 1.95)), v_(25.82, .60, (33.9, -7.3, 1.95), (36.9, -1.6, 1.65), (34.1, -7.0, 1.95)), v_(26.39, 0, (10.80, -5.55, 2.05), (10.92, 2.4, 1.60), (10.90, -5.15, 2.05)), v_(27.95, .60, (12.05, -2.75, 2.05), (11.85, 2.4, 1.50), (11.85, -2.50, 2.0)),
         v_(29.16, 0, (-3.65, -1.70, 1.85), (-4.30, 1.2, 1.55), (-3.85, -1.50, 1.85)), v_(30.22, .55, (-3.55, -.75, 1.62), PH_, (-3.72, -.62, 1.58)), v_(31.05, .55, (-1.15, -1.35, 1.95), (-1.05, .30, 1.85), (-1.05, -1.25, 1.95)), v_(31.98, .65, (.35, -3.55, 1.72), (.45, 1.0, 1.15), (.40, -3.30, 1.68)),
         v_(33.03, 0, (35.6, -7.4, 1.95), (36.9, -1.9, 1.35), (35.25, -7.15, 1.9), (36.2, -1.9, 1.3)), v_(34.95, .75, (33.45, -.35, 1.95), (33.55, 2.75, 1.72), (33.35, -.15, 1.95), up=1.4), v_(36.40, .70, (34.75, -6.25, 1.85), (35.55, -2.5, 1.40), (35.0, -5.95, 1.85), up=1.6), v_(37.20, .50, (35.85, -4.65, 1.95), FC(c4), (36.05, -4.45, 1.95)), v_(38.25, .60, (36.85, -7.35, 1.90), (37.55, -3.3, 1.60), (37.15, -7.05, 1.90)),
         v_(39.05, 0, lambda t: BOXC(t) + V((.55, -8.4, .75)), lambda t: BOXC(t) + V((0, 0, -.10)), lambda t: BOXC(t) + V((.05, -7.9, .70))), v_(40.45, .60, lambda t: BOXC(t) + V((-2.05, -2.55, .50)), lambda t: BOXC(t) + V((-1.55, 0, .25)), lambda t: BOXC(t) + V((-1.85, -2.35, .48))), v_(41.35, .60, lambda t: BOXC(t) + V((.35, -7.9, .75)), lambda t: BOXC(t) + V((0, 0, -.05)), lambda t: BOXC(t) + V((.1, -7.5, .70))),
         v_(42.20, .60, (33.75, -.45, 1.95), (33.65, 2.8, 1.75), (33.65, -.20, 1.95)), v_(43.00, .55, (XBE + .55, -3.45, 1.70), (XBE, .8, 1.25), (XBE + .25, -3.35, 2.05), (XBE, .9, 1.62)), v_(44.42, .50, (XBE + 2.0, -2.75, 1.92), (XBE + 1.95, .8, 1.68), (XBE + 2.1, -2.6, 1.9)), v_(45.34, .60, (XBE, -.02, 1.24), (XBE, .8, 1.22)),
         v_(45.35, 0, P + V((-2, -18, 2.6)), P + V((.6, 6, 5.2)), P + V((-1.5, -17.4, 2.5)), P + V((.4, 6, 4.0))), v_(46.55, .80, P + V((-1.35, -8.9, 1.70)), P + V((-.6, -1.0, 2.15)), P + V((-.6, -8.6, 1.70)), P + V((.35, -1.0, 2.15))), v_(47.95, .75, P + V((2.4, -14.6, 2.3)), P + V((3.4, 3.0, 2.85)), P + V((2.9, -14.0, 2.3)), P + V((3.9, 3.0, 2.8))),
         v_(48.92, 0, (12.9, -4.30, 1.85), (11.9, .8, 1.50), (12.7, -4.0, 1.85)), v_(50.18, .60, (12.75, -1.95, 1.92), (12.0, .4, 1.72), (12.55, -1.75, 1.9)), v_(50.94, 0, P + V((-1.4, -14.6, 1.6)), P + V((0, 1.5, 5.2)), P + V((-.9, -14.0, 1.55)), P + V((0, 1.5, 4.4))), v_(52.58, .70, P + V((.6, -13.9, 1.75)), P + V((0, .5, 2.9)), P + V((.25, -13.4, 1.8)), P + V((0, .5, 2.5))),
         v_(53.58, 0, (11.72, -5.95, 1.95), (12.12, .5, 1.42), (11.80, -5.40, 1.95), (12.05, .5, 1.45)), v_(55.68, .60, (10.9, -4.35, 1.88), (11.0, .4, 1.55), (11.1, -4.05, 1.88)), v_(56.55, .60, (13.35, -2.25, 1.90), (13.85, .4, 1.74), (13.6, -2.0, 1.9)),
         v_(57.76, 0, (.75, -3.35, 1.90), (1.15, 2.5, 1.95), (.95, -3.05, 1.9)), v_(59.15, .75, (1.55, 1.95, 2.68), (2.08, 4.9, 2.75), (1.75, 2.15, 2.7), up=2.5), v_(60.20, .60, (.95, -2.75, 1.85), (.90, 1.0, 1.72), (.9, -2.55, 1.85), up=2.5), v_(61.05, .50, (-.05, -1.10, 1.92), FC(mA), (.02, -.92, 1.92)), v_(61.82, .50, (1.95, -.95, 1.92), FC(sA), (1.85, -.82, 1.92)),
         v_(62.48, 0, (32.95, -4.25, 2.05), (31.0, .2, 1.45), (32.75, -4.0, 2.05)), v_(63.52, .60, (31.45, -3.25, 1.72), (31.72, -1.3, 1.42), (31.52, -3.05, 1.70)), v_(64.28, 0, (9.35, -4.35, 1.90), (9.35, .8, 1.40), (9.75, -4.15, 1.88), (9.75, .8, 1.4)), v_(65.52, .75, (13.2, -4.45, 1.95), (13.55, .8, 1.40), (13.5, -4.15, 1.92), (13.75, .8, 1.4)),
         v_(66.59, 0, (51.7, -7.1, 1.95), (52.05, 1.7, 1.40), (51.85, -6.7, 1.95)), v_(68.00, .65, (49.95, -.35, 2.0), (49.65, 2.75, 1.78), (49.8, -.15, 2.0)), v_(69.05, .65, (NX + .85, -3.15, 1.65), (NX + .85, .5, 1.35), (NX + .75, -2.75, 1.6))]
for a_, b_ in zip(VIEWS, VIEWS[1:]):      # softer flights: a quarter longer where the shot before has the time
    if b_["d"] > 0: b_["d"] = min(b_["d"] * 1.28, .9, .72 * (b_["t"] - a_["t"]))
CAM = Kamera(VIEWS, 70.4); CAM.c.data.lens = 28
BASE = {k: o.data.energy * .555 for q in LIGHT.values() for k, o in q.items()}
LK = dict(b_key=[(0, .75), (.3, .8), (.42, 1.1), (3.1, .8), (3.55, 1.3), (5.2, 1.0), (6.4, .75), (7.5, 1.05), (8.8, .7), (9.4, 1.0), (15.8, 1.1), (17.2, .85), (19, 1), (29.1, .55), (30.9, .55), (31.4, 1.0), (32.9, 1.25), (57.7, .22), (58.1, .22), (58.5, 1.15), (59.8, 1.3), (60.7, .8), (62.4, .7)], b_fill=[(0, 1), (57.7, .35), (58.1, .35), (58.5, 1.1), (60.7, .8)], b_wall=[(0, 1), (3.1, .8), (3.6, 1.15), (29.1, .6), (31, .7), (31.6, 1), (57.7, .30), (58.1, .30), (58.5, 1.25)], b_rim=[(0, 1), (8.7, 1.8), (57.7, 1.6), (58.5, 1)], b_red=[(0, 0)],
          d_key=[(0, 1), (17.5, 1), (18.3, .8), (18.7, 1.1), (20, .75), (20.55, .8), (20.7, 1.2), (26.3, 1), (27.3, .9), (27.6, .55), (28.6, .8), (48.9, .95), (49.9, .75), (50.5, 1), (53.5, .7), (55.3, .62), (55.75, 1.25), (57.7, 1.1), (64.2, 1.1)], d_wall=[(0, 1), (27.3, 1), (27.6, .6), (53.5, .7), (55.3, .7), (55.75, 1.2)], d_door=[(0, 1), (20, 1.6), (21, 1)],
          j_sun=[(0, 1), (10.16, 1.05), (10.9, .95), (11.4, .62), (12.6, .75), (13.5, 1.0), (14.7, 1.15), (21.8, 1.1), (24.5, 1), (25.6, .7), (33, 1.05), (34.6, .95), (35.1, .5), (36.4, .55), (36.85, 1.15), (39, 1.0), (40.4, .82), (41.9, 1.1), (62.4, .95), (63.5, .8), (66.5, 1.1), (67.9, .85), (69.2, 1.1)], j_flash=[(0, 0), (62.93, 0), (62.96, 1), (63.02, 1), (63.12, 0)],
          w_sun=[(0, 1), (45.3, 1.0), (46.5, .85), (47.9, 1.1), (50.9, .95), (51.7, .55), (52.5, .5), (52.62, 1.25), (53.4, 1.0)])
from bpy_extras.object_utils import world_to_camera_view as w2c
RX_ = dict(bengkel=0.0, depot=12.0, jalan=24.0); DP = {("bengkel", "depot"): 6.0, ("depot", "jalan"): 18.0}
def rooms(eye):
    """rooms that can be seen: where the camera is, and every room behind a doorway that is in the picture"""
    if eye.y > 150: return {"dunia"}
    a = {"jalan" if eye.x > 18 else "depot" if eye.x > 6 else "bengkel"}; c = CAM.c; q = c.rotation_quaternion.to_matrix(); L_ = c.data.lens / 36
    for _ in range(2):
        for (p, r), x in DP.items():
            if (p in a) != (r in a):
                for y in (-5.2, -4.1, -3.0, -1.9, -.8):
                    for z in (0, 1.0, 2.0, 3.0, 4.0):
                        d = V((x, y, z)) - c.location; m = q.m if hasattr(q, "m") else q; u = [sum(m[i][k] * d[i] for i in range(3)) for k in range(3)]
                        if u[2] < 0 and abs(u[0] / u[2]) * L_ < .32 and abs(u[1] / u[2]) * L_ < .55 or abs(eye.x - x) < .9: a |= {p, r}
    if "jalan" in a and "depot" in a and "bengkel" in a and eye.x > 18: a.discard("bengkel")
    return a
def HB(t): x = CAM.pose(t)[0]; return -9 if x.x > 18 or x.y > 150 else TZ if D0 <= t < 30.9 else 0.0      # height of the shiny surface that mirrors the room
def hit(t, t0, a=.05, f=30): return a * math.exp(-(t - t0) / .09) * sin(f * 2 * pi / 6 * (t - t0)) if 0 <= t - t0 < .5 else 0.0
HITS = [(.42, .03), (3.58, .03), (10.60, .06), (18.36, .05), (19.14, .02), (19.42, .02), (19.70, .02), (20.58, .07), *[(a + .42, .035) for a in THR], (27.46, .05), (49.95, .04), (52.60, .16), *[(a, .025) for a in SLP]]
PW = "xyz"
def guling(q, a, rz=0.0): h = R.BH / 2; x = -h * sin(a); return V(q) + V((x * cos(rz), x * sin(rz), h * (1 - cos(a)) + .55 * abs(sin(a))))      # a box that turns about its middle, never into the floor
def place(o, loc, rx=0.0, ry=0.0, rz=0.0, k=1.0): on(o); o.location = loc; o.rotation_euler = (rx, ry, rz); o.scale = (k,) * 3 if not isinstance(k, tuple) else k
def quat(o, loc, a, b):      # a local axis turned to direction b
    on(o); o.rotation_mode = "QUATERNION"; o.location = loc; o.rotation_quaternion = V(a).rotation_difference(V(b))


[reg(*o.sisi) for o in COIN]
def STEP(t):
    CAM.set(t); eye = V(CAM.pose(t)[0]); act = rooms(eye); it = lambda a, b: a <= t < b
    for r, obs in R.ROOM.items():
        for o in obs: o.hide_render = r not in act
    for r, q in LIGHT.items():
        for k, o in q.items(): e = BASE[k] * keys(t, LK.get(k, [(0, 1)])); o.data.energy = e; o.hide_render = r not in act or e <= 0
    for o in MOV: o.hide_render = True
    b, d, j, w = (r in act for r in ("bengkel", "depot", "jalan", "dunia")); live = {}
    for f in STAGE:
        ok = f.on[0] <= t < f.on[1] and act & ({"dunia"} if f.base.y > 150 else {"jalan"} if f.base.x > 18.6 and f is not dr else {"depot"} if f.base.x > 6 else {"bengkel"}) != set(); f.show(ok); live[f.name] = ok
        if ok and f not in (m6, c5, c6, c7, dr): f.play(t, eye)
    T1, T2 = jO["t1"], jO["t2"]; gold = it(21.5, 26.39); on(T1, j and not gold); on(T2, j and gold); on(jO["ramp"], j and not gold)
    H_ = lambda f, q, dx=0, dy=0, dz=0: hand(f, q) + V((dx, dy, dz))
    # ---------------- workshop
    if b:
        night = it(57.0, 58.28); on(bO["day"], not night); on(bO["nite"], night); n = 10 - int(clamp((t - 58.55) / 1.15) * 7.001) if t > 40 else 10
        for k, o in bO["bd"].items(): on(o, k == n and t > 50)
        for o, t0 in PILE:
            z0 = o.location; u = t - t0
            if t0 - .5 < t < 10.2 or t >= 57: on(o)
            o.location = V((z0.x, z0.y, (2.02 if o is PILE[1][0] else 0) + (fall(t, t0, 2.2, .05) if t < t0 + .3 else 0)))
        jr = max(0, sin(2 * pi * 1.15 * (t - 29.16))) if it(D0, 31) else 0; a = .030 * jr * abs(sin(52 * t)); bO["tel"].location = (-4.25, .55, TZ + a); bO["tel"].rotation_euler = (0, .10 * jr * sin(47 * t), 0); bO["hset"].location = (-4.25, .55, TZ + .20 + a + .14 * jr * abs(sin(31 * t))); bO["hset"].rotation_euler = (0, .28 * jr * sin(39 * t), 0); bL["b_red"].data.energy = 130 * jr; bL["b_red"].hide_render = jr <= .02
    if b and it(A0, 10.2):      # the box with the picture; the front falls open: a bike
        o_ = clamp((t - 3.22) / .36) ** 2 if t < 3.58 else 1; o_ -= hit(t, 3.58, .05); K1.show(True); K1.put(KX + V((0, 0, hit(t, .42, .02))), 0, open_=o_, lid=.95 * ramp(t, 3.42, 3.75)); on(K1.pr, t >= .42); S1.show(t > 3.1); S1.put(KX + V((0, .02, .03)), 0, spin=max(0, t - 3.6) * 2.6)
        if t < .42: u = clamp(t / .42) ** 2; a, z = V((-.62, -.15, .62)), KX + V((0, -R.BD_ / 2 - .010, .16)); place(SH, a.lerp(z, u), rad(8 * (1 - u)), rad(-13 * (1 - u)), rad(26 * (1 - u)))
    if b and it(15.84, 18.4):      # more and more bubble wrap
        S1.show(True); S1.put(KX, 0); k = .30 + .30 * snap(t, [(0, 0), (15.95, 1), (16.30, 1.55), (16.65, 2.0), (17.0, 2.4)], .22, 1.6); wb = .012 * sin(9 * t); on(BG, t > 15.9); BG.location = KX + V((0, 0, .02)); BG.scale = (k * (1 + wb), k * (1 - wb), k); BG.rotation_euler = (0, 0, 0)
        if it(15.9, 17.6): h = H_(m2, "r", .05, -.08, 0); q = KX + V((-1.0 * k, -.70 * k, 1.12 + .55 * sin(5.2 * (t - 15.9)))); D = q - h; on(TAPE); TAPE.rotation_mode = "QUATERNION"; TAPE.location = h; TAPE.rotation_quaternion = V((1, 0, 0)).rotation_difference(D); TAPE.scale = (D.length, 1, 1)
    if b and it(19.0, 20.02): place(PT_, KX + V((0, 0, sum(hit(t, a, .012) for a in (19.14, 19.42, 19.70))))); h = H_(m3, "r", 0, -.06, 0); u = m3.arm["r"][1].rotation_quaternion; s = snap(t, m3.C["bend"], .2); place(HMR, h + V((.12, 0, .16)), 0, rad(20 + 7.5 * s), 0, 1.15)
    if b and it(30.9, 33.05):      # a few cents, then ink
        KS.show(True); KS.put(KX, 0); u = t - 31.2
        for i, o in enumerate(COIN):
            on(o.sisi, t < 31.62)
            if t < 31.75: v = t - 31.16 - .05 * i; h = H_(m5, "r", -.10 + .11 * i, -.10, .10) if t < 31.62 else V((0, 0, 0)); z = max(0, 3.1 * v - 7.6 * v * v) if v > 0 else 0; on(o, t < 31.62); o.location = h + V((0, 0, z)); o.rotation_euler = (0 if v <= 0 else 17 * v, 0, i); o.scale = (.72,) * 3
        tau = max(0, t - 31.62); xr = -1.35 + 2.0 * tau; x0 = xr - .44
        for i, o in enumerate(KS.pr): on(o, KX.x - 1.36 + 2.72 * (i + .5) / 14 < x0)
        if live["m6"]:
            z = 1.12 + .42 * sin(10.5 * tau); q = V((x0, KX.y - R.BD_ / 2 - .11, z)); m6.loc = m6.base + V((2.0 * tau, 0, 0)); m6.play(t, eye, walk=tau, yaw=0.0); g = m6.reach(q + V((.10, -.35, 0))); m6.play(t, eye, walk=tau, yaw=0.0, l=g); h = hand(m6, "l"); on(ROL); ROL.location = q; ROL.rotation_euler = (0, 0, math.atan2(h.x - q.x, q.y - h.y) if q.y - h.y > .02 else .6)
    # ---------------- street, the wrecks
    if j and it(10.16, 15.84):
        z = fall(t, 10.60, 2.6, .08); u = clamp((t - 10.16) / .44); fly = t < 10.60; p0, p1 = V((32.05, .35, 0)), V((31.15, 1.05, .085)); q = p0.lerp(p1, u); q.z = .085 + (1.55 * (1 - u) + 1.5 * 4 * u * (1 - u) * .45 if fly else z * .5); RM_[0].location = q; RM_[0].rotation_euler = (0, rad(-62 * (1 - u)), .12); on(RM_[0])
        if t > 11.18: u = clamp((t - 11.18) / .40); a = V((31.1, 1.0, 1.2)).lerp(V((29.75, .95, .12)), u); S2_.show(True); S2_.put(a + V((0, 0, 1.5 * 4 * u * (1 - u) * .8 + (fall(t, 11.58, .5, .06) if t > 11.58 else 0))), .22 + 2 * (1 - u), rad(76 * u), 0, .92, fold=.32 * u, spin=3 * t if t < 12.6 else 37.8)
        if it(12.2, 13.9): c = WHL(t); place(WH[0], c, rad(9 * sin(9 * t)), (c.x - 31.3) * 1.85 + 2.2 * sin(5 * t) * .1, rad(6 * sin(7 * t)))
        if it(12.35, 14.10):      # he looks through the wheel; the spokes jump out
            c = (hand(r2, "l") + hand(r2, "r")) * .5 + V((0, -.20, .32)); place(WH[1], c, 0, 0, r2.yaw)
            for i, o in enumerate(SPK):
                v = t - (13.30 + .075 * i)
                if v > 0: a = 1.1 + .9 * i; o.rotation_euler = (7 * v + i, 11 * v, i); o.location = c + V((cos(a) * (.25 + 1.5 * v), -.10 - 1.1 * v, sin(a) * .25 + (1.4 + .3 * (i % 3)) * v - 6 * v * v)); on(o, o.location.z > .12)
        if it(14.05, 15.84): u = clamp((t - 14.42) / .30); u = 1 - (1 - u) ** 3 * cos(7 * u) if t > 14.42 else 0; S3.show(t > 14.0); S3.put((34.62, 1.24, .085 + fall(t, 14.42, 1.6, .05)), 0, 0, rad(-6 * u), .92, fold=1.30 * u, spin=0)
        if live["r2"] and t > 14.8: u = ramp(t, 14.8, 15.05); r2.play(t, eye, sit=1 if u > .5 else 0, dz=-330 * u)
    # ---------------- depot
    if d and it(17.2, 19.01):
        x = 13.05 + 1.9 * (t - 17.2); u = t - 18.02; k = 1.02
        if x < 14.75: BGp = V((min(x, 14.75), 2.52, R.CV[0] + .02)); r_ = 0
        else: v = t - (17.2 + 1.70 / 1.9); BGp = V((14.75 + 1.1 * min(v, .33), 2.52 - .7 * min(v, .33), max(0, R.CV[0] - 9 * v * v))); r_ = rad(min(26, 80 * v))
        sq = 1 - .30 * math.exp(-max(0, t - 18.36) / .10) * (t > 18.36); on(BG); BG.location = BGp; BG.rotation_euler = (0, r_, 0); BG.scale = (.86 * (2 - sq), .86, .86 * sq * .95)
        if t > 18.42: v = t - 18.42; q = V((14.6 - 1.15 * v, 1.55 - 2.6 * v, .56 + max(0, 1.9 * v - 7 * v * v))); place(WH[2], q, rad(8 * sin(11 * t)), 0, rad(65) + .12 * sin(8 * t)); WH[2].rotation_euler = (0, 2.8 * v / .56, rad(62))
        if t > 18.40:
            for i, o in enumerate(SPK[:4]): v = t - 18.40; o.location = V((14.9 + (i - 1.5) * 1.1 * v, 1.7 - 1.6 * v, max(.02, .9 + (2.2 + .4 * i) * v - 9 * v * v))); o.rotation_euler = (6 * v + i, 9 * v, i); on(o)
    if (d or j) and it(20.02, 21.89):      # the forklift goes through the strong crate
        X = fx(t); v = t - 20.56; px = 13.2 - (.30 * smooth(v / .25) if v > 0 else 0); place(PT_, (px, -2.6, hit(t, 20.56, .05)), 0, rad(-4 * smooth(v / .3)) if v > 0 else 0, -pi / 2)
        for o, dz in zip(FK, (0, 0, .62)): place(o, X + V((0, 0, dz)), 0, 0, -pi / 2)
        if v > 0:
            for i, o in enumerate(HL): place(o, (px - .455, -2.6 + (-.45, .45)[i], .66), 0, 0, -pi / 2, 1.0)
            for o, (vel, spn), i in zip(CHIP, CR_, range(99)): z = .8 + vel.z * v - 9 * v * v; y = -2.6 + (-.45, .45)[i % 2]; n_ = v if z > .03 else (vel.z + math.sqrt(vel.z ** 2 + 36 * .77)) / 18; o.location = (12.6 + (vel.x - 1.4) * n_, y + vel.y * n_ * .8, max(.03, z)); o.rotation_euler = tuple(a * n_ for a in spn) if z > .03 else (0, 0, spn.z); on(o)
            if v > .05: q = V((12.5 - 2.3 * v, -3.2 - .9 * v, .56 + max(0, 2.4 * v - 6 * v * v))); place(WH[3], q, 0, -4 * v, rad(35))
        dr.loc = X + V((.35, 0, .55)); dr.play(t, eye)
    if d and it(26.39, D0):      # four parcels, one collapses
        for i, o in enumerate(FR):
            x = 9.10 + 1.16 * i - 1.1 * (1 - ramp(t, 26.2, 27.05)); z = R.CV[0] + .03; v = t - 27.44
            if i == 2 and v > 0: s = 1 - .56 * smooth(v / .16) + .06 * math.exp(-v / .12) * sin(30 * v); place(RM_[1], (x, 2.52, z), 0, 0, pi / 2, (1.0, 1.06, s))
            else: place(o, (x, 2.52, z + (abs(sin(40 * t)) * .006 if t < 27.05 else 0) + (hit(t, 27.46, .03))), 0, 0, pi / 2)
        if t > 27.46: v = t - 27.46; q = V((11.42 - .5 * v, 1.85 - 1.3 * min(v, .7), max(.56, 1.5 + 1.5 * v - 7 * v * v))); place(WH[2], q, 0, 3 * v, rad(20) + .3 * v)
        if t > 27.98: u = clamp((t - 27.98) / .12); q = V((11.42, .98 + .02, 1.12)); k = 1 + 1.4 * (1 - u); place(STM, q + V((0, -.9 * (1 - u), 0)), rad(-4), rad(-7), 0, k)
    if j and it(21.89, 24.59):
        c0, c1_ = H_(mg, "r", .16, -.12, .02), H_(bu, "l", -.12, -.12, .02); u = ramp(t, 23.52, 23.80); place(CASH, c0.lerp(c1_, u) + V((0, 0, .02)), 0, 0, 0, .95); on(CASH, t > 23.1)
    if j and it(24.59, 26.39):      # thrown out of the van
        EN = [(V((35.7, -2.3, 0)), .15), (V((36.4, -.95, 0)), -.25), (V((35.9, -1.75, 1.05)), .35), (V((36.2, -2.6, .35)), -.5)]
        for i, (o, a) in enumerate(zip(FL, THR)):
            v = (t - a) / .42; e_, rz = EN[i]
            if v < 0: continue
            if v < 1: s0 = V((37.75, -1.75, 1.3)); place(o, guling(s0.lerp(e_, v) + V((0, 0, 1.0 * 4 * v * (1 - v))), rad(-360 * v), rz * v), 0, rad(-360 * v), rz * v)
            else: place(RM_[i], e_ + V((0, 0, .05 * math.exp(-(v - 1) * 4))), 0, rad((0, 0, 9, -14)[i]), rz)
        for i, o in enumerate((WH[0], WH[2], WH[3])):
            v = t - THR[i] - .42
            if v > 0: q = V((35.4 - .5 * i - 1.5 * v, -3.0 - .9 * v * (i + 1) * .6, .56 + max(0, (2.6 + i * .3) * v - 7 * v * v))); place(o, q, 0, -4 * v, rad(8 + 14 * i))
    # ---------------- the TV box on the street
    if j and it(33.03, 45.36):
        u = clamp((t - 33.10) / 1.25); u = u * u * (3 - 2 * u) if t < 34.35 else 1; x = 40.2 - 5.3 * u; sl = math.atan2(1.03, 3.25); ry = 0; z = 1.07
        if t < 39.05:
            hw_, tilt = 1.55, 0
            def gr(q): return 1.07 if q > 38.45 else .04 + 1.03 * (q - 35.2) / 3.25 if q > 35.2 else 0.0
            za, zb = gr(x - 1.3), gr(x + 1.3); tilt = math.atan2(zb - za, 2.6); z = max((za + zb) / 2, gr(x) if x > 38.45 else (za + zb) / 2); KT.show(True); KT.put(V((x, -1.9, z + .01)), 0, 0, -tilt)
        else:
            y0 = Y0; k = ramp(t, 41.95, 42.23); z = .085 + .50 * (1 - k) + .30 * k + .022 * sin(2 * pi * (t - TB0) / CW["T"]) * (1 - k); q = V((XB(t), y0, z)); up = ramp(t, 43.35, 43.62); KT.show(True); KT.put(q, 0, 0, rad(1.2 * sin(4.1 * t)) * (1 - k), lid=up); S1.show(t > 43.3); S1.put(q + V((0, .02, .03 + .85 * up)), 0, spin=4 * t)
            on(BLK_, t < 42.60); BLK_.location = q; BLK_.rotation_euler = (0, rad(1.2 * sin(4.1 * t)) * (1 - k), 0); BLK_.scale = (1, 1, 1)
            for i, o in enumerate(PIL):
                u = clamp((t - 41.05 - .12 * i) / .42)
                if u > 0: place(o, V((29.6, 2.95, 1.35)).lerp(V((XBE + (-.85, .85)[i], y0, .075)), u) + V((0, 0, .8 * 4 * u * (1 - u))), rad(300 * (1 - u)), 0, .1 * i, (1.15, 1.25, 1 - .16 * k))
            for f, s in ((c6, CL), (c7, CR)):
                tau = min(t, TB1) - TB0; st = ramp(t, TB1, TB1 + .25); f.loc = V((XB(t) + s, y0, .085)); f.play(t, eye, walk=tau, settle=st, yaw=0.0)
                if t < 42.25:
                    a, b_ = q + V((s - .30 * (1 if s > 0 else -1), -.10, .60)), q + V((s - .30 * (1 if s > 0 else -1), -.42, .95)); sh = f is c7 and it(40.15, 40.95); near = "r" if s < 0 else "l"; oth = "l" if s < 0 else "r"; g = {near: f.reach(b_), oth: (600, 905) if sh else f.reach(a)}; f.play(t, eye, walk=tau, settle=st, yaw=0.0, **g)
    if live["c5"]: tau = min(t - 37.55, 1.72); c5.loc = c5.base + V((-.74 / .32 * tau, 0, 0)); c5.play(t, eye, walk=tau, settle=ramp(t, 39.2, 39.4), yaw=0.0)
    # ---------------- inside the TV
    if w and it(45.35, 48.92):
        k = 2.62; u = ramp(t, 47.62, 48.15); q = WB.lerp(WT + V((0, -1.9, 0)), u) + V((0, -1.2 * 4 * u * (1 - u), .5 * 4 * u * (1 - u))); KB.show(True); KB.put(q, 0, k=k); TV.show(True); TV.put(WT, k=.52); TV.pecah(-1); g = ramp(t, 46.70, 47.30) * (1 - ramp(t, 47.55, 47.7)); z = BH2 = R.BH * k
        if g > .01: on(GAR); GAR.location = WB + V((-R.BW / 2 * k, -1.4, z + .06)); GAR.scale = (17.6 * g, 1.6, 1.6); GAR.rotation_euler = (0, 0, 0)
    if w and it(50.94, 53.6):
        z = fall(t, 52.60, 3.4, 0) if t > 52.0 else 3.4 + .10 * sin(3 * t); tl = rad(5 * sin(2.2 * t)) if t < 52.0 else rad(9) * (1 - ramp(t, 52.4, 52.6)); TV.show(True); TV.put(P + V((0, 1.5, z)), 0, tl, .60); TV.pecah(t - 52.60, 0.0)
    # ---------------- tossing, begging, the picture
    if d and it(48.92, 50.94):
        v = (t - cT) / .50; e_ = V((9.9, 1.05, 0)); h = (hand(cA, "l") + hand(cA, "r")) * .5
        if v < 0: KP.show(True); KP.put(V((11.0, .15, .30 + .10 * smooth((t - 49.12) / .2))), 1.25, 0, rad(3 * sin(6 * t)))
        elif v < 1: s0 = V((11.0, .15, .40)); KP.show(True); q = s0.lerp(e_, v) + V((0, .5 * sin(pi * v), 2.2 * 4 * v * (1 - v) * .55)); w_ = 1.25 - .95 * v; KP.put(guling(q, rad(-360 * v), w_), w_, 0, rad(-360 * v))
        else: place(RM_[2], e_, 0, 0, .30); v2 = t - cT - .5; q = V((10.3 + .5 * v2, .2 - 1.6 * v2, .56 + max(0, 2.3 * v2 - 7 * v2 * v2))); place(WH[0], q, 0, 3 * v2, rad(60))
    if d and it(53.58, 57.76):
        S1.show(True); S1.put((11.35, 1.15, 0), 0, crank=t * 1.2); u = snap(t, [(0, 0), (55.60, 1)], .30, 1.3)
        if t > 55.35: c = (hand(m9, "l") + hand(m9, "r")) * .5; q0, q1 = V((7.8, .25, .42)), V((11.28, .22, .42)); place(SH, q0.lerp(q1, u), 0, rad(2.5 * sin(3 * t)), 0, 1.0)
    if d and it(64.28, 66.59):
        for i, k in enumerate(KRV):
            a = SLP[i]; k.show(True); k.put(V((RVX[i], .95, hit(t, a, .02))), 0); on(k.pr, t >= a)
            if t < a: u = clamp((t - a + .42) / .42) ** 2; q = RV[i].base; s0, z = q + V((1.0, -.75, .55)), V((RVX[i], .95 - R.BD_ / 2 - .01, .16)); place(SH2[i], s0.lerp(z, u), rad(8 * (1 - u)), rad(-12 * (1 - u)), rad(22 * (1 - u)))
    # ---------------- the photo, the neighbour
    if j and it(62.48, 64.28):
        KT.show(True); KT.put(V((29.75, .95, .085)), .10); h = (hand(hp, "l") + hand(hp, "r")) * .5
        if t < 63.25: place(HPH, h + V((-.06, .12, .22)), 0, 0, rad(-160) + pi * 0, 1.0)
        else: place(HPH, h + V((0, -.040, .08)), 0, 0, hp.yaw, 1.1)
        on(HPS)
    if j and t >= 66.59:
        s = 0 if t < 69.3 else .010 * sin(60 * t) * math.exp(-(t - 69.3) / .25); KT.show(True); KT.put(V((NX, 1.0, .085 + abs(s))), 0); u = snap(t, [(0, 0), (69.33, 1)], .16, 1.8)
        if t > 69.33: on(S4.C); k = 1.9; S4.root.location = V((NX + .55, 1.0 - R.BD_ / 2 + .10 - .13 * u, 1.10 - .52 * k)); S4.root.rotation_euler = (0, 0, 0); S4.root.scale = (k,) * 3; place(HL[0], (NX + .55 - .12 * k, 1.0 - R.BD_ / 2 - .008, 1.10), 0, 0, 0, (.62, .30, .95)); S4.C.rotation_euler = (0, 6.5 * (t - 69.33), 0)
    s = sum(hit(t, a, x) for a, x in HITS); CAM.c.location = V(CAM.pose(t)[0]) + V((0, 0, s))


NOBLUR = [(v["t"] - .05, v["t"] + .05) for v in VIEWS if v["d"] == 0]
CUTS = [v["t"] for v in VIEWS if v["d"] == 0 and v["t"] > 0]
