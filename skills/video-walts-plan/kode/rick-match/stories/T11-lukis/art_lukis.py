"""painted-detail versions of the two workshop figures: hair by the strand, knitted and worn clothes, gloves, boots, soft painted light and shade.  python art_lukis.py"""
import os, sys, json, random, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import art_tv as T
from art_tv import *
HERE = os.path.dirname(os.path.abspath(__file__)); C_ = C; Rn = random.Random(11); op = lambda v: 'opacity="%g"' % v
def mixc(a, b, u): p = lambda c: [int(c[i:i + 2], 16) for i in (1, 3, 5)]; return "#%02x%02x%02x" % tuple(int(x + (y - x) * u) for x, y in zip(p(a), p(b)))
def fold(d, w=26, o=.34): return path(d, stroke="#1c0c14", w=w, extra='opacity="%g" filter="url(#soft5)"' % o) + path(d, stroke="#1c0c14", w=5, extra=op(.55))
def glow(d, w=20, o=.32, c="#fff2d8"): return path(d, stroke=c, w=w, extra='opacity="%g" filter="url(#soft5)"' % o)
def patchy(n, box, cols, r=(30, 90), o=.16): return "".join(circ(Rn.uniform(box[0], box[2]), Rn.uniform(box[1], box[3]), Rn.uniform(*r), Rn.choice(cols), ry=Rn.uniform(*r), extra='opacity="%g" filter="url(#soft)"' % o) for _ in range(n))
# ------------------------------------------------------------------ clothes
def maker():
    knit = rect(320, 850, 580, 780, "#22857e")
    for i in range(15):      # knitted ribs, each stitch a little v
        x = 384 + i * 31
        knit += path("M%g 860 V1620" % (x + 15), stroke="#0e4a4a", w=7, extra=op(.75))
        for j in range(34): y = 876 + j * 22; knit += path("M%g %g l11 12 l11 -12" % (x - 11, y), stroke=Rn.choice(("#46b0a4", "#38a094", "#5cc4b4", "#2c9088")), w=7) + path("M%g %g l11 12 l11 -12" % (x - 11, y + 9), stroke="#125a58", w=3, extra=op(.8))
    s = knit + path("M506 862 Q603 962 700 862 L716 898 Q603 1008 490 898Z", "#1a6e68", w=11) + "".join(path("M%g %g l%g 34" % (510 + i * 16, 884 + 46 * math.sin(math.pi * (i + .5) / 12), (i - 5.5) * -1.2), stroke="#7ad2c2", w=4, extra=op(.8)) for i in range(12))
    lt = "M500 1070 H706 L724 1230 L772 1290 V1620 H434 V1290 L482 1230Z"
    s += path("M492 880 L520 1086 M714 880 L686 1086", w=42) + path("M492 880 L520 1086 M714 880 L686 1086", stroke="#7c4a24", w=25) + path("M488 884 L515 1080 M710 884 L682 1080", stroke="#c88a50", w=5, extra='stroke-dasharray="14 9"')
    s += path(lt, "#9a5e30", w=0) + clipg("lth", lt, patchy(26, (430, 1070, 780, 1620), ("#5c3014", "#c68a50", "#6e3c1c", "#d8a068"), (26, 80), .36) + "".join(path("M%g %g q%g %g %g %g" % ((lambda x, y: (x, y, Rn.uniform(-10, 20), Rn.uniform(4, 16), Rn.uniform(16, 70), Rn.uniform(-8, 24)))(Rn.uniform(436, 740), Rn.uniform(1080, 1600))), stroke=Rn.choice(("#5a2e12", "#d29a60", "#6c3a18")), w=Rn.uniform(2, 5), extra=op(.6)) for _ in range(46))
        + fold("M470 1236 Q520 1290 500 1420") + fold("M740 1240 Q700 1300 716 1400") + fold("M560 1600 Q580 1540 548 1490") + glow("M530 1100 Q520 1200 470 1300 V1600", 26, .42) + circ(690, 1548, 34, "#e8d8b0", ry=20, extra=op(.55)) + circ(646, 1580, 14, "#e8d8b0", extra=op(.5)) + circ(480, 1500, 20, "#3a86a8", ry=13, extra=op(.6)))
    s += path(lt, w=13) + path("M514 1088 H692 M712 1238 L756 1298 M494 1238 L450 1298 M450 1304 V1610 M756 1304 V1610", stroke="#f0c890", w=5, extra='stroke-dasharray="15 10"')
    pk = "M508 1336 H698 V1456 Q603 1500 508 1456Z"
    s += path("M560 1350 L540 1232 l22 -8 l24 122Z", "#e8b43c", w=8) + path("M540 1232 l6 -22 l16 14Z", "#f4dcb0", w=6) + path("M640 1360 V1250 q-28 -10 -24 -48 l15 21 h18 l15 -21 q6 38 -24 48 V1360", "#b8c0c8", w=9) + path("M634 1350 V1256", stroke="#f4f8fc", w=5)
    s += path(pk, "#86502a", w=11) + clipg("pkt", pk, patchy(7, (508, 1336, 698, 1490), ("#5c3014", "#b87c48"), (20, 50), .4) + path("M508 1346 H698", stroke="#4a240e", w=16, extra=op(.55))) + path("M522 1366 H684 M522 1366 V1448 Q603 1482 684 1448 V1366", stroke="#f0c890", w=4.5, extra='stroke-dasharray="12 9"')
    s += "".join(circ(x, 1102, 14, "url(#goldb)", 6) + circ(x - 4, 1097, 4, "#fffbe0") for x in (524, 682))
    return torso("bmak", g("teals"), s)
