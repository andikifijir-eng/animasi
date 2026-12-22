"""T10 art: new cast (home, bank, shop, court), papers, screens, wall pictures. python art_bank.py [name ...]. Helpers from T08/art_box.py."""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE + "/../T08-heavy-box"]
import art_box as B
from art_box import *
HERE = os.path.dirname(os.path.abspath(__file__))
COL4 = dict(hood=("#7a2c06", "#ffb060", "#f0822c", "#d46a1c"), bvest=("#0c2a44", "#5a9ccc", "#2a6696", "#20527c"), pin=("#14182c", "#66709c", "#363e62", "#2a3050"), jrobe=("#060610", "#4a4a62", "#1e1e2c", "#161622"), law=("#1a2030", "#7484a4", "#46546e", "#384458"), lawr=("#2c1024", "#a06088", "#6a3258", "#542646"), lawg=("#10261e", "#5c9478", "#305e4a", "#264c3c"), apr=("#5a0c14", "#f06468", "#cc3038", "#ac242c"))


# ------------------------------------------------------------------ bodies
def hoodie():
    s = path("M470 872 Q603 1090 736 872 Q700 1010 603 1050 Q506 1010 470 872Z", "#c85e18", w=13) + path("M536 880 Q603 960 670 880Z", "#fffaf2", w=11) + "".join(path("M%g 1010 q%g 70 %g 150" % (603 + q * 46, q * 10, q * 4), w=17) + path("M%g 1010 q%g 70 %g 150" % (603 + q * 46, q * 10, q * 4), stroke="#fff6e4", w=8) + circ(603 + q * 50, 1166, 10, "#fff6e4", 6) for q in (-1, 1))
    s += path("M474 1310 H732 L776 1480 H430Z", "#dc7220", w=12) + path("M474 1310 L430 1480 M732 1310 L776 1480", w=12) + rect(380, 1520, 460, 90, "#c05c18", 12) + "".join(path("M%g 1530 V1600" % x, w=6, extra='opacity=".4"') for x in range(410, 820, 34)) + path("M452 1130 l34 26 M760 1120 l-30 30", w=8, extra='opacity=".45"')
    return torso("bhood", g("hood"), s)


def banker():
    """clerk: pale shirt, blue knitted waistcoat, short bow tie, name badge, pens"""
    s = path("M500 870 L603 1130 L706 870Z", "#fffdfb", w=12) + path("M494 872 L603 1150 L712 872 H840 V1600 H370 V872Z", g("bvest"), w=13) + "".join(path("M%g %g l20 20 l-20 20 l-20 -20Z" % (440 + i * 82, 1210 + j * 78), "#7ab8e0", w=0, extra='opacity=".55"') for i in range(5) for j in range(5)) + path("M603 1150 V1600", w=9) + "".join(circ(603, 1210 + i * 74, 12, "#ffe9b0", 6) for i in range(5))
    s += path("M603 950 l-84 -44 v90Z M603 950 l84 -44 v90Z", "#e8b030", w=12) + circ(603, 951, 20, "#e8b030", 10) + rect(674, 1130, 110, 52, "#fffdf6", 9, 6) + path("M690 1156 h78", stroke="#8a8698", w=8) + path("M440 1120 v66 M462 1112 v74", w=16) + path("M440 1120 v60", stroke="#e0404c", w=7) + path("M462 1112 v68", stroke="#3a9a5a", w=7) + rect(420, 1160, 74, 80, "#245a86", 9, 6); return torso("bbank", g("shirt"), s)


def owner():
    """bank owner: chalk stripe double breasted suit, gold tie, watch chain, red flower"""
    s = path("M500 870 L603 1190 L706 870Z", "#fffdfb", w=12) + path("M578 926 h50 l-10 50 l34 160 l-49 70 l-49 -70 l34 -160Z", "#e8b030", w=12) + "".join(path("M572 %g l62 -30" % (1040 + i * 46), stroke="#a87414", w=9) for i in range(4))
    s += path("M494 870 L430 1030 L520 1062 L600 1250 L590 1600 H370 V900Z M712 870 L776 1030 L686 1062 L606 1250 L640 1600 H840 V900Z", g("pin"), w=13) + "".join(path("M%g 900 V1600" % x, stroke="#c8d0f0", w=4, extra='opacity=".5"') for x in (400, 434, 468, 502, 536, 670, 704, 738, 772, 806)) + "".join(circ(603 + q * 58, 1320 + i * 92, 15, "url(#goldb)", 7) for q in (-1, 1) for i in range(2)) + circ(452, 1104, 30, "#e0303c", 10) + path("M440 1100 q12 -14 24 0 q-6 14 -16 8", w=6) + path("M700 1210 l64 -16 l8 44 l-60 14Z", "#fffaf0", w=9); return torso("bown", g("pin"), s)


def judge():
    s = path("M530 868 L603 940 L676 868Z", "#fffdfb", w=11) + path("M572 930 h62 l26 210 l-57 -22 l-57 22Z", "#fffdfb", w=12) + path("M603 940 V1120", stroke="#c8c4d8", w=7) + "".join(path("M%g %g Q%g 1250 %g 1620" % (603 + q * a, 890, 603 + q * (a + 34), 603 + q * (a + 26)), stroke="#4c4c66", w=11) for q in (-1, 1) for a in (70, 118, 160)) + path("M452 880 L530 1600 M754 880 L676 1600", stroke="#8c2434", w=30) + path("M452 880 L530 1600 M754 880 L676 1600", w=7, extra='opacity=".6"'); return torso("bjud", g("jrobe"), s)


