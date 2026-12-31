"""joins the way Rick makes them (TRANSISI_RICK.md).
mix(a, b, u)                 dissolve, straight ramp, 8 frames at 30 fps (0.27 s); both shots keep moving under it
through(a, b, c, r, u)       leave scene a through a round hole of picture b (pupil, telescope, ring): b is zoomed so far in that the hole fills the screen, then pulls
                             back to full size. c = hole centre, r = hole radius in b, u 0..1 over 18-22 frames. shut=True: the hole goes black at the end (a pupil)"""
import cv2, numpy as np


def mix(a, b, u): return cv2.addWeighted(a, 1 - u, b, u, 0)


def through(a, b, c, r, u, shut=True):
    h, w = b.shape[:2]; cx, cy = c; R = np.hypot(w, h) / 2 * 1.03; z0 = R / r; e = 1 - (1 - u) ** 2.2; z = z0 ** (1 - e); k = 1 - 1 / z; px, py = cx + (w / 2 - cx) * k, cy + (h / 2 - cy) * k
    out = cv2.warpAffine(b, np.float32([[z, 0, px - cx * z], [0, z, py - cy * z]]), (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    s = min(1.0, 2 * r * z / w); m = np.float32([[s, 0, px - w / 2 * s], [0, s, py - h / 2 * s]]); inner = cv2.warpAffine(a, m, (w, h), flags=cv2.INTER_AREA if s < .5 else cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    yy, xx = np.mgrid[:h, :w].astype(np.float32); d = np.hypot(xx - px, yy - py) / (r * z); al = np.clip((1 - d) * r * z + .5, 0, 1)
    if shut: q = np.clip(u / .25, 0, 1); al *= (1 - q * np.clip((d - .45) / .5, 0, 1)) * np.clip((1 - u) / .35, 0, 1)      # a pupil: the picture melts into the dark rim
    return (out + (inner - out) * al[..., None] + .5).clip(0, 255).astype(np.uint8)


def pupil(b, near, reach=140):
    """centre and safe radius of the dark pupil of picture b nearest to a guessed point: use them as c, r"""
    x, y = map(int, near); g = (b[..., :3].max(-1) < 75).astype(np.uint8); n, lab, st, ce = cv2.connectedComponentsWithStats(g); best = None
    for i in range(1, n):
        d = np.hypot(*(ce[i] - (x, y)))
        if d < reach and st[i, 4] > 400 and .5 < st[i, 2] / st[i, 3] < 2 and st[i, 4] > .65 * st[i, 2] * st[i, 3] and (best is None or d < best[0]): best = (d, tuple(ce[i]), .5 * min(st[i, 2], st[i, 3]) * .96)
    assert best, "no pupil near %s" % (near,); return best[1:]
