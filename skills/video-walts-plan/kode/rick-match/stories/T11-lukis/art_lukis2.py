"""painted versions of everybody else, hand shapes and shoes for the whole cast.  python art_lukis2.py [names]"""
import sys, os, math, json
import art_lukis as A
from art_lukis import *
HERE = A.HERE; Rn = random.Random(31); K = T.K; TORSO = T.torso; op = A.op
# ------------------------------------------------------------------ cloth: weave, patches, folds laid under and over the drawn garment
def weave(d_, l_, n=420, kind="v"):
    s = patchy(18, (340, 860, 870, 1600), (d_, l_), (36, 96), .30)
    for _ in range(n):
        x, y = Rn.uniform(350, 850), Rn.uniform(860, 1610); q = Rn.uniform(10, 34); s += path(("M%g %g v%g" if kind == "v" else "M%g %g h%g") % (x, y, q), stroke=Rn.choice((d_, l_)), w=Rn.uniform(2, 4), extra=op(.40))
    return s
FOLDS = [fold("M450 1060 Q498 1140 466 1250"), fold("M756 1050 Q708 1150 742 1280"), fold("M642 1320 Q606 1400 648 1500", 22), fold("M478 1470 Q540 1500 604 1480", 18), glow("M496 1080 Q468 1240 498 1410", 32, .30), glow("M694 1310 Q672 1410 702 1490", 22, .24)]
def stitch(d, c="#fff", w=4): return path(d, stroke=c, w=w, extra='stroke-dasharray="13 9" opacity=".75"')
def kain(fn, d_, l_, extra="", folds=(0, 1, 2, 3, 4, 5), n=420):
    """draw the old garment again with cloth in it"""
    def go():
        def tor(id_, g_, s, *a): return TORSO(id_, g_, weave(d_, l_, n) + s + "".join(FOLDS[i] for i in folds) + (extra() if callable(extra) else extra))
        o = T.torso, K.torso; T.torso = K.torso = tor
        try: return fn()
        finally: T.torso, K.torso = o
    return go
