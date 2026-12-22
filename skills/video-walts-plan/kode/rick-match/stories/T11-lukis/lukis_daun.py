"""painted leaf clumps, grass tufts and flowers with see-through edges -> art/dn_*.png"""
import numpy as np, cv2, os
A = os.path.dirname(os.path.abspath(__file__)) + "/art/"; hx = lambda s: np.array([int(s[i:i + 2], 16) for i in (5, 3, 1)], float)
PAL = dict(t=("#8cba48", "#a8cc5c", "#74a43c", "#c2dc78"), m=("#588a34", "#6c9e3e", "#4a7a30", "#86b04c"), g=("#2f5c2a", "#3c6e30", "#264c24", "#4c7e38"))
def daun(im, x, y, a, l, w, c):
    d, n = np.array([np.cos(a), np.sin(a)]), np.array([-np.sin(a), np.cos(a)]); P = [np.array([x, y]) + d * l * t + n * w * s for t, s in ((0, 0), (.3, .5), (.65, .42), (1, 0), (.65, -.42), (.3, -.5))]; q = lambda P: [np.round(np.array(P) * 8).astype(np.int32)]
    cv2.fillPoly(im, q(P), (*map(float, np.clip(c, 0, 255)), 255), cv2.LINE_AA, 3); cv2.fillPoly(im, q([P[0], P[1], P[2], P[3]]), (*map(float, np.clip(c * 1.16 + 6, 0, 255)), 255), cv2.LINE_AA, 3); cv2.polylines(im, q([P[0], P[3]]), False, (*map(float, c * .62), 255), 2, cv2.LINE_AA, 3)
def clump(k, seed, bunga=None):
    r = np.random.default_rng(seed); S = 768; im = np.zeros((S, S, 4), np.uint8); im[..., :3] = hx(PAL[k][2]); L = []
    for _ in range(520): a = r.uniform(0, 6.28); d = 265 * r.random() ** .55 * (1 + .16 * np.sin(5 * a + seed) + .10 * np.sin(9 * a)); L.append((d + 60 * r.random(), a))
    for _ in range(150): a, d = r.uniform(0, 6.28), 190 * r.random() ** .5; daun(im, S / 2 + d * np.cos(a), S / 2 + d * np.sin(a), r.uniform(0, 6.28), r.uniform(60, 100), r.uniform(36, 54), hx(PAL[k][2]) * r.uniform(.62, .86))
    for d, a in sorted(L, reverse=True):
        x, y = S / 2 + d * np.cos(a), S / 2 + d * np.sin(a); u = np.clip(.5 + (-(x - S / 2) * .5 - (y - S / 2) * .9) / 620 + .20 * r.normal(), 0, .999); c = hx(PAL[k][[2, 0, 1, 3][int(u * 4)]]) * r.uniform(.88, 1.10) * (.72 + .28 * d / 265 if d < 265 else 1); daun(im, x, y, a + .8 * r.normal(), r.uniform(44, 84), r.uniform(22, 38), c)
    if bunga:
        for _ in range(15):
            a, d = r.uniform(0, 6.28), 240 * r.random() ** .6; x, y = S / 2 + d * np.cos(a), S / 2 + d * np.sin(a); c = hx(r.choice(bunga)); w = r.uniform(17, 25)
            for q in np.arange(0, 6.28, 1.257) + r.uniform(0, 1): cv2.circle(im, (int(x + w * np.cos(q)), int(y + w * np.sin(q))), int(w * .72), (*map(float, (c * r.uniform(.84, 1.08)).clip(0, 255)), 255), -1, cv2.LINE_AA)
            cv2.circle(im, (int(x), int(y)), int(w * .5), (60, 190, 246, 255), -1, cv2.LINE_AA)
    return im
def rumpun(seed, k=("#4c7c30", "#6c9e3c", "#8fbc4a", "#a9cc5c")):
    r = np.random.default_rng(seed); W, H = 512, 360; im = np.zeros((H, W, 4), np.uint8); im[..., :3] = hx(k[1])
    for i in range(34):
        x = W / 2 + 95 * r.normal(); x = np.clip(x, 60, W - 60); h = r.uniform(110, 320) * (1 - .5 * abs(x - W / 2) / W); b = (x - W / 2) * .5 + 50 * r.normal(); t = np.linspace(0, 1, 9); cx, cy = x + b * t ** 2, H - h * t; w = 9 * (1 - t) ** .7 + .5; P = np.r_[np.c_[cx - w, cy], np.c_[cx + w, cy][::-1]]; c = hx(k[min(3, int(i / 34 * 4))]) * r.uniform(.88, 1.1); cv2.fillPoly(im, [np.round(P * 8).astype(np.int32)], (*map(float, c.clip(0, 255)), 255), cv2.LINE_AA, 3); cv2.polylines(im, [np.round(np.c_[cx, cy] * 8).astype(np.int32)], False, (*map(float, (c * 1.2 + 8).clip(0, 255)), 255), 2, cv2.LINE_AA, 3)
    return im
if __name__ == "__main__":
    O = {**{"dn_%s%d" % (k, i): clump(k, 10 * j + i) for j, k in enumerate("tmg") for i in (0, 1)}, "dn_b0": clump("m", 50, ("#e2483c", "#f08c98", "#fff0e0")), "dn_b1": clump("m", 51, ("#8a5cc8", "#f4e8ff", "#f0b83a")), "dn_r0": rumpun(1), "dn_r1": rumpun(2), "dn_r2": rumpun(3, ("#5c8a34", "#7cab42", "#a2c856", "#bcd670"))}
    for k, v in O.items(): cv2.imwrite(A + k + ".png", v)
    T = [cv2.resize((v[..., :3] * (v[..., 3:] / 255.) + np.array([150, 170, 190]) * (1 - v[..., 3:] / 255.)).astype(np.uint8), (330, 330)) for v in O.values()]; T += [T[0] * 0] * (-len(T) % 6); cv2.imwrite(A + "../dbg/daun.jpg", np.vstack([np.hstack(T[i:i + 6]) for i in range(0, len(T), 6)]))
