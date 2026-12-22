"""T06 cast as layered art (kit3/svgkit). Figure canvas 1200x2100, head centre HC, feet/hem on y=2040. Layers are separate strings so the
rig can export body / head / face / hat apart later. python -I art_cast.py [out_dir]"""
import os, sys, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..", "kit3")))
from svgkit import *
W, H = 1200, 2100; CX = 600; HC = (600, 640); LW = 30
RX, RY = 318, 292


def head_pts(cx, cy, rx=RX, ry=RY):
    """Rick's head: a wide, slightly squarish round, a touch heavier at the jaw"""
    out = []
    for i in range(28):
        a = 2 * math.pi * i / 28; c, s = math.cos(a), math.sin(a); e = 0.90
        x = math.copysign(abs(c) ** e, c); y = math.copysign(abs(s) ** e, s)
        out.append((cx + rx * x * (1.0 + 0.035 * max(0, s)), cy + ry * y))
    return out


def defs():
    return (rad("skin", [(0, "#ffffff"), (0.55, "#fffdfb"), (0.78, "#ece0f0"), (1, "#b39fcb")], 0.42, 0.40, 0.68) +
            lin("robe", [(0, "#2a1148"), (0.12, "#7a4ab0"), (0.2, "#54289a"), (0.55, "#43207c"), (1, "#22103c")], 0, 0, 1, 0) +
            lin("robe_d", [(0, "#000", 0), (0.65, "#0c0420", 0.05), (1, "#0c0420", 0.55)]) +
            lin("sash", [(0, "#8c1420"), (0.2, "#f0453f"), (0.6, "#d0202c"), (1, "#7a0f1c")], 0, 0, 1, 0) +
            lin("beard", [(0, "#4a2c20"), (0.5, "#33201a"), (1, "#1e1210")]) +
            lin("tunic", [(0, "#8a4a0c"), (0.14, "#ffd25a"), (0.26, "#f2ac28"), (0.62, "#dc8c1a"), (1, "#8a4a0c")], 0, 0, 1, 0) +
            lin("skirt", [(0, "#0c3a44"), (0.14, "#3f9aa4"), (0.26, "#1f7480"), (0.62, "#185e6a"), (1, "#08303a")], 0, 0, 1, 0) +
            lin("bronze", [(0, "#6a3a14"), (0.25, "#ffdf9a"), (0.42, "#d8913c"), (0.75, "#a5601f"), (1, "#5a2e10")], 0, 0, 1, 0))


# ------------------------------------------------------------------ faces
def eye(x, y, w=33, h=42, lid=0.0, look=0.0, tilt=0.0, big=0.0):
    """solid ink eye; lid 0..1 cuts the top with a straight heavy line; big = white eye with a small pupil"""
    s = ""; cid = "e%d%d%d" % (x, y, int(lid * 100))
    if big:
        s += circ(x, y, w * 1.55, "#ffffff", 9, ry=h * 1.45) + circ(x + look * 12, y, 13, INK) + circ(x + look * 12 - 4, y - 5, 4, "#fff")
        return s
    top = y - h + 2 * h * lid
    s += '<clipPath id="%s"><rect x="%g" y="%g" width="%g" height="%g"/></clipPath>' % (cid, x - 60, top, 120, 2 * h + 20)
    s += '<g transform="rotate(%g %g %g)">' % (tilt, x, y) + circ(x + look * 8, y, w, INK, ry=h, extra='clip-path="url(#%s)"' % cid)
    # no white glint: Rick's half-lidded eyes are solid ink
    if lid > 0: s += path("M%g %g L%g %g" % (x - w - 22, top + 2, x + w + 22, top + 2), w=15)
    return s + "</g>"


def brow(x, y, w=62, a=0.0, arch=16, th=24):
    """thick tapered brow"""
    p = [(x - w, y + 4), (x - w * 0.4, y - arch), (x + w * 0.35, y - arch), (x + w, y + 2), (x + w * 0.3, y - arch + th), (x - w * 0.45, y - arch + th)]
    return '<g transform="rotate(%g %g %g)">%s</g>' % (a, x, y, path(smooth(p), INK))