def cour_x(): return stitch("M590 1000 V1416 M618 1000 V1416", "#bff0c8") + stitch("M658 1122 H766 V1208 H658Z", "#bff0c8") + stitch("M392 1500 H810", "#8a94a8") + path("M440 1450 h40 M720 1450 h40", stroke="#8a6a50", w=5, extra=op(.8)) + path("M690 1112 v-26 q10 -10 18 0 v26", "#e8b43c", w=7) + circ(470, 1300, 26, "#0c3a1c", ry=16, extra=op(.30))
def but_x(): return stitch("M500 1090 V1590 M706 1210 V1590", "#c8a050") + "".join(path("M%g %g l24 10" % (430 + i * 7, 1130 + i * 2), stroke="#ffd24a", w=5, extra=op(.7)) for i in range(0)) + path("M706 1060 l40 -20 l10 36 l-38 14Z", "#e2383a", w=7) + path("M712 1056 l12 24 M730 1048 l12 24", stroke="#ffb0a0", w=4)
def rob_x(): return "".join(circ(Rn.uniform(380, 830), Rn.uniform(880, 1600), Rn.uniform(5, 10), "#ffe4ee", extra=op(.55)) for _ in range(70)) + "".join(circ(500 + (596 - 500) * u + Rn.uniform(-7, 7), 866 + 400 * u, 11, "#fffafc", extra=op(.85)) for u in [i / 26 for i in range(27)]) + "".join(circ(706 - (706 - 600) * u + Rn.uniform(-7, 7), 866 + 424 * u, 11, "#fffafc", extra=op(.85)) for u in [i / 26 for i in range(27)]) + stitch("M384 1362 H820 M384 1404 H820", "#ffd4e2")
def haw_x(): return "".join(path("M%g %g q14 -34 44 -40 q-8 34 -44 40Z" % (x, y), "#7a1218", extra=op(.55)) for x, y in ((470, 1070), (700, 1100), (560, 1230), (430, 1380), (720, 1430), (560, 1530), (640, 1080))) + stitch("M590 1006 V1590 M618 1006 V1590", "#ffc8b0")
def hop_x(): return "".join(path("M%g 1532 v58" % x, stroke="#a47ce4", w=4, extra=op(.6)) for x in range(400, 830, 17)) + stitch("M486 1324 H720 M480 1326 L444 1470 M726 1326 L762 1470", "#c8a8f8") + rect(650, 1100, 74, 50, "#f4eee0", 6, 5) + path("M664 1130 l12 -14 l12 14 l12 -14 l12 14", stroke="#583498", w=5)
def tee_x(): return "".join(path("M%g %g v%g" % (Rn.uniform(385, 830), Rn.uniform(1116, 1170), 14), stroke="#a86e08", w=3, extra=op(.5)) for _ in range(60)) + stitch("M384 1100 H822 M384 1200 H822", "#9cc8f8") + circ(603, 1330, 74, "#ffd24a", 9) + path("M603 1276 l17 36 l40 5 l-29 28 l7 40 l-35 -19 l-35 19 l7 -40 l-29 -28 l40 -5Z", "#235fae", w=6) + rect(566, 1524, 74, 52, "#d8a040", 7, 6)
def riv_x(p): return lambda: stitch("M500 1010 L560 1270 M706 1010 L646 1270", "#fff") + path("M694 1096 l64 -8 l4 14 l-66 10Z", p, w=6) + path("M700 1092 l10 -26 l14 18 l14 -22 l14 28", p, w=6) + "".join(path("M%g 870 V1600" % x, stroke="#fff", w=2.5, extra=op(.16)) for x in range(385, 840, 26)) + "".join(path("M%g %g l22 -9" % (588, 990 + i * 34), stroke="#fff", w=5, extra=op(.35)) for i in range(5))
# ------------------------------------------------------------------ hats and hair
def kaintopi(c, d_, l_, seams=()):      # cap cloth
    s = "".join(path("M%g %g l%g %g" % (X + Rn.uniform(-340, 340), Y - Rn.uniform(120, 420), Rn.uniform(-6, 6), Rn.uniform(12, 30)), stroke=Rn.choice((d_, l_)), w=3, extra=op(.38)) for _ in range(320)); return s + "".join(stitch("M%g %g Q%g %g %g %g" % (X + o, Y - 420, X + a * .9 + o, Y - 330, X + a + o, Y - 130), l_, 4) for a in seams for o in (-13, 13)) + circ(X + 60, Y - 150, 330, d_, ry=50, extra='opacity=".55" filter="url(#soft30)"') + path("M%g %g q70 -80 190 -92" % (X - 270, Y - 270), stroke=l_, w=34, extra='opacity=".45" filter="url(#soft5)"')
def capped(fn, inner):
    def go():
        o = T.cap, K.cap, T.L7.cap; f = lambda d, fill, s="", id_="hc", w=LW - 4: o[2](d, fill, inner() + s, id_, w); T.cap = K.cap = T.L7.cap = f
        try: return fn()
        finally: T.cap, K.cap, T.L7.cap = o
    return go
def polosan(): d = smooth(C_.head_pts(X, Y)); return clipg("fsp", d, path("M%g %g C%g %g %g %g %g %g" % (X + 300, Y - 170, X + 330, Y + 130, X + 160, Y + 280, X - 130, Y + 290), stroke="#8478a8", w=120, extra='opacity=".42" filter="url(#soft30)"') + path("M%g %g q60 -70 150 -80" % (X - 190, Y - 150), stroke="#fff", w=30, extra=op(.8)) + blush()) + path(d, w=LW)
def mus(c, d_, l_, big=False):
    if big: P = [smooth([(X - 34, Y + 74), (X - 34 + q * 84, Y + 52), (X - 34 + q * 176, Y + 92), (X - 34 + q * 246, Y + 40), (X - 34 + q * 214, Y + 138), (X - 34 + q * 96, Y + 142), (X - 34, Y + 112)]) for q in (-1, 1)]
    else: P = [smooth([(X - 34, Y + 52), (X - 34 + q * 106, Y + 48), (X - 34 + q * 186, Y + 96), (X - 34 + q * 180, Y + 156), (X - 34 + q * 84, Y + 134), (X - 34, Y + 108)]) for q in (-1, 1)]
    s = C_.head() + (polosan() if big else facesh())
    for q, d in zip((-1, 1), P): s += path(d, c, w=17) + clipg("mu%d%d" % (q, big), d, "".join(path("M%g %g Q%g %g %g %g" % ((lambda j, u: (X - 34 + q * 4, Y + 60 + j * .5, X - 34 + q * 110, Y + 42 + j, X - 34 + q * 250, Y + 70 + j * 1.1 - (40 if big else 0) * u))(Rn.uniform(-6, 84), Rn.random())), stroke=Rn.choice((d_, d_, l_)), w=Rn.uniform(3, 7), extra=op(.85)) for _ in range(46))) + path(d, w=17)
    return s
