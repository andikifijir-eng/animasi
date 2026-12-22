"""T11 art: new cast (bike maker, partner, two couriers, gentleman courier, customers, rivals) and printed pictures (TV print, labels, signs). python art_tv.py [name ...]"""
import os, sys, json, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE + "/../T10-fine-print"]
import art_bank as K
from art_bank import *
HERE = os.path.dirname(os.path.abspath(__file__)); L7 = B.L7
COL5 = dict(teals=("#06343a", "#4cc4bc", "#1c948e", "#137a76"), leath=("#4a260c", "#d89a5c", "#b0703a", "#965a2a"), sunny=("#8a5204", "#ffe27a", "#f8bc30", "#e0a01e"), cour=("#0c3a1c", "#5cc87c", "#2a9a50", "#1f8042"), ivory=("#a89878", "#ffffff", "#f8f0de", "#e8dcc2"), pinkr=("#8a2c50", "#ffc0d4", "#f48cac", "#e07496"), red2=("#5a0a10", "#ff7468", "#e2383a", "#c4282c"), purp=("#2c1450", "#a47ce4", "#6c42b4", "#583498"), blu2=("#0c2c5e", "#6aaaf0", "#2e74cc", "#235fae"), lime=("#2c4a08", "#c4ec70", "#88c234", "#72a628"))


def maker():
    """bike maker: teal knitted sweater, leather work apron, spanner in the pocket"""
    s = "".join(path("M%g %g q12 12 24 0 q12 12 24 0" % (380 + i * 48, 900 + j * 40), stroke="#0c5f60", w=6, extra='opacity=".6"') for i in range(10) for j in range(18)) + path("M510 872 Q603 960 696 872 L708 900 Q603 1000 498 900Z", "#137a76", w=11)
    s += path("M494 880 L520 1080 M712 880 L686 1080", w=36) + path("M494 880 L520 1080 M712 880 L686 1080", stroke="#965a2a", w=19) + path("M500 1070 H706 L724 1230 L770 1290 V1610 H436 V1290 L482 1230Z", g("leath"), w=13) + path("M514 1086 H692 M452 1300 V1600 M754 1300 V1600", stroke="#ffe0a8", w=5, extra='stroke-dasharray="16 12"')
    s += path("M510 1330 H696 V1450 Q603 1490 510 1450Z", "#a4622e", w=11) + path("M640 1350 V1240 M640 1240 q-26 -10 -22 -44 l14 20 h16 l14 -20 q6 34 -22 44", "#c8d0da", w=9) + path("M640 1340 V1240", stroke="#c8d0da", w=14) + "".join(circ(x, 1100, 11, "url(#goldb)", 6) for x in (522, 684)); return torso("bmak", g("teals"), s)
def striper():
    """partner: yellow shirt with navy stripes, red scarf"""
    s = "".join(rect(330, y, 560, 34, "#24356a") for y in range(1040, 1620, 82)) + path("M452 890 Q603 1010 754 890 L772 950 Q603 1090 434 950Z", "#e2383a", w=13) + path("M650 1010 L730 1230 L660 1250 L604 1030Z", "#e2383a", w=12) + path("M664 1060 l46 -16 M684 1120 l46 -16 M702 1180 l42 -14", stroke="#fff", w=10) + "".join(path("M%g %g q20 26 54 34" % (470 + i * 60, 920 + 16 * (2 - abs(i - 2))), stroke="#a4202c", w=8) for i in range(5)); return torso("bstp", g("sunny"), s)