def lawyer(c, tie, pin="#f6c94a"):
    s = path("M506 870 L603 1200 L700 870Z", "#fffdfb", w=12) + path("M582 926 h42 l-8 46 l28 170 l-41 60 l-41 -60 l28 -170Z", tie, w=12) + path("M494 872 L446 1010 L524 1036 L590 1280 L570 1600 H370 V900Z M712 872 L760 1010 L682 1036 L616 1280 L636 1600 H840 V900Z", g(c), w=13) + circ(470, 1090, 15, pin, 7) + circ(603, 1330, 14, "#15131a", 6) + circ(603, 1420, 14, "#15131a", 6) + path("M430 1400 h90 M690 1400 h90", w=11); return torso("bl" + c, g(c), s)


def cashier():
    s = path("M530 872 L603 970 L676 872Z", "#fff", w=11) + "".join(path("M%g 860 V1600" % x, stroke="#e8b4b4", w=12) for x in range(400, 830, 46)) + path("M486 870 L500 1080 H706 L720 870", w=40) + path("M486 870 L500 1080 H706 L720 870", stroke="#cc3038", w=22) + path("M476 1070 H730 L770 1600 H436Z", g("apr"), w=13) + rect(520, 1150, 166, 60, "#fffdf6", 10, 8) + txt(603, 1196, "HELLO", 42, "#c42c3c") + path("M500 1330 H706 V1440 Q603 1480 500 1440Z", "#ac242c", w=11); return torso("bcash", g("shirt"), s)


# ------------------------------------------------------------------ hair and heads
def messy():
    d = smooth([(X - 330, Y + 30), (X - 366, Y - 110), (X - 420, Y - 210), (X - 330, Y - 246), (X - 330, Y - 370), (X - 220, Y - 350), (X - 150, Y - 452), (X - 60, Y - 384), (X + 40, Y - 470), (X + 110, Y - 384), (X + 230, Y - 420), (X + 260, Y - 320), (X + 376, Y - 300), (X + 340, Y - 190), (X + 384, Y - 90), (X + 328, Y + 20), (X + 290, Y - 110), (X + 214, Y - 190), (X + 150, Y - 120), (X + 60, Y - 200), (X - 20, Y - 124), (X - 110, Y - 206), (X - 190, Y - 116), (X - 270, Y - 140)], k=.13)
    return cap(d, "#8a4e26", "".join(path("M%g %g q%g -70 %g -120" % (X + a, Y - 200 + b, c, e), stroke="#5e3014", w=14) for a, b, c, e in ((-250, 20, -30, 10), (-120, -30, -10, 40), (30, -40, 20, 60), (170, -20, 40, 50), (280, 40, 30, 20))) + shine(X - 200, Y - 300, .9), "mes")
def comb():
    """clerk: thin hair combed over, big round glasses"""
    s = path(smooth([(X - 318, Y + 40), (X - 350, Y - 90), (X - 300, Y - 190), (X - 262, Y - 80), (X - 276, Y + 40)]), "#c88a3c", w=17) + path(smooth([(X + 318, Y + 40), (X + 350, Y - 90), (X + 300, Y - 190), (X + 262, Y - 80), (X + 276, Y + 40)]), "#c88a3c", w=17)
    s += "".join(path("M%g %g Q%g %g %g %g" % (X - 290, Y - 190 - i * 26, X - 20, Y - 420 - i * 26, X + 250, Y - 236 - i * 14), w=26) + path("M%g %g Q%g %g %g %g" % (X - 290, Y - 190 - i * 26, X - 20, Y - 420 - i * 26, X + 250, Y - 236 - i * 14), stroke="#c88a3c", w=11) for i in range(4))
    return s
def glassesr(c="#cfeefa"): return "".join(circ(X - 34 + q * 84, Y - 4, 88, c, 15, extra='fill-opacity=".10"') for q in (-1, 1)) + path("M%g %g q14 -18 26 0" % (X - 40, Y - 14), w=14) + path("M%g %g L%g %g M%g %g L%g %g" % (X - 206, Y - 20, X - 316, Y - 50, X + 138, Y - 20, X + 312, Y - 50), w=14)
def silver():
    """owner: silver hair brushed back at the sides, bald top shine, thick grey brows are in the face"""
    s = "".join(path(smooth([(X + q * 300, Y + 90), (X + q * 372, Y + 20), (X + q * 392, Y - 110), (X + q * 350, Y - 220), (X + q * 256, Y - 262), (X + q * 276, Y - 130), (X + q * 262, Y)]), "#d8d8e6", w=18) + path("M%g %g q%g -80 %g -170" % (X + q * 322, Y + 40, q * 26, -q * 10), stroke="#9a9ab0", w=11) + path("M%g %g q%g -60 %g -150" % (X + q * 350, Y - 10, q * 14, -q * 30), stroke="#9a9ab0", w=11) for q in (-1, 1))
    return s + path("M%g %g q70 -56 170 -40" % (X - 170, Y - 258), stroke="#fff", w=20, extra='opacity=".8"')
def curls():
    """judge: short grey curls and half glasses"""
    s = "".join(circ(x, y, 66, "#b8b4c8", 17) for x, y in [(X + 336 * math.cos(a), Y - 60 - 270 * math.sin(a)) for a in [(-.10 + i * .34) for i in range(11)]]) + "".join(circ(x, y, 70, "#cac6d8", 0) for x, y in [(X + 262 * math.cos(a), Y - 90 - 216 * math.sin(a)) for a in [(.3 + i * .32) for i in range(9)]]) + "".join(path("M%g %g q30 -34 56 0" % (X - 230 + i * 92, Y - 300 + 20 * abs(i - 2)), stroke="#8c88a0", w=11) for i in range(5))
    return s