def beanie():
    knit = ""
    for i, a in enumerate(range(-330, 331, 44)):
        for j in range(15):
            u = j / 14; x, y = X + a * (.3 + .7 * u ** .6), Y - 456 + 300 * u; knit += path("M%g %g l14 15 l14 -15" % (x - 14, y), stroke=Rn.choice(("#ffc864", "#f4b048", "#ffd888")), w=8) + path("M%g %g l14 15 l14 -15" % (x - 14, y + 10), stroke="#9c5c08", w=4, extra=op(.8))
    s = "".join(path(smooth([(X + q * 300, Y - 150), (X + q * 352, Y - 40), (X + q * 330, Y + 70), (X + q * 290, Y - 30)]), "#5a3420", w=18) + "".join(path("M%g %g q%g 80 %g 170" % (X + q * (304 + i * 8), Y - 130, q * 12, q * (4 - i)), stroke=("#8a5a38", "#3a1e10")[i % 2], w=5, extra=op(.8)) for i in range(5)) for q in (-1, 1))
    s += cap(smooth([(X - 330, Y - 150), (X - 330, Y - 300), (X - 200, Y - 430), (X, Y - 464), (X + 200, Y - 430), (X + 330, Y - 300), (X + 330, Y - 150)]), "#e09a20", knit + circ(X + 60, Y - 160, 330, "#7a3c04", ry=60, extra='opacity=".5" filter="url(#soft30)"'), "bea2")
    b = "M%g %g Q%g %g %g %g" % (X - 330, Y - 150, X, Y - 210, X + 330, Y - 150); s += path(b, w=92) + path(b, stroke="#c87c10", w=66) + "".join(path("M%g %g v52" % (X + a, Y - 206 + 30 * (a / 330) ** 2 - 2), stroke=("#f4b850", "#8a5004")[i % 2], w=7, extra=op(.85)) for i, a in enumerate(range(-312, 316, 16)))
    pm_ = "".join(path("M%g %g L%g %g" % (X, Y - 500, X + 76 * math.cos(a) * r, Y - 500 + 70 * math.sin(a) * r), stroke=Rn.choice(("#fff4dc", "#e8d4a8", "#cdb080")), w=9) for a, r in ((Rn.uniform(0, 6.28), Rn.uniform(.7, 1.05)) for _ in range(90)))
    return s + circ(X, Y - 500, 74, "#e8d4a8", 17) + pm_
def tophat():
    felt = lambda: "".join(path("M%g %g h%g" % (X + Rn.uniform(-330, 330), Y - Rn.uniform(110, 520), Rn.uniform(14, 50)), stroke=Rn.choice(("#c8b890", "#ffffff", "#b09c70")), w=3, extra=op(.38)) for _ in range(330)); s = B_top(); return s + clipg("tph", "M%g %g H%g V%g H%gZ" % (X - 206, Y - 562, X + 206, Y - 190, X - 206), felt() + path("M%g %g V%g" % (X - 150, Y - 560, Y - 250), stroke="#fff", w=34, extra='opacity=".5" filter="url(#soft5)"') + path("M%g %g V%g" % (X + 176, Y - 570, Y - 180), stroke="#8a7848", w=60, extra='opacity=".45" filter="url(#soft5)"')) + "".join(path("M%g %g q8 20 0 44" % (X + a, Y - 256 - 0), stroke="#3c1c70", w=4, extra=op(.5)) for a in range(-180, 190, 40)) + circ(X + 118, Y - 238, 26, "url(#goldb)", 7) + path("M%g %g q-34 -90 26 -150 q30 70 -8 150Z" % (X + 130, Y - 250), "#e2383a", w=9) + path("M%g %g q-6 -70 18 -120" % (X + 128, Y - 260), stroke="#ffb0a0", w=5)
