"""T07 art: modern cast (bodies, hair, hats), props and indoor sets, all ink. Figure parts are cropped and added to art/rig.json.
python art_lotto.py [name ...]"""
import os, sys, json, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); T6 = os.path.join(HERE, "..", "T06-xerxes-tree"); sys.path[:0] = [HERE, T6, os.path.join(HERE, "..", "..", "kit3")]
import art_cast as C
from svgkit import *
HC, CX, LW = C.HC, C.CX, C.LW; X, Y = HC; H_ = (0, 0, 1, 0)
R = random.Random(7)
FONT = "font-family=\"Segoe UI Black,Arial Black\" text-anchor=\"middle\""


def txt(x, y, s, size, fill=INK, w=0, stroke=INK, rot=0, extra=""):
    st = ' stroke="%s" stroke-width="%g" paint-order="stroke" stroke-linejoin="round"' % (stroke, w) if w else ""
    return '<text x="%g" y="%g" %s font-size="%g" fill="%s"%s transform="rotate(%g %g %g)" %s>%s</text>' % (x, y, FONT, size, fill, st, rot, x, y, extra, s)


def clipg(id_, d, inner): return '<clipPath id="%s"><path d="%s"/></clipPath><g clip-path="url(#%s)">%s</g>' % (id_, d, id_, inner)


def cloth(id_, c): return lin(id_, [(0, c[0]), (.14, c[1]), (.28, c[2]), (.62, c[3]), (1, c[0])], *H_)


# ------------------------------------------------------------------ bodies: dark, light, main, mid
COL = dict(grey=("#2c3242", "#8b96ae", "#69748c", "#565f76"), navy=("#0c1430", "#4c62a4", "#2c3f7a", "#22325f"), black=("#0c0c14", "#50505e", "#2c2c38", "#20202a"), green=("#123a22", "#5cb46c", "#39904c", "#2c7a3e"), red=("#4a0c18", "#e8505a", "#c42c3c", "#a42030"), mustard=("#6a3c08", "#ffd060", "#eaa628", "#cc861a"),
           teal=("#08343c", "#48b0b4", "#248890", "#1a6e78"), white=("#8a86a0", "#ffffff", "#f2f0f6", "#dcd8e6"), pink=("#7a3050", "#ffb4cc", "#f08cb0", "#d86e98"), brown=("#3a1e10", "#a8714a", "#84502e", "#6c3e22"), blue=("#123a6a", "#6ab4ee", "#3a8ad0", "#2a70b0"), purple=("#2a1148", "#9a6ad0", "#6a3ca4", "#54288a"), orange=("#6a2408", "#ffa050", "#ee7424", "#cc5c14"))
BX = (330, 830, 560, 800); X0, X1, Y0, Y1 = 430, 776, 900, 1560


def torso(id_, fill, inner, y1=Y1):
    d = C.torso_d(X0, X1, Y0, y1); return path(d, fill, w=LW) + clipg(id_, d, inner + path(d, "url(#robe_d)", extra='opacity=".45"') + path("M%g 1010 Q%g 1240 %g 1400" % (X0 + 30, X0 + 2, X0 + 18), stroke="#fff", w=11, extra='opacity=".45"')) + path(d, w=LW)


def suit(c, tie="#c42c3c", shirt="#ffffff", pants=None, bow=False, badge=False, loose=False):
    s = path("M500 870 L603 1230 L706 870Z", shirt, w=13)
    s += (path("M603 1000 l-92 -50 v100Z M603 1000 l92 -50 v100Z", tie, w=12) + circ(603, 1000, 22, tie, 11)) if bow else path("M%g 930 h46 l-8 52 l30 150 l-45 56 l-45 -56 l30 -150Z" % 580, tie, w=12, extra='transform="rotate(%g 603 930)"' % (7 if loose else 0))
    s += path("M603 1236 V1600", w=13) + "".join(circ(630, y, 13, "url(#goldb)", 6) for y in (1300, 1400))
    s += path("M494 872 L440 1000 L520 1030 L500 1072 L600 1236", "url(#%s)" % c, w=13) + path("M712 872 L766 1000 L686 1030 L706 1072 L606 1236", "url(#%s)" % c, w=13)
    s += path("M456 1372 h104 M650 1372 h104", w=12) + (rect(680, 1150, 78, 56, "#fff", 10, 6) + rect(680, 1150, 78, 18, "#c42c3c", 0) if badge else "")
    if pants: s += rect(380, 1490, 460, 120, pants) + path("M380 1490 h460", w=13)
    return torso("bd" + c, "url(#%s)" % c, s)


def tee(c, stripe=None, text=None, apron=None, pants="#3a4460"):
    s = "".join(rect(380, 960 + i * 90, 460, 40, stripe) for i in range(7)) if stripe else ""
    s += path("M520 880 Q603 980 686 880", "#fffdfb", w=12)
    if apron: s += path("M500 1000 H706 L722 1240 L800 1260 V1640 H400 V1260 L484 1240Z", "url(#%s)" % apron, w=13) + path("M510 1000 L540 880 M696 1000 L666 880", stroke=INK, w=34) + path("M510 1000 L540 880 M696 1000 L666 880", stroke=COL[apron][2], w=14) + path("M520 1330 h166 v120 q-83 34 -166 0Z", w=11) + rect(548, 1060, 112, 62, "#fff", 10, 8) + path("M566 1092 h76", stroke="#c42c3c", w=10)
    elif pants: s += rect(380, 1480, 460, 140, pants) + path("M380 1480 h460", w=13) + rect(380, 1454, 460, 30, "#4a2c1c", 8)
    if text: s += txt(603, 1230, text, 96, "#ffe27a", 14)
    return torso("bt" + c + (apron or ""), "url(#%s)" % c, s)


def vest(c):
    """rolled-up shirt with a knitted vest: the hero"""
    s = path("M506 866 L603 1010 L700 866Z", "#ffffff", w=12) + path("M582 930 h42 l-6 44 l24 120 l-39 50 l-39 -50 l24 -120Z", "#c42c3c", w=11, extra='transform="rotate(8 603 930)"')
    s += path("M470 860 L600 1180 L606 1600 H380 V900Z M736 860 L606 1180 L604 1600 H840 V900Z", "url(#%s)" % c, w=13) + "".join(circ(632, 1230 + i * 82, 14, "#5a2c10", 6) for i in range(4))
    for j in range(6): s += path("M390 %g " % (1040 + j * 86) + "l36 26 l36 -26 " * 6, stroke="#8a4a10", w=8, extra='opacity=".45"')
    return torso("bv", "#f4f2f8", s + rect(380, 1500, 460, 120, "#4a3a5e") + path("M380 1500 h460", w=13))


def robe_bath():
    s = path("M500 860 L640 1300 L580 1600 M706 860 L560 1300", w=13) + path("M500 860 L640 1300 L700 1300 L560 860Z", "#ffd8e6", w=12) + path("M706 860 L560 1300 L500 1300 L646 860Z", "#ffd8e6", w=12) + rect(380, 1290, 460, 70, "#d86e98", 12) + path("M560 1330 l-60 170 l44 10 l44 -170Z", "#d86e98", w=11)
    s += "".join(circ(x, y, 15, "#fff", 0, extra='opacity=".7"') for x, y in ((450, 1150), (470, 1430), (740, 1120), (720, 1440), (660, 1460), (560, 1480)))
    return torso("brb", "url(#pink)", s)


