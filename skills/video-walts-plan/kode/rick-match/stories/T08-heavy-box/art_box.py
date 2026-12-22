"""T08 art: new cast (bodies, hats, heads), held things and flat pictures for the 3D sets. python art_box.py [name ...]
Drawing helpers come from T07/art_lotto.py; every body, hat and colour below is new for this story."""
import os, sys, json, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, HERE + "/../T07-every-ticket", HERE + "/../../kit3", HERE + "/../T06-xerxes-tree"]
import art_lotto as L7, art_cast as C
from art_lotto import torso, cloth, cap, clipg, shine, txt, hair_part, CX, LW, X, Y, COL
from svgkit import *
HERE = os.path.dirname(os.path.abspath(__file__)); R = random.Random(5)
COL2 = dict(tail=("#0a0a16", "#4a4a68", "#26263c", "#1a1a2c"), gvest=("#7a4a08", "#ffe48a", "#f0b93a", "#d0942a"), burw=("#8a7c6c", "#fffaf0", "#f0e6d2", "#dccdb2"), burr=("#4a0a14", "#e04a4a", "#b02430", "#8e1a28"), burg=("#0c3424", "#4aa87a", "#247a54", "#1a6044"), burb=("#0e2a52", "#5a90d0", "#2c60a4", "#204c88"), burs=("#5a3810", "#f0c078", "#cc9448", "#b07a34"),
            tealv=("#063a3c", "#3ac0b4", "#128a84", "#0c706c"), sold=("#101c48", "#5a78c8", "#2c4690", "#223874"), plum=("#321436", "#a868ac", "#743a7c", "#5c2c64"), rose=("#6a2038", "#ffb0bc", "#e87c90", "#c86078"), sky=("#1c4a66", "#a4dcf0", "#62b0d0", "#4894b6"), olive=("#2c3010", "#a8ac5c", "#767c34", "#5e6428"), shirt=("#8a86a0", "#ffffff", "#f2f0f6", "#dcd8e6"), kid=("#7a4a04", "#ffe070", "#f6bc2c", "#dc9c1c"), rust=("#4c1c0c", "#e08a50", "#b4582c", "#944420"))
g = lambda c: "url(#%s)" % c
GO = "url(#gold)"


# ------------------------------------------------------------------ bodies
def tails():
    """the magician: midnight tailcoat, gold waistcoat, white bow, red lining"""
    s = path("M500 870 L603 1200 L706 870Z", "#fffdfb", w=12) + path("M470 1010 L603 1180 L736 1010 V1480 H470Z", g("gvest"), w=13) + "".join(circ(603, 1240 + i * 72, 13, "#8a5418", 6) for i in range(3)) + path("M603 1180 V1480", w=9)
    s += "".join(path("M%g %g q14 16 0 32 q-14 -16 0 -32" % (520 + i * 56 + (28 if j % 2 else 0), 1230 + j * 70), "#b87818") for i in range(4) for j in range(4))
    s += path("M603 986 l-96 -52 v104Z M603 986 l96 -52 v104Z", "#fffdfb", w=12) + circ(603, 986, 22, "#fffdfb", 11)
    s += path("M430 840 L520 866 L570 1150 L548 1560 H380 V900Z M776 840 L686 866 L636 1150 L658 1560 H830 V900Z", g("tail"), w=13) + path("M520 866 L470 1010 L520 1040 L570 1170 M686 866 L736 1010 L686 1040 L636 1170", stroke="#c42c3c", w=16) + path("M520 866 L470 1010 L520 1040 L570 1170 M686 866 L736 1010 L686 1040 L636 1170", w=5)
    s += path("M692 1090 l46 -16 l10 42 l-50 14Z", "#e8303c", w=9) + path("M548 1560 L560 1440 M658 1560 L646 1440", w=10) + rect(380, 1500, 460, 110, "#1c1c30") + path("M380 1500 H840", w=12)
    return torso("bmag", g("tail"), s)


BS = (270, 820, 680, 820)
def strong():
    """the strong man: huge shoulders, open embroidered waistcoat, wide red sash"""
    d = smooth([(436, 900), (603, 872), (770, 900), (862, 990), (872, 1130), (812, 1310), (792, 1500), (720, 1566), (603, 1580), (486, 1566), (414, 1500), (394, 1310), (334, 1130), (344, 990)])
    s = path("M520 860 Q603 1010 686 860Z", "#fff", w=12) + path("M603 1040 V1330", stroke="#b8a8c0", w=8) + path("M470 1150 q66 50 133 6 q66 44 133 -6", stroke="#b8a8c0", w=9) + path("M540 1250 h126", stroke="#b8a8c0", w=7)
    s += path("M300 860 H520 Q500 1040 560 1180 L540 1400 H300Z M906 860 H686 Q706 1040 646 1180 L666 1400 H906Z", g("tealv"), w=13)
    for sg in (-1, 1):
        s += path("M%g 866 Q%g 1040 %g 1176 L%g 1380" % (603 + sg * 100, 603 + sg * 122, 603 + sg * 62, 603 + sg * 84), stroke="#ffd25a", w=16) + "".join(path("M%g %g q%g -34 %g 0 q%g 34 %g 0" % (603 + sg * 168, 1010 + i * 92, sg * 24, sg * 48, -sg * 24, -sg * 48), stroke="#ffd25a", w=10) for i in range(4)) + "".join(circ(603 + sg * 144, 1056 + i * 92, 9, "#ffd25a") for i in range(3))
    s += path("M330 1370 Q603 1430 880 1370 V1500 Q603 1556 330 1500Z", g("burr"), w=13) + "".join(path("M330 %g Q603 %g 880 %g" % (k, k + 56, k), stroke="#7a1420", w=8) for k in (1402, 1440, 1476)) + path("M680 1450 l70 10 l-10 180 l-80 -10Z", g("burr"), w=12) + rect(300, 1510, 620, 110, "#e8dcc4") + path("M300 1516 Q603 1568 900 1516", w=12)
    id_ = "bstr"; return path(d, "#fdf8ee", w=LW) + clipg(id_, d, s + path(d, "url(#robe_d)", extra='opacity=".45"') + path("M372 1000 Q352 1120 384 1240", stroke="#fff", w=11, extra='opacity=".45"')) + path(d, w=LW)