def striper():
    s = rect(320, 850, 580, 780, "#e4b03a") + patchy(16, (330, 860, 880, 1600), ("#a06a10", "#ffe08a"), (40, 100), .30)
    for y in range(1000, 1640, 74):      # stripes bend round the belly and break at the folds
        s += path("M322 %g Q470 %g 603 %g T890 %g V%g Q730 %g 603 %g T322 %gZ" % (y - 10, y + 26, y + 20, y - 8, y + 26, y + 60, y + 56, y + 26), "#2c3a68") + "".join(path("M%g %g h%g" % (Rn.uniform(340, 820), y + Rn.uniform(8, 46), Rn.uniform(20, 80)), stroke=Rn.choice(("#4c5e98", "#1a2446")), w=4, extra=op(.7)) for _ in range(9))
    s += "".join(path("M%g %g v%g" % (Rn.uniform(340, 860), Rn.uniform(960, 1560), Rn.uniform(14, 40)), stroke=Rn.choice(("#fff0b0", "#7a4c08")), w=2.6, extra=op(.42)) for _ in range(220))
    s += fold("M452 1050 Q500 1130 470 1240") + fold("M752 1040 Q706 1150 738 1270") + fold("M640 1300 Q600 1390 646 1500") + fold("M480 1480 Q540 1510 610 1500", 20) + glow("M500 1080 Q470 1240 500 1420", 34, .34) + glow("M690 1320 Q670 1420 700 1500", 24, .26)
    s += path("M380 1546 Q603 1590 830 1546 V1640 H380Z", "#3e4a5c", w=11) + "".join(path("M%g 1560 v60" % x, stroke="#7888a0", w=4, extra=op(.6)) for x in range(400, 830, 22))
    kn = lambda x0, x1, f, c, n=26: "".join(path("M%g %g q8 12 16 0" % (lambda u: (x0 + (x1 - x0) * u, f(u) + Rn.uniform(-26, 26)))(Rn.random()), stroke=Rn.choice(c), w=4.5, extra=op(.8)) for _ in range(n))
    tail = "M640 1010 L700 1004 L748 1236 L664 1258 L604 1040Z"; s += path(tail, "#b8322e", w=12) + clipg("tl", tail, "".join(path("M%g %g l96 -20" % (596 + i * 9.4, 1052 + i * 34), stroke=("#e8d4a8", "#8c2020")[i % 2], w=11) for i in range(7)) + path("M690 1010 L744 1240", stroke="#5a1014", w=26, extra=op(.35))) + "".join(path("M%g %g l%g 40" % (670 + i * 13, 1258 - i * 3.4, Rn.uniform(-4, 8)), w=9) + path("M%g %g l%g 38" % (670 + i * 13, 1258 - i * 3.4, Rn.uniform(-4, 8)), stroke="#d85048", w=4.5) for i in range(7))
    sc = "M448 890 Q603 1010 758 890 L782 962 Q603 1112 424 962Z"; s += path(sc, "#c43a34", w=13) + clipg("sc", sc, "".join(path("M%g %g q%g 40 %g 96" % (452 + i * 31, 890 + 58 * math.sin(math.pi * i / 10), (i - 5) * -3, (i - 5) * -4), stroke="#7c1a1c", w=8, extra=op(.7)) + path("M%g %g q%g 40 %g 90" % (463 + i * 31, 896 + 58 * math.sin(math.pi * i / 10), (i - 5) * -3, (i - 5) * -4), stroke="#ee7a6a", w=6, extra=op(.75)) for i in range(11)) + path("M430 966 Q603 1112 776 966", stroke="#4c0c10", w=26, extra=op(.4))) + path("M604 1010 q44 -16 66 14 q-6 40 -50 36 q-28 -18 -16 -50Z", "#cc443c", w=11)
    return torso("bstp", g("mustard" if 0 else "sunny"), s)
