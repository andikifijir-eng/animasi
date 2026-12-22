"""photo-like surfaces the library has not: cardboard, asphalt, bubble wrap, concrete floor -> assets/<name>_t11/"""
import numpy as np, cv2, os
K = (os.path.abspath(os.path.dirname(os.path.abspath(__file__)) + "/../../..").replace("\\", "/") + "/rick-match/assets/"); r = np.random.default_rng(3); N = 1024
def nz(s, a=1.0, sx=None):      # tiling soft noise
    f = np.fft.fft2(r.normal(0, 1, (N, N))); y, x = np.meshgrid(np.fft.fftfreq(N), np.fft.fftfreq(N), indexing="ij"); g = np.exp(-2 * (np.pi ** 2) * ((y * s) ** 2 + (x * (sx or s)) ** 2)); q = np.real(np.fft.ifft2(f * g)); return a * q / q.std()
def save(n, d, ro, h):
    p = K + n + "_t11"; os.makedirs(p, exist_ok=True); w = lambda f, a: cv2.imwrite(p + "/" + f, np.clip(a, 0, 255).astype(np.uint8), [1, 95]); w("Diffuse.jpg", d[..., ::-1]); w("Rough.jpg", ro); w("Displacement.jpg", h)
y, x = np.mgrid[:N, :N]
fib = nz(1.0, 1, 9) + nz(9, .8, 1.2) + nz(.6, .7); blot = nz(60, 1) + nz(18, .6); flu = np.sin(2 * np.pi * x / 16) * .5 + np.sin(2 * np.pi * x / 16 + .8 * nz(40)) * .5; sp = (nz(1.4) > 2.9) * 1.0
v = 1 + .014 * fib + .028 * blot + .008 * flu - .22 * cv2.GaussianBlur(sp, (0, 0), .8); save("kardus", np.stack([197 * v, 152 * v ** 1.05, 104 * v ** 1.1], -1), 205 + 8 * fib, 128 + 9 * flu + 5 * fib)
gr = nz(1.1) + .8 * nz(2.4); st = np.clip(nz(1.6) - 1.2, 0, 3); cr = np.exp(-(nz(38) / .018) ** 2) * (nz(90) > .4); v = 92 + 9 * gr + 16 * st + 7 * nz(70) - 34 * cr; save("aspal", np.stack([v * 1.0, v * 1.0, v * 1.03], -1), 215 + 6 * gr, 128 + 20 * gr + 20 * st - 70 * cr)
cr = np.exp(-(nz(52) / .010) ** 2) * (nz(110) > .7); v = 186 + 3.5 * nz(1) + 5 * nz(9) + 9 * nz(48) + 7 * nz(120) - 50 * cr; save("beton", np.stack([v, v * .985, v * .955], -1), 150 + 20 * nz(40) + 6 * nz(3), 128 + 9 * nz(1.5) + 8 * nz(8) - 60 * cr)
c = 64; row = (y // c); ox = (x + (row % 2) * c // 2) % c - c / 2; oy = y % c - c / 2; d = np.hypot(ox, oy) / (c * .44); b = np.sqrt(np.clip(1 - d ** 2, 0, 1)); v = 205 + 40 * b - 26 * np.exp(-((d - 1) / .10) ** 2) + 2 * nz(3); hl = np.exp(-(((ox + 9) ** 2 + (oy + 10) ** 2) / 40)); save("gelembung", np.stack([v * .93 + 40 * hl, v * .97 + 40 * hl, v + 40 * hl], -1), 90 - 40 * b, 40 + 210 * b)