BB = (290, 820, 640, 960)
def burnous(c, trim="#f6c94a", inner="#fff6e2", sash=None, medal=False):
    """long wool cloak, tied at the neck, hanging to the shins"""
    d = smooth([(470, 890), (603, 868), (736, 890), (806, 1030), (838, 1330), (862, 1660), (770, 1716), (603, 1732), (436, 1716), (344, 1660), (368, 1330), (400, 1030)])
    s = path("M560 860 L500 1730 H706 L646 860Z", inner, w=12) + "".join(path("M%g 1010 L%g 1730" % (603 + i * 14, 603 + i * 30), stroke="#b8a68c", w=8) for i in (-1, 1))
    if sash: s += path("M480 1300 H726 V1390 H480Z", sash, w=12) + path("M490 1344 H716", stroke="#fff", w=7, extra='opacity=".4"')
    s += path("M300 840 H566 Q560 1200 504 1740 H300Z M906 840 H640 Q646 1200 702 1740 H906Z", g(c), w=13) + path("M566 850 Q560 1200 504 1740 M640 850 Q646 1200 702 1740", stroke=trim, w=15) + path("M552 850 Q546 1200 488 1740 M654 850 Q660 1200 718 1740", w=6)
    for q in (-1, 1): s += "".join(path("M%g %g Q%g %g %g 1720" % (603 + q * (120 + i * 52), 980 + i * 60, 603 + q * (150 + i * 50), 1350, 603 + q * (150 + i * 48)), w=9, extra='opacity=".38"') for i in range(3))
    s += circ(603, 946, 26, GO, 11) + path("M590 970 l-20 70 M616 970 l20 70", stroke=trim, w=11)
    if medal: s += circ(470, 1130, 28, GO, 9) + path("M456 1070 h28 v34 h-28Z", "#c42c3c", w=8)
    id_ = "bn" + c + trim[1:]; return path(d, g(c), w=LW) + clipg(id_, d, s + path(d, "url(#robe_d)", extra='opacity=".42"')) + path(d, w=LW)


def soldier():
    s = path("M520 880 Q603 960 686 880 V860 H520Z", "#c42c3c", w=11) + path("M603 950 V1500", w=12) + "".join(circ(603 + q * 46, 1030 + i * 84, 14, "url(#goldb)", 6) for i in range(5) for q in (-1, 1))
    s += path("M420 900 L800 1420 M790 900 L400 1420", w=62) + path("M420 900 L800 1420 M790 900 L400 1420", stroke="#fffaf0", w=40) + rect(370, 1404, 480, 66, "#fffaf0", 12) + rect(556, 1392, 96, 90, GO, 11, 8) + rect(380, 1476, 460, 140, "#c42c3c") + path("M380 1480 H840", w=12)
    e = "".join(path(smooth([(603 + q * 110, 890), (603 + q * 190, 900), (603 + q * 224, 970), (603 + q * 130, 968)]), "#c42c3c", w=14) + "".join(path("M%g 966 v34" % (603 + q * (142 + i * 20)), stroke="#f6c94a", w=11) for i in range(4)) for q in (-1, 1)); return torso("bsol", g("sold"), s) + e


def marshal():
    s = path("M510 870 L603 960 L696 870Z", "#20202a", w=11) + path("M603 950 V1560", w=12) + "".join(circ(603 + q * 60, 1010 + i * 92, 15, "url(#goldb)", 6) for i in range(6) for q in (-1, 1)) + "".join(path("M%g %g H%g" % (543, 1010 + i * 92, 663), stroke="#f6c94a", w=9) for i in range(6))
    s += path("M430 880 L800 1400 L800 1480 L400 930Z", "#c8202c", w=12) + path("M420 910 L800 1440", stroke="#f6c94a", w=8) + circ(720, 1120, 40, GO, 10) + circ(720, 1120, 18, "#2c60a4", 5) + circ(700, 1030, 24, "#fff", 8) + rect(380, 1470, 460, 56, GO, 11) + rect(380, 1526, 460, 90, "#fffaf0")
    e = "".join(path(smooth([(603 + q * 100, 880), (603 + q * 200, 884), (603 + q * 246, 968), (603 + q * 130, 976)]), GO, w=14) + "".join(path("M%g 974 v52" % (603 + q * (140 + i * 22)), stroke="#e0a634", w=14) for i in range(5)) for q in (-1, 1)); return torso("bgov", g("navy"), s) + e


def worker():
    s = path("M520 872 L603 980 L686 872Z", "#ece0f0", w=11) + path("M603 980 V1400", stroke="#b8a8c0", w=8) + "".join(path("M%g 870 L%g 1440" % (a, b), w=46) + path("M%g 870 L%g 1440" % (a, b), stroke="#8a4e2c", w=24) for a, b in ((492, 516), (714, 690))) + rect(380, 1430, 460, 190, "#5a5040") + path("M380 1430 H840", w=13) + "".join(circ(x, 1446, 12, "url(#goldb)", 6) for x in (516, 690)) + path("M440 1150 l40 30 l-30 34 M740 1260 l-34 16", stroke="#8a7c90", w=7)
    return torso("bast", g("shirt"), s)