B_top = lambda: T.B.tophat("#fbf4e2", "#6c42b4")
def curl():
    s = T.L7.curlers()
    for a in [math.radians(q) for q in (12, 42, 72, 104, 136, 168)]:
        cx, cy = X + 300 * math.cos(a), Y - 40 - 262 * math.sin(a); s += "".join(path("M%g %g v%g" % (cx - 52 + i * 15, cy - 40, 80), stroke="#ffd4e4", w=4, extra=op(.8)) for i in range(8)) + path("M%g %g q50 -22 96 -2" % (cx - 46, cy - 38), stroke="#fff", w=9, extra=op(.75)) + "".join(path("M%g %g q46 16 92 0" % (cx - 46, cy - 14 + 18 * i), stroke="#c88a3c", w=6, extra=op(.75)) for i in range(3)) + circ(cx, cy, 78, "none", 18, ry=66)
    return s
# hand shapes; the arm comes from above, the thumb is on the left. cuff colour, cuff light, hand, shade, light
def tangan(k, cuff, cl, a="#f6f0ea", b="#a89cb4", h="#ffffff", lea=False):
    s = path("M96 40 H204 L212 96 H88Z", cuff, w=13) + "".join(path("M%g 46 V92" % x, stroke=cl, w=5, extra=op(.8)) for x in range(110, 200, 17)); fg = lambda d, w: path(d, w=w + 24) + path(d, stroke=a, w=w) + path(d, stroke=h, w=w * .3, extra='opacity=".55" transform="translate(-6 -3)"'); W = 32
    palm = smooth([(90, 106), (78, 150), (90, 204), (146, 222), (206, 204), (222, 150), (210, 106), (150, 94)]); sh = clipg("pl" + k, palm, path("M232 110 Q236 226 110 230", stroke=b, w=40, extra='opacity=".6" filter="url(#soft5)"') + circ(120, 140, 24, h, extra='opacity=".8" filter="url(#soft5)"'))
    if k == "buka": F = "M108 196 L88 270 M136 206 L130 292 M168 206 L178 288 M198 192 L222 258"; return s + path("M96 150 L36 176", w=62) + path(F, w=W + 24) + path(palm, a, w=14) + path("M96 150 L36 176", stroke=a, w=38) + path(F, stroke=a, w=W) + sh + "".join(path("M%g %g l%g %g" % q, stroke=h, w=9, extra=op(.8)) for q in ((94, 226, -9, 34), (127, 232, -3, 44), (166, 232, 5, 40), (203, 214, 12, 32), (70, 156, -28, 12))) + path("M118 176 q30 18 66 2", stroke=b, w=5, extra=op(.8))
    if k == "tunjuk": return s + path("M112 190 L108 306", w=60) + path(palm, a, w=14) + path("M112 186 L108 306", stroke=a, w=36) + sh + path("M102 214 L99 296", stroke=h, w=9, extra=op(.8)) + path("M142 222 q-10 -34 10 -44 q24 4 22 40 M174 218 q-6 -34 14 -40 q22 6 18 34", a, w=11) + path(smooth([(82, 124), (60, 150), (76, 184), (126, 184), (140, 160), (110, 134)]), a, w=12)
    if k == "jempol": return s + path(palm, a, w=14) + sh + path("M98 130 L30 116", w=66) + path("M106 134 L30 116", stroke=a, w=42) + path("M82 122 L36 111", stroke=h, w=9, extra=op(.8)) + path("M126 150 H206 M122 178 H208 M130 204 H196", w=9)
    if k == "pegang": return s + path(palm, a, w=14) + sh + "".join(path("M%g %g q34 -14 70 2" % (92 + i * 3, 138 + i * 26), w=9) for i in range(3)) + path(smooth([(150, 116), (196, 122), (214, 150), (196, 172), (160, 160), (140, 138)]), a, w=12)