def courier(big=False):
    s = path("M520 872 L603 990 L686 872 L720 900 L660 1010 L603 950 L546 1010 L486 900Z", "#1f8042", w=11) + path("M603 990 V1420", w=9) + "".join(circ(603, 1050 + i * 86, 10, "#fff", 6) for i in range(5)) + rect(650, 1110, 124, 108, "#247a44", 10, 8) + path("M650 1140 H774", w=8) + rect(440, 1116, 130, 58, "#fffdf6", 9, 8) + txt(505, 1158, "SPEEDY", 30, "#1f8042")
    s += rect(380, 1430, 460, 56, "#3a2a20", 12) + rect(566, 1424, 78, 68, "url(#gold)", 10, 8) + rect(380, 1486, 460, 130, "#2c3444") + path("M400 960 L440 1010 M806 960 L766 1010", w=9) + path("M380 1010 H440 M770 1010 H830", stroke="#ffd24a", w=16); return torso("bcou" + str(int(big)), g("cour"), s)
def butler():
    """the expensive one: ivory tail coat, gold buttons, purple bow and sash"""
    s = path("M500 870 L603 1200 L706 870Z", "#fffdfb", w=12) + path("M430 850 L520 868 L566 1200 L546 1600 H370 V900Z M776 850 L686 868 L640 1200 L660 1600 H840 V900Z", g("ivory"), w=13) + path("M520 868 L468 1020 L524 1050 L566 1190 M686 868 L738 1020 L682 1050 L640 1190", stroke="#e0a020", w=16) + path("M520 868 L468 1020 L524 1050 L566 1190 M686 868 L738 1020 L682 1050 L640 1190", w=5)
    s += "".join(circ(603 + q * 74, 1230 + i * 78, 16, "url(#goldb)", 7) for q in (-1, 1) for i in range(4)) + path("M603 976 l-100 -54 v108Z M603 976 l100 -54 v108Z", "#6c42b4", w=12) + circ(603, 976, 24, "#6c42b4", 11) + path("M400 1090 L800 1500 V1580 L380 1160Z", "#6c42b4", w=11) + path("M400 1120 L800 1536", stroke="#ffd24a", w=8); return torso("bbut", g("ivory"), s)
def robe():
    s = path("M470 860 L603 1240 L736 860Z", "#fff6f0", w=12) + path("M440 860 L520 868 L620 1260 L600 1610 H370 V900Z M766 860 L686 868 L590 1300 L640 1610 H840 V900Z", g("pinkr"), w=13) + path("M500 866 L604 1262 M706 866 L596 1290", stroke="#fff", w=20) + "".join(circ(x, y, 17, "#fff", 0, extra='opacity=".8"') for x, y in ((430, 1010), (452, 1130), (426, 1260), (764, 1040), (740, 1170), (780, 1290), (470, 1520), (720, 1530), (560, 1480))) + rect(380, 1350, 460, 66, "#e07496", 12) + path("M600 1384 l-60 150 M620 1384 l50 130", w=36) + path("M600 1384 l-60 150 M620 1384 l50 130", stroke="#fff", w=17); return torso("brob", g("pinkr"), s)
def hawaii():
    fl = lambda x, y, c: "".join('<ellipse cx="%g" cy="%g" rx="17" ry="34" fill="%s" transform="rotate(%g %g %g)"/>' % (x, y - 28, c, a, x, y) for a in range(0, 360, 72)) + circ(x, y, 12, "#ffd24a")
    s = path("M520 868 L603 1000 L686 868Z", "#fffaf0", w=11) + "".join(fl(x, y, c) for x, y, c in ((450, 1000, "#fff"), (740, 1030, "#ffd8a0"), (520, 1150, "#ffd8a0"), (690, 1190, "#fff"), (440, 1290, "#fff"), (590, 1330, "#ffd8a0"), (760, 1360, "#fff"), (500, 1460, "#fff"), (680, 1500, "#ffd8a0"))) + path("M520 868 L470 960 L560 990 L603 1000 L646 990 L736 960 L686 868", w=12) + path("M603 1000 V1600", w=10) + "".join(circ(603, 1060 + i * 92, 11, "#fff", 6) for i in range(6)); return torso("bhaw", g("red2"), s)