def tunic(c, sash, trim="#fff6e2"):
    s = path("M520 870 Q603 940 686 870 M603 930 V1200", w=11) + path("M540 880 Q603 960 666 880 M603 930 V1200", stroke=trim, w=20) + path("M603 930 V1200", w=6) + path("M360 1330 H860 V1410 H360Z", sash, w=12) + "".join(path("M%g 1420 L%g 1590" % (x, x + (x - 603) * .12), w=8, extra='opacity=".4"') for x in (470, 550, 660, 740)); return torso("bk" + c, g(c), s)


def coat(c, tie, vest, flower=None):
    """city gentleman at home"""
    s = path("M500 870 L603 1230 L706 870Z", "#fffdfb", w=12) + path("M486 1060 L603 1200 L720 1060 V1470 H486Z", vest, w=12) + "".join(circ(603, 1260 + i * 66, 11, "url(#goldb)", 5) for i in range(3)) + path("M603 960 q-70 -50 -84 10 q40 50 84 10 q44 40 84 -10 q-14 -60 -84 -10 M590 990 l-30 100 l40 20 l40 -20 l-26 -100Z", tie, w=11)
    s += path("M494 872 L440 1010 L520 1040 L560 1280 L540 1560 H380 V900Z M712 872 L766 1010 L686 1040 L646 1280 L666 1560 H830 V900Z", g(c), w=13) + (circ(470, 1090, 26, flower, 9) + circ(470, 1090, 9, "#ffe27a") if flower else "") + rect(380, 1500, 460, 110, "#3a3448") + path("M380 1500 H840", w=12); return torso("bc" + c, g(c), s)


def gown(c, lace="#fff6f2"):
    d = smooth([(490, 900), (603, 880), (716, 900), (770, 1010), (736, 1250), (810, 1420), (900, 1700), (760, 1760), (603, 1772), (446, 1760), (306, 1700), (396, 1420), (470, 1250), (436, 1010)])
    s = path("M440 880 Q603 1100 766 880 L790 960 Q603 1200 416 960Z", lace, w=12) + "".join(path("M%g %g q18 26 36 0" % (440 + i * 36, 1010 + 74 * math.sin(math.pi * (i + .5) / 9)), w=8) for i in range(9)) + path("M440 1240 Q603 1300 766 1240 V1300 Q603 1360 440 1300Z", COL2[c][0], w=11)
    for j, y in enumerate((1440, 1560, 1680)): s += path("M280 %g " % y + "q32 48 64 0 " * 11, lace, w=11) + path("M280 %g H930" % (y - 4), stroke=COL2[c][2], w=16)
    id_ = "bg" + c; return path(d, g(c), w=LW) + clipg(id_, d, s + path(d, "url(#robe_d)", extra='opacity=".4"')) + path(d, w=LW)


# ------------------------------------------------------------------ hats and heads
HT = (110, 20, 1000, 900)
def tophat(c="#1e1e34", band="#d8303c", tall=330, w=236, brim=352):
    y0 = Y - 188; d = "M%g %g C%g %g %g %g %g %g Q%g %g %g %g C%g %g %g %g %g %g Q%g %g %g %gZ" % (X - w, y0, X - w + 22, y0 - tall * .4, X - w + 4, y0 - tall * .8, X - w - 12, y0 - tall, X, y0 - tall - 46, X + w + 12, y0 - tall, X + w - 4, y0 - tall * .8, X + w - 22, y0 - tall * .4, X + w, y0, X, y0 + 50, X - w, y0)
    s = cap(d, c, rect(X - 320, y0 - 80, 640, 78, band, 0) + path("M%g %g H%g M%g %g H%g" % (X - 320, y0 - 82, X + 320, X - 320, y0 - 4, X + 320), w=11) + '<rect x="%g" y="%g" width="54" height="%g" fill="#fff" opacity=".28"/>' % (X - w + 50, y0 - tall - 40, tall + 80), "th" + c[1:])
    b = smooth([(X - brim, y0 - 26), (X - brim + 30, y0 + 22), (X - 180, y0 + 62), (X, y0 + 74), (X + 180, y0 + 62), (X + brim - 30, y0 + 22), (X + brim, y0 - 26), (X + 220, y0 + 8), (X, y0 + 22), (X - 220, y0 + 8)]); return s + path(b, c, w=LW - 6)


def sideburn(c="#8a5a34", hi="#b8844e"):
    """curls beside the face and a small pointed chin beard: drawn on the bare head"""
    s = "".join(path(smooth([(X + q * 316, Y - 150), (X + q * 366, Y - 90), (X + q * 350, Y - 20), (X + q * 372, Y + 40), (X + q * 322, Y + 92), (X + q * 296, Y + 30), (X + q * 306, Y - 40), (X + q * 286, Y - 130)]), c, w=19) + path("M%g %g q%g 60 0 110" % (X + q * 328, Y - 96, q * 14), stroke=hi, w=9) for q in (-1, 1))
    return s + path(smooth([(X - 74, Y + 196), (X - 34, Y + 210), (X + 6, Y + 196), (X - 4, Y + 262), (X - 34, Y + 330), (X - 64, Y + 262)]), c, w=17) + path("M%g %g q4 30 0 60" % (X - 36, Y + 226), stroke=hi, w=8)