def grin(x, y, w, h, tilt=0, open_=1.0):
    cid = "g%d%d" % (x, y)
    d = "M%g %g Q%g %g %g %g Q%g %g %g %g Z" % (x - w, y - h * 0.15, x, y + h * 0.28, x + w, y - h * 0.15, x, y + h * 1.75 * open_, x - w, y - h * 0.15)
    s = '<g transform="rotate(%g %g %g)"><clipPath id="%s"><path d="%s"/></clipPath>' % (tilt, x, y, cid, d) + path(d, "#4a1018", w=15)
    s += '<g clip-path="url(#%s)">' % cid + path("M%g %g Q%g %g %g %g L%g %g L%g %g Z" % (x - w, y - h * 0.2, x, y + h * 1.2, x + w, y - h * 0.2, x + w, y - h, x - w, y - h), "#ffffff", w=9)
    for i in range(-3, 4): s += path("M%g %g L%g %g" % (x + i * w * 0.27, y - h * 0.3, x + i * w * 0.25, y + h * 0.62), w=7, extra='clip-path="url(#%s)"' % cid)
    s += circ(x, y + h * 1.0, w * 0.35, "#e0606a", ry=h * 0.25) + "</g>" + path(d, "none", w=15)
    return s + path("M%g %g l-12 -16 M%g %g l12 -16" % (x - w, y - h * 0.15, x + w, y - h * 0.15), w=11) + "</g>"


def face(kind, x=HC[0], y=HC[1]):
    x -= 34   # faces sit a little toward the light side, as Rick's do
    if kind == "smug":      # half-lidded king: sees everything, impressed by nothing
        return (eye(x - 82, y - 6, lid=0.40, look=0.5) + eye(x + 88, y - 6, lid=0.40, look=0.5) + brow(x - 84, y - 92, 66, 4, 12) + brow(x + 94, y - 108, 66, -10, 20) +
                path("M%g %g Q%g %g %g %g" % (x - 58, y + 92, x + 20, y + 108, x + 84, y + 66), w=15) + path("M%g %g q14 4 16 18" % (x + 76, y + 58), w=12))
    if kind == "love":      # he sees the tree
        hs = "M0 22 C-60 -22 -40 -66 0 -34 C40 -66 60 -22 0 22Z"
        return ("".join('<g transform="translate(%g %g) scale(1.12)">%s%s</g>' % (ex, y - 2, path(hs, "#e8232f", w=10), path("M-24 -30 q4 -10 14 -8", stroke="#fff", w=7)) for ex in (x - 84, x + 90)) +
                brow(x - 86, y - 118, 60, -8, 18) + brow(x + 92, y - 118, 60, 8, 18) + grin(x + 2, y + 66, 120, 74))
    if kind == "angry":
        return (eye(x - 80, y - 4, lid=0.28, tilt=14) + eye(x + 88, y - 4, lid=0.28, tilt=-14) + brow(x - 80, y - 70, 74, 20, 8, 28) + brow(x + 90, y - 70, 74, -20, 8, 28) +
                path("M%g %g Q%g %g %g %g" % (x - 66, y + 104, x + 4, y + 66, x + 76, y + 104), w=16))
    if kind == "shout":
        d = smooth([(x - 70, y + 62), (x, y + 44), (x + 78, y + 60), (x + 66, y + 126), (x + 2, y + 146), (x - 58, y + 128)])
        return (eye(x - 80, y - 14, lid=0.24, tilt=14) + eye(x + 88, y - 14, lid=0.24, tilt=-14) + brow(x - 80, y - 80, 74, 20, 8, 28) + brow(x + 90, y - 80, 74, -20, 8, 28) +
                path(d, "#4a1018", w=15) + path("M%g %g Q%g %g %g %g L%g %g Q%g %g %g %gZ" % (x - 54, y + 66, x, y + 54, x + 62, y + 64, x + 58, y + 84, x, y + 78, x - 52, y + 86), "#fff", w=6))
    if kind == "nervous":   # guard, glancing at the king
        return (eye(x - 78, y - 10, 26, 30, look=-1.0, big=1) + eye(x + 84, y - 10, 26, 30, look=-1.0, big=1) + brow(x - 80, y - 92, 56, -16, 12) + brow(x + 88, y - 92, 56, 16, 12) +
                path("M%g %g q18 -16 36 0 t36 0 t36 0" % (x - 52, y + 88), w=14) +
                path("M%g %g q-26 40 0 56 q26 -16 0 -56Z" % (x + 232, y - 6), "#9fdcf6", w=8) + path("M%g %g q-6 12 0 20" % (x + 224, y + 24), stroke="#fff", w=5))
    if kind == "stern":     # guard, eyes front
        return (eye(x - 78, y - 4, lid=0.34) + eye(x + 86, y - 4, lid=0.34) + brow(x - 78, y - 76, 64, 10, 8, 26) + brow(x + 88, y - 76, 64, -10, 8, 26) +
                path("M%g %g Q%g %g %g %g" % (x - 36, y + 122, x + 4, y + 114, x + 46, y + 122), w=14))
    import art_faces
    return art_faces.face(kind, x, y)   # raises KeyError for an unknown face