def jacket_fbi():
    s = path("M520 870 L603 1000 L686 870Z", "#ffffff", w=12) + path("M603 1000 V1600", w=13) + path("M582 910 h42 l-8 90 h-26Z", "#20202a", w=9) + rect(380, 1470, 460, 60, "#101830", 10) + rect(640, 1100, 110, 70, "#f6c94a", 10, 8)
    return torso("bfbi", "url(#navy)", s + txt(520, 1180, "FBI", 80, "#f6c94a", 10))


# ------------------------------------------------------------------ hair and hats (worn on the bare head)
HT = (110, 90, 1000, 830)
def cap(d, fill, inner="", id_="hc", w=LW - 4): return path(d, fill, w=w) + clipg(id_, d, inner) + path(d, w=w)
def shine(x, y, k=1): return path("M%g %g q%g -56 %g -44" % (x, y, 60 * k, 130 * k), stroke="#fff", w=16, extra='opacity=".35"')


def hair_part(c, d_, side=1):
    """short side parting"""
    d = "M%g %g C%g %g %g %g %g %g C%g %g %g %g %g %g C%g %g %g %g %g %g C%g %g %g %g %g %gZ" % (X - 322, Y - 20, X - 360, Y - 240, X - 190, Y - 350, X + 20, Y - 340, X + 230, Y - 340, X + 352, Y - 210, X + 322, Y - 20, X + 290, Y - 90, X + 270, Y - 130, X + 230, Y - 160, X + 60, Y - 120, X - 120, Y - 130, X - 190, Y - 214)
    d = d[:-1] + " C%g %g %g %g %g %gZ" % (X - 230, Y - 140, X - 290, Y - 100, X - 322, Y - 20)
    s = cap(d, c, "".join(path("M%g %g Q%g %g %g %g" % (X - 170, Y - 230 - i * 22, X + 60, Y - 270 - i * 26, X + 280, Y - 90 - i * 44), stroke=d_, w=10, extra='opacity=".7"') for i in range(4)) + shine(X - 90, Y - 262))
    return '<g transform="translate(%g 0) scale(%g 1)">%s</g>' % (0 if side > 0 else 2 * X, side, s)


def hero_top():
    """messy dark hair with a pencil behind the ear and round glasses pushed up"""
    d = smooth([(X - 322, Y - 10), (X - 350, Y - 160), (X - 270, Y - 290), (X - 300, Y - 372), (X - 170, Y - 338), (X - 100, Y - 416), (X - 20, Y - 352), (X + 90, Y - 410), (X + 140, Y - 336), (X + 270, Y - 340), (X + 262, Y - 262), (X + 350, Y - 170), (X + 320, Y - 10), (X + 276, Y - 110), (X + 190, Y - 178), (X + 110, Y - 130), (X + 10, Y - 196), (X - 90, Y - 136), (X - 190, Y - 190), (X - 280, Y - 110)])
    s = cap(d, "#5a3826", "".join(path("M%g %g q%g -70 %g -120" % (X + a, Y - 190, b, b * 1.8), stroke="#2e1a12", w=11, extra='opacity=".75"') for a, b in ((-230, -20), (-130, -14), (-30, 0), (80, 14), (190, 24))) + shine(X - 180, Y - 276))
    g = "".join(circ(X - 20 + a, Y - 236, 66, "#bfe6f6", 17, extra='fill-opacity=".75"') + path("M%g %g l34 -40" % (X - 46 + a, Y - 216), stroke="#fff", w=10) for a in (-92, 92)) + path("M%g %g q18 -16 36 0" % (X - 38, Y - 240), w=15)
    return s + g + '<g transform="rotate(-18 %g %g)">%s</g>' % (X + 330, Y - 60, rect(X + 190, Y - 78, 230, 34, "#ffc83c", 12, 6) + path("M%g %g l46 17 l-46 17Z" % (X + 420, Y - 78), "#f4dcb4", w=11) + rect(X + 168, Y - 78, 34, 34, "#f08cb0", 11, 6))


def curlers():
    s = "".join(circ(X + 300 * math.cos(a), Y - 40 - 262 * math.sin(a), 78, "#f7a8c4", 20, ry=66) + path("M%g %g h90 M%g %g h90" % (X + 300 * math.cos(a) - 45, Y - 54 - 262 * math.sin(a), X + 300 * math.cos(a) - 45, Y - 24 - 262 * math.sin(a)), stroke="#c45a86", w=9) for a in [math.radians(q) for q in (12, 42, 72, 104, 136, 168)])
    return cap("M%g %g C%g %g %g %g %g %g C%g %g %g %g %g %g C%g %g %g %g %g %gZ" % (X - 318, Y - 40, X - 320, Y - 260, X - 160, Y - 320, X, Y - 320, X + 160, Y - 320, X + 320, Y - 260, X + 318, Y - 40, X + 180, Y - 190, X - 180, Y - 190, X - 318, Y - 40), "#d9a860") + s


def pomp():
    d = smooth([(X - 320, Y - 30), (X - 350, Y - 200), (X - 300, Y - 360), (X - 120, Y - 440), (X + 110, Y - 430), (X + 300, Y - 340), (X + 340, Y - 180), (X + 318, Y - 30), (X + 250, Y - 150), (X + 60, Y - 190), (X - 160, Y - 180), (X - 270, Y - 130)]); return cap(d, "#f2b83a", "".join(path("M%g %g C%g %g %g %g %g %g" % (X - 290 + i * 24, Y - 150 - i * 20, X - 180, Y - 330 - i * 12, X + 80, Y - 360 - i * 14, X + 290, Y - 190 - i * 20), stroke="#b87818", w=11, extra='opacity=".7"') for i in range(4)) + shine(X - 200, Y - 310, 1.5))


def bald(c="#8a5a3a", mous=True):
    s = "".join(path(smooth([(X + q * 322, Y - 100), (X + q * 360, Y - 40), (X + q * 344, Y + 50), (X + q * 312, Y + 70), (X + q * 296, Y - 20)]), c, w=20) for q in (-1, 1)) + "".join(path("M%g %g q%g -70 %g -20" % (X - 120 + i * 60, Y - 284 - (1 if i in (1, 2) else 0) * 10, 40, 90), stroke=c, w=13) for i in range(3))
    return s


def moust(c="#6a4028"): return path(smooth([(X - 34, Y + 50), (X - 120, Y + 64), (X - 168, Y + 104), (X - 90, Y + 112), (X - 34, Y + 92), (X + 22, Y + 112), (X + 100, Y + 104), (X + 54, Y + 64)]), c, w=15)


def pony():
    return path(smooth([(X + 250, Y - 250), (X + 400, Y - 260), (X + 430, Y - 60), (X + 380, Y + 110), (X + 330, Y - 20), (X + 300, Y - 130)]), "#c4602c", w=22) + hair_part("#c4602c", "#7a3414") + path("M%g %g C%g %g %g %g %g %gZ" % (X - 250, Y - 220, X - 170, Y - 420, X + 170, Y - 420, X + 250, Y - 220), "#ffffff", w=20) + path("M%g %g Q%g %g %g %g L%g %g Q%g %g %g %gZ" % (X - 262, Y - 190, X, Y - 270, X + 262, Y - 190, X + 250, Y - 250, X, Y - 330, X - 250, Y - 250), "url(#green)", w=18)