def wrap(c1, c2, gem=None, tail=False):
    """wound turban: wide, sits on top of the round head"""
    d = smooth([(X - 336, Y - 96), (X - 396, Y - 190), (X - 350, Y - 310), (X - 190, Y - 396), (X, Y - 420), (X + 190, Y - 396), (X + 350, Y - 310), (X + 396, Y - 190), (X + 336, Y - 96), (X + 170, Y - 152), (X, Y - 166), (X - 170, Y - 152)])
    s = "".join(path("M%g %g C%g %g %g %g %g %g" % (X - 420, Y - 110 - i * 62, X - 160, Y - 190 - i * 66, X + 130, Y - 330 - i * 34, X + 400, Y - 320 - i * 22), stroke=(c2, INK)[k], w=(26, 9)[k]) for i in range(5) for k in (0, 1)) + path("M%g %g C%g %g %g %g %g %g" % (X + 420, Y - 110, X + 260, Y - 220, X + 60, Y - 270, X - 130, Y - 420), w=12) + shine(X - 230, Y - 290, 1.2)
    t = path(smooth([(X + 300, Y - 130), (X + 372, Y - 60), (X + 380, Y + 90), (X + 420, Y + 230), (X + 340, Y + 250), (X + 318, Y + 90), (X + 290, Y - 40)]), c1, w=20) if tail else ""
    return t + cap(d, c1, s, "wr" + c1[1:] + c2[1:]) + (circ(X, Y - 250, 40, GO, 11) + circ(X, Y - 250, 21, gem, 6) if gem else "")


def fez(c="#c8242e"):
    d = "M%g %g L%g %g Q%g %g %g %g L%g %g Q%g %g %g %gZ" % (X - 262, Y - 168, X - 196, Y - 430, X, Y - 474, X + 196, Y - 430, X + 262, Y - 168, X, Y - 96, X - 262, Y - 168)
    return cap(d, c, rect(X - 214, Y - 440, 60, 340, "#fff", 0, extra='opacity=".2"'), "fz" + c[1:]) + path("M%g %g Q%g %g %g %g" % (X - 196, Y - 430, X, Y - 388, X + 196, Y - 430), w=12) + path("M%g %g C%g %g %g %g %g %g" % (X, Y - 438, X + 190, Y - 470, X + 262, Y - 380, X + 254, Y - 250), w=19) + path("M%g %g l-26 96 h62Z" % (X + 252, Y - 262), "#20202a", w=12)


def hoodw(c, edge):
    """cloak hood round the head, face open"""
    o = [(X - 330, Y + 270), (X - 400, Y + 60), (X - 396, Y - 160), (X - 270, Y - 350), (X - 60, Y - 440), (X + 60, Y - 446), (X + 270, Y - 350), (X + 396, Y - 160), (X + 400, Y + 60), (X + 330, Y + 270)]; i = [(X + 214, Y + 250), (X + 286, Y + 60), (X + 270, Y - 130), (X + 150, Y - 232), (X, Y - 256), (X - 150, Y - 232), (X - 270, Y - 130), (X - 286, Y + 60), (X - 214, Y + 250)]
    return path(smooth(o + i), g(c), w=LW - 5) + path(smooth([(a * .94 + X * .06, b * .97 + Y * .03) for a, b in [(X - 240, Y + 262)] + i[::-1][1:-1] + [(X + 240, Y + 262)]], False), stroke=edge, w=13) + path("M%g %g Q%g %g %g %g" % (X - 350, Y - 120, X - 260, Y - 300, X - 90, Y - 384), stroke="#fff", w=12, extra='opacity=".45"')


def curly(c="#20161a", hi="#4c3640", band="#d8303c"):
    s = path(smooth([(X - 322, Y + 6), (X - 366, Y - 110), (X - 340, Y - 250), (X - 240, Y - 350), (X - 120, Y - 380), (X, Y - 402), (X + 130, Y - 380), (X + 250, Y - 340), (X + 344, Y - 240), (X + 366, Y - 110), (X + 322, Y + 6), (X + 284, Y - 110), (X + 160, Y - 176), (X, Y - 190), (X - 160, Y - 176), (X - 284, Y - 110)]), c, w=LW - 6)
    for j, (n, y, r) in enumerate(((7, -350, 250), (9, -280, 318))): s += "".join(path("M%g %g a26 26 0 1 1 34 10" % (X - r + i * 2 * r / (n - 1) - 12, Y + y + 46 * abs(i / (n - 1) * 2 - 1) ** 2), stroke=hi, w=10) for i in range(n))
    b = "M%g %g Q%g %g %g %g L%g %g Q%g %g %g %gZ" % (X - 346, Y - 172, X, Y - 292, X + 346, Y - 172, X + 340, Y - 92, X, Y - 212, X - 340, Y - 92); return s + path(b, band, w=19) + path("M%g %g Q%g %g %g %g" % (X - 330, Y - 136, X, Y - 254, X + 330, Y - 136), stroke="#ffd25a", w=11) + path("M%g %g l70 -34 l10 60Z M%g %g l60 46 l-34 44Z" % (X + 330, Y - 130, X + 334, Y - 120), band, w=15)


def skullcap(c="#2c60a4", tr="#ffd25a"):
    h = path(smooth([(X - 320, Y - 10), (X - 344, Y - 130), (X - 250, Y - 250), (X, Y - 300), (X + 250, Y - 250), (X + 344, Y - 130), (X + 320, Y - 10), (X + 250, Y - 130), (X + 60, Y - 150), (X - 20, Y - 90), (X - 110, Y - 156), (X - 256, Y - 120)]), "#2c1c1c", w=22)
    d = "M%g %g Q%g %g %g %g Q%g %g %g %g Q%g %g %g %gZ" % (X - 262, Y - 214, X - 220, Y - 400, X, Y - 408, X + 220, Y - 400, X + 262, Y - 214, X, Y - 150, X - 262, Y - 214); return h + cap(d, c, path("M%g %g Q%g %g %g %g" % (X - 270, Y - 236, X, Y - 176, X + 270, Y - 236), stroke=tr, w=22) + "".join(path("M%g %g l30 -50 l30 50" % (X - 216 + i * 64, Y - 270 + 16 * (1 - abs(i - 3) / 3)), stroke=tr, w=11) for i in range(7)), "sk" + c[1:])