# ------------------------------------------------------------------ shared body pieces
def head(shade=True):
    x, y = HC; d = smooth(head_pts(x, y))
    s = path(d, "url(#skin)", w=LW)
    # the outline gets heavier on the shadow side (low right), as in his close-ups
    s += path("M%g %g Q%g %g %g %g Q%g %g %g %g" % (x + RX + 1, y - 60, x + RX + 14, y + 130, x + 190, y + 246, x + 60, y + RY + 14, x - 90, y + RY - 12), w=17)
    return s + circ(x - 176, y - 150, 30, "#ffffff", ry=20, extra='opacity="0.95" transform="rotate(-35 %g %g)"' % (x - 176, y - 150))


def arm(pts, w=42, hand=None, r=44):
    s = path(smooth(pts, False), w=w)
    s += path(smooth([(p[0] - 8, p[1] - 8) for p in pts], False), stroke="#5b4450", w=5, extra='opacity="0.75"')
    if hand: s += circ(hand[0], hand[1], r, INK) + circ(hand[0] - 13, hand[1] - 15, 8, "#6b5360")
    return s


def torso_d(x0, x1, y0, y1, belly=26):
    return smooth([(x0 + 52, y0), ((x0 + x1) / 2, y0 - 16), (x1 - 52, y0), (x1 - 6, y0 + 120), (x1 + belly, (y0 + y1) / 2 + 90), (x1 - 4, y1 - 40), (x1 - 80, y1 + 10), ((x0 + x1) / 2, y1 + 22),
                   (x0 + 80, y1 + 10), (x0 + 4, y1 - 40), (x0 - belly, (y0 + y1) / 2 + 90), (x0 + 6, y0 + 120)])


def skirt(y0, y1, x0, x1, fill, hem, flare=34):
    d = "M%g %g Q%g %g %g %g L%g %g Q%g %g %g %g Z" % (x0, y0, CX, y0 - 16, x1, y0, x1 + flare, y1 - 18, CX, y1 + 26, x0 - flare, y1 - 18)
    cid = "sk%d" % y0
    s = '<clipPath id="%s"><path d="%s"/></clipPath>' % (cid, d) + path(d, fill, w=LW)
    s += '<g clip-path="url(#%s)">' % cid + path(d, "url(#robe_d)")
    for fx, k in ((0.24, -10), (0.47, 0), (0.7, 10)):    # soft cloth folds
        xx = x0 + (x1 - x0) * fx; s += path("M%g %g Q%g %g %g %g" % (xx, y0 + 60, xx + k * 0.4, (y0 + y1) / 2, xx + k * 2, y1 - 20), stroke="#000", w=12, extra='opacity="0.22" filter="url(#soft5)"')
        s += path("M%g %g Q%g %g %g %g" % (xx + 14, y0 + 90, xx + 14 + k * 0.4, (y0 + y1) / 2, xx + 14 + k * 2, y1 - 20), stroke="#fff", w=7, extra='opacity="0.14" filter="url(#soft5)"')
    s += path("M%g %g L%g %g" % (x0 + 26, y0 + 40, x0 - flare + 34, y1 - 60), stroke="#fff", w=9, extra='opacity="0.35"')
    return s + hem(x0 - flare, x1 + flare, y1) + "</g>" + path(d, w=LW)