def hoodp(): return hoodie().replace("url(#hood)", "url(#purp)").replace("#c85e18", "#583498").replace("#dc7220", "#7a52c0").replace("#c05c18", "#4a2a86").replace("bhood", "bhoodp")
def tee2(): return torso("btee", g("blu2"), path("M500 870 Q603 960 706 870", stroke="#fff", w=24) + path("M500 870 Q603 960 706 870 M488 868 Q603 990 718 868", w=8) + rect(330, 1110, 560, 80, "#ffd24a") + path("M330 1110 H890 M330 1190 H890", w=9) + rect(380, 1520, 460, 90, "#5a4a3a", 12))
def rival(c, tie, v): return torso("brv" + c, g(c), path("M500 870 L603 1200 L706 870Z", "#fffdfb", w=12) + path("M582 926 h42 l-8 46 l28 170 l-41 60 l-41 -60 l28 -170Z", tie, w=12) + path("M494 872 L446 1010 L524 1036 L590 1280 L570 1600 H370 V900Z M712 872 L760 1010 L682 1036 L616 1280 L636 1600 H840 V900Z", g(c), w=13) + circ(603, 1340, 15, v, 7) + circ(603, 1430, 15, v, 7) + path("M430 1400 h90 M690 1400 h90", w=11))


# ------------------------------------------------------------------ hair and heads
def ging(c="#c8622a", hi="#f09a58"):
    """swept up ginger hair"""
    d = smooth([(X - 322, Y - 10), (X - 372, Y - 150), (X - 350, Y - 280), (X - 250, Y - 390), (X - 90, Y - 470), (X + 110, Y - 520), (X + 300, Y - 470), (X + 372, Y - 350), (X + 330, Y - 300), (X + 368, Y - 170), (X + 322, Y - 10), (X + 286, Y - 150), (X + 150, Y - 226), (X - 40, Y - 200), (X - 200, Y - 210), (X - 284, Y - 130)], k=.15); return cap(d, c, "".join(path("M%g %g Q%g %g %g %g" % (X - 290 + i * 84, Y - 190 - i * 6, X - 200 + i * 96, Y - 420 - i * 10, X + 40 + i * 76, Y - 470 + i * 26), stroke="#8a3c14", w=11) for i in range(4)) + shine(X - 170, Y - 380, 1.1), "gin")
def beardh(c="#c8622a"):
    return C.head() + path(smooth([(X - 312, Y - 10), (X - 292, Y + 90), (X - 236, Y + 150), (X - 150, Y + 178), (X - 36, Y + 184), (X + 90, Y + 178), (X + 210, Y + 150), (X + 288, Y + 90), (X + 312, Y - 10), (X + 330, Y + 110), (X + 290, Y + 220), (X + 190, Y + 306), (X + 60, Y + 352), (X - 40, Y + 362), (X - 140, Y + 350), (X - 246, Y + 296), (X - 320, Y + 200), (X - 336, Y + 90)]), c, w=19) + "".join(path("M%g %g q%g 40 %g 84" % (X - 34 + a, Y + 214, a * .05, -a * .16), stroke="#8a3c14", w=9) for a in (-190, -110, -36, 40, 120, 200))
def afrog(): return L7.afro() + glassesr("#ffffff")
def ccap(back=False, c="#2a9a50", d_="#1f8042"):
    h = "".join(path(smooth([(X + q * 312, Y - 140), (X + q * 352, Y - 50), (X + q * 324, Y + 40), (X + q * 288, Y - 40)]), "#3a2a24" if not back else "#8a8490", w=18) for q in (-1, 1)); s = cap(smooth([(X - 332, Y - 130), (X - 344, Y - 270), (X - 220, Y - 392), (X, Y - 424), (X + 220, Y - 392), (X + 344, Y - 270), (X + 332, Y - 130), (X, Y - 180)]), c, "".join(path("M%g %g Q%g %g %g %g" % (X, Y - 424, X + a * .9, Y - 330, X + a, Y - 130), w=8, extra='opacity=".55"') for a in (-190, 0, 190)) + shine(X - 230, Y - 300), "cc%d" % back)
    if back: return h + s + path("M%g %g Q%g %g %g %g" % (X - 330, Y - 136, X, Y - 196, X + 330, Y - 136), w=34) + path("M%g %g Q%g %g %g %g" % (X - 330, Y - 136, X, Y - 196, X + 330, Y - 136), stroke=d_, w=17) + path(smooth([(X - 110, Y - 168), (X, Y - 262), (X + 110, Y - 168), (X, Y - 184)]), "#fff8ee", w=13)
    return h + s + circ(X, Y - 292, 62, "#fffdf6", 11) + path("M%g %g l54 -34 l-14 34 h32 l-60 44 l14 -44Z" % (X - 22, Y - 290), "#ffb020", w=8) + path(smooth([(X - 330, Y - 140), (X, Y - 206), (X + 330, Y - 140), (X + 384, Y - 66), (X, Y - 112), (X - 384, Y - 66)]), d_, w=18)