# ------------------------------------------------------------------ hair
def strands(n, f, cols, w=(3, 9), o=(.5, .95)):
    r = ""
    for _ in range(n): u, l = Rn.random(), Rn.uniform(.35, 1); a = Rn.uniform(0, 1 - l); P = f(u, Rn.uniform(-9, 9)); q = lambda t: tuple((1 - t) ** 2 * p0 + 2 * t * (1 - t) * p1 + t * t * p2 for p0, p1, p2 in zip(*P)); r += path(smooth([q(a + l * k / 5) for k in range(6)], False), stroke=Rn.choice(cols), w=Rn.uniform(*w), extra=op(Rn.uniform(*o)))
    return r
def ging():
    d = smooth([(X - 322, Y - 10), (X - 372, Y - 150), (X - 350, Y - 280), (X - 250, Y - 390), (X - 90, Y - 470), (X + 60, Y - 508), (X + 128, Y - 556), (X + 158, Y - 506), (X + 236, Y - 520), (X + 250, Y - 482), (X + 350, Y - 440), (X + 372, Y - 350), (X + 330, Y - 300), (X + 368, Y - 170), (X + 322, Y - 10), (X + 286, Y - 150), (X + 150, Y - 226), (X - 40, Y - 200), (X - 200, Y - 210), (X - 284, Y - 130)], k=.15)
    def f(u, j): i = -1.4 + 6.2 * u; return (X - 290 + i * 84 + j, Y - 170 - i * 6), (X - 200 + i * 96 + j, Y - 420 - i * 10), (X + 40 + i * 76 + j, Y - 480 + i * 30 + j)
    def f2(u, j): return (X + 40 + 150 * u + j, Y - 230 + 30 * u), (X + 120 + 190 * u + j, Y - 400 + 80 * u), (X + 60 + 340 * u + j, Y - 590 + 240 * u + j)
    def f3(u, j): return (X + 296 + 40 * u + j * .4, Y - 20), (X + 300 + 56 * u + j * .4, Y - 150), (X + 214 + 150 * u + j, Y - 280 - 30 * u)
    def f4(u, j): return (X - 330 + 34 * u + j * .4, Y - 20), (X - 380 + 70 * u + j * .4, Y - 170), (X - 330 + 90 * u + j, Y - 330)
    lk = "".join(path("M%g %g Q%g %g %g %g" % sum(f(u, 0), ()), stroke="#5a240c", w=12) + path("M%g %g Q%g %g %g %g" % sum(f(u + .02, 0), ()), stroke="#f0a868", w=7, extra=op(.8)) for u in (.14, .30, .46, .62, .80))
    sd = "".join(path("M%g %g q%g -90 %g -170" % (X + q * 318, Y - 20, q * 40, q * 14), stroke=c, w=6, extra=op(.8)) for q in (-1, 1) for c in ("#7a3414", "#e09050"))
    return cap(d, "#b45e2c", strands(150, f, ("#7e3816", "#8e4420", "#69290e"), (4, 11)) + strands(120, f, ("#d88848", "#e89c5c", "#c87438"), (3, 8)) + strands(26, f, ("#ffd09a", "#ffc488"), (3, 6), (.6, .9)) + "".join(strands(n, q, ("#7e3816", "#69290e", "#d88848", "#c87438", "#e89c5c", "#96481e"), (4, 10)) for q, n in ((f2, 130), (f3, 60), (f4, 60))) + lk + sd + circ(X, Y - 196, 330, "#3a1408", ry=52, extra='opacity=".5" filter="url(#soft30)"'), "gin")