def beard():
    """the king's squared, curled beard: hangs from the chin, well under the mouth; the round white head stays visible beside it"""
    x, y = HC; y0 = y + 182; y1 = y + RY + 84; hw = 138
    d = ("M%g %g C%g %g %g %g %g %g C%g %g %g %g %g %g C%g %g %g %g %g %g L%g %g Q%g %g %g %g L%g %g C%g %g %g %g %g %gZ" %
         (x - 288, y + 96, x - 222, y + 196, x - 120, y + 190, x - 10, y + 184, x + 110, y + 190, x + 222, y + 196, x + 292, y + 96, x + 280, y + 196, x + 226, y + 250, x + hw + 14, y + 288,
          x + hw - 4, y1 - 22, x, y1 + 34, x - hw + 4, y1 - 22, x - hw - 14, y + 288, x - 226, y + 250, x - 278, y + 196, x - 288, y + 96))
    s = '<clipPath id="bd"><path d="%s"/></clipPath>' % d + path(d, "url(#beard)", w=LW - 8) + '<g clip-path="url(#bd)">'
    for i in range(-2, 3):      # long combed locks ...
        xx = x + i * 50; s += path("M%g %g C%g %g %g %g %g %g" % (xx * .94 + x * .06, y0 + 30, xx - 10, y0 + 60, xx + 10, y0 + 90, xx, y1 - 60), stroke="#7d5038", w=8, extra='opacity="0.9"')
    for row in (0, 1):          # ... ending in two rows of rolled curls
        for i in range(-4, 5):
            cx_ = x + i * 46 + (23 if row else 0); cy_ = y1 - 46 + row * 36
            s += path("M%g %g a18 18 0 1 1 32 5 a9 9 0 0 1 -16 -1" % (cx_ - 16, cy_), stroke="#a87350", w=7)
    return s + "</g>" + path(d, w=LW - 8)


def moustache():
    x, y = HC[0] - 34, HC[1] + 62
    return path("M%g %g C%g %g %g %g %g %g C%g %g %g %g %g %g C%g %g %g %g %g %g C%g %g %g %g %g %gZ" %
                (x + 4, y - 6, x - 40, y - 34, x - 92, y - 6, x - 112, y + 44, x - 84, y + 26, x - 40, y + 30, x + 4, y + 16, x + 48, y + 30, x + 92, y + 26, x + 120, y + 44, x + 100, y - 6, x + 48, y - 34, x + 4, y - 6), INK, w=6)


# ------------------------------------------------------------------ Xerxes
def crown(tilt=-5):
    x, y = HC; yb = y - 218; g = ""
    w0, w1, h = 232, 262, 140
    pts = [(x - w0, yb), (x - w1, yb - h)]; n = 4; step = 2 * w1 / n
    for i in range(n):      # stepped merlons, like the Persepolis parapets
        a = x - w1 + i * step; m = step
        pts += [(a + m * .17, yb - h), (a + m * .17, yb - h - 30), (a + m * .33, yb - h - 30), (a + m * .33, yb - h - 60), (a + m * .67, yb - h - 60), (a + m * .67, yb - h - 30), (a + m * .83, yb - h - 30), (a + m * .83, yb - h)]
    pts += [(x + w1, yb - h), (x + w0, yb)]
    d = poly(pts)[:-1] + " Q%g %g %g %g Z" % (x, yb + 40, x - w0, yb)
    s = '<clipPath id="cr"><path d="%s"/></clipPath>' % d + path(d, "url(#goldh)", w=LW - 13) + '<g clip-path="url(#cr)">'
    s += path("M%g %g Q%g %g %g %g L%g %g Q%g %g %g %gZ" % (x - 300, yb - 44, x, yb - 4, x + 300, yb - 44, x + 300, yb + 60, x, yb + 90, x - 300, yb + 60), "#a81e2c") + path("M%g %g Q%g %g %g %g" % (x - 300, yb - 44, x, yb - 4, x + 300, yb - 44), w=10)
    s += "".join(circ(x + i * 62, yb - 4 + 18 * (1 - (i / 3.6) ** 2), 15, "url(#goldb)", 5) for i in range(-3, 4))
    s += path("M%g %g Q%g %g %g %g" % (x - 290, yb - h + 8, x, yb - h + 34, x + 290, yb - h + 8), w=8) + path("M%g %g Q%g %g %g %g" % (x - 290, yb - h + 18, x, yb - h + 44, x + 290, yb - h + 18), stroke="#fff3b8", w=6)
    s += '<rect x="%g" y="%g" width="70" height="420" fill="#fff" opacity="0.28" transform="skewX(-8)" filter="url(#soft5)"/>' % (x - 250, yb - 260) + "</g>"
    for i, c in ((-1, "#1fa37a"), (0, "#d8202e"), (1, "#1f6ac8")):
        gx, gy = x + i * 140, yb - 84 + (12 if i == 0 else 4); r = 34 if i == 0 else 25
        s += circ(gx, gy, r + 9, "url(#gold)", 7) + circ(gx, gy, r, c, 5) + circ(gx - r * .3, gy - r * .35, r * .3, "#fff", extra='opacity="0.85"')
    s += path(d, w=LW - 13)
    return '<g transform="rotate(%g %g %g)">%s</g>' % (tilt, x, yb, s)