def fedora(c="black"):
    return path("M%g %g C%g %g %g %g %g %g C%g %g %g %g %g %gZ" % (X - 400, Y - 160, X - 200, Y - 90, X + 200, Y - 90, X + 400, Y - 160, X + 300, Y - 230, X - 300, Y - 230, X - 400, Y - 160), "url(#%s)" % c, w=LW - 4) + cap(smooth([(X - 250, Y - 210), (X - 236, Y - 370), (X - 120, Y - 430), (X, Y - 396), (X + 120, Y - 430), (X + 236, Y - 370), (X + 250, Y - 210), (X, Y - 170)]), "url(#%s)" % c, path("M%g %g Q%g %g %g %g" % (X - 270, Y - 236, X, Y - 190, X + 270, Y - 236), stroke="#c9ccd8", w=44), "fd")


def shades(): return "".join(path("M%g %g h150 q10 92 -66 96 q-84 0 -84 -96Z" % (X - 34 + a, Y - 58), "#17131c", w=15) + path("M%g %g l40 -20" % (X - 4 + a, Y - 10), stroke="#8aa0c8", w=10) for a in (-166, 14)) + path("M%g %g H%g" % (X - 318, Y - 48, X + 300), w=19)


def visor():
    return "".join(path(smooth([(X + q * 316, Y - 130), (X + q * 356, Y - 40), (X + q * 330, Y + 60), (X + q * 290, Y - 30)]), "#b8b4c4", w=20) for q in (-1, 1)) + path("M%g %g Q%g %g %g %g L%g %g Q%g %g %g %gZ" % (X - 330, Y - 120, X, Y - 200, X + 330, Y - 120, X + 318, Y - 210, X, Y - 300, X - 318, Y - 210), "#3a2a20", w=20) + path("M%g %g Q%g %g %g %g Q%g %g %g %gZ" % (X - 300, Y - 140, X - 30, Y - 20, X + 250, Y - 140, X, Y - 206, X - 300, Y - 140), "#3fae6a", w=18, extra='fill-opacity=".85"')


def bun(): return circ(X, Y - 400, 92, "#8a8698", 22) + hair_part("#a8a4b4", "#6a6678", -1)
def afro(): return cap(smooth([(X - 330, Y + 10), (X - 420, Y - 110), (X - 400, Y - 300), (X - 260, Y - 420), (X - 60, Y - 440), (X + 140, Y - 440), (X + 330, Y - 370), (X + 420, Y - 220), (X + 400, Y - 70), (X + 326, Y + 10), (X + 270, Y - 120), (X + 100, Y - 180), (X - 130, Y - 176), (X - 270, Y - 110)]), "#3a2418", "".join(circ(X + R.uniform(-360, 360), Y - R.uniform(150, 420), 22, "#5a3a28", 0) for _ in range(50)))
def capb(c="blue"): return path("M%g %g Q%g %g %g %g L%g %g Q%g %g %g %gZ" % (X - 120, Y - 170, X - 320, Y - 190, X - 430, Y - 110, X - 400, Y - 80, X - 240, Y - 110, X + 40, Y - 130), COL[c][3], w=20) + cap("M%g %g C%g %g %g %g %g %g C%g %g %g %g %g %g Q%g %g %g %gZ" % (X - 322, Y - 130, X - 330, Y - 320, X - 180, Y - 390, X, Y - 390, X + 190, Y - 390, X + 336, Y - 310, X + 322, Y - 100, X, Y - 190, X - 322, Y - 130), "url(#%s)" % c, path("M%g %g q-40 130 -20 250 M%g %g q110 60 130 260" % (X, Y - 390, X + 60, Y - 384), w=10) + shine(X - 220, Y - 260)) + circ(X, Y - 392, 22, COL[c][2], 12)


# ------------------------------------------------------------------ tickets
TKC = [("#fff4d6", "#e8443c"), ("#e4f6ff", "#2c7ad0"), ("#ffe6f0", "#d0408a"), ("#eafbe0", "#3a9a4a"), ("#fff0c8", "#ee7424"), ("#f0eaff", "#6a3ca4")]
def nums(i): q = random.Random(100 + i); return sorted(q.sample(range(1, 45), 6))
def ticket(i, w=520, h=300, win=False):
    b, c = ("#ffe98a", "#d49a18") if win else TKC[i % 6]; n = [4, 11, 19, 27, 33, 42] if win else nums(i)
    s = rect(10, 10, w - 20, h - 20, b, 13, 12) + clipg("tk%d" % i, "M16 16h%gv%gh-%gZ" % (w - 32, h - 32, w - 32), rect(10, 10, w - 20, 84, c) + path("M10 94 h%g" % w, w=9)) + txt(w / 2, 78, "LOTTO", 70, "#fff", 10)
    s += "".join(circ(66 + k * 78, 158, 36, "#fff", 8) + txt(66 + k * 78, 173, str(v), 42) for k, v in enumerate(n))
    s += "".join(rect(40 + k * 15, 214, (5, 9, 4)[(k * 7 + i) % 3], 54, INK) for k in range(20)) + txt(w - 92, 258, "$1", 60, c, 8)
    return s


def mini(x, y, a, i, k=1.0):
    b, c = TKC[i % 6]; return '<g transform="translate(%g %g) rotate(%g) scale(%g)">%s%s%s</g>' % (x, y, a, k, rect(-70, -42, 140, 84, b, 8, 6), rect(-66, -38, 132, 26, c), "".join(circ(-50 + j * 20, 8, 7, INK) for j in range(6)) + path("M-52 28 h60 M28 28 h26", w=6))


def pile(w, h, n, seed):
    q = random.Random(seed); P = []
    top = lambda x: (h - 120) * (math.exp(-((x - .5) / .27) ** 2) + .16 * math.sin(9 * x + seed)) * min(1, 8 * x, 8 * (1 - x))
    for _ in range(n): x = q.uniform(.04, .96); m = max(30, top(x)); P.append((x * w, h - 60 - q.random() ** .8 * m, q.uniform(-60, 60), q.randrange(6)))
    d = "M40 %g " % (h - 12) + " ".join("L%.0f %.0f" % (40 + (w - 80) * i / 40, h - 34 - max(0, top(i / 40)) * .96) for i in range(41)) + " L%g %gZ" % (w - 40, h - 12)
    P.sort(key=lambda p: p[1]); return path(d, "#c9a878", w=16) + "".join(mini(x, y, a, i, 1.0) for x, y, a, i in P) + path("M60 %g H%g" % (h - 12, w - 60), w=12)


def stack(n=9):
    """a tied brick of tickets"""
    s = "".join(rect(14 + (i * 37 % 13), 330 - i * 34, 440, 40, ("#fff4d6", "#f0e2bc")[i % 2], 9, 5) for i in range(n)); y = 330 - (n - 1) * 34
    return s + path("M20 %g L70 %g H500 L460 %gZ" % (y, y - 44, y), "#fffaf0", w=11) + rect(190, y - 2, 70, 34 * n + 8, "#e8443c", 10) + path("M190 %g L238 %g h70 L260 %gZ" % (y, y - 44, y), "#e8443c", w=10)


