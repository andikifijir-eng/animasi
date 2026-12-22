"""repaint flat pictures (TV print, window view, signs) with brush strokes that follow the shapes"""
import cv2, numpy as np, os, sys
A = os.path.dirname(os.path.abspath(__file__)) + "/art/"; SRC = A.replace("T11-lukis", "T11-tv-box")
def cat(nm, big, wear=0):
    im = cv2.imread(SRC + nm + ".png", -1); a = im[..., 3].copy() if im.shape[2] == 4 else None; c = im[..., :3].astype(np.float32); h, w = c.shape[:2]; r = np.random.default_rng(5); s = cv2.GaussianBlur(c, (0, 0), 1.5); hs = cv2.cvtColor(np.clip(s, 0, 255).astype(np.uint8), 40).astype(np.float32); hs[..., 1] = np.clip(hs[..., 1] * .92, 0, 255); s = cv2.cvtColor(hs.astype(np.uint8), 54).astype(np.float32)
    g = cv2.GaussianBlur(s.mean(-1), (0, 0), 5); an = np.arctan2(cv2.Sobel(g, 5, 0, 1), cv2.Sobel(g, 5, 1, 0)) + np.pi / 2; mg = np.hypot(cv2.Sobel(g, 5, 0, 1), cv2.Sobel(g, 5, 1, 0)); o = s.copy() if not big else cv2.GaussianBlur(s, (0, 0), 5); k = w / 1500 if not nm.startswith("sky") else .9
    for n, l, t, j in ((26000, 90, 17, .022), (30000, 50, 9, .028)) if nm.startswith("sky") else ((9000, 80, 20, .035), (12000, 46, 11, .04), (9000, 26, 5, .05)) if big else ((5000, 70, 8, .035), (4000, 40, 4, .05)):
        for y, x in zip(r.integers(0, h, n), r.integers(0, w, n)):
            q = an[y, x] if mg[y, x] > 1.2 else .35; q += .3 * r.normal(); d = np.array([np.cos(q), np.sin(q)]) * l * k * r.uniform(.4, 1.1)
            if not big and mg[y, x] > 1.0: continue
            p = np.round(np.array([(x, y) - d / 2, (x, y) + d / 2]) * 8).astype(int); cv2.line(o, tuple(map(int, p[0])), tuple(map(int, p[1])), tuple(float(v) for v in np.clip(s[y, x] * (1 + j * r.normal()) + 3 * r.normal() * np.array([-1, .2, 1]), 0, 255)), max(1, int(t * k * r.uniform(.6, 1.3))), cv2.LINE_AA, 3)
    if nm.startswith("sky"): o = .55 * cv2.GaussianBlur(o, (0, 0), 1.2) + .45 * s
    if wear:
        n = cv2.resize(r.random((14, 40)).astype(np.float32), (w, h), interpolation=2) * .6 + cv2.resize(r.random((60, 180)).astype(np.float32), (w, h), interpolation=2) * .4; e = np.minimum(np.minimum(*np.meshgrid(np.minimum(np.arange(w), np.arange(w)[::-1]), np.minimum(np.arange(h), np.arange(h)[::-1]))), 90) / 90.; m = cv2.GaussianBlur((n > .63 + .12 * e).astype(np.float32), (0, 0), 1)[..., None] * .55; o = o * (1 - m) + np.array([70, 110, 150]) * .8 * m; o *= (.80 + .2 * e)[..., None]; o += 14 * (np.linspace(1, -1, h)[:, None, None])
    if big and a is not None and nm[:3] in ("tvp", "tvr"): k_ = c.max(-1) < 60; o[k_] = c[k_]
    o = np.clip(o, 0, 255).astype(np.uint8); cv2.imwrite(A + nm + ".png", np.dstack([o, a]) if a is not None else o); print(nm, w, h)
if __name__ == "__main__":
    from multiprocessing import Pool
    J = [("sky1", 1), ("sky2", 1), ("sign", 0, 1), ("post", 0, 1), ("load", 0, 1), ("log2", 0, 0), ("log3", 0, 0), ("ret0", 0, 0), ("haz", 0, 1), ("labl", 0, 0), ("frag", 0, 1)] + [("bd%d" % i, 0, 1) for i in (10, 9, 8, 7, 6, 5, 4, 3)]
    if len(sys.argv) > 1: J = [j for j in J if j[0] in sys.argv[1:]]
    with Pool(5) as p: p.starmap(cat, J, 1)