def xerxes_body():
    x0, x1 = 420, 790; y0, y1 = 900, 1500
    def hem(a, b, y):
        s = rect(a, y - 128, b - a, 190, "#c8202c") + rect(a, y - 128, b - a, 16, "url(#gold)", 4) + rect(a, y - 34, b - a, 14, "url(#gold)", 4)
        return s + "".join(rosette(a + 44 + i * 84, y - 72, 31, 8) for i in range(int((b - a) / 84) + 1))
    s = skirt(1400, 2030, 396, 812, "url(#robe)", hem)
    d = torso_d(x0, x1, y0, y1); s += '<clipPath id="tx"><path d="%s"/></clipPath>' % d + path(d, "url(#robe)", w=LW) + '<g clip-path="url(#tx)">'
    for (a, b) in ((1060, 22), (1120, 22)): s += path("M%g %g Q%g %g %g %g" % (x0 - 40, a, CX, a + b, x1 + 40, a), stroke="#000", w=0)
    for i in range(5):      # woven gold dots on the robe
        for j in range(6): s += circ(440 + j * 66 + (33 if i % 2 else 0), 1010 + i * 74, 8, "#e9b94a", 2.5)
    # broad gold collar with lappets of colour
    s += path("M%g %g Q%g %g %g %g L%g %g Q%g %g %g %gZ" % (x0 - 10, 900, CX, 1150, x1 + 10, 900, x1 - 90, 860, CX, 1010, x0 + 90, 860), "url(#gold)", w=12)
    for i in range(-4, 5):
        t = i / 4.6; s += path("M%g %g l%g %g" % (CX + t * 178, 1050 - 108 * t * t, t * 26, -44), stroke=("#1f6ac8", "#c8202c")[i % 2], w=17)
    # sash + long end
    s += path("M%g %g Q%g %g %g %g L%g %g Q%g %g %g %gZ" % (x0 - 60, 1352, CX, 1404, x1 + 60, 1352, x1 + 60, 1436, CX, 1490, x0 - 60, 1436), "url(#sash)", w=12)
    for k in (1364, 1428): s += path("M%g %g Q%g %g %g %g" % (x0 - 60, k, CX, k + 52, x1 + 60, k), stroke="#f6c94a", w=8)
    s += path(d, "url(#robe_d)", extra='opacity="0.7"') + path("M%g %g Q%g %g %g %g" % (x0 + 34, 990, x0 - 2, 1200, x0 + 24, 1330), stroke="#fff", w=10, extra='opacity="0.5"') + "</g>" + path(d, w=LW)
    s += path("M640 1440 L700 1440 L716 1700 L668 1726 L630 1700Z", "url(#sash)", w=13) + path("M636 1652 L714 1652", stroke="#f6c94a", w=9)
    s += "".join(path("M%g 1712 l%g 44" % (644 + i * 17, (i - 2) * 2), stroke="#f6c94a", w=8) for i in range(5)) + circ(670, 1436, 42, "url(#goldb)", 12) + circ(670, 1436, 19, "#1fa37a", 6)
    return s


def sceptre(x, y):
    """short gold sceptre with a lotus head"""
    s = rect(x - 13, y - 250, 26, 420, "url(#goldh)", 10, 10) + circ(x, y + 176, 26, "url(#goldb)", 10)
    for a, c in ((-46, "#f4ead0"), (46, "#f4ead0"), (-23, "#f29aa8"), (23, "#f29aa8"), (0, "#fff6e0")):
        s += '<g transform="translate(%g %g) rotate(%g)">%s</g>' % (x, y - 256, a, path("M0 0 C-34 -40 -22 -92 0 -124 C22 -92 34 -40 0 0Z", c, w=9))
    return s + circ(x, y - 252, 24, "url(#goldb)", 9)