def ball(i):
    n = [4, 11, 19, 27, 33, 42, 8, 15, 22, 36, 40, 2][i]; c = ("#e8443c", "#2c7ad0", "#3a9a4a", "#ee9a24", "#8a4ac0", "#e05a9a")[i % 6]
    return circ(130, 130, 116, c, 14) + circ(130, 130, 70, "#fff", 8) + txt(130, 162, str(n), 92) + path("M52 84 q24 -40 64 -48", stroke="#fff", w=15, extra='opacity=".7"') + path("M214 170 q-20 44 -66 60", stroke="#000", w=14, extra='opacity=".2"')


def bill():
    return rect(8, 8, 384, 184, "#a8d89a", 12, 8) + rect(34, 32, 332, 136, "none", 7, 4, "#4a8a4a") + circ(200, 100, 52, "#d8f0cc", 9, ry=58) + txt(200, 128, "$", 84, "#2c6a34") + txt(70, 72, "100", 36, "#2c6a34") + txt(332, 156, "100", 36, "#2c6a34")


# ------------------------------------------------------------------ objects
def printer():
    s = path("M130 130 L190 20 H700 L760 130Z", "#f8f4ea", w=15) + path("M226 110 L262 40 H628 L664 110Z", "#fff", w=10)
    s += rect(60, 130, 780, 330, "url(#beige)", 18, 26) + rect(120, 250, 560, 60, "#2b1c22", 0, 10) + path("M100 160 H800", stroke="#fff", w=12, extra='opacity=".7"') + rect(710, 180, 94, 110, "#3a4460", 11, 8) + rect(722, 192, 70, 34, "#8af0a0", 6, 4) + "".join(circ(736 + i * 24, 258, 9, ("#e8443c", "#ffc83c", "#3a9a4a")[i], 4) for i in range(3))
    s += path("M100 400 H800 M100 430 H800", stroke="#a89878", w=8) + path("M130 312 L90 420 H710 L670 312Z", "#d8ccb0", w=14); return s


def cal():
    s = rect(20, 60, 520, 620, "#fffdf6", 15, 10) + rect(20, 60, 520, 150, "#e8443c", 15, 10) + "".join(circ(120 + i * 106, 62, 22, "#cfd4e0", 10) for i in range(4)); return s + txt(280, 180, "DAY", 100, "#fff", 12)


def bulbw():
    return path("M200 0 V180", w=16) + path("M60 330 Q200 60 340 330Z", "url(#green)", w=16) + path("M60 330 Q200 372 340 330", w=14) + circ(200, 350, 46, "#fff6c8", 12)


def boxo(full=True):
    s = path("M60 260 L20 130 L190 190Z", "#c48a50", w=14) + path("M640 260 L690 120 L510 190Z", "#c48a50", w=14) + "".join(mini(150 + i * 62, 190 + (i * 53 % 50), -50 + i * 31 % 100, i) for i in range(7)) * (1 if full else 0)
    return s + path("M60 250 H640 L610 640 H90Z", "url(#card)", w=18) + path("M90 290 L116 600", stroke="#fff", w=12, extra='opacity=".4"') + rect(230, 360, 240, 110, "#fff4d6", 11, 6) + txt(350, 440, "LOTTO", 62, "#e8443c")


def boxc():
    return rect(40, 120, 620, 470, "url(#card)", 18, 6) + path("M40 120 L110 40 H590 L660 120Z", "#d8a468", w=16) + path("M300 40 V120 H400 V40", "#e8d0a0", w=10) + rect(300, 120, 100, 150, "#e8d0a0", 10) + txt(350, 420, "TICKETS", 96, "#7a4a1c") + path("M70 160 V550", stroke="#fff", w=12, extra='opacity=".35"')


def counter():
    s = rect(30, 120, 2540, 900, "url(#wood)", 20, 8) + "".join(rect(100 + i * 490, 250, 430, 640, "#b87440", 14, 10) + rect(134 + i * 490, 284, 362, 572, "#c98850", 10, 8) for i in range(5)) + rect(0, 60, 2600, 100, "#f2e0c0", 18, 20) + path("M40 84 H2560", stroke="#fff", w=14, extra='opacity=".8"') + rect(30, 980, 2540, 60, "#5a3018", 16)
    return s


def register():
    s = rect(60, 330, 620, 260, "url(#beige)", 17, 18) + path("M120 330 L180 120 H600 L640 330Z", "#e4d8c0", w=16) + "".join(rect(210 + i * 74 - j * 12, 170 + j * 48, 56, 36, ("#fff", "#ffc83c", "#e8443c")[(i + j) % 3], 8, 6) for j in range(3) for i in range(5)) + rect(300, 20, 260, 100, "#3a4460", 14, 10) + txt(430, 90, "$10000", 58, "#8af0a0") + path("M430 120 V150", w=30) + rect(100, 430, 540, 120, "#cbbd9e", 12, 8) + circ(370, 490, 16, INK)
    return s


def clock():
    s = circ(300, 300, 270, "#e8443c", 20) + circ(300, 300, 222, "#fffdf6", 14) + "".join('<g transform="rotate(%d 300 300)">%s</g>' % (i * 30, path("M300 104 v%d" % (44 if i % 3 == 0 else 24), w=17 if i % 3 == 0 else 10)) for i in range(12)); return s