def mhead(): return C.head() + path(smooth([(X - 34, Y + 52), (X - 140, Y + 50), (X - 220, Y + 96), (X - 206, Y + 146), (X - 110, Y + 126), (X - 34, Y + 104), (X + 42, Y + 126), (X + 138, Y + 146), (X + 152, Y + 96), (X + 72, Y + 50)]), "#8a8490", w=16)
def beanie(c="#f0a020", d_="#c87c10"): return "".join(path(smooth([(X + q * 300, Y - 150), (X + q * 352, Y - 40), (X + q * 330, Y + 70), (X + q * 290, Y - 30)]), "#5a3420", w=18) for q in (-1, 1)) + cap(smooth([(X - 330, Y - 150), (X - 330, Y - 300), (X - 200, Y - 430), (X, Y - 464), (X + 200, Y - 430), (X + 330, Y - 300), (X + 330, Y - 150)]), c, "".join(path("M%g %g Q%g %g %g %g" % (X + a * .3, Y - 460, X + a * .9, Y - 330, X + a, Y - 150), stroke=d_, w=12) for a in range(-300, 301, 75)), "bea") + path("M%g %g Q%g %g %g %g" % (X - 330, Y - 150, X, Y - 210, X + 330, Y - 150), w=86) + path("M%g %g Q%g %g %g %g" % (X - 330, Y - 150, X, Y - 210, X + 330, Y - 150), stroke=d_, w=62)
def messb():
    s = messy()
    for a, b in (("#8a4e26", "#e8c04c"), ("#5e3014", "#b08420"), ("hc_mes", "hc_mesb"), ("#mes", "#mesb"), ('"mes"', '"mesb"')): s = s.replace(a, b)
    return s


# ------------------------------------------------------------------ prints and signs
KR = "#3a2412"
def bikeicon(x, y, s, c=KR, w=15):
    p = lambda a, b: (x + a * s, y + b * s); L = lambda a, b: path("M%g %g L%g %g" % (*p(*a), *p(*b)), stroke=c, w=w); rw, fw, bb, st, hd = (-1, 0), (1, 0), (-.16, 0), (-.42, -.92), (.62, -.98)
    return "".join('<circle cx="%g" cy="%g" r="%g" fill="none" stroke="%s" stroke-width="%g"/>' % (*p(*q), .56 * s, c, w) for q in (rw, fw)) + L(rw, bb) + L(bb, (.56, -.74)) + L(bb, st) + L((-.36, -.72), (.56, -.76)) + L(rw, (-.36, -.72)) + L(fw, hd) + L((-.62, -.95), (-.24, -.95)) + L(hd, (.36, -1.08)) + circ(*p(*bb), .12 * s, c)
def tvprint(brand="", bez="#101216"):
    """what is printed on the box: a big flat television, no words. The picture inside is pasted by one()"""
    return rect(0, 0, 1500, 900, "none") + rect(60, 40, 1380, 780, bez, 0, 18) + rect(66, 46, 1368, 768, "none", 5, 16, "#5a6068") + path("M560 822 L520 872 H980 L940 822Z", "#23262c") + rect(440, 868, 620, 20, "#15171b", 0, 8) + (tx(750, 812, brand, 26, "#c8ccd4", 700, "middle", ARI) if brand else "")