def blush(): return "".join(circ(X - 36 + q * 176, Y + 86, 62, "#f08a80", ry=42, extra='opacity=".42" filter="url(#soft)"') for q in (-1, 1)) + "".join(circ(X - 36 + q * 176 + Rn.uniform(-44, 44), Y + 84 + Rn.uniform(-22, 22), 4.5, "#c8604c", extra=op(.55)) for q in (-1, 1) for _ in range(5))
def facesh():
    d = smooth(C_.head_pts(X, Y)); return clipg("fsh", d, path("M%g %g C%g %g %g %g %g %g" % (X + 300, Y - 170, X + 330, Y + 130, X + 160, Y + 280, X - 130, Y + 290), stroke="#8478a8", w=120, extra='opacity=".42" filter="url(#soft30)"') + circ(X, Y - 236, 330, "#6a5a80", ry=70, extra='opacity=".50" filter="url(#soft30)"') + circ(X - 150, Y - 40, 130, "#fff6e4", extra='opacity=".6" filter="url(#soft30)"') + blush()) + path(d, w=LW)
def beardh():
    d = smooth([(X - 312, Y - 10), (X - 292, Y + 90), (X - 236, Y + 150), (X - 150, Y + 178), (X - 36, Y + 184), (X + 90, Y + 178), (X + 210, Y + 150), (X + 288, Y + 90), (X + 312, Y - 10), (X + 334, Y + 110), (X + 300, Y + 226), (X + 238, Y + 270), (X + 206, Y + 322), (X + 150, Y + 326), (X + 92, Y + 378), (X + 34, Y + 362), (X - 26, Y + 398), (X - 78, Y + 360), (X - 146, Y + 368), (X - 184, Y + 316), (X - 246, Y + 304), (X - 290, Y + 236), (X - 336, Y + 100)])
    def f(u, j): a = -320 + 640 * u; y = Y + 172 - 170 * abs(u * 2 - 1) ** 2.2; return (X - 6 + a + j, y - 20), (X - 6 + a * 1.10 + j, y + 90), (X - 6 + a * .80 + 1.5 * j, y + 220 - 40 * abs(u * 2 - 1))
    sd = lambda q: (lambda u, j: ((X + q * (312 + 6 * u) + j * .4, Y - 10 + 150 * u * 0), (X + q * (326 - 40 * u) + j, Y + 120 + 40 * u), (X + q * (300 - 150 * u) + j, Y + 230 + 130 * u)))
    return C_.head() + facesh() + path(d, "#b45e2c", w=19) + clipg("brd", d, strands(130, f, ("#7e3816", "#8e4420", "#69290e"), (4, 11)) + strands(110, f, ("#d88848", "#e89c5c", "#c87438"), (3, 8)) + strands(26, f, ("#ffd09a", "#ffc488"), (3, 6)) + "".join(strands(75, sd(q), ("#7e3816", "#69290e", "#d88848", "#c87438", "#e89c5c", "#96481e"), (4, 10)) for q in (-1, 1)) + path("M%g %g Q%g %g %g %g" % (X - 280, Y + 110, X, Y + 220, X + 280, Y + 110), stroke="#4a1c0a", w=30, extra='opacity=".45" filter="url(#soft5)"')) + path(d, w=19)