def kepi(c="#c42c3c", band="#22387a"):
    d = "M%g %g L%g %g Q%g %g %g %g L%g %g Q%g %g %g %gZ" % (X - 300, Y - 130, X - 250, Y - 372, X + 20, Y - 420, X + 250, Y - 350, X + 300, Y - 130, X, Y - 190, X - 300, Y - 130)
    return cap(d, c, path("M%g %g Q%g %g %g %g L%g %g Q%g %g %g %gZ" % (X - 330, Y - 120, X, Y - 190, X + 330, Y - 120, X + 330, Y - 216, X, Y - 286, X - 330, Y - 216), band, w=12) + shine(X - 220, Y - 320)) + path("M%g %g Q%g %g %g %g" % (X - 250, Y - 372, X + 20, Y - 322, X + 250, Y - 350), w=11) + circ(X - 10, Y - 310, 26, GO, 9) + path(smooth([(X - 310, Y - 126), (X - 200, Y - 176), (X, Y - 196), (X + 200, Y - 176), (X + 290, Y - 130), (X + 130, Y - 90), (X - 40, Y - 78), (X - 230, Y - 84), (X - 340, Y - 76)]), "#1c1a26", w=19)


def bicorne():
    hair = "".join(path(smooth([(X + q * 312, Y - 120), (X + q * 364, Y - 40), (X + q * 350, Y + 60), (X + q * 310, Y + 130), (X + q * 284, Y + 40), (X + q * 296, Y - 60)]), "#d4d0dc", w=19) for q in (-1, 1)); d = smooth([(X - 452, Y - 110), (X - 400, Y - 250), (X - 220, Y - 400), (X, Y - 452), (X + 220, Y - 400), (X + 400, Y - 250), (X + 452, Y - 110), (X + 250, Y - 190), (X, Y - 206), (X - 250, Y - 190)])
    return hair + cap(d, "#1a2044", path(smooth([(X - 440, Y - 130), (X - 380, Y - 250), (X - 210, Y - 380), (X, Y - 428), (X + 210, Y - 380), (X + 380, Y - 250), (X + 440, Y - 130)], False), stroke="#f6c94a", w=26), "bic") + circ(X - 6, Y - 300, 58, "#c8202c", 11) + circ(X - 6, Y - 300, 36, "#fff", 0) + circ(X - 6, Y - 300, 18, "#2c60a4", 0) + path("M%g %g V%g" % (X - 6, Y - 250, Y - 196), stroke="#f6c94a", w=18)


def newsboy(c="#8a7448", d_="#6a5632"):
    h = "".join(path(smooth([(X + q * 314, Y - 130), (X + q * 350, Y - 50), (X + q * 322, Y + 30), (X + q * 290, Y - 40)]), "#c4602c", w=18) for q in (-1, 1)); d = smooth([(X - 336, Y - 130), (X - 390, Y - 260), (X - 240, Y - 392), (X + 20, Y - 420), (X + 280, Y - 384), (X + 400, Y - 250), (X + 336, Y - 120), (X + 120, Y - 180), (X - 130, Y - 176)])
    s = cap(d, c, "".join(path("M%g %g Q%g %g %g %g" % (X + 10, Y - 420, X + a * .9, Y - 330, X + a, Y - 120), stroke=d_, w=11) for a in (-300, -120, 60, 240)) + "".join(path("M%g %g H%g" % (X - 420, Y - 180 - i * 60, X + 420), stroke=d_, w=6, extra='opacity=".5"') for i in range(4)) + shine(X - 240, Y - 310), "nb"); return h + s + circ(X + 12, Y - 418, 24, d_, 12) + path(smooth([(X - 340, Y - 128), (X - 200, Y - 186), (X + 40, Y - 190), (X + 130, Y - 160), (X - 30, Y - 106), (X - 250, Y - 80), (X - 392, Y - 70)]), d_, w=19)


def bonnet(c="#e87c90", hair="#e0a848"):
    h = "".join(path(smooth([(X + q * 290, Y - 180), (X + q * 360, Y - 60), (X + q * 330, Y + 40), (X + q * 370, Y + 130), (X + q * 310, Y + 170), (X + q * 280, Y + 40)]), hair, w=19) for q in (-1, 1)); d = smooth([(X - 350, Y - 130), (X - 350, Y - 330), (X - 180, Y - 440), (X, Y - 460), (X + 180, Y - 440), (X + 350, Y - 330), (X + 350, Y - 130), (X + 180, Y - 226), (X, Y - 246), (X - 180, Y - 226)])
    return h + cap(d, c, "".join(path("M%g %g Q%g %g %g %g" % (X + a * .4, Y - 460, X + a * .8, Y - 330, X + a, Y - 130), w=9, extra='opacity=".5"') for a in (-260, -130, 0, 130, 260)), "bo" + c[1:]) + "".join(circ(X + a, Y - b, r, f, 11) + circ(X + a, Y - b, r * .35, "#ffe27a", 0) for a, b, r, f in ((-210, 350, 50, "#fff"), (-130, 400, 44, "#ffd25a"), (-60, 360, 40, "#fff")))


def updo(c="#5a3222", hi="#8a5436"): return circ(X + 20, Y - 400, 108, c, 22) + path("M%g %g q50 -60 110 -10" % (X - 40, Y - 420), stroke=hi, w=12) + hair_part(c, hi) + path(smooth([(X + 90, Y - 430), (X + 190, Y - 600), (X + 330, Y - 590), (X + 280, Y - 470), (X + 150, Y - 390)]), "#62b0d0", w=16) + path("M%g %g Q%g %g %g %g" % (X + 110, Y - 410, X + 200, Y - 530, X + 310, Y - 570), w=8) + circ(X + 100, Y - 400, 26, GO, 10)


def monocle(): return L7.bald("#b8b0c4") + circ(X + 54, Y - 6, 74, "#cfeefa", 15, stroke="#c98a24", extra='fill-opacity=".35"') + path("M%g %g Q%g %g %g %g" % (X + 116, Y + 36, X + 220, Y + 130, X + 250, Y + 260), stroke="#c98a24", w=9)