def plain(): return rect(0, 0, 1500, 900, "none") + bikeicon(750, 560, 330, KR, 26) + tx(750, 860, "BICYCLE", 110, KR, 900, "middle", ARI, 'letter-spacing="18"')
def frag(): return rect(0, 0, 420, 300, "#d8241c", 0, 6) + tx(210, 120, "FRAGILE", 88, "#fff", 900, "middle", ARI) + tx(210, 220, "THIS WAY UP", 52, "#fff", 700, "middle", ARI) + path("M40 262 H380", stroke="#fff", w=8)
def arrows(): return rect(0, 0, 300, 260, "none") + "".join(path("M%g 220 V110 h-40 L%g 24 L%g 110 h-40 V220Z" % (x - 24, x, x + 64), KR, w=0) for x in (80, 220))
def label(): return rect(0, 0, 420, 280, "#f4f1e8", 0, 4) + tx(24, 60, "SPEEDY PARCEL", 42, "#1f8042", 900, f=ARI) + "".join(rect(24 + i * 12.4, 90, 4 + (i * 7 % 3) * 3, 92, "#15131a") for i in range(30)) + fine(24, 212, 370, 3, 13)
def logo2(): return rect(0, 0, 1600, 620, "none") + path("M150 420 L560 120 L470 300 H700 L300 560 L400 380 H150Z", "#ffb020") + tx(720, 310, "SPEEDY", 196, "#1f8042", 900, "start", ARI, 'font-style="italic"') + tx(716, 430, "PARCEL SERVICE", 88, "#2c3444", 700, "start", ARI)
def logo3(): return rect(0, 0, 1600, 620, "none") + path("M250 180 L330 320 L410 150 L490 320 L570 180 L540 450 H280Z", "#e8b030") + rect(280, 470, 260, 40, "#e8b030") + tx(640, 330, "GOLDEN", 186, "#e8b030", 700, "start", GEO) + tx(664, 460, "GLOVE DELIVERY", 92, "#f6ecd0", 400, "start", GEO)
def sign(): return rect(0, 0, 1400, 420, "#134c54", 0, 24) + rect(18, 18, 1364, 384, "none", 8, 18, "#f6e6bc") + bikeicon(270, 268, 130, "#f6e6bc", 15) + tx(500, 262, "BIKES", 220, "#f6e6bc", 900, "start", ARI) + tx(504, 350, "BUILT BY HAND", 72, "#f8bc30", 700, "start", ARI)
def bill2(n): return rect(0, 0, 500, 700, "#f8f4ea") + rect(0, 0, 500, 110, "#c42c30") + tx(250, 80, "RETURNED", 74, "#fff", 900, "middle", ARI) + bikeicon(250, 330, 120, "#2a2a38", 13) + path("M110 180 L390 420 M390 180 L110 420", stroke="#d8241c", w=26) + tx(250, 540, "BROKEN", 92, "#d8241c", 900, "middle", ARI) + fine(40, 590, 420, 5, 13, seed=n)
def shot(liked=0):
    """the photo on a phone; the picture is pasted by one()"""
    return rect(0, 0, 560, 1000, "#ffffff") + rect(0, 0, 560, 96, "#f4f4f6") + circ(56, 48, 28, "#6c42b4") + tx(100, 60, "my new TV... oh wait", 34, "#1c1c24", 700, f=ARI) + path("M66 858 C10 810 24 760 64 776 C104 760 118 810 66 858Z", "#e2383a") + tx(130, 838, "214,000", 52, "#1c1c24", 900, f=ARI) + tx(30, 930, "it's a BIKE!!", 46, "#1c1c24", 700, f=ARI)