def bob(c="#2a1a2e", hi="#5e4468"):
    d = smooth([(X - 356, Y + 210), (X - 392, Y + 20), (X - 372, Y - 200), (X - 240, Y - 366), (X, Y - 404), (X + 240, Y - 366), (X + 372, Y - 200), (X + 392, Y + 20), (X + 356, Y + 210), (X + 282, Y + 200), (X + 292, Y - 60), (X + 190, Y - 150), (X - 60, Y - 160), (X - 270, Y - 90), (X - 286, Y + 200)]); return cap(d, c, "".join(path("M%g %g Q%g %g %g %g" % (X - 330 + i * 26, Y + 180, X - 380 + i * 60, Y - 200, X - 100 + i * 70, Y - 370), stroke=hi, w=10) for i in range(3)) + shine(X - 190, Y - 300, 1.0), "bob")
def flat(c="#d8a040", hi="#a87424"): return cap(smooth([(X - 326, Y - 40), (X - 350, Y - 200), (X - 310, Y - 400), (X - 150, Y - 436), (X + 40, Y - 424), (X + 200, Y - 440), (X + 320, Y - 396), (X + 350, Y - 200), (X + 326, Y - 40), (X + 280, Y - 176), (X, Y - 214), (X - 280, Y - 176)]), c, "".join(path("M%g %g v-150" % (X - 260 + i * 74, Y - 230), stroke=hi, w=11) for i in range(8)), "flt")
def capr(): return cap(smooth([(X - 330, Y - 130), (X - 340, Y - 280), (X - 200, Y - 396), (X, Y - 420), (X + 200, Y - 396), (X + 340, Y - 280), (X + 330, Y - 130), (X, Y - 176)]), "#e0404c", path("M%g %g V%g" % (X, Y - 430, Y - 160), w=8) + circ(X, Y - 280, 66, "#fffdf6", 11) + txt(X, Y - 250, "$", 86, "#2c8a4c"), "cpr") + path(smooth([(X - 330, Y - 140), (X, Y - 200), (X + 330, Y - 140), (X + 372, Y - 70), (X, Y - 110), (X - 372, Y - 70)]), "#a82430", w=18)
def tache(c="#d8d8e6"): return C.head() + "".join(path(smooth([(X - 34, Y + 100), (X - 34 + q * 84, Y + 74), (X - 34 + q * 180, Y + 100), (X - 34 + q * 226, Y + 74), (X - 34 + q * 180, Y + 146), (X - 34 + q * 76, Y + 142)]), c, w=16) for q in (-1, 1))


# ------------------------------------------------------------------ papers. All words are real; no bank name
R7 = random.Random(3); GEO = 'font-family="Georgia" style="font-variant-numeric:lining-nums"'; ARI = 'font-family="Arial"'
def tx(x, y, s, size, c="#2a2a38", b=400, a="start", f=GEO, extra=""): return '<text x="%g" y="%g" font-size="%g" fill="%s" font-weight="%d" text-anchor="%s" %s %s>%s</text>' % (x, y, size, c, b, a, f, extra, s)
LEG = "The holder agrees to pay all sums due under this agreement on demand and accepts that the bank may change any of these terms at any time and for any reason without asking first The holder further agrees that silence means yes and that reading this far is not required Charges may be added to other charges and those charges may also be charged".split()
def fine(x, y, w, n, size, c="#5a5a68", lead=1.45, seed=1):
    r = random.Random(seed); s = ""; i = r.randrange(len(LEG))
    for k in range(n):
        L = ""; cw = size * .47
        while (len(L) + 9) * cw < w: L += LEG[i % len(LEG)] + " "; i += 1
        s += tx(x, y + k * size * lead, L, size, c, extra='textLength="%g"' % w)
    return s
def seal(x, y, r, c="#1e3f7a"): return circ(x, y, r, c) + circ(x, y, r * .86, "none", r * .04, "#e8d8a0") + path("M%g %g L%g %g L%g %gZ" % (x - r * .6, y - r * .22, x, y - r * .62, x + r * .6, y - r * .22), "#e8d8a0") + "".join(rect(x + a * r - r * .07, y - r * .16, r * .14, r * .5, "#e8d8a0") for a in (-.42, -.14, .14, .42)) + rect(x - r * .6, y + r * .38, r * 1.2, r * .13, "#e8d8a0")
def offer():
    """the letter everybody throws away: huge happy words, tiny grey ones at the foot"""
    s = rect(0, 0, 1000, 1400, "#f6f1e4") + rect(0, 0, 1000, 330, "#1d5fa8") + path("M0 330 Q500 420 1000 330 V300 H0Z", "#1d5fa8") + seal(130, 130, 82) + tx(560, 130, "YOU ARE", 92, "#fff", 900, "middle", ARI) + tx(560, 240, "APPROVED!", 118, "#ffd84a", 900, "middle", ARI) + tx(500, 500, "YOUR NEW CREDIT CARD", 64, "#23324e", 900, "middle", ARI) + tx(500, 850, "13%", 420, "#d2232f", 900, "middle", ARI) + tx(500, 940, "INTEREST. WOW.", 74, "#23324e", 900, "middle", ARI)
    s += '<g transform="rotate(-6 500 1080)">' + rect(300, 1000, 400, 200, "#2a7ab8", 0, 22) + rect(300, 1040, 400, 38, "#15304c") + rect(334, 1110, 62, 46, "#e8c050", 0, 8) + tx(334, 1186, "0000 0000 0000", 32, "#fff", 700, f=ARI) + "</g>"
    return s + fine(60, 1268, 880, 7, 11.5, "#77736a") + tx(60, 1268 + 7 * 16.7, "The interest rate is 45%.", 11.5, "#77736a")