def goatee_head(c="#33242a"): return C.head() + path(smooth([(X - 300, Y + 110), (X - 250, Y + 160), (X - 150, Y + 196), (X - 36, Y + 206), (X + 90, Y + 196), (X + 220, Y + 160), (X + 300, Y + 110), (X + 280, Y + 210), (X + 180, Y + 292), (X + 60, Y + 350), (X - 20, Y + 384), (X - 100, Y + 350), (X - 200, Y + 286), (X - 276, Y + 210)]), c, w=20) + "".join(path("M%g %g q%g 40 %g 92" % (X - 34 + a, Y + 232, a * .05, -a * .18), stroke="#6a5058", w=9) for a in (-170, -100, -30, 40, 110, 180))


# ------------------------------------------------------------------ held things (grip = 600, 640)
def at(x, y, s): return '<g transform="translate(%g %g)">%s</g>' % (x, y, s)
def wand(): return '<g transform="rotate(0 600 640)">%s</g>' % (rect(588, 330, 24, 370, "#1c1a26", 9, 9) + rect(588, 330, 24, 62, "#fffaf0", 9, 9) + rect(588, 650, 24, 50, "#fffaf0", 9, 9) + path("M596 400 V640", stroke="#8a86a0", w=5))
def rifle(): return rect(584, 120, 18, 560, "#8a92a4", 9, 4) + path("M576 420 L610 420 L620 900 L650 1090 L566 1090 L578 900Z", "#8a5230", w=12) + path("M590 450 V900", stroke="#c98850", w=6) + path("M612 640 q34 10 8 60", w=10) + path("M582 130 L593 -60 L602 130Z", "#dfe6ee", w=9)
def hmag(): return '<g transform="rotate(180 600 560)">%s</g>' % (path("M470 420 V560 A130 130 0 0 0 730 560 V420 H640 V560 A40 40 0 0 1 560 560 V420Z", "#e0303c", w=17) + rect(470, 400, 90, 74, "#e6ebf2", 15) + rect(640, 400, 90, 74, "#e6ebf2", 15) + path("M494 520 V570 A106 106 0 0 0 530 640", stroke="#fff", w=13, extra='opacity=".6"'))
def opera(): return rect(590, 560, 20, 260, GO, 9, 8) + circ(540, 540, 62, "#e8dcc4", 13) + circ(660, 540, 62, "#e8dcc4", 13) + circ(540, 540, 38, "#2c3a5a", 9) + circ(660, 540, 38, "#2c3a5a", 9) + path("M516 524 l22 -20 M636 524 l22 -20", stroke="#fff", w=8) + rect(588, 522, 24, 36, GO, 8)
def torch(): return rect(584, 560, 32, 420, "#7a4a2a", 11, 8) + rect(566, 530, 68, 84, "#4a3a30", 12, 10) + path("M600 540 C500 470 548 390 586 290 C596 350 640 340 634 270 C700 350 720 470 600 540Z", "#ff8a1e", w=0) + path("M600 534 C548 480 566 430 596 372 C606 410 634 410 636 380 C660 440 660 490 600 534Z", "#ffe27a", w=0)
def sandw(): return path("M500 600 L720 560 L736 620 L520 668Z", "#e8b868", w=13) + path("M506 640 q30 -16 52 2 t52 -12 t52 -8 t60 -14", stroke="#5cb46c", w=17) + path("M516 668 L734 626 L724 680 L540 716Z", "#e8b868", w=13)
def pen(): return path("M596 700 L560 420 Q600 300 690 250 Q680 400 616 470Z", "#fffaf0", w=11) + path("M600 690 L640 360", w=6)