def xerxes(kind="smug", pose="sceptre", tilt=0.0):
    b = xerxes_body(); far = arm([(760, 1060), (880, 1190), (806, 1350)], hand=(800, 1356))
    h = '<g transform="rotate(%g %g %g)">%s</g>' % (tilt, HC[0], HC[1] + RY, head() + beard() + face(kind) + crown())
    near = sceptre(338, 1290) + arm([(470, 1060), (398, 1220), (338, 1292)], hand=(338, 1292))
    return far + b + shade_under() + h + near


def shade_under():
    """soft contact shadow of the head/beard on the chest"""
    return '<g opacity="0.5">%s</g>' % circ(HC[0] + 10, HC[1] + RY + 60, 190, "#12061f", ry=70, extra='filter="url(#soft)"')


# ------------------------------------------------------------------ the Immortal guard
def helmet(tilt=-3):
    x, y = HC; yb = y - 120
    d = "M%g %g C%g %g %g %g %g %g C%g %g %g %g %g %g Q%g %g %g %gZ" % (x - 318, yb, x - 312, yb - 190, x - 150, yb - 268, x, yb - 270, x + 150, yb - 268, x + 312, yb - 190, x + 318, yb, x, yb + 66, x - 318, yb)
    s = circ(x, yb - 292, 24, "url(#goldb)", 10) + path("M%g %g q40 -92 168 -96 q-30 40 -62 58 q30 4 44 14 q-60 48 -132 46Z" % (x + 2, yb - 300), "#d8202e", w=13)
    s += '<clipPath id="hm"><path d="%s"/></clipPath>' % d + path(d, "url(#bronze)", w=LW - 2) + '<g clip-path="url(#hm)">'
    for i in range(-5, 6): s += path("M%g %g Q%g %g %g %g" % (x, yb - 280, x + i * 48, yb - 190, x + i * 66, yb + 60), stroke="#6a3a14", w=7, extra='opacity="0.7"')
    s += circ(x - 150, yb - 160, 60, "#fff", ry=34, extra='opacity="0.55" filter="url(#soft)"') + "</g>"
    band = "M%g %g Q%g %g %g %g L%g %g Q%g %g %g %gZ" % (x - 336, yb - 30, x, yb + 40, x + 336, yb - 30, x + 334, yb + 30, x, yb + 102, x - 334, yb + 30)
    s += path(band, "url(#gold)", w=LW - 10) + circ(x, yb + 38, 33, "#1f6ac8", 11) + circ(x - 10, yb + 28, 9, "#fff")
    s += "".join(circ(x + i * 66, yb + 38 - 66 * (i / 5.0) ** 2, 10, "#fff3b8", 4) for i in (-4, -3, -2, 2, 3, 4))
    return '<g transform="rotate(%g %g %g)">%s</g>' % (tilt, x, yb, s)


def guard_body(legs_on=True):
    x0, x1 = 424, 784; y0, y1 = 900, 1470
    def hem(a, b, y): return rect(a, y - 92, b - a, 150, "#f0a828") + rect(a, y - 92, b - a, 12, INK) + "".join(path("M%g %g l36 -52 l36 52Z" % (a + i * 72, y - 10), "#0f4650") for i in range(9))
    legs = "".join(path("M%g 1880 L%g 2030" % (a, a), w=36) + path("M%g 2036 l%g 0" % (a, k), w=34) for a, k in ((520, -46), (690, 46)))
    s = (legs if legs_on else '') + skirt(1380, 1900, 400, 806, "url(#skirt)", hem, 30)
    d = torso_d(x0, x1, y0, y1); s += '<clipPath id="tg"><path d="%s"/></clipPath>' % d + path(d, "url(#tunic)", w=LW) + '<g clip-path="url(#tg)">'
    for j in range(8):      # bronze scale armour
        for i in range(-1, 9):
            cx_ = 410 + i * 50 + (25 if j % 2 else 0); cy_ = 980 + j * 46
            s += path("M%g %g v22 q22 34 44 0 v-22Z" % (cx_, cy_), "url(#bronze)", w=6) + path("M%g %g v14" % (cx_ + 10, cy_ + 5), stroke="#fff0c0", w=5, extra='opacity="0.8"')
    s += path("M%g %g Q%g %g %g %g L%g 880 L%g 880Z" % (x0 - 10, 940, CX, 1060, x1 + 10, 940, x1 + 10, x0 - 10), "url(#skirt)", w=12)
    s += circ(CX, 1150, 70, "url(#gold)", 12) + rosette(CX, 1150, 54, 10)
    s += path("M%g 1316 Q%g 1364 %g 1316 L%g 1392 Q%g 1442 %g 1392Z" % (x0 - 60, CX, x1 + 60, x1 + 60, CX, x0 - 60), "#7a3a1e", w=12) + rect(556, 1330, 96, 84, "url(#gold)", 11, 10) + circ(604, 1372, 18, "#1f6ac8", 6)
    s += path(d, "url(#robe_d)", extra='opacity="0.6"') + "</g>" + path(d, w=LW)
    return s