def hand_(l, w): return path("M%g %g V%g" % (60, 520 + 30, 520 - l), w=w) + circ(60, 520, 26, INK)      # the hub also gives the group a width: a zero-width group is dropped by the hand filter
def bag(): return path("M40 120 H280 L300 420 H20Z", "#e8c890", w=14) + path("M40 120 l30 26 l30 -26 l30 26 l30 -26 l30 26 l30 -26 l30 26 l30 -26", w=10) + txt(160, 320, "THX", 80, "#8a4a1c")
def case(): return path("M150 90 q0 -60 60 -60 h80 q60 0 60 60", w=34) + path("M150 90 q0 -60 60 -60 h80 q60 0 60 60", stroke="#8a5a30", w=12) + rect(30, 90, 440, 300, "#8a4e2a", 18, 22) + path("M30 220 H470", w=13) + rect(212, 190, 76, 62, "url(#gold)", 11, 6) + path("M60 120 H440", stroke="#fff", w=10, extra='opacity=".35"')
def shutter(): return rect(0, 0, 2600, 1800, "#a8b0c0") + "".join(rect(0, i * 90, 2600, 90, ("#b8c0d0", "#98a2b4")[i % 2], 9) + path("M0 %g H2600" % (i * 90 + 16), stroke="#fff", w=8, extra='opacity=".5"') for i in range(20)) + rect(0, 1700, 2600, 100, "#5a6274", 18) + rect(860, 640, 880, 420, "#fffdf6", 22, 16) + txt(1300, 920, "CLOSED", 200, "#e8443c", 0)
def desk(): return rect(60, 130, 2080, 800, "url(#darkw)", 20, 6) + "".join(rect(130 + i * 670, 230, 600, 600, "#7a4426", 14, 8) + circ(430 + i * 670, 520, 22, "url(#goldb)", 9) for i in range(3)) + rect(0, 60, 2200, 110, "#a86038", 18, 16) + path("M40 86 H2160", stroke="#ffd0a0", w=12, extra='opacity=".7"')
def book(): return path("M40 120 Q400 20 600 110 Q800 20 1160 120 V640 Q800 540 600 640 Q400 540 40 640Z", "#7a2030", w=18) + path("M80 110 Q400 20 600 110 Q800 20 1120 110 V590 Q800 500 600 600 Q400 500 80 590Z", "#fff8e6", w=13) + path("M600 110 V600", w=10) + "".join(path("M%g %g q200 -56 400 20" % (x, 170 + i * 56), stroke="#8a7a8a", w=9) for x in (130, 660) for i in range(7))
def bookcl(): return rect(20, 40, 760, 200, "#7a2030", 16, 14) + rect(50, 66, 740, 148, "#fff8e6", 10, 4) + path("M60 100 H780 M60 140 H780 M60 180 H780", stroke="#b8a890", w=7) + rect(20, 40, 120, 200, "#94283c", 14, 14) + txt(84, 160, "LAW", 46, "#f6c94a")
def rules(): return rect(20, 20, 1160, 1160, "#8a5230", 22, 18) + rect(70, 70, 1060, 1060, "#fffdf6", 14, 8) + txt(600, 250, "NEW RULE", 170, "#e8443c") + path("M170 300 H1030", w=14) + txt(600, 520, "NO BUYING", 150) + txt(600, 710, "ALL", 210, "#e8443c") + txt(600, 890, "THE TICKETS", 136) + path("M150 985 q80 -40 160 0 t160 0 t160 0", w=10) + circ(930, 990, 70, "#e8443c", 12)
def hammer(): return rect(180, 120, 46, 560, "#c98850", 14, 14) + rect(60, 40, 290, 130, "#8a92a4", 16, 14) + path("M80 66 H320", stroke="#fff", w=10, extra='opacity=".6"')
def mag(): return circ(170, 170, 130, "#c8ecfa", 26, extra='fill-opacity=".6"') + path("M100 130 q30 -50 80 -50", stroke="#fff", w=16) + path("M262 262 L420 420", w=60) + path("M262 262 L420 420", stroke="#8a5230", w=30)
def mug(): return rect(40, 60, 180, 220, "#fff", 15, 16) + path("M220 110 q90 0 90 60 t-90 60", w=32) + path("M220 110 q90 0 90 60 t-90 60", stroke="#fff", w=10) + txt(130, 200, "#1", 90, "#e8443c")
def torch(): return path("M30 60 H260 L330 20 H400 V200 H330 L260 160 H30Z", "#3a3a48", w=15) + rect(392, 14, 26, 192, "#fff6c0", 12, 6)
def crate(): return rect(30, 120, 940, 560, "url(#wood)", 20, 8) + rect(70, 160, 860, 480, "#b87440", 12) + "".join(path("M70 %g H930" % (280 + i * 120), w=12) for i in range(3)) + rect(180, 300, 640, 190, "#fffdf6", 14, 10) + txt(500, 440, "LOTTO FUND", 96, "#3a9a4a") + rect(0, 80, 1000, 70, "#d09050", 18, 8)


def drum():
    """the glass ball on its gold stand; open middle so the balls show"""
    s = path("M420 1400 L520 1200 H880 L980 1400Z", "url(#goldh)", w=20) + rect(340, 1390, 720, 170, "#8a2036", 20, 14) + "".join(circ(400 + i * 100, 1476, 26, "#fff0a8", 9) for i in range(7))
    s += circ(700, 660, 600, "#bfe6fa", 30, extra='fill-opacity=".16"') + circ(700, 660, 566, "none", 9, "#ffffff", 'opacity=".6"') + path("M250 420 Q340 220 520 150", stroke="#fff", w=40, extra='opacity=".75"') + path("M1140 860 Q1060 1060 900 1150", stroke="#fff", w=26, extra='opacity=".5"')
    return s + rect(610, 20, 180, 90, "url(#goldh)", 16, 12)


def sign(on=True):
    s = rect(20, 20, 1960, 760, "#c42c3c", 26, 60) + rect(90, 90, 1820, 620, "#2a1148", 16, 36) + txt(1000, 270, "JACKPOT", 190, "#ffe27a", 20) + txt(1000, 590, "$27,000,000", 260, "#ffffff", 26, "#e8443c")
    n = 0
    for i in range(25): s += circ(70 + i * 77.5, 55, 22, ("#fff6c0", "#ffb52e")[i % 2], 8) + circ(70 + i * 77.5, 745, 22, ("#ffb52e", "#fff6c0")[i % 2], 8)
    return s + "".join(circ(x, 130 + i * 78, 22, ("#fff6c0", "#ffb52e")[i % 2], 8) for x in (55, 1945) for i in range(8))


def podium(): return path("M40 90 H560 L520 900 H80Z", "url(#purple)", w=18) + rect(10, 30, 580, 90, "url(#goldh)", 17, 12) + circ(300, 420, 130, "#ffe27a", 15) + txt(300, 480, "$1", 160, "#c42c3c")
def rail(): return rect(20, 40, 1560, 170, "#bfe6fa", 18, 80, extra='fill-opacity=".28"') + path("M90 78 H1500", stroke="#fff", w=16, extra='opacity=".8"') + rect(120, 200, 80, 300, "url(#goldh)", 15, 6) + rect(1400, 200, 80, 300, "url(#goldh)", 15, 6)


# ------------------------------------------------------------------ walls (2600 x 3000, floor line at y = 2755)
FL = 2755
def skirting(c="#6a3a20"): return rect(0, FL - 120, 2600, 400, c, 14) + path("M0 %g H2600" % (FL - 96), stroke="#fff", w=9, extra='opacity=".3"')
def light(x, y, r, c="#fff0c0", k=.5): return '<ellipse cx="%g" cy="%g" rx="%g" ry="%g" fill="%s" opacity="%g" filter="url(#soft60)"/>' % (x, y, r, r * 1.1, c, k)


def ws_wall():
    """hero's workshop: boards, a window, pegboard with tools, shelf with boxes, cables"""
    s = rect(0, 0, 2600, 3000, "#c98e5a") + "".join(rect(i * 200, 0, 200, 3000, ("#d09a66", "#c48850")[i % 2], 10, 0, "#7a4a28") + path("M%g %g q18 200 0 420" % (i * 200 + 100, 300 + i * 317 % 1500), stroke="#8a5832", w=7, extra='opacity=".5"') for i in range(13)) + light(1300, 900, 900)
    s += rect(1740, 700, 640, 800, "#7a4a28", 20, 10)       # window frame; the pane is a hole filled by a card behind
    s += rect(230, 760, 760, 620, "#e8c48c", 18, 10) + "".join(circ(280 + i * 60, 810 + j * 60, 6, "#a87c48") for i in range(12) for j in range(9))
    s += '<g transform="translate(330 860) scale(.62)">%s</g>' % hammer() + path("M640 860 l60 60 v300 l-30 40 l-30 -40 v-300Z", "#e8443c", w=13) + circ(850, 960, 80, "none", 34) + circ(850, 960, 80, "none", 14, "#a8b0c0") + path("M760 1120 h180 l-20 60 h-140Z M830 1180 v130 h40 v-130", "#ffc83c", w=13)
    s += rect(180, 1620, 900, 50, "#8a5230", 16, 6) + "".join('<g transform="translate(%g %g) scale(.36)">%s</g>' % (x, 1410, boxc()) for x in (210, 480, 800)) + path("M1180 0 C1160 300 1240 500 1200 800 S1180 1500 1240 2600", w=15)
    return s + skirting()