HANDS = dict(mak=("#1a6e68", "#6cc8b8", "#c89048", "#7c4a1c", "#ecc484"), stp=("#e4b03a", "#8a5c10"), cou=("#1f8042", "#8ae0a0", "#e8dcc0", "#8a7858", "#fffaf0"), co2=("#1f8042", "#8ae0a0", "#8a8f9c", "#4a4e5c", "#c0c6d4"), but=("#6c42b4", "#ffd24a"), rob=("#f0a0bc", "#fff4f8"), haw=("#c4282c", "#ffd8a0"), hop=("#583498", "#a47ce4"), tee=("#235fae", "#ffd24a"), rv1=("#583498", "#ffd24a"), rv2=("#c4282c", "#ffd24a"), rv3=("#72a628", "#e8ffb0"))
SHOES = dict(mak=("#8a5430", "#4a2410", "#d09a64", "#f0d8a8"), stp=("#b83a30", "#641418", "#f08a78", "#fff6e8"), cou=("#4a4038", "#1c1612", "#988878", "#e8b43c"), co2=("#5a4430", "#2a1c10", "#a8886a", "#d8c8a0"), but=("#2c2838", "#0c0a14", "#7a7490", "#ffd24a"), haw=("#c89048", "#7c4a1c", "#f0cc90", "#e2383a"), hop=("#e8a020", "#8a5404", "#ffd888", "#fff"), tee=("#f0ece4", "#9a94a4", "#ffffff", "#e2383a"), rv1=("#5a3420", "#2a140a", "#a87050", "#d8b080"), rv2=("#2c2c38", "#101018", "#7c7c90", "#c8c8d8"), rv3=("#6a4424", "#301c0c", "#b48858", "#e8d0a0"))
def slipper():
    p = smooth([(74, 104), (120, 84), (200, 92), (256, 128), (260, 170), (72, 170)], k=.13); return path(p, "#f48cac", w=13) + clipg("slp", p, path("M70 160 Q170 130 262 170", stroke="#a83c68", w=40, extra='opacity=".6" filter="url(#soft5)"') + "".join(circ(Rn.uniform(80, 250), Rn.uniform(92, 165), 5, "#ffd4e2", extra=op(.7)) for _ in range(40))) + "".join(circ(206 + 30 * math.cos(q), 104 + 24 * math.sin(q), 15, "#fff8fa", 6) for q in [i * .785 for i in range(8)]) + circ(206, 104, 26, "#fff8fa") + path("M62 170 H264 V186 Q264 192 256 192 H70 Q62 192 62 186Z", "#e0d0d8", w=11)
HD = lambda c, d_, l_, big: (lambda: mus(c, d_, l_, big))
L2 = {"b_cou": (kain(T.courier, "#0c4a20", "#7ad890", cour_x), BX, 84), "b_co2": (kain(lambda: T.courier(True), "#0c4a20", "#7ad890", cour_x), BX, 84), "b_but": (kain(T.butler, "#a08c60", "#ffffff", but_x), BX, 86), "b_rob": (kain(T.robe, "#b04870", "#ffd8e6", rob_x), BX, 80), "b_haw": (kain(T.hawaii, "#8a0c14", "#ff8a78", haw_x), BX, 84), "b_hop": (kain(T.hoodp, "#38186c", "#a884ec", hop_x), BX, 84), "b_tee": (kain(T.tee2, "#123c78", "#7ab8f8", tee_x), BX, 84),
      "b_rv1": (kain(lambda: T.rival("purp", "#ffd24a", "#fff"), "#2c1450", "#a47ce4", riv_x("#ffd24a")), BX, 86), "b_rv2": (kain(lambda: T.rival("red2", "#24356a", "#ffd24a"), "#6a0c14", "#ff8478", riv_x("#fff4e0")), BX, 86), "b_rv3": (kain(lambda: T.rival("lime", "#583498", "#fff"), "#3c6008", "#d0f480", riv_x("#a47ce4")), BX, 86),
      "h_cap": (capped(T.ccap, lambda: kaintopi("", "#0f5024", "#8ae8a4", (-190, 0, 190))), HH_, None), "h_cab": (capped(lambda: T.ccap(True), lambda: kaintopi("", "#0f5024", "#8ae8a4", (-190, 0, 190))), HH_, None), "h_top": (tophat, (60, -140, 1100, 1060), None), "h_cur": (curl, HH_, ("#d9a860", "naik")), "h_bal": (lambda: T.L7.bald("#8a5a3a", False), HH_, ("#8a5a3a", "turun")), "h_bea": (beanie, HH_, None), "h_msb": (T.messb, HH_, ("#e8c04c", "pusat", 5, "#dc9c3c")), "h_bob": (lambda: T.bob("#6a2c8c", "#b47cd8"), HH_, ("#6a2c8c", "bob")), "h_flt": (T.flat, HH_, ("#d8a040", "tegak", 5, "#b87a34")), "h_pmp": (T.L7.pomp, HH_, ("#f2b83a", "sapu", 5, "#e09a40")), "hd_mus": (HD("#8a8490", "#4c4854", "#c8c4d0", False), T.HDB, None), "hd_mu2": (HD("#6a4028", "#3a1e10", "#b07848", True), T.HDB, None)}