def rhead(): return C_.head() + facesh()
def afro():
    P = [(X - 330, Y + 10), (X - 420, Y - 110), (X - 400, Y - 300), (X - 260, Y - 420), (X - 60, Y - 450), (X + 140, Y - 445), (X + 330, Y - 370), (X + 420, Y - 220), (X + 400, Y - 70), (X + 326, Y + 10)]; Q = []
    for (a, b), (c, e) in zip(P, P[1:]):      # bumpy outline of curls
        n = 4
        for k in range(n): u = k / n; x, y = a + (c - a) * u, b + (e - b) * u; h = math.hypot(x - X, y - Y + 150); r = 1 + (.045 if k % 2 else 0) + .03 * math.sin(math.pi * u); Q.append((X + (x - X) * r, Y - 150 + (y - Y + 150) * r))
    d = smooth(Q + [(X + 326, Y + 10), (X + 270, Y - 120), (X + 100, Y - 180), (X - 130, Y - 176), (X - 270, Y - 110)]); s = ""
    for k in range(760):
        x, y = X + Rn.uniform(-430, 430), Y + Rn.uniform(-480, 10); r = Rn.uniform(13, 27); li = max(0, min(1, .5 - (x - X) / 1300 - (y - Y + 260) / 520 + Rn.uniform(-.22, .22))); c = mixc("#21100a", "#8c5832", li) if k % 6 else mixc("#4a2a18", "#c48c58", li); a = Rn.uniform(0, 6.28); e = a + Rn.uniform(3.2, 5.0)
        s += path("M%.1f %.1f A%.1f %.1f 0 1 1 %.1f %.1f" % (x + r * math.cos(a), y + r * math.sin(a), r, r, x + r * math.cos(e), y + r * math.sin(e)), stroke=c, w=Rn.uniform(5, 9), extra=op(.95))
    pc = path("M%g %g l150 -78 l12 24 l-150 78 l-26 4Z" % (X + 236, Y - 60), "#e8b43c", w=9) + path("M%g %g l22 -12 l12 24 l-22 12Z" % (X + 386, Y - 138), "#e07a70", w=8)
    return cap(d, "#34190e", s + circ(X, Y - 150, 320, "#0c0402", ry=60, extra='opacity=".5" filter="url(#soft30)"'), "afr") + pc + T.glassesr("#cfe8f4")
# ------------------------------------------------------------------ hands and boots (the arm comes from above)
def glove(cuff, cl, lea=False):
    a, b, h = ("#c89048", "#7c4a1c", "#ecc484") if lea else ("#f4eee6", "#a89cb4", "#ffffff"); s = path("M96 40 H204 L212 96 H88Z", cuff, w=13) + "".join(path("M%g 46 V92" % x, stroke=cl, w=5, extra=op(.8)) for x in range(110, 200, 17))
    p = smooth([(92, 104), (74, 150), (78, 196), (102, 220), (128, 214), (150, 226), (174, 216), (200, 218), (224, 190), (224, 146), (208, 104), (150, 92)]); s += path(p, a, w=14) + clipg("gl", p, path("M236 110 Q240 230 110 236", stroke=b, w=44, extra='opacity=".6" filter="url(#soft5)"') + circ(116, 136, 24, h, extra='opacity=".8" filter="url(#soft5)"')) + path("M124 212 V176 M152 222 V180 M182 216 V176", w=9) + path("M112 122 H190", stroke=b, w=5, extra=op(.8))
    return s + path(smooth([(82, 118), (50, 138), (42, 174), (62, 190), (88, 176), (104, 150)]), a, w=13)
def boot(c, d_, l, lace):
    p = smooth([(80, 20), (150, 20), (156, 88), (196, 108), (246, 122), (262, 156), (256, 170), (72, 170), (70, 100)], k=.13); s = path(p, c, w=13) + clipg("bt", p, path("M70 160 Q170 130 262 170", stroke=d_, w=46, extra='opacity=".6" filter="url(#soft5)"') + path("M94 30 V120", stroke=l, w=16, extra='opacity=".6" filter="url(#soft5)"') + circ(222, 132, 16, l, ry=8, extra=op(.7)) + path("M196 108 Q186 140 204 170", stroke=d_, w=7) + "".join(circ(Rn.uniform(80, 250), Rn.uniform(100, 165), Rn.uniform(3, 8), d_, extra=op(.35)) for _ in range(16)))
    return s + "".join(path("M112 %g L160 %g M160 %g L112 %g" % (y, y + 16, y, y + 16), stroke=lace, w=6) for y in (40, 62, 84)) + path("M62 170 H264 V186 Q264 192 256 192 H70 Q62 192 62 186Z", "#3a2a22", w=11) + path("M74 178 H252", stroke="#8a7060", w=5)