def ws_pane(night):
    c = ("#121c50", "#2a3a88", "#4a5ab0") if night else ("#5ab0f0", "#a8dcfa", "#fff4d0"); s = '<defs>' + lin("pn", [(0, c[0]), (.6, c[1]), (1, c[2])]) + '</defs>' + rect(0, 0, 640, 800, "url(#pn)")
    s += "".join(circ(R.uniform(40, 600), R.uniform(40, 500), R.uniform(3, 6), "#fff") for _ in range(26)) + circ(450, 190, 70, "#fff6d8", 0) if night else circ(170, 190, 80, "#fff6c0") + "".join(circ(330 + i * 62, 330 + (i % 2) * 20, 60, "#fff", 0) for i in range(4))
    d = "M0 800 V620 Q160 520 330 610 T640 590 V800Z"; s += path(d, "#1f3a4a" if night else "#5aa04a", w=12)
    return s + rect(18, 18, 604, 764, "none", 36, 0, "#f2e0c0") + path("M320 0 V800 M0 400 H640", w=44) + path("M320 0 V800 M0 400 H640", stroke="#f2e0c0", w=22) + rect(0, 0, 640, 800, "none", 14)


def dr_wall():
    """apartment corridor with the hero's doorway (dark opening is a hole)"""
    hole = "M0 0H2600V3000H0Z M860 900V%gH1740V900Z" % FL; s = '<clipPath id="dh"><path clip-rule="evenodd" d="%s"/></clipPath><g clip-path="url(#dh)">' % hole
    s += rect(0, 0, 2600, 3000, "#5c9c94") + "".join(rect(i * 130, 0, 65, 3000, "#6aaca2") for i in range(20)) + "".join(path("M%g %g q16 -40 32 0 q-16 40 -32 0Z" % (i * 130 + 82, j * 170 + (i % 2) * 85), "#8cc8ba") for i in range(20) for j in range(11)) + light(430, 1000, 620, k=.6) + light(2200, 1000, 620, k=.6)
    s += rect(0, 1900, 2600, 1100, "#e8dcc0", 16) + "".join(rect(60 + i * 330, 1990, 270, 620, "#f4ead2", 12, 6) for i in range(8)) + skirting("#c8b890") + "</g>"
    s += path("M800 %g V850 H1800 V%g" % (FL, FL), w=116) + path("M800 %g V850 H1800 V%g" % (FL, FL), stroke="#8a5230", w=84) + path("M776 %g V826 H1824" % FL, stroke="#c48850", w=12)
    for x in (430, 2200): s += path("M%g 1090 l-110 -220 h220Z" % x, "#fff0b8", w=16) + rect(x - 22, 1090, 44, 90, "url(#gold)", 12)
    return s + circ(1300, 700, 74, "url(#goldb)", 14) + txt(1300, 728, "7", 84)


def dr_leaf(): return rect(10, 10, 860, 1830, "#b8582e", 22, 6) + "".join(rect(90 + i * 370, 110 + j * 620, 310, 520, "#c86a3a", 14, 8) + rect(120 + i * 370, 140 + j * 620, 250, 460, "#a84c26", 9, 6) for i in range(2) for j in range(2)) + rect(90, 1400, 680, 340, "#c86a3a", 14, 8) + circ(790, 960, 44, "url(#goldb)", 13) + circ(440, 330, 18, "#fff", 10)
def dr_in(): return rect(0, 0, 1000, 2000, "#3a2430") + light(500, 900, 420, "#ffb860", .55)


def st_wall():
    """television studio: violet curtain, star lights, stage edge"""
    s = rect(0, 0, 2600, 3000, "#5a2a8c") + "".join(path("M%g 0 C%g 900 %g 1900 %g 3000 H%g C%g 1900 %g 900 %g 0Z" % (i * 170, i * 170 + 22, i * 170 - 16, i * 170, i * 170 + 70, i * 170 + 54, i * 170 + 92, i * 170 + 70), "#3c1866", extra='opacity=".75" filter="url(#soft5)"') + path("M%g 0 C%g 900 %g 1900 %g 3000" % (i * 170, i * 170 + 22, i * 170 - 16, i * 170), w=10, extra='opacity=".8"') + path("M%g 0 V3000" % (i * 170 + 122), stroke="#b07ae8", w=20, extra='opacity=".5" filter="url(#soft5)"') for i in range(16)) + light(1300, 1500, 1100, "#ff9ae0", .45)
    for i in range(34): x, y = 80 + (i * 397) % 2460, 120 + (i * 211) % 1900; s += circ(x, y, 13, "#fff6c0", 5)
    s += "".join(path("M%g 0 V130 M%g 130 l-60 110 h120Z" % (x, x), "#3a3a48", w=16) for x in (350, 950, 1650, 2250))
    return s + rect(0, FL - 70, 2600, 320, "#ffb52e", 16) + "".join(circ(50 + i * 100, FL - 20, 28, "#fff6c0", 10) for i in range(26))


def hl_wall():
    s = rect(0, 0, 2600, 3000, "#e8d0a0") + "".join(path("M%g 0 V3000" % (i * 260), stroke="#c8a870", w=9) for i in range(11)) + light(1300, 900, 1000) + rect(0, 1980, 2600, 1020, "#7aa07a", 16) + "".join(rect(40 + i * 260, 2060, 190, 560, "#8ab48a", 11, 6) for i in range(10)) + skirting("#5a7a5a")
    for k, y in ((0, 420), (1, 640)): s += path("M0 %g Q650 %g 1300 %g T2600 %g" % (y, y + 190, y, y), w=10) + "".join(path("M%g %g l80 0 l-40 110Z" % (60 + i * 130, y + 78 * math.sin(math.pi * ((60 + i * 130) % 1300) / 1300) * (1 if i < 10 else -1) - 2), ("#e8443c", "#2c7ad0", "#ffc83c", "#3a9a4a")[(i + k) % 4], w=11) for i in range(19))
    for x in (500, 1900): s += rect(x, 900, 420, 720, "#8a5230", 18, 8) + rect(x + 40, 940, 340, 640, "#a8dcfa", 10) + path("M%g 940 V1580 M%g 1260 H%g" % (x + 210, x + 40, x + 380), w=20)
    return s


