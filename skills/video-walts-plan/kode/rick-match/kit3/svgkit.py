"""svgkit: draw art as SVG, rasterise with the installed Chrome (headless, own profile). Style seen in Rick's frames: thick even ink
outline, painted gradients inside, thin gold trims with a light top edge. Canvas(w, h) -> .add(svg) -> .png(path, scale)."""
import os, subprocess, math, tempfile, shutil
EDGE = os.environ.get("WALT_CHROME", r"C:\Program Files\Google\Chrome\Application\chrome.exe")   # Chrome waits for the file; Edge returns before it is written
INK = "#2b1c22"
TMP = os.path.join(tempfile.gettempdir(), "svgkit")


def lin(id_, stops, x1=0, y1=0, x2=0, y2=1, units="objectBoundingBox"):
    s = "".join('<stop offset="%g" stop-color="%s" stop-opacity="%g"/>' % ((o, c, 1) if len(t) == 2 else t) for t in stops for o, c in [t[:2]])
    return '<linearGradient id="%s" x1="%g" y1="%g" x2="%g" y2="%g" gradientUnits="%s">%s</linearGradient>' % (id_, x1, y1, x2, y2, units, s)


def rad(id_, stops, cx=0.5, cy=0.5, r=0.5, fx=None, fy=None, units="objectBoundingBox"):
    s = "".join('<stop offset="%g" stop-color="%s" stop-opacity="%g"/>' % ((o, c, 1) if len(t) == 2 else t) for t in stops for o, c in [t[:2]])
    f = "" if fx is None else ' fx="%g" fy="%g"' % (fx, fy)
    return '<radialGradient id="%s" cx="%g" cy="%g" r="%g"%s gradientUnits="%s">%s</radialGradient>' % (id_, cx, cy, r, f, units, s)


GOLD_DEFS = (lin("gold", [(0, "#fff0a8"), (0.28, "#f6c94a"), (0.6, "#d4952a"), (1, "#8a5418")]) +
             lin("goldh", [(0, "#8a5418"), (0.22, "#f6c94a"), (0.4, "#fff0a8"), (0.62, "#e0a634"), (1, "#7a4814")], 0, 0, 1, 0) +
             rad("goldb", [(0, "#fff6c4"), (0.35, "#f8cf54"), (0.8, "#c98a24"), (1, "#7a4814")], 0.5, 0.5, 0.55, 0.35, 0.3))
FILTERS = ('<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="14"/></filter>'
           '<filter id="soft5" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="5"/></filter>'
           '<filter id="soft30" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="34"/></filter>'
           '<filter id="drop" x="-30%" y="-30%" width="160%" height="170%"><feGaussianBlur in="SourceAlpha" stdDeviation="9"/><feOffset dx="5" dy="12"/>'
           '<feComponentTransfer><feFuncA type="linear" slope="0.55"/></feComponentTransfer><feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
           '<filter id="hand" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.006" numOctaves="2" seed="4"/>'
           '<feDisplacementMap in="SourceGraphic" scale="9" xChannelSelector="R" yChannelSelector="G"/></filter>'
           '<filter id="woodf" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.045 0.0035" numOctaves="4" seed="7" result="n"/>'
           '<feColorMatrix in="n" type="matrix" values="0 0 0 0 0.12  0 0 0 0 0.05  0 0 0 0 0.02  1.9 0 0 0 -0.72" result="g"/><feComposite in="g" in2="SourceAlpha" operator="in" result="gi"/>'
           '<feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="gi"/></feMerge></filter>'
           '<filter id="stonef" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.012 0.018" numOctaves="4" seed="11" result="n"/>'
           '<feColorMatrix in="n" type="matrix" values="0 0 0 0 0.1  0 0 0 0 0.08  0 0 0 0 0.14  1.3 0 0 0 -0.5" result="g"/><feComposite in="g" in2="SourceAlpha" operator="in" result="gi"/>'
           '<feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="gi"/></feMerge></filter>')


