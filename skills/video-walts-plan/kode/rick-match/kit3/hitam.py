# hitam.py DIR : pictures with a block of pure black (a texture lost during the render); also dead or missing files
import cv2, sys, os, numpy as np
from multiprocessing.pool import ThreadPool
D = sys.argv[1]; N = int(sys.argv[2]) if len(sys.argv) > 2 else 2097
def f(i):
    p = "%s/f%04d.png" % (D, i); a = cv2.imread(p) if os.path.exists(p) else None
    if a is None: return i, -1
    if a[::8, ::8].std((0, 1)).max() < 3: return i, -2      # one flat colour: empty picture between two worlds
    m = (a.max(2) == 0).astype(np.uint8); k = max(3, a.shape[1] // 40); return i, int(cv2.erode(m, np.ones((k, k), np.uint8)).sum())
R = ThreadPool(8).map(f, range(1, N + 1)); B = [i for i, n in R if n]; g = []
for i in B:
    if g and i == g[-1][1] + 1: g[-1][1] = i
    else: g.append([i, i])
print("BLACK/MISSING", len(B), g[:40])