def contract(rate="45%", fees="ALL OF THEM", lim="LOW", extra=0, sig=0, bank=0):
    """the agreement. extra: 0 none, 1 the added line; sig: his name; bank: signature and stamp of the bank"""
    s = rect(0, 0, 1000, 1400, "#f6f3ea") + seal(500, 110, 66) + tx(500, 246, "CREDIT CARD AGREEMENT", 54, "#1c2438", 700, "middle") + path("M80 280 H920", stroke="#1c2438", w=4) + fine(80, 330, 840, 6, 17, seed=2); y = 545
    for a, b in (("INTEREST", rate), ("FEES", fees), ("LIMIT", lim)): s += path("M80 %g H920" % (y - 52), stroke="#b8b4a8", w=2) + tx(100, y + 14, a, 46, "#1c2438", 700) + tx(900, y + 14, b, 52, "#c01c2a" if extra == 0 and rate == "45%" else "#15703a", 700, "end"); y += 92
    s += path("M80 %g H920" % (y - 52), stroke="#b8b4a8", w=2) + fine(80, y, 840, 8, 17, seed=5) + fine(80, 1006, 840, 4, 12, "#77736a", seed=9)
    if extra: s += tx(80, 1088, "If the bank ever cancels this card, the bank owes the holder $180,000.", 24.6, "#15131a", 700, extra='textLength="840"')
    s += path("M80 1250 H440 M560 1250 H920", stroke="#1c2438", w=3) + tx(80, 1282, "THE CARD HOLDER", 20, "#77736a", f=ARI) + tx(560, 1282, "THE BANK", 20, "#77736a", f=ARI)
    if sig: s += path("M110 1236 q20 -110 52 -96 q26 14 -40 100 q60 -70 84 -50 q14 20 -10 44 q40 -50 62 -30 q8 26 20 20 q50 -60 60 -20 q6 30 86 -26", stroke="#1c3fa8", w=7)
    if bank: s += path("M590 1240 q-6 -120 44 -120 q50 14 -30 64 q80 0 44 52 q50 -10 60 -46 q10 40 26 40 q20 -44 32 -42 q0 40 22 38 q26 -40 40 -36 q-4 30 92 6", stroke="#15131a", w=8)
    if bank > 1: s += '<g transform="rotate(-11 820 1222)" opacity=".86">' + circ(820, 1222, 96, "none", 9, "#c01c2a") + circ(820, 1222, 75, "none", 4, "#c01c2a") + tx(820, 1220, "BANK", 45, "#c01c2a", 900, "middle", ARI) + tx(820, 1254, "APPROVED", 25, "#c01c2a", 900, "middle", ARI) + "</g>"
    return s
def bill():
    s = rect(0, 0, 1000, 1400, "#f8efe6") + rect(0, 0, 1000, 210, "#b81c2a") + tx(500, 148, "PAY NOW", 140, "#fff", 900, "middle", ARI); y = 340
    for a, b in (("WHAT YOU SPENT", "$575"), ("INTEREST", "+ + +"), ("FEES", "+ + +"), ("LATE FEES", "+ + +")): s += tx(70, y, a, 58, "#2a2a38", 700, f=ARI) + tx(930, y, b, 62, "#2a2a38" if y < 400 else "#b81c2a", 900, "end", ARI) + path("M70 %g H930" % (y + 34), stroke="#c8b8ac", w=4); y += 130
    return s + tx(70, 930, "TOTAL", 90, "#15131a", 900, f=ARI) + tx(930, 1140, "$1,360", 236, "#b81c2a", 900, "end", ARI) + path("M70 1180 H930", stroke="#b81c2a", w=12) + fine(70, 1240, 860, 6, 14)
def lawsuit(): return rect(0, 0, 1000, 1400, "#f6f3ea") + tx(500, 300, "HIM", 190, "#1c2438", 700, "middle") + tx(500, 430, "versus", 80, "#77736a", 400, "middle") + tx(500, 620, "THE BANK", 170, "#b81c2a", 700, "middle") + path("M100 700 H900", stroke="#1c2438", w=8) + tx(500, 900, "$700,000", 190, "#15703a", 700, "middle") + fine(100, 1000, 800, 10, 20)
def card():
    s = rect(0, 0, 860, 540, "#1f6fae") + path("M0 540 L0 330 Q300 180 860 260 V540Z", "#2f8ccc") + path("M0 540 L0 440 Q360 300 860 400 V540Z", "#46a4de") + seal(740, 110, 70) + rect(70, 170, 130, 96, "#e8c050", 0, 14) + path("M70 218 H200 M112 170 V266 M158 170 V266", stroke="#a87c1c", w=5) + tx(70, 380, "0000 0000 0000 0000", 64, "#fff", 700, f=ARI) + tx(70, 470, "NO LIMIT", 48, "#ffe27a", 700, f=ARI); return s