def path(d, fill="none", stroke=INK, w=0, extra=""):
    st = ' stroke="%s" stroke-width="%g" stroke-linejoin="round" stroke-linecap="round"' % (stroke, w) if w else ""
    return '<path d="%s" fill="%s"%s %s/>' % (d, fill, st, extra)


def poly(pts, close=True): return "M" + " L".join("%.1f %.1f" % tuple(p) for p in pts) + ("Z" if close else "")


def smooth(pts, close=True, k=1 / 6.0):
    """Catmull-Rom through the points as cubic Beziers"""
    n = len(pts); g = (lambda i: pts[i % n]) if close else (lambda i: pts[max(0, min(n - 1, i))])
    d = "M%.1f %.1f" % tuple(pts[0])
    for i in range(n if close else n - 1):
        p0, p1, p2, p3 = g(i - 1), g(i), g(i + 1), g(i + 2)
        d += " C%.1f %.1f %.1f %.1f %.1f %.1f" % (p1[0] + (p2[0] - p0[0]) * k, p1[1] + (p2[1] - p0[1]) * k, p2[0] - (p3[0] - p1[0]) * k, p2[1] - (p3[1] - p1[1]) * k, p2[0], p2[1])
    return d + ("Z" if close else "")


def circ(x, y, r, fill, w=0, stroke=INK, extra="", ry=None):
    return '<ellipse cx="%g" cy="%g" rx="%g" ry="%g" fill="%s" %s %s/>' % (x, y, r, ry or r, fill, 'stroke="%s" stroke-width="%g"' % (stroke, w) if w else "", extra)


def rect(x, y, w, h, fill, sw=0, r=0, stroke=INK, extra=""):
    return '<rect x="%g" y="%g" width="%g" height="%g" rx="%g" fill="%s" %s %s/>' % (x, y, w, h, r, fill, 'stroke="%s" stroke-width="%g"' % (stroke, sw) if sw else "", extra)


def rosette(x, y, r, n=12, petal="#f4ead0", core="url(#goldb)", ring="url(#gold)", w=2.0):
    """the Achaemenid rosette: n rounded petals round a boss, inside a ring"""
    s = circ(x, y, r, ring, w)
    s += circ(x, y, r * 0.86, "#173a66", w * 0.6)
    for i in range(n):
        a = 360.0 * i / n
        s += '<g transform="translate(%g %g) rotate(%g)">%s</g>' % (x, y, a, circ(0, -r * 0.54, r * 0.135, petal, w * 0.6, ry=r * 0.28))
    return s + circ(x, y, r * 0.26, core, w * 0.8)


class Canvas:
    def __init__(self, w, h): self.w, self.h, self.defs, self.body = w, h, GOLD_DEFS + FILTERS, ""
    def add(self, *s): self.body += "".join(s); return self
    def d(self, *s): self.defs += "".join(s); return self
    def svg(self): return ('<svg xmlns="http://www.w3.org/2000/svg" width="%g" height="%g" viewBox="0 0 %g %g"><defs>%s</defs>%s</svg>' % (self.w, self.h, self.w, self.h, self.defs, self.body))
    def png(self, out, scale=1.0):
        os.makedirs(TMP, exist_ok=True); os.makedirs(os.path.dirname(out), exist_ok=True)
        t = tempfile.mkdtemp(dir=TMP); h = os.path.join(t, "a.html")
        open(h, "w", encoding="utf-8").write('<!doctype html><style>*{margin:0;padding:0}html,body{background:transparent;overflow:hidden}svg{display:block}</style>' + self.svg())
        subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--no-first-run", "--hide-scrollbars", "--user-data-dir=" + os.path.join(t, "p"),
                        "--default-background-color=00000000", "--force-device-scale-factor=%g" % scale, "--window-size=%d,%d" % (self.w, self.h + 120),
                        "--screenshot=" + os.path.join(t, "o.png"), "file:///" + h.replace("\\", "/")], check=True, timeout=90, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        from PIL import Image
        im = Image.open(os.path.join(t, "o.png")).convert("RGBA").crop((0, 0, int(self.w * scale), int(self.h * scale))); im.save(out)
        shutil.rmtree(t, ignore_errors=True); return im