for w_, v in HANDS.items():
    for k in ("buka", "tunjuk", "jempol", "pegang"): L2["g_%s_%s" % (w_, k)] = ((lambda k=k, v=v: tangan(k, *v)), (0, 0, 300, 340), None)
    if w_ not in ("mak", "stp"): L2["g_" + w_] = ((lambda v=v: glove(v[0], v[1]).replace("#f4eee6", v[2] if len(v) > 2 else "#f4eee6").replace("#a89cb4", v[3] if len(v) > 2 else "#a89cb4")), (0, 0, 300, 260), None)
for w_, v in SHOES.items():
    if w_ not in ("mak", "stp"): L2["s_" + w_] = ((lambda v=v: boot(*v)), (0, 0, 300, 210), None)
L2["s_rob"] = (slipper, (0, 0, 300, 210), None)
def rambut(f, box, col, flow, seed=5, cat=None):
    """hair by the strand on a finished picture: long strokes that follow a flow, only on the hair colour"""
    import cv2, numpy as np
    im = cv2.imread(f, -1); r = np.random.default_rng(seed); h, w = im.shape[:2]; L = cv2.cvtColor(im[..., :3].astype(np.float32) / 255, cv2.COLOR_BGR2LAB); q = np.array([[[int(col[i:i + 2], 16) / 255 for i in (5, 3, 1)]]], np.float32); q = cv2.cvtColor(q, cv2.COLOR_BGR2LAB)[0, 0]
    m = (np.hypot(L[..., 1] - q[1], L[..., 2] - q[2]) < max(16, .42 * np.hypot(q[1], q[2]))) & (im[..., 3] > 230) & (L[..., 0] > 13); m = cv2.morphologyEx(m.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5))); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((19, 19))) * (L[..., 0] > 0) ; Lm = im[..., :3].max(-1); m = m & ((Lm > 52) | (cv2.morphologyEx(m, cv2.MORPH_ERODE, np.ones((25, 25))) > 0))
    ys, xs = np.nonzero(m); base = np.array([int((cat or col)[i:i + 2], 16) for i in (5, 3, 1)], np.float32); o = np.ones((h, w, 3), np.float32) * base * .62; cx, cy = (X - box[0]) * 2, (Y - box[1]) * 2
    def dr(x, y):
        a, b = x - cx, y - cy
        if flow == "tegak": return .10 * np.sin(x * .02), 1
        if flow == "turun": return .15 * np.sign(a), 1
        if flow == "sapu": return 1, .55 * (a / 640) - .25 + .1 * np.sin(y * .02)
        if flow == "naik": return -.4 * np.sign(a), 1
        if flow == "bob": u = min(1, abs(a) / 640); return np.sign(a) * (1 - u) + 1e-3, .12 + 1.6 * u ** 2
        d = np.hypot(a, b + 60) + 1; return a / d, (b + 60) / d
    n = int(len(xs) / 260)
    for i, k in enumerate(r.integers(0, len(xs), n)):
        x, y = float(xs[k]), float(ys[k]); P = [(x, y)]; w_ = r.normal() * .10
        for _ in range(int(r.integers(7, 18))): dx, dy = dr(x, y); l = np.hypot(dx, dy) + 1e-6; x += 12 * (dx / l + w_); y += 12 * (dy / l + w_); P.append((x, y))
        g = np.clip(1.15 - .5 * (P[0][0] - cx) / 900 - .45 * (P[0][1] - cy + 500) / 700, .55, 1.35); t = i / n; v = g * (r.uniform(.55, .85) if r.random() < .5 else r.uniform(.95, 1.35)) * (1.25 if t > .9 else 1); c = np.clip(base * v + (30 if t > .93 else 0), 0, 255); cv2.polylines(o, [np.round(np.array(P) * 8).astype(np.int32)], False, tuple(map(float, c)), int(r.uniform(4, 11) if t < .7 else r.uniform(3, 6)), cv2.LINE_AA, 3)
    M = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.3)[..., None]; im[..., :3] = np.clip(im[..., :3] * (1 - M) + o * M, 0, 255).astype(np.uint8); cv2.imwrite(f, im)