def cardb(): return rect(0, 0, 860, 540, "#1f6fae") + rect(0, 70, 860, 110, "#15202c") + rect(60, 240, 560, 80, "#f4f0e4") + tx(640, 298, "000", 50, "#fff", 700, f=ARI)
def enve(): return rect(0, 0, 1000, 620, "#efe6d2") + path("M0 0 L500 360 L1000 0", "none", "#c8b894", 8) + tx(500, 500, "TO THE BANK", 84, "#2a3a5c", 700, "middle") + rect(830, 440, 120, 140, "#d2404c") + tx(890, 530, "1", 80, "#fff", 700, "middle")
def enver(): return rect(0, 0, 1000, 620, "#f2e4dc") + rect(0, 0, 1000, 90, "#b81c2a") + '<g transform="rotate(-8 500 360)">' + rect(170, 230, 660, 230, "none", 20, 20, "#b81c2a") + tx(500, 400, "OVERDUE", 116, "#b81c2a", 900, "middle", ARI) + "</g>"
def screen(k):
    """his computer: the scanned page, the number being changed"""
    s = rect(0, 0, 1280, 960, "#2c6e8e") + rect(0, 910, 1280, 50, "#d8d4c8") + rect(14, 918, 130, 34, "#3a9a5a", 0, 6) + rect(110, 50, 1060, 830, "#d8d4c8") + rect(114, 54, 1052, 48, "#1c3f8a") + tx(134, 90, "contract_final.doc", 32, "#fff", 700, f=ARI) + "".join(rect(1040 + i * 42, 62, 34, 32, "#d8d4c8") for i in range(3)) + rect(124, 112, 1032, 758, "#f8f6ee"); y = 260
    v = {0: ("45%", "ALL OF THEM", "LOW"), 1: ("4", "ALL OF THEM", "LOW"), 2: ("", "ALL OF THEM", "LOW"), 3: ("0%", "ALL OF THEM", "LOW"), 4: ("0%", "NONE", "LOW"), 5: ("0%", "NONE", "NONE")}.get(min(k, 5)); s += tx(640, 178, "CREDIT CARD AGREEMENT", 40, "#1c2438", 700, "middle")
    for i, (a, b) in enumerate(zip(("INTEREST", "FEES", "LIMIT"), v)):
        good = (i == 0 and k >= 3) or (i == 1 and k >= 4) or (i == 2 and k >= 5); cur = (i == 0 and k in (1, 2, 3)) or (i == 1 and k == 4) or (i == 2 and k == 5); s += rect(150, y - 74, 980, 104, "#ffe99a" if cur else "#f8f6ee") + tx(170, y + 6, a, 66, "#1c2438", 700) + tx(1096, y + 10, b, 88, "#15803a" if good else "#c01c2a", 700, "end") + path("M150 %g H1130" % (y + 32), stroke="#b8b4a8", w=3) + (rect(1104, y - 62, 8, 80, "#15131a") if cur else ""); y += 122
    s += fine(150, 620, 980, 4, 19)
    if k >= 6: L = "If the bank ever cancels this card, the bank owes the holder $180,000."; n = {6: 22, 7: 46, 8: len(L)}[k]; s += rect(150, 742, 980, 64, "#ffe99a") + tx(164, 786, L[:n], 25.5, "#15131a", 700)
    return s
def monback(): return rect(0, 0, 200, 200, "#d8d2c0")