def gs_wall():
    """grocery shelves, full of goods"""
    q = random.Random(5); s = rect(0, 0, 2600, 3000, "#f2e4c4") + rect(0, 0, 2600, 560, "#3a9a6a", 16) + "".join(rect(i * 260, 560, 130, 120, "#e8443c", 11) + rect(i * 260 + 130, 560, 130, 120, "#fff", 11) for i in range(10)) + txt(1300, 380, "FRESH &amp; CHEAP", 260, "#fff6c0", 24)
    for r in range(5):
        y = 1130 + r * 400; s += rect(0, y - 400, 2600, 400, ("#d8b888", "#d0ae7c")[r % 2]) + path("M0 %g H2600" % (y - 380), stroke="#000", w=50, extra='opacity=".14" filter="url(#soft5)"'); x = 30
        while x < 2540:
            w = q.choice((90, 110, 130, 160)); h = q.uniform(170, 290); c = q.choice(("#e8443c", "#2c7ad0", "#ffc83c", "#3a9a4a", "#ee7424", "#8a4ac0", "#f08cb0", "#48b0b4")); k = q.randrange(3)
            if k == 0: s += rect(x, y - h - 20, w, h, c, 11, 8) + rect(x + 12, y - h * .66 - 20, w - 24, h * .3, "#fff8e6", 7, 4)
            elif k == 1: s += path("M%g %g v%g h%g v%g l%g -50 v-40 h%g v40Z" % (x, y - h * .7 - 20, h * .7, w, -h * .7, -w * .3, -w * .4), c, w=11) + rect(x + 8, y - h * .45 - 20, w - 16, h * .24, "#fff8e6", 7)
            else: s += rect(x, y - h * .7 - 20, w, h * .7, c, 11, 16) + circ(x + w / 2, y - h * .35 - 20, w * .28, "#fff8e6", 7) + path("M%g %g H%g" % (x + 4, y - h * .7 - 2, x + w - 4), stroke="#fff", w=8, extra='opacity=".6"')
            x += w + q.uniform(8, 30)
        s += rect(0, y - 24, 2600, 46, "#8a5230", 13) + "".join(rect(120 + i * 420, y - 16, 110, 40, "#fff6c0", 7, 4) for i in range(6))
    return s


def wh_wall():
    """warehouse: steel racks stacked with ticket boxes, hanging lamps"""
    s = rect(0, 0, 2600, 3000, "#4a5878") + "".join(path("M%g 0 V3000" % (i * 130), stroke="#3a4662", w=12) for i in range(21)) + light(700, 700, 700, "#ffdf9a", .55) + light(1900, 700, 700, "#ffdf9a", .55)
    for r in range(4):
        y = 1080 + r * 560
        for i in range(9):
            if (i * 3 + r) % 7 != 3: s += '<g transform="translate(%g %g) scale(.43)">%s</g>' % (14 + i * 288, y - 258, boxc())
        s += rect(0, y - 4, 2600, 54, "#e87a2c", 15)
    s += "".join(rect(x, 560, 56, 2440, "#2c5a9a", 15) for x in (0, 860, 1720, 2544)) + "".join(path("M%g 0 V200" % x, w=14) + path("M%g 330 Q%g 90 %g 330Z" % (x - 150, x, x + 150), "#e8443c", w=16) + circ(x, 340, 42, "#fff6c8", 11) for x in (700, 1900))
    return s


def of_wall():
    s = rect(0, 0, 2600, 3000, "#7a8a5c") + "".join(rect(i * 200, 0, 100, 3000, "#849466") for i in range(13)) + light(1300, 1000, 1000) + rect(860, 560, 900, 980, "#5a3018", 20, 8) + rect(910, 610, 800, 880, "#a8dcfa", 12) + "".join(rect(900, 620 + i * 72, 820, 40, "#f2e0c0", 9, 6) for i in range(12)) + path("M1640 600 V1500", w=8)
    s += rect(120, 620, 560, 2140, "url(#darkw)", 20, 8) + "".join(rect(160, 680 + j * 400, 480, 340, "#3a1e12", 11) + "".join(rect(172 + i * 58, 700 + j * 400 + (i * 29 % 50), 52, 318 - (i * 29 % 50), ("#7a2030", "#24508c", "#3a7a4a", "#b87818", "#54288a")[(i + j) % 5], 9, 4) + rect(180 + i * 58, 770 + j * 400, 36, 22, "#f6c94a") for i in range(8)) for j in range(5))
    s += rect(1920, 720, 480, 380, "url(#goldh)", 16, 6) + rect(1965, 765, 390, 290, "#fffdf6", 10) + txt(2160, 880, "STATE", 70, "#24508c") + txt(2160, 975, "LOTTERY", 78, "#c42c3c") + rect(1960, 1240, 400, 300, "#8a5230", 16, 6) + rect(1996, 1276, 328, 228, "#ffe6c0", 10) + circ(2160, 1370, 60, "#fff", 12) + path("M2080 1500 q80 -90 160 0Z", "#24508c", w=12)
    return s + skirting("#4a2c1a")


def tiles(c1, c2, n=5, line="#5a4a44"): return rect(0, 0, 2000, 2000, c1) + "".join(rect(i * 2000 / n, j * 2000 / n, 2000 / n, 2000 / n, (c1, c2)[(i + j) % 2], 9, 0, line) + path("M%g %g h%g" % (i * 2000 / n + 30, j * 2000 / n + 26, 1200 / n), stroke="#fff", w=7, extra='opacity=".4"') for i in range(n) for j in range(n))
def boards(c1, c2, line, n=10):
    s = rect(0, 0, 2000, 2000, c1); w = 2000 / n
    for i in range(n): x = i * w; s += (rect(x, 0, w, 2000, c2) if i % 2 else "") + path("M%g 0 V2000" % x, stroke=line, w=11) + path("M%g %g q12 160 0 340" % (x + 90, 200 + (i * 370) % 1300), stroke=line, w=6, extra='opacity=".4"') + path("M%g %g h%g" % (x, (i * 613) % 2000, w), stroke=line, w=10)
    return s


def glint():
    return "".join('<path d="M128 0 C134 100 156 122 256 128 C156 134 134 156 128 256 C122 156 100 134 0 128 C100 122 122 100 128 0Z" fill="#fff" opacity="%g" %s/>' % (o, e) for o, e in ((.8, 'filter="url(#soft5)"'), (1, "")))


