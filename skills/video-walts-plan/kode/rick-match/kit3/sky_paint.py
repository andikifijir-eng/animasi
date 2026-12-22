"""painted daylight sky like Rick's R03/R08: broken cloud banks in perspective, lit on the sun side, lilac-grey underneath.
python sky_paint.py out.png [seed] [cover 0..1]"""
import sys, numpy as np, cv2
out = sys.argv[1]; rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 3); cover = float(sys.argv[3]) if len(sys.argv) > 3 else 0.5
W, H = 2000, 2000
T = [rng.random((256, 256)).astype(np.float32) for _ in range(7)]
def noise(x, y, k):
    t = T[k % 7]; xi, yi = np.floor(x).astype(int), np.floor(y).astype(int); fx, fy = x - xi, y - yi; fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy); g = lambda a, b: t[(yi + b) & 255, (xi + a) & 255]
    return (g(0, 0) * (1 - fx) + g(1, 0) * fx) * (1 - fy) + (g(0, 1) * (1 - fx) + g(1, 1) * fx) * fy
def fbm(x, y, o=6):
    s, a, n = 0, .5, 0
    for i in range(o): s = s + a * noise(x * 2 ** i + 17 * i, y * 2 ** i + 5 * i, i); n += a; a *= .5
    return s / n
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); u = xx / W - .5; v = 1 - yy / H          # v 0 horizon .. 1 top
d = 1 / (v + 0.30); px, py = u * d * 3.6 + 9, d * 3.4 + 4
wx = fbm(px * .9 + 40, py * .9, 3) - .5; dens = lambda a, b: fbm(a * 1.1 + wx * 1.5, b * 1.5 + wx, 6)
n = dens(px, py); lo = 0.60 - .22 * cover; a = np.clip((n - lo) / .085, 0, 1); a = a * a * (3 - 2 * a); thick = np.clip((n - lo) / .22, 0, 1)
lit = np.clip(.55 + (n - dens(px - .16, py - .10)) * 5.5 - thick * .30, 0, 1); lit = lit * lit * (3 - 2 * lit)
c = lambda h: np.array([int(h[i:i + 2], 16) for i in (5, 3, 1)], np.float32) / 255
g = np.interp(v, [0, .10, .32, .65, 1], [0, 1, 2, 3, 4]); S = np.stack([c(h) for h in ("#e9f2f7", "#c3def5", "#79b4ef", "#3d86dd", "#2262c4")]); i = np.clip(g.astype(int), 0, 3); sky = S[i] * (1 - (g - i))[..., None] + S[i + 1] * (g - i)[..., None]
cl = c("#9fa9c6") * (1 - lit)[..., None] + c("#fffdf6") * lit[..., None]; a = a * np.clip(v / .05, 0, 1) * .97; far = np.clip(1 - v / .22, 0, 1) * .5
im = sky * (1 - a)[..., None] + (cl * (1 - far)[..., None] + S[0] * far[..., None]) * a[..., None]
sun = np.exp(-(((u + .42) / .34) ** 2 + ((v - .52) / .34) ** 2))[..., None]; im = 1 - (1 - im) * (1 - sun * .62 * c("#fff3cf"))
cv2.imwrite(out, np.clip(im * 255, 0, 255).astype(np.uint8))