LK = {"b_mak": (maker, BX, 82), "h_gin": (ging, HH_, None), "hd_brd": (beardh, (190, 300, 820, 790), None), "b_stp": (striper, BX, 84), "h_afr": (afro, HH_, None), "r_head": (rhead, (230, 300, 740, 700), None), "g_mak": (lambda: glove("#1a6e68", "#6cc8b8", True), (0, 0, 300, 260), None), "g_stp": (lambda: glove("#e4b03a", "#8a5c10"), (0, 0, 300, 260), None), "s_mak": (lambda: boot("#8a5430", "#4a2410", "#d09a64", "#f0d8a8"), (0, 0, 300, 210), None), "s_stp": (lambda: boot("#b83a30", "#641418", "#f08a78", "#fff6e8"), (0, 0, 300, 210), None)}
def poles(f, ang):
    """brush work and soft form shading on a finished picture; ink lines stay"""
    import cv2, numpy as np
    from lukis_tex import N as _
    im = cv2.imread(f, -1).astype(np.float32); r = np.random.default_rng(3); h, w = im.shape[:2]; a = im[..., 3] / 255; c = im[..., :3].copy(); L = c.mean(-1); ink = L < 58; fill = cv2.erode(((a > .9) & ~ink).astype(np.uint8), np.ones((5, 5))) > 0; o = c.copy()
    if ang is not None:
        for n, l, t, j in ((2600, 60, 11, .06), (3600, 34, 5, .09)):
            for y, x in zip(r.integers(0, h, n), r.integers(0, w, n)):
                if fill[y, x]: k = np.radians(ang + 14 * r.normal()); d = np.array([np.cos(k), np.sin(k)]) * l * r.uniform(.4, 1); p = np.round(np.array([(x, y) - d / 2, (x, y) + d / 2]) * 8).astype(int); cv2.line(o, tuple(map(int, p[0])), tuple(map(int, p[1])), tuple(float(v) for v in np.clip(c[y, x] * (1 + j * r.normal()) + 5 * r.normal() * np.array([-1, .2, 1]), 0, 255)), max(1, int(t * r.uniform(.6, 1.3))), cv2.LINE_AA, 3)
        m = cv2.GaussianBlur(fill.astype(np.float32), (0, 0), 2)[..., None]; c = c * (1 - .55 * m) + o * .55 * m
    g = cv2.GaussianBlur(a, (0, 0), w * .055); gx, gy = cv2.Sobel(g, 5, 1, 0, 3) * w * .05, cv2.Sobel(g, 5, 0, 1, 3) * w * .05; s = np.clip(.75 * gx + .65 * gy, -1, 1)[..., None]; k = .34 if ang is not None else .24; c = np.where(s > 0, c * (1 + k * s * 1.2) + 26 * s * np.array([.5, .8, 1]), c * (1 + 1.25 * k * s) - 0); keep = (L < 40)[..., None]; im[..., :3] = np.where(keep, im[..., :3], np.clip(c, 0, 255)); cv2.imwrite(f, im.astype(np.uint8))
def one(nm):
    fn, (x, y, w, h), ang = LK[nm]; c = Canvas(w, h); c.d(DEFS); c.add('<g transform="translate(%g %g)"><g%s>%s</g></g>' % (-x, -y, ' filter="url(#hand)"' if nm[0] in "bhr" else "", ART[nm])); f = HERE + "/art/" + nm + ".png"; c.png(f, 2)
    if nm[0] in "bh" and nm != "hd_brd": poles(f, ang)
    return nm
if __name__ == "__main__":
    from multiprocessing.pool import ThreadPool
    from PIL import Image
    n = sys.argv[1:] or list(LK); ART = {k: LK[k][0]() for k in n}; print(list(ThreadPool(5).imap_unordered(one, n))); p = HERE + "/art/rig.json"; b = json.load(open(p)); b.update({k: v[1] for k, v in LK.items()}); json.dump(b, open(p, "w")); S = Image.new("RGB", (2100, 1300), "#8a7a62")
    for i, (bd, hd, ha, fc, gl, bt) in enumerate((("b_mak", "hd_brd", "h_gin", "smug", "g_mak", "s_mak"), ("b_stp", "r_head", "h_afr", "deadpan", "g_stp", "s_stp"))):
        im = Image.new("RGBA", (1200, 1800))
        for q in (bd, hd, "r_f_" + fc, ha): x, y, w, h = b[q]; z = Image.open(HERE + "/art/%s.png" % q).convert("RGBA").resize((w, h), 1); im.paste(z, (x, y + 60), z)
        im = im.resize((866, 1300), 1); S.paste(im, (i * 860, 0), im)
        for j, q in enumerate((gl, bt)): z = Image.open(HERE + "/art/%s.png" % q).convert("RGBA").resize((300, 260 if j == 0 else 210), 1); S.paste(z, (1780, 40 + i * 600 + j * 280), z)
    S.save(HERE + "/dbg/tokoh.jpg", quality=90)