def one(nm):
    fn, (x, y, w, h), ang = L2[nm]; c = Canvas(w, h); c.d(DEFS); c.add('<g transform="translate(%g %g)"><g%s>%s</g></g>' % (-x, -y, ' filter="url(#hand)"' if nm[0] in "bh" else "", ART[nm])); f = HERE + "/art/" + nm + ".png"; c.png(f, 2)
    if isinstance(ang, tuple): rambut(f, (x, y), *ang); ang = None
    if nm[0] in "bh" and not nm.startswith("hd_"):
        import cv2
        a = cv2.imread(f, -1); poles(f, ang)
        if nm in ("b_cou", "b_co2"): b = cv2.imread(f, -1); q = (slice((1112 - y) * 2, (1180 - y) * 2), slice((434 - x) * 2, (576 - x) * 2)); b[q] = a[q]; cv2.imwrite(f, b)      # the name tag stays readable
    return nm
def lembar():
    from PIL import Image
    J = [("cou", "r_head", "h_cap", "happy"), ("co2", "hd_mus", "h_cab", "deadpan"), ("but", "r_head", "h_top", "smug"), ("rob", "r_head", "h_cur", "shock"), ("haw", "hd_mu2", "h_bal", "happy"), ("hop", "r_head", "h_bea", "awe"), ("tee", "r_head", "h_msb", "stern"), ("rv1", "r_head", "h_bob", "smug"), ("rv2", "r_head", "h_flt", "happy"), ("rv3", "r_head", "h_pmp", "smug")]; b = json.load(open(HERE + "/art/rig.json")); S = Image.new("RGB", (2400, 1640), "#8a7a62")
    for i, (w_, hd, ha, fc) in enumerate(J):
        im = Image.new("RGBA", (1200, 1900))
        for q in ("b_" + w_, hd, "r_f_" + fc, ha): x, y, w, h = b[q]; y += 160 + (40 if q.startswith("r_f") and fc in ("happy", "shock", "deadpan", "awe") else 0); z = Image.open(HERE + "/art/%s.png" % q).convert("RGBA").resize((w, h), 1); im.paste(z, (x, y), z)
        im = im.resize((430, 680), 1); S.paste(im, (i % 5 * 480, i // 5 * 700), im)
        for j, q in enumerate(("g_%s_buka" % w_, "g_%s_tunjuk" % w_, "s_" + w_)): z = Image.open(HERE + "/art/%s.png" % q).convert("RGBA"); z.thumbnail((110, 125)); S.paste(z, (i % 5 * 480 + 372, i // 5 * 700 + 260 + j * 130), z)
    for j, q in enumerate([a + "_" + k for a in ("g_mak", "g_stp", "g_co2") for k in ("buka", "tunjuk", "jempol", "pegang")]): z = Image.open(HERE + "/art/%s.png" % q).convert("RGBA"); z.thumbnail((190, 215)); S.paste(z, (10 + j * 198, 1415), z)
    S.save(HERE + "/dbg/tokoh2.jpg", quality=90)
if __name__ == "__main__":
    from multiprocessing.pool import ThreadPool
    n = [q for q in L2 if not sys.argv[1:] or any(q.startswith(a) for a in sys.argv[1:])]; ART = {k: L2[k][0]() for k in n}; print(len(list(ThreadPool(6).imap_unordered(one, n)))); p = HERE + "/art/rig.json"; b = json.load(open(p)); b.update({k: v[1] for k, v in L2.items()}); json.dump(b, open(p, "w")); lembar()