# ------------------------------------------------------------------ wall and floor pictures
def nightcity(): return rect(0, 0, 1000, 800, "url(#nsky)") + "".join(circ(R.uniform(0, 1000), R.uniform(0, 380), 3, "#fff") for _ in range(40)) + "".join(rect(x, 800 - h, w, h, c) + "".join(rect(x + 14 + 30 * a, 820 - h + 40 * b, 16, 22, "#ffd25a" if (a * 7 + b * 3 + int(x)) % 5 > 1 else "#3a3466") for a in range(int((w - 20) // 30)) for b in range(int((h - 20) // 40))) for x, w, h, c in ((0, 150, 320, "#17123a"), (140, 120, 470, "#1c1644"), (270, 170, 260, "#140f32"), (430, 130, 540, "#1f184a"), (570, 160, 380, "#17123a"), (740, 110, 480, "#1c1644"), (850, 150, 300, "#140f32")))
def daysky(): return rect(0, 0, 1000, 800, "url(#dsky)") + "".join(circ(x + a, y + b, r, "#fff", extra='opacity=".92"') for x, y in ((240, 210), (690, 330)) for a, b, r in ((-70, 14, 44), (-20, -14, 60), (44, 0, 52), (90, 18, 36))) + "".join(rect(x, 800 - h, w, h, c) + "".join(rect(x + 14 + 30 * a, 820 - h + 40 * b, 16, 22, "#7ea4c4") for a in range(int((w - 20) // 30)) for b in range(int((h - 20) // 40))) for x, w, h, c in ((0, 170, 260, "#b8c4d4"), (180, 130, 380, "#a4b4c8"), (560, 150, 300, "#b0bccc"), (720, 120, 430, "#9cacc2"), (860, 140, 240, "#b8c4d4")))
def marble(a="#e8e4dc", b="#24483e"):
    s = "".join(rect(i * 400, j * 400, 400, 400, (a, b)[(i + j) % 2]) for i in range(2) for j in range(2)); r = random.Random(4)
    for _ in range(26): x, y = r.uniform(0, 800), r.uniform(0, 800); s += path("M%g %g q%g %g %g %g t%g %g" % (x, y, r.uniform(-60, 60), r.uniform(-60, 60), r.uniform(-120, 120), r.uniform(-120, 120), r.uniform(-90, 90), r.uniform(-90, 90)), stroke="#9a948a", w=r.uniform(1, 3.4), extra='opacity=".5"')
    return s + "".join(path("M%g 0 V800 M0 %g H800" % (k, k), stroke="#6a665e", w=4) for k in (0, 400, 800))
def ctile(): return "".join(rect(i * 200, j * 200, 200, 200, ("#dfe6e8", "#cfd9de", "#e6ebec")[(i * 2 + j) % 3], 4, stroke="#a8b4ba") for i in range(4) for j in range(4))
def carpr(): return rect(0, 0, 800, 800, "#6e1420") + "".join(path("M%g %g l50 50 l-50 50 l-50 -50Z" % (x, y - 50), "#8a2430") + circ(x, y, 9, "#c89a48") for x in range(0, 801, 200) for y in range(0, 801, 200)) + "".join(circ(x, y, 5, "#c89a48") for x in range(100, 800, 200) for y in range(100, 800, 200))
def wallp(): return rect(0, 0, 600, 600, "#2c6a72") + "".join(path("M%g %g q40 -50 0 -110 q-40 60 0 110 q50 -20 74 -70 q-60 0 -74 70 q-50 -20 -74 -70 q60 0 74 70" % (x, y), "#3a8088") for x, y in ((150, 250), (450, 550), (150, 850), (450, -50)))
def sale(a, b, bg): return rect(0, 0, 600, 420, bg) + rect(20, 20, 560, 380, "none", 10, 12, "#fff") + tx(300, 200, a, 150, "#fff", 900, "middle", ARI) + tx(300, 340, b, 110, "#ffe27a", 900, "middle", ARI)
def goods(i):
    c, d_, w = (("#a82a34", "#fff", "TOASTER"), ("#1f5f8c", "#ffe27a", "BIG TV"), ("#c88428", "#fff6dc", "BLENDER"), ("#2a7a4c", "#fff", "BOOTS"), ("#553680", "#ffd25a", "GAME"), ("#d8d2c2", "#8c2430", "FAN"))[i]
    p = [rect(165, 95, 170, 125, "url(#mtl)", 0, 30) + rect(195, 86, 44, 14, "#2a2a30") + rect(261, 86, 44, 14, "#2a2a30") + rect(338, 130, 12, 40, "#2a2a30", 0, 5), rect(120, 66, 260, 160, "#0c1016", 0, 6) + rect(130, 76, 240, 138, "url(#dsky)") + rect(220, 226, 60, 14, "#15181e"), path("M205 60 H295 L278 178 H222Z", "url(#mtl)", extra='opacity=".85"') + rect(208, 180, 84, 60, "#22252c", 0, 8) + circ(250, 210, 12, "#c8ccd4"), path("M205 66 h66 v92 q60 14 74 46 v22 h-140Z", "url(#lth)") + rect(203, 222, 144, 14, "#1c1410"), rect(145, 96, 210, 112, "url(#mtl2)", 0, 52) + circ(200, 152, 22, "#c8ccd4") + circ(300, 152, 22, "#b83038"), circ(250, 150, 88, "url(#mtl)") + circ(250, 150, 78, "#38424c") + "".join('<ellipse cx="250" cy="112" rx="24" ry="38" fill="#a8b4be" transform="rotate(%g 250 150)"/>' % q for q in (0, 120, 240)) + circ(250, 150, 12, "#e8ecf0")][i]
    return rect(0, 0, 500, 400, "#ffffff") + rect(0, 0, 500, 400, c) + rect(0, 262, 500, 138, "#000", extra='opacity=".18"') + circ(250, 238, 130, "#000", extra='opacity=".20" filter="url(#soft)"', ry=12) + p + tx(250, 356, w, 88 if len(w) < 7 else 74, d_, 900, "middle", ARI)
def boxside(i): return rect(0, 0, 100, 100, ("#a82430", "#1f6890", "#b87818", "#267a48", "#573280", "#c8c2b0")[i])
def crest(): return circ(400, 400, 390, "#b8862c") + circ(400, 400, 350, "#1c2f5a") + circ(400, 400, 330, "none", 8, "#e8d08a") + path("M400 170 V600 M220 270 H580 M330 610 H470", stroke="#e8d08a", w=22) + "".join(path("M%g 270 L%g 440 H%g Z" % (x, x - 80, x + 80), "none", "#e8d08a", 10) + path("M%g 440 Q%g 540 %g 440Z" % (x - 90, x, x + 90), "#e8d08a") for x in (220, 580)) + circ(400, 160, 30, "#e8d08a")
def painting(i):
    """a small landscape in oil, soft edges"""
    return rect(0, 0, 600, 760, "url(#pt%d)" % i) + '<g filter="url(#soft5)">' + circ(420, 190, 46, "#ffe6b0") + path("M0 470 Q160 360 300 430 T600 380 V760 H0Z", ("#41546a", "#6a4a3a", "#3e5a48")[i]) + path("M0 580 Q200 480 380 560 T600 540 V760 H0Z", ("#2a3a4c", "#4a3026", "#28402f")[i]) + path("M0 690 Q240 610 600 680 V760 H0Z", "#1a221c") + "</g>"
def calen(i): return rect(0, 0, 500, 600, "#fbf8f0") + rect(0, 0, 500, 150, ("#d2232f", "#1d5fa8")[i % 2]) + tx(250, 108, ("YEAR 1", "YEAR 2")[i % 2], 96, "#fff", 900, "middle", ARI) + "".join(rect(40 + 62 * a, 190 + 74 * b, 50, 60, "#e4e0d4") + path("M%g %g l34 40 M%g %g l-34 40" % (48 + 62 * a, 200 + 74 * b, 82 + 62 * a, 200 + 74 * b), stroke="#d2232f", w=7) for a in range(7) for b in range(5))


HH_ = (60, -40, 1100, 960)
RIG = {"b_he": (hoodie, BX), "b_clk": (banker, BX), "b_own": (owner, BX), "b_jud": (judge, BX), "b_l1": (lambda: lawyer("law", "#c42c3c"), BX), "b_l2": (lambda: lawyer("lawr", "#e8b030"), BX), "b_l3": (lambda: lawyer("lawg", "#5a90d0"), BX), "b_cash": (cashier, BX),
       "h_mes": (messy, HH_), "h_comb": (lambda: comb() + glassesr(), HH_), "h_silv": (silver, HH_), "h_curl": (lambda: curls(), HH_), "h_slk": (lambda: hair_part("#3a2418", "#6a4630"), HH_), "h_bob": (bob, HH_), "h_flat": (flat, HH_), "h_cap": (capr, HH_), "hd_own": (lambda: tache(), HDB)}
def pprint():
    """floor of the fine print: old paper with lines of small print"""
    return rect(0, 0, 1200, 1200, "#d6c8a4") + "".join(fine(20, 70 + i * 100, 1160, 1, 54, "#8a8068", seed=i) for i in range(12))
SETS = {"pprint": (1200, 1200, pprint, 2), "offer": (1000, 1400, offer, 3), "con0": (1000, 1400, lambda: contract(), 3), "con1": (1000, 1400, lambda: contract("0%", "NONE", "NONE", 1), 3), "con2": (1000, 1400, lambda: contract("0%", "NONE", "NONE", 1, 1), 3), "con3": (1000, 1400, lambda: contract("0%", "NONE", "NONE", 1, 1, 2), 3), "con25": (1000, 1400, lambda: contract("0%", "NONE", "NONE", 1, 1, 1), 3), "bill": (1000, 1400, bill, 2), "suit": (1000, 1400, lawsuit, 2), "cc": (860, 540, card, 2), "ccb": (860, 540, cardb, 1), "env": (1000, 620, enve, 1), "envr": (1000, 620, enver, 1),
        **{"scr%d" % i: (1280, 960, (lambda i=i: screen(i)), 1.5) for i in range(9)}, "psky": (1000, 350, nightcity, 1), "city": (1000, 800, nightcity, 1), "day": (1000, 800, daysky, 1), "marb": (800, 800, marble, 2), "ctile": (800, 800, ctile, 1), "carpr": (800, 800, carpr, 1), "wallp": (600, 600, wallp, 1), "sale0": (600, 420, lambda: sale("SALE", "-50%", "#d2232f"), 1), "sale1": (600, 420, lambda: sale("NEW", "WOW!", "#1d7a4a"), 1), **{"gd%d" % i: (500, 400, (lambda i=i: goods(i)), 1) for i in range(6)}, "crest": (800, 800, crest, 1), **{"pt%d" % i: (600, 760, (lambda i=i: painting(i)), 1) for i in range(3)}, "cal0": (500, 600, lambda: calen(0), 1), "cal1": (500, 600, lambda: calen(1), 1), "logo": (400, 400, lambda: seal(200, 200, 198), 2)}
DEFS = B.DEFS + "".join(cloth(k, v) for k, v in COL4.items()) + lin("mtl", [(0, "#f4f6f8"), (.45, "#a8b0ba"), (1, "#5c646e")]) + lin("mtl2", [(0, "#5a5a68"), (1, "#15151c")]) + lin("lth", [(0, "#a86a3c"), (1, "#54301a")]) + "".join(lin("pt%d" % i, [(0, a), (1, b)]) for i, (a, b) in enumerate((("#5a7ea0", "#e8c89a"), ("#7a5a78", "#f0a868"), ("#6a94a0", "#e8dca8")))) + lin("dsky", [(0, "#2f7ec8"), (.6, "#8cc4ea"), (1, "#dceef6")])


def one(nm):
    k = 2
    if nm in RIG: fn, (x, y, w, h) = RIG[nm]
    else: (w, h, fn, k), x, y = SETS[nm], 0, 0
    if nm in ("city", "day", "psky"): return view(nm)
    c = Canvas(w, h); c.d(DEFS); c.add('<g transform="translate(%g %g)"><g%s>%s</g></g>' % (-x, -y, ' filter="url(#hand)"' if nm in RIG else "", fn())); c.png(HERE + "/art/" + nm + ".png", k)
    if nm in ("offer", "con0", "con1", "con2", "con25", "con3", "bill", "suit", "envr", "env", "pprint"):      # real paper: not pure white, a little fibre and unevenness
        import cv2, numpy as np
        im = cv2.imread(HERE + "/art/" + nm + ".png").astype(np.float32); r = np.random.default_rng(2); a, b = im.shape[:2]; f = cv2.resize(r.normal(0, 1, (a // 90 + 2, b // 90 + 2)).astype(np.float32), (b, a), interpolation=cv2.INTER_CUBIC) * .018 + cv2.GaussianBlur(r.normal(0, 1, (a, b)).astype(np.float32), (0, 0), 1.2) * .035; im *= ((.80 if nm != "pprint" else .92) * (1 + f))[..., None]; cv2.imwrite(HERE + "/art/" + nm + ".png", np.clip(im, 0, 255).astype(np.uint8))
    return nm
def view(nm):
    """what the windows show: a real photographed sky with a hazy, out-of-focus town in front of it"""
    import cv2, numpy as np
    os.environ["OPENCV_IO_ENABLE_OPENEXR"] = "1"; day = nm == "day"; h = cv2.imread(HERE + "/../../assets/dl_hdri/" + ("kloofendal_48d_partly_cloudy_puresky_4k.hdr" if day else "kloppenheim_07_puresky_4k.hdr"), cv2.IMREAD_UNCHANGED).astype(np.float32); H_, W_ = h.shape[:2]; x0 = int(W_ * (.62 if day else .30)); s = cv2.resize(h[int(H_ * .24):int(H_ * .49), x0:x0 + int(H_ * .3125)], (1000, 800), interpolation=cv2.INTER_CUBIC); s = np.clip(s / np.percentile(s, 97), 0, 1) ** (1 / 2.2)
    if nm == "psky":      # dusk around the page: the real sky, darkened, warm at the foot
        q = cv2.resize(h[int(H_ * .10):int(H_ * .50)], (3000, 900), interpolation=cv2.INTER_CUBIC); q = np.clip(q / np.percentile(q, 97), 0, 1) ** (1 / 2.2); g = q.mean(2, keepdims=True); g = np.clip((g - g.mean()) * 1.5 + .55, 0, 1.2); w = np.linspace(0, 1, 900)[:, None, None]; c = np.array([.34, .17, .09]) * (1 - w ** 2) + np.array([.30, .42, .74]) * w ** 2; q = c * (.45 + .85 * g); q = np.concatenate([q, q[:, ::-1]], 1); cv2.imwrite(HERE + "/art/psky.png", (np.clip(q, 0, 1) * 255).astype(np.uint8)); return nm
    if not day: g = s.mean(2, keepdims=True); s = np.array([.42, .20, .10]) * (.35 + .55 * g) + np.linspace(0, .16, 800)[:, None, None] * np.array([.3, .5, .9])
    r = np.random.default_rng(5); im = s.astype(np.float32); hz = np.array([.86, .80, .74]) if day else np.array([.26, .15, .10])
    for d in range(4):      # far to near rows of houses
        lay, al, x = im.copy(), np.zeros((800, 1000), np.float32), -30; k = .30 + .20 * d
        while x < 1000:
            w, t = int(r.uniform(55, 130) * (1 + .25 * d)), int(800 - r.uniform(130, 420) * (1 - .14 * d) - (60 if d < 2 else 0)); c = (np.array([.46, .52, .58]) if day else np.array([.07, .045, .04])) * r.uniform(.75, 1.2); c = c * k + hz * (1 - k); a, b = max(0, x), min(1000, x + w)
            if b > a:
                lay[t:, a:b] = c * np.linspace(1, .8, b - a)[None, :, None]; al[t:, a:b] = 1
                for yy in range(t + 14, 790, 24):
                    for xx in range(a + 9, b - 12, 19):
                        q = r.random()
                        if day: lay[yy:yy + 13, xx:xx + 9] = c * .72 if q < .8 else np.array([.95, .93, .88])
                        elif q < .34: lay[yy:yy + 13, xx:xx + 9] = np.array([.30, .66, 1.0]) * r.uniform(.6, 1.25)
            x += w + int(r.uniform(-8, 26))
        z = 5.5 - .7 * d; im = im * (1 - cv2.GaussianBlur(al, (0, 0), 1.6)[..., None]) + cv2.GaussianBlur(lay, (0, 0), z) * cv2.GaussianBlur(al, (0, 0), 1.6)[..., None]
    if not day: gl = cv2.GaussianBlur(np.clip(im - .45, 0, 2).astype(np.float32), (0, 0), 14); im = im + gl * 1.6
    im = np.clip(im + r.normal(0, .008, im.shape), 0, 1); cv2.imwrite(HERE + "/art/%s.png" % nm, (im * 255).astype(np.uint8)); return nm
def tint():
    from PIL import Image
    import numpy as np
    for src, n, c in (("r_head", "hd_pale", (.74, .80, .97)), ("hd_own", "hd_opale", (.74, .80, .97)), ("hd_own", "hd_ored", (1, .56, .50))): q = np.asarray(Image.open(HERE + "/art/%s.png" % src).convert("RGBA")).astype(float).copy(); q[..., :3] *= c; Image.fromarray(q.astype("uint8")).save(HERE + "/art/%s.png" % n)
def sheet(out):
    from PIL import Image
    J = [("b_he", "r_head", "h_mes", "smug"), ("b_clk", "r_head", "h_comb", "deadpan"), ("b_own", "hd_own", "h_silv", "stern"), ("b_jud", "r_head", "h_curl", "deadpan"), ("b_l1", "r_head", "h_slk", "smug"), ("b_l2", "r_head", "h_bob", "smug"), ("b_l3", "r_head", "h_flat", "happy"), ("b_cash", "r_head", "h_cap", "happy")]; box = json.load(open(HERE + "/art/rig.json")); S = Image.new("RGB", (2400, 1350), "#8a6a54")
    for i, j in enumerate(J):
        im = Image.new("RGBA", (1200, 2100))
        for k, n in enumerate((j[0], j[1], "r_f_" + j[3], j[2])):
            x, y, w, h = box[n]; q = Image.open(HERE + "/art/%s.png" % n).convert("RGBA").resize((w, h), 1); y += 40 if k == 2 and j[3] in ("happy", "shock", "deadpan") else 0; im.paste(q, (x, y), q)
        im = im.resize((300, 525), 1); S.paste(im, (i * 300, 0), im)
    for i, n in enumerate(SETS): q = Image.open(HERE + "/art/%s.png" % n).convert("RGBA"); q.thumbnail((165, 250)); S.paste(q, (i % 14 * 171, 540 + i // 14 * 262), q)
    S.save(out, quality=88)


if __name__ == "__main__":
    from multiprocessing.pool import ThreadPool
    n = list(ThreadPool(5).imap_unordered(one, sys.argv[1:] or list(RIG) + list(SETS))); print(len(n)); p = HERE + "/art/rig.json"; b = json.load(open(p)); b.update({k: v[1] for k, v in RIG.items()}); b.update({"hd_pale": b["r_head"], "hd_opale": b["hd_own"], "hd_ored": b["hd_own"]}); tint(); json.dump(b, open(p, "w")); sheet(HERE + "/dbg/cast.jpg")