def spear(x):
    s = rect(x - 15, 60, 30, 1960, "#8a5530", 11, 10) + rect(x - 9, 70, 7, 1930, "#c98a58")
    s += path("M%g 110 L%g -70 L%g 110 Q%g 134 %g 110Z" % (x - 46, x, x + 46, x, x - 46), "#c9d2dc", w=13) + path("M%g 100 L%g -40" % (x, x), stroke="#fff", w=8)
    return s + rect(x - 24, 104, 48, 52, "url(#goldh)", 10, 8) + circ(x, 2010, 34, "url(#goldb)", 11)


def shield(x=815, y=1370):
    """tall oval wicker-and-hide shield in the army's colours"""
    s = circ(x, y, 178, "url(#gold)", 26, ry=300) + circ(x, y, 146, "#14606c", 10, ry=264) + '<clipPath id="shd"><ellipse cx="%g" cy="%g" rx="142" ry="260"/></clipPath><g clip-path="url(#shd)">' % (x, y)
    for k in (-190, 150): s += path("M%g %g l73 -56 l73 56 l73 -56 l73 56 v44 l-73 -56 l-73 56 l-73 -56 l-73 56Z" % (x - 146, y + k + 20), "#f0a828", w=8)
    s += circ(x - 66, y - 120, 46, "#fff", ry=110, extra='opacity="0.28" filter="url(#soft)" transform="rotate(14 %g %g)"' % (x - 66, y - 120)) + "</g>"
    return s + rosette(x, y, 78, 10, w=7)


HELM_DY = 78; HELM_LOW = ("blink", "happy", "laugh", "shock", "grit", "wince", "deadpan", "gulp", "sad", "sleep", "relief", "talk1", "talk2", "talk3")   # these faces sit lower so the helmet does not hide the brows


def guard(kind="stern", flip=False, tilt=0.0, sh=False):
    sx = 224
    h = '<g transform="rotate(%g %g %g)">%s</g>' % (tilt, HC[0], HC[1] + RY, head() + face(kind, HC[0], HC[1] + (HELM_DY if kind in HELM_LOW else 0)) + (moustache() if kind == 'stern' else '') + helmet())
    return arm([(752, 1050), (860, 1180), (790, 1330)], hand=(786, 1334)) + guard_body() + shade_under() + h + spear(sx) + arm([(468, 1050), (350, 1220), (sx, 1180)], hand=(sx, 1180)) + (shield() if sh else '')


CAST = {"xerxes_smug": lambda: xerxes("smug", tilt=-5), "xerxes_love": lambda: xerxes("love", tilt=5), "xerxes_shout": lambda: xerxes("shout"),
        "guard_stern": lambda: guard("stern", tilt=-3), "sol_shout": lambda: guard("shout", tilt=-4, sh=True), "sol_angry": lambda: guard("angry", tilt=3, sh=True), "sol_stern": lambda: guard("stern", sh=True), "sol_yell": lambda: guard("shout", tilt=5),
        "sol_mad": lambda: guard("angry", tilt=-3), "guard_nervous": lambda: guard("nervous", tilt=7)}


def one(a):
    nm, out = a; c = Canvas(W, H + 120); c.d(defs()); c.add('<g transform="translate(0 100)"><g filter="url(#hand)">%s</g></g>' % CAST[nm]()); c.png(os.path.join(out, nm + ".png")); return nm


if __name__ == "__main__":
    from multiprocessing.pool import ThreadPool
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "art")
    for n in ThreadPool(3).imap_unordered(one, [(n, out) for n in CAST]): print(n, flush=True)