# ------------------------------------------------------------------ flat pictures
def zell():
    """eight-pointed star tile, repeats"""
    s = rect(0, 0, 800, 800, "#f4ecd8"); cs = ("#1c6e8a", "#d88a28", "#1c6e8a", "#2a8a64")
    star = lambda x, y, r, f, w=9: path(poly([(x + (r if k % 2 == 0 else r * .765) * math.cos(math.pi / 8 * k), y + (r if k % 2 == 0 else r * .765) * math.sin(math.pi / 8 * k)) for k in range(16)]), f, w=w)
    for i, (x, y) in enumerate([(200, 200), (600, 200), (200, 600), (600, 600)]): s += star(x, y, 190, cs[(i + i // 2) % 4]) + star(x, y, 120, "#fffaf0") + star(x, y, 70, "#d88a28") + circ(x, y, 24, "#1c3a5a")
    for x, y in [(a, b) for a in (0, 400, 800) for b in (0, 400, 800)]: s += path("M%g %g l80 80 l-80 80 l-80 -80Z" % (x, y - 80), "#1c3a5a", w=9) + path("M%g %g l40 40 l-40 40 l-40 -40Z" % (x, y - 40), "#fffaf0", w=6)
    return s


def rug():
    s = rect(0, 0, 1000, 1600, "#7a1624") + rect(40, 40, 920, 1520, "#e8c078", 10) + rect(76, 76, 848, 1448, "#1c3a66", 10) + rect(170, 170, 660, 1260, "#e8c078", 10) + rect(196, 196, 608, 1208, "#a42030", 10)
    for i in range(14): s += "".join(path("M%g %g l34 34 l-34 34 l-34 -34Z" % (x, 100 + i * 106), "#e8c078", w=7) + circ(x, 134 + i * 106, 12, "#a42030") for x in (124, 876))
    for j in range(3): y = 400 + j * 400; s += path("M500 %g L720 %g L500 %g L280 %gZ" % (y - 190, y, y + 190, y), "#1c3a66", w=10) + path("M500 %g L640 %g L500 %g L360 %gZ" % (y - 120, y, y + 120, y), "#e8c078", w=9) + path("M500 %g L570 %g L500 %g L430 %gZ" % (y - 60, y, y + 60, y), "#a42030", w=8)
    return s + "".join(circ(x, y, 17, "#e8c078", 5) for x in (260, 740) for y in range(250, 1400, 100))


def damask(c1="#1c3c78", c2="#2c549a", c3="#e0b04a"):
    m = lambda x, y, f: path("M%g %g C%g %g %g %g %g %g C%g %g %g %g %g %gZ" % (x, y - 120, x + 96, y - 40, x + 84, y + 60, x, y + 120, x - 84, y + 60, x - 96, y - 40, x, y - 120), f) + "".join(path("M%g %g q%g -80 %g -120 M%g %g q%g -20 %g -50" % (x, y + 120, q * 130, q * 110, x, y + 40, q * 70, q * 96), stroke=f, w=15) for q in (-1, 1)) + path("M%g %g q36 50 0 110 q-36 -60 0 -110Z" % (x, y - 60), c3)
    return rect(0, 0, 600, 800, c1) + "".join(m(x, y, c2) for x, y in ((300, 200), (0, 600), (600, 600)))


def mapp():
    s = rect(0, 0, 1600, 1100, "#8a5230", 20, 10) + rect(36, 36, 1528, 1028, "#f2deb0", 12) + path("M36 36 H1564 V300 C1380 250 1300 360 1120 320 C960 280 900 380 700 340 C520 300 420 400 36 330Z", "#7cc0dc", w=12) + "".join(path("M%g %g q40 -24 80 0 t80 0" % (x, y), stroke="#fff", w=9) for x, y in ((150, 150), (520, 190), (900, 130), (1250, 200)))
    s += "".join(path("M%g %g l70 -110 l70 110" % (x, y), "#d8b070", w=11) + path("M%g %g l22 -36 l26 14" % (x + 48, y - 72), stroke="#fff", w=8) for x, y in ((220, 620), (340, 660), (480, 610), (980, 600), (1110, 650), (1240, 590))) + path("M260 440 Q620 520 800 780 T1440 900", stroke="#a06c38", w=11, extra='stroke-dasharray="34 26"')
    s += "".join(circ(x, y, 74, "#e0303c", 0, extra='opacity=".35"') + path("M%g %g v-120 l84 34 l-84 34" % (x, y), "#e0303c", w=12) + circ(x, y, 13, INK) for x, y in ((420, 840), (760, 600), (1080, 860), (1340, 740), (640, 930), (900, 460))); return s


def gsky():
    s = rect(0, 0, 1600, 1600, "url(#nsky)") + "".join(circ(R.uniform(0, 1600), R.uniform(0, 1050), R.choice((2.5, 3.5, 5)), "#fff", extra='opacity="%.2f"' % R.uniform(.4, 1)) for _ in range(150)) + circ(1180, 360, 210, "#fff3c8", extra='opacity=".22" filter="url(#soft30)"') + circ(1180, 360, 118, "#fff3d0") + circ(1140, 330, 22, "#ecd8a4") + circ(1216, 396, 30, "#ecd8a4") + circ(1190, 300, 13, "#ecd8a4"); return s


def sparkf(): return path("M128 0 L150 96 L256 128 L150 160 L128 256 L106 160 L0 128 L106 96Z", "#dff4ff")
def flame(): return '<g filter="url(#soft5)">' + path("M150 390 C20 330 40 210 110 120 C120 170 150 170 140 20 C240 110 290 260 240 330 C220 370 190 390 150 390Z", "#ff7a14") + path("M150 384 C80 340 90 260 130 200 C150 240 170 220 166 150 C220 220 230 320 150 384Z", "#ffd040") + path("M150 378 C116 350 124 310 148 270 C176 310 182 350 150 378Z", "#fff6d0") + "</g>"


BX = (330, 800, 560, 840); HDB = (190, 300, 820, 760)
RIG = {"b_mag": (tails, BX), "b_str": (strong, BS), "b_sol": (soldier, (310, 800, 600, 840)), "b_gov": (marshal, (300, 800, 620, 840)), "b_ast": (worker, BX), "b_kid": (lambda: tunic("kid", "#c8242e"), BX), "b_mgreen": (lambda: burnous("burg", sash="#c8242e"), BB), "b_bw": (lambda: burnous("burw", trim="#c8242e", inner="#f4ead6", sash="#247a54"), BB), "b_br": (lambda: burnous("burr", medal=True), BB), "b_bb": (lambda: burnous("burb", sash="#d88a28"), BB), "b_bs": (lambda: burnous("burs", trim="#fff6e2", sash="#2c60a4"), BB),
       "b_tr": (lambda: tunic("rust", "#247a54"), BX), "b_tt": (lambda: tunic("olive", "#c8242e"), BX), "b_g1": (lambda: coat("plum", "#ffd25a", "#e8dcc4", "#fff"), BX), "b_g2": (lambda: coat("olive", "#c8242e", "#d8b070"), BX), "b_g3": (lambda: coat("grey", "#2c60a4", "#f0e6d2", "#e87c90"), BX), "b_l1": (lambda: gown("rose"), (270, 830, 670, 990)), "b_l2": (lambda: gown("sky"), (270, 830, 670, 990)),
       "h_top": (tophat, (110, 0, 1000, 940)), "h_topg": (lambda: tophat("#6a6478", "#c9ccd8", 270, 224, 340), HT), "h_topb": (lambda: tophat("#4a3024", "#d8a848", 300, 230, 340), HT), "h_wr": (lambda: wrap("#fffaf0", "#e2d4bc", "#c8242e"), HT), "h_wg": (lambda: wrap("#3fa87c", "#247a54", "#ffd25a", True), HT), "h_wo": (lambda: wrap("#f0a83c", "#cc7c1c", tail=True), HT), "h_wb": (lambda: wrap("#5a90d0", "#2c60a4"), HT), "h_fez": (fez, HT), "h_hw": (lambda: hoodw("burw", "#c8242e"), HT), "h_hr": (lambda: hoodw("burr", "#ffd25a"), HT), "h_hs": (lambda: hoodw("burs", "#fff6e2"), HT), "h_str": (curly, HT), "h_kid": (skullcap, HT), "h_kepi": (kepi, HT), "h_bic": (bicorne, (90, 100, 1020, 900)), "h_news": (newsboy, HT), "h_bon": (bonnet, HT), "h_up": (updo, HT), "h_mono": (monocle, HT), "h_gp": (lambda: hair_part("#7a4a2c", "#4a2a18"), HT),
       "hd_mag": (lambda: C.head() + sideburn(), HDB), "hd_str": (lambda: C.head(), (230, 300, 740, 700)), "hd_bk": (goatee_head, HDB), "hd_gr": (lambda: goatee_head("#a8a2b4"), HDB),
       "p_wand": (wand, (570, 310, 70, 410)), "p_rifle": (rifle, (540, -80, 130, 1190)), "p_hmag": (hmag, (440, 360, 320, 400)), "p_opera": (opera, (460, 460, 280, 380)), "p_tch": (torch, (500, 250, 220, 750)), "p_sand": (sandw, (480, 540, 280, 200)), "p_pen": (pen, (540, 230, 170, 490))}
SETS = {"zell": (800, 800, zell), "rug": (1000, 1600, rug), "wp_dam": (600, 800, damask), "wp_damr": (600, 800, lambda: damask("#5a1830", "#7a2444", "#e0b04a")), "map": (1600, 1100, mapp), "skyn": (1600, 1600, gsky), "spark": (256, 256, sparkf), "flame": (300, 400, flame), "carpb": (600, 600, lambda: rect(0, 0, 600, 600, "#22305c") + "".join(circ(x, y, 34, "#c99a3c", 0) + circ(x, y, 18, "#22305c") for x, y in ((150, 150), (450, 450))) + "".join(path("M%g %g l40 40 l-40 40 l-40 -40Z" % (x, y - 40), "#3a4c86") for x, y in ((450, 150), (150, 450))))}
DEFS = L7.DEFS + "".join(cloth(k, v) for k, v in COL2.items()) + lin("nsky", [(0, "#0c1440"), (.5, "#24306c"), (.82, "#5a4684"), (1, "#a8607c")])


def one(nm):
    if nm in RIG: fn, (x, y, w, h) = RIG[nm]
    else: (w, h, fn), x, y = SETS[nm], 0, 0
    c = Canvas(w, h); c.d(DEFS); c.add('<g transform="translate(%g %g)"><g%s>%s</g></g>' % (-x, -y, ' filter="url(#hand)"' if nm in RIG else "", fn())); c.png(os.path.join(HERE, "art", nm + ".png")); return nm


def sheet(out):
    """every figure with a hat and a face, for the eye"""
    from PIL import Image
    J = [("b_mag", "hd_mag", "h_top", "smug"), ("b_str", "hd_str", "h_str", "stern"), ("b_kid", "r_head", "h_kid", "happy"), ("b_ast", "r_head", "h_news", "deadpan"), ("b_gov", "r_head", "h_bic", "gulp"), ("b_sol", "r_head", "h_kepi", "stern"), ("b_mgreen", "hd_bk", "h_wg", "smug"), ("b_bw", "hd_bk", "h_hw", "laugh"), ("b_br", "hd_gr", "h_wr", "deadpan"), ("b_bb", "r_head", "h_wo", "happy"), ("b_bs", "r_head", "h_hs", "shock"), ("b_tr", "r_head", "h_fez", "laugh"), ("b_tt", "hd_bk", "h_wb", "shout"), ("b_g1", "r_head", "h_topg", "deadpan"), ("b_g2", "r_head", "h_mono", "stern"), ("b_g3", "r_head", "h_topb", "sleep"), ("b_l1", "r_head", "h_bon", "deadpan"), ("b_l2", "r_head", "h_up", "smug")]
    box = json.load(open(HERE + "/art/rig.json")); S = Image.new("RGB", (9 * 300, 2 * 520 + 250), "#cdb894")
    for i, j in enumerate(J):
        im = Image.new("RGBA", (1200, 2100))
        for k, n in enumerate((j[0], j[1], "r_f_" + j[3], j[2])): x, y, w, h = box[n]; im.alpha_composite(Image.open(HERE + "/art/%s.png" % n).convert("RGBA"), (x, y + (70 if k == 2 and j[3] in ("happy", "laugh", "shock", "deadpan", "gulp", "sleep") else 0)))
        im = im.resize((300, 525), 1); S.paste(im, (i % 9 * 300, i // 9 * 520), im)
    for i, n in enumerate(("p_wand", "p_rifle", "p_hmag", "p_opera", "p_tch", "p_sand", "p_pen", "zell", "rug", "wp_dam", "wp_damr", "map", "skyn", "flame", "carpb")): im = Image.open(HERE + "/art/%s.png" % n).convert("RGBA"); im.thumbnail((175, 240)); S.paste(im, (i * 180, 1045), im)
    S.save(out, quality=90)


if __name__ == "__main__":
    from multiprocessing.pool import ThreadPool
    q = [a for a in sys.argv[1:]]; print(len([print(n, end=" ", flush=True) for n in ThreadPool(6).imap_unordered(one, q or list(RIG) + list(SETS))]))
    p = HERE + "/art/rig.json"; src = p if os.path.exists(p) else HERE + "/../T07-every-ticket/art/rig.json"; b = json.load(open(src)); b.update({k: v[1] for k, v in RIG.items()}); json.dump(b, open(p, "w")); sheet(HERE + "/dbg/cast.jpg")