HB = (190, 300, 820, 720)
bd = lambda c, **k: (lambda: suit(c, **k))
RIG = {"b_hero": (lambda: vest("mustard"), BX), "b_robe": (robe_bath, BX), "b_host": (bd("red", tie="#20202a", bow=True, pants="#20202a"), BX), "b_acc": (bd("grey", tie="#2c7ad0", pants="#3c4558"), BX), "b_acc2": (bd("brown", tie="#3a9a4a", pants="#4a2a18"), BX), "b_boss": (bd("navy", tie="#ffc83c", pants="#1a2648"), BX), "b_fbi": (jacket_fbi, BX),
       "b_cash": (lambda: tee("white", stripe="#e8443c", apron="green"), BX), "b_mgr": (lambda: tee("blue", apron="red"), BX), "b_t1": (lambda: tee("teal"), BX), "b_t2": (lambda: tee("orange", stripe="#ffe0b0"), BX), "b_t3": (lambda: tee("purple", text="44"), BX), "b_t4": (lambda: tee("pink", pants="#54288a"), BX), "b_t5": (lambda: tee("green", stripe="#d8f0cc"), BX),
       "h_hero": (hero_top, HT), "h_curl": (curlers, HT), "h_pomp": (pomp, HT), "h_part": (lambda: hair_part("#3a2a2c", "#181014"), HT), "h_red": (lambda: hair_part("#b8582e", "#6a2c12", -1), HT), "h_bald": (bald, HT), "h_pony": (pony, HT), "h_fed": (lambda: fedora(), HT), "h_visor": (visor, HT), "h_bun": (bun, HT), "h_afro": (afro, HT), "h_cap": (lambda: capb("blue"), HT), "h_capr": (lambda: capb("red"), HT), "h_grey": (lambda: hair_part("#d0ccd8", "#8a869a"), HT),
       "hd_shades": (lambda: C.head(), (230, 300, 740, 700)), "hd_moust": (lambda: C.head(), (230, 300, 740, 700)),
       "r_f_cool": (lambda: shades() + path("M%g %g h90" % (X - 76, Y + 104), w=15) + C.brow(X - 120, Y - 110, 58, 8, 10) + C.brow(X + 60, Y - 110, 58, -8, 10), (200, 400, 840, 520)), "r_f_cool2": (lambda: shades() + path("M%g %g q50 -40 100 0" % (X - 80, Y + 112), w=15) + C.brow(X - 120, Y - 130, 58, -16, 12) + C.brow(X + 60, Y - 130, 58, 16, 12), (200, 400, 840, 520)),
       "p_case": (lambda: '<g transform="translate(350 560)">%s</g>' % case(), (340, 560, 520, 420)), "p_tk": (lambda: '<g transform="translate(340 400)">%s</g>' % ticket(0), (340, 400, 520, 300)), "p_win": (lambda: '<g transform="translate(340 400)">%s</g>' % ticket(99, win=True), (340, 400, 520, 300)), "p_bill": (lambda: '<g transform="translate(400 440)">%s</g>' % bill(), (400, 440, 400, 200)), "p_bag": (lambda: '<g transform="translate(440 560)">%s</g>' % bag(), (440, 560, 320, 440)), "p_mag": (lambda: '<g transform="translate(220 220)">%s</g>' % mag(), (200, 200, 470, 470)), "p_torch": (lambda: '<g transform="translate(540 490)">%s</g>' % torch(), (540, 490, 430, 220)), "p_mug": (lambda: '<g transform="translate(330 440)">%s</g>' % mug(), (330, 440, 330, 300)), "p_ham": (lambda: '<g transform="translate(396 20)">%s</g>' % hammer(), (396, 20, 400, 700)), "p_stack": (lambda: '<g transform="translate(345 300)">%s</g>' % stack(), (345, 300, 520, 390))}
SETS = {**{"tk%d" % i: (520, 300, (lambda i=i: ticket(i))) for i in range(6)}, "tk_win": (520, 300, lambda: ticket(99, win=True)), "tk_back": (520, 300, lambda: rect(10, 10, 500, 280, "#f4ead2", 13, 12) + txt(260, 190, "LOTTO", 110, "#d8c8a0")), **{"ball%d" % i: (260, 260, (lambda i=i: ball(i))) for i in range(12)}, "bill": (400, 200, bill),
        "pileA": (2400, 900, lambda: pile(2400, 900, 620, 1)), "pileB": (1700, 700, lambda: pile(1700, 700, 330, 4)), "pileC": (1100, 420, lambda: pile(1100, 420, 130, 8)), "stack": (520, 390, stack), "printer": (900, 480, printer), "cal": (560, 700, cal), "lampw": (400, 420, bulbw), "boxo": (710, 660, boxo), "boxc": (700, 610, boxc), "counter": (2600, 1060, counter), "register": (740, 610, register), "clock": (600, 600, clock), "handh": (120, 600, lambda: hand_(130, 34)), "handm": (120, 600, lambda: hand_(200, 24)), "shutter": (2600, 1800, shutter), "desk": (2200, 940, desk), "book": (1200, 680, book), "bookcl": (800, 260, bookcl), "rules": (1200, 1200, rules), "crate": (1000, 700, crate), "drum": (1400, 1580, drum), "sign": (2000, 800, sign), "podium": (600, 920, podium), "rail": (1600, 520, rail), "mug": (330, 300, mug), "hammer": (400, 700, hammer),
        "ws_wall": (2600, 3000, ws_wall), "ws_day": (640, 800, lambda: ws_pane(False)), "ws_night": (640, 800, lambda: ws_pane(True)), "dr_wall": (2600, 3000, dr_wall), "dr_leaf": (880, 1850, dr_leaf), "dr_in": (1000, 2000, dr_in), "st_wall": (2600, 3000, st_wall), "hl_wall": (2600, 3000, hl_wall), "gs_wall": (2600, 3000, gs_wall), "wh_wall": (2600, 3000, wh_wall), "of_wall": (2600, 3000, of_wall),
        "fl_wood": (2000, 2000, lambda: boards("#a8683c", "#98602f", "#5a3018")), "fl_hall": (2000, 2000, lambda: boards("#d8a860", "#cc9a50", "#8a5c28")), "fl_shop": (2000, 2000, lambda: tiles("#f4ecd8", "#8cc0b0")), "fl_conc": (2000, 2000, lambda: tiles("#8c94a8", "#848ca0", 3, "#5a6278")), "fl_stage": (2000, 2000, lambda: tiles("#e0508c", "#c43a78", 4, "#7a1c48")), "fl_carp": (2000, 2000, lambda: rect(0, 0, 2000, 2000, "#8a3a3c") + "".join(circ(100 + i * 200, 100 + j * 200, 34, "#a8504c") for i in range(10) for j in range(10))), "glint": (256, 256, glint)}
DEFS = (C.defs() + "".join(cloth(k, v) for k, v in COL.items()) + lin("beige", [(0, "#fbf4e2"), (.5, "#e8dcc2"), (1, "#bfae8c")]) + lin("wood", [(0, "#d89a5c"), (.5, "#b87440"), (1, "#8a5028")]) + lin("darkw", [(0, "#8a4e2c"), (.5, "#6a3a20"), (1, "#4a2614")]) + lin("card", [(0, "#dfae72"), (.5, "#c99258"), (1, "#a06c38")]) +
        '<filter id="soft60" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="150"/></filter>')


def one(nm):
    if nm in RIG: fn, (x, y, w, h) = RIG[nm]
    else: (w, h, fn), x, y = SETS[nm], 0, 0
    c = Canvas(w, h); c.d(DEFS); c.add('<g transform="translate(%g %g)"><g%s>%s</g></g>' % (-x, -y, "" if nm[:2] in ("tk", "ba", "gl") else ' filter="url(#hand)"', fn())); c.png(os.path.join(HERE, "art", nm + ".png")); return nm


if __name__ == "__main__":
    from multiprocessing.pool import ThreadPool
    for n in ThreadPool(4).imap_unordered(one, sys.argv[1:] or list(RIG) + list(SETS)): print(n, end=" ", flush=True)
    p = HERE + "/art/rig.json"; b = json.load(open(p)); b.update({k: v[1] for k, v in RIG.items()}); json.dump(b, open(p, "w"))