def poster(): return rect(0, 0, 600, 800, "#f8bc30") + '<circle cx="300" cy="330" r="210" fill="#f6e6bc"/>' + bikeicon(300, 420, 150, "#134c54", 20) + tx(300, 690, "RIDE", 150, "#134c54", 900, "middle", ARI)
def door(): return rect(0, 0, 900, 260, "#2c3444", 0, 16) + tx(450, 175, "LOADING", 150, "#ffd24a", 900, "middle", ARI)
def board(n): return rect(0, 0, 900, 700, "#22282c", 0, 16) + rect(16, 16, 868, 668, "none", 10, 12, "#c89a5c") + tx(450, 140, "BROKEN BIKES", 104, "#f6f0dc", 900, "middle", ARI) + tx(450, 560, str(n), 430, "#ff5a48" if n > 4 else "#62e07c", 900, "middle", ARI) + tx(450, 650, "THIS WEEK", 60, "#c8d0cc", 700, "middle", ARI)
def haz(): return rect(0, 0, 400, 100, "#ffc020") + "".join(path("M%g 100 l60 -100 h50 l-60 100Z" % x, "#1c1c20") for x in range(-60, 420, 100))


RIG = {"b_mak": (maker, BX), "b_stp": (striper, BX), "b_cou": (courier, BX), "b_co2": (lambda: courier(True), BX), "b_but": (butler, BX), "b_rob": (robe, BX), "b_haw": (hawaii, BX), "b_hop": (hoodp, BX), "b_tee": (tee2, BX), "b_rv1": (lambda: rival("purp", "#ffd24a", "#fff"), BX), "b_rv2": (lambda: rival("red2", "#24356a", "#ffd24a"), BX), "b_rv3": (lambda: rival("lime", "#583498", "#fff"), BX),
       "h_gin": (ging, HH_), "h_afr": (afrog, HH_), "h_cap": (ccap, HH_), "h_cab": (lambda: ccap(True), HH_), "h_top": (lambda: B.tophat("#fbf4e2", "#6c42b4"), (60, -140, 1100, 1060)), "h_cur": (L7.curlers, HH_), "h_bal": (lambda: L7.bald("#8a5a3a", False), HH_), "h_bea": (beanie, HH_), "h_msb": (messb, HH_), "h_bob": (lambda: bob("#6a2c8c", "#b47cd8"), HH_), "h_flt": (flat, HH_), "h_pmp": (L7.pomp, HH_), "hd_brd": (beardh, HDB), "hd_mus": (mhead, HDB), "hd_mu2": (lambda: tache("#6a4028"), HDB)}
SETS = {"tvp": (1500, 900, tvprint, 1), "tvr1": (1500, 900, lambda: tvprint("", "#e8e8ec"), 1), "tvr2": (1500, 900, lambda: tvprint("", "#4a2020"), 1), "plain": (1500, 900, plain, 1), "frag": (420, 300, frag, 1), "arro": (300, 260, arrows, 1), "labl": (420, 280, label, 2), "log2": (1600, 620, logo2, 1), "log3": (1600, 620, logo3, 1), "sign": (1400, 420, sign, 1), "ret0": (500, 700, lambda: bill2(1), 1), "shot": (560, 1000, shot, 1.5), "post": (600, 800, poster, 1), "load": (900, 260, door, 1), **{"bd%d" % n: (900, 700, (lambda n=n: board(n)), 1) for n in (10, 9, 8, 7, 6, 5, 4, 3)}, "haz": (400, 100, haz, 1)}
DEFS = K.DEFS + "".join(cloth(k, v) for k, v in COL5.items())
def field():
    """photo picture for the TV: the TV world itself if it has been rendered (dbg/dunia.png), else sky and hills"""
    import cv2, numpy as np
    p = HERE + "/dbg/dunia.png"
    if os.path.exists(p): return cv2.imread(p)
    h = cv2.imread(HERE + "/../../assets/dl_hdri/kloofendal_48d_partly_cloudy_puresky_4k.hdr", -1).astype(np.float32); H_, W_ = h.shape[:2]; s = cv2.resize(h[int(H_ * .26):int(H_ * .49), int(W_ * .55):int(W_ * .75)], (1320, 720)); s = np.clip(s / np.percentile(s, 97), 0, 1) ** (1 / 2.2); im = (s * 255).astype(np.uint8); y = np.arange(720)[:, None]; x = np.arange(1320)[None]
    for a, c, f, q in ((470, (170, 150, 120), 90, 1), (540, (110, 140, 90), 150, 2), (610, (60, 150, 100), 210, 3)): m = y > a + 40 * np.sin(x / f + q) + 18 * np.sin(x / f * 2.7 + q); im[m] = (np.array(c) * (1 - .25 * ((y - a) / 250).clip(0, 1)))[..., None, :].repeat(1320, 1)[m] if False else c
    return im
def one(nm):
    import cv2, numpy as np
    k = 2
    if nm in RIG: fn, (x, y, w, h) = RIG[nm]
    else: (w, h, fn, k), x, y = SETS[nm], 0, 0
    c = Canvas(w, h); c.d(DEFS); c.add('<g transform="translate(%g %g)"><g%s>%s</g></g>' % (-x, -y, ' filter="url(#hand)"' if nm in RIG else "", fn())); f = HERE + "/art/" + nm + ".png"; c.png(f, k)
    if nm.startswith("tv"):
        im = cv2.imread(f, -1); q = im.shape[1] / 1500; a = cv2.resize(field(), (int(1320 * q), int(720 * q)), interpolation=cv2.INTER_AREA); a = a if nm == "tvp" else a[:, ::-1]; y0, x0 = int(70 * q), int(90 * q); im[y0:y0 + a.shape[0], x0:x0 + a.shape[1], :3] = a; im[y0:y0 + a.shape[0], x0:x0 + a.shape[1], 3] = 255; cv2.imwrite(f, im)
    return nm
def sheet(out):
    from PIL import Image
    J = [("b_mak", "hd_brd", "h_gin", "smug"), ("b_stp", "r_head", "h_afr", "deadpan"), ("b_cou", "r_head", "h_cap", "happy"), ("b_co2", "hd_mus", "h_cab", "deadpan"), ("b_but", "r_head", "h_top", "smug"), ("b_rob", "r_head", "h_cur", "shock"), ("b_haw", "hd_mu2", "h_bal", "happy"), ("b_hop", "r_head", "h_bea", "awe"), ("b_tee", "r_head", "h_msb", "stern"), ("b_rv1", "r_head", "h_bob", "smug"), ("b_rv2", "r_head", "h_flt", "happy"), ("b_rv3", "r_head", "h_pmp", "smug")]; box = json.load(open(HERE + "/art/rig.json")); S = Image.new("RGB", (2400, 1300), "#9a9a92")
    for i, j in enumerate(J):
        im = Image.new("RGBA", (1200, 2100))
        for k, n in enumerate((j[0], j[1], "r_f_" + j[3], j[2])): x, y, w, h = box[n]; q = Image.open(HERE + "/art/%s.png" % n).convert("RGBA").resize((w, h), 1); y += 40 if k == 2 and j[3] in ("happy", "shock", "deadpan", "awe") else 0; im.paste(q, (x, y), q)
        im = im.resize((200, 350), 1).resize((370, 648), 1) if 0 else im.resize((390, 683), 1); S.paste(im, (i % 6 * 400, i // 6 * 430 - 0), im)
    x = 0
    for i, n in enumerate(SETS): q = Image.open(HERE + "/art/%s.png" % n).convert("RGBA"); q.thumbnail((225, 190)); S.paste(q, (i % 10 * 240, 900 + i // 10 * 200), q)
    S.save(out, quality=88)
if __name__ == "__main__":
    from multiprocessing.pool import ThreadPool
    n = list(ThreadPool(5).imap_unordered(one, sys.argv[1:] or list(RIG) + list(SETS))); print(len(n)); p = HERE + "/art/rig.json"; b = json.load(open(p)); b.update({k: v[1] for k, v in RIG.items()}); json.dump(b, open(p, "w")); sheet(HERE + "/dbg/cast.jpg")
