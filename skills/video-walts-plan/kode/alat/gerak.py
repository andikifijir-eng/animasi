"""camera motion at 10 fps: speed (share of width per s), zoom (%/s), share of time still, whips, sharp changes: gerak.py VIDEO [crop]"""
import sys, cv2, numpy as np
v = sys.argv[1]; crop = len(sys.argv) > 2; c = cv2.VideoCapture(v); G = []; nx = 0.; i = 0
while True:
    ok, f = c.read()
    if not ok: break
    t = c.get(0) / 1000 if crop else i / c.get(5); i += 1
    if t + .002 < nx: continue
    nx += .1; h, w = f.shape[:2]
    if crop: f = f[int(.035 * h):int(.875 * h)]
    G.append(cv2.cvtColor(cv2.resize(f, (270, 480), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY))
M = np.full((480, 270), 255, np.uint8); M[300:375] = 0; S = []; Z = []; X = []
for a, b in zip(G, G[1:]):
    p = cv2.goodFeaturesToTrack(a, 500, .005, 6, mask=M); d = np.abs(a.astype(int) - b).mean(); s = z = np.nan; r = 0
    if p is not None and len(p) > 20:
        q, st, _ = cv2.calcOpticalFlowPyrLK(a, b, p, None, winSize=(31, 31), maxLevel=5); bk, s2, _ = cv2.calcOpticalFlowPyrLK(b, a, q, None, winSize=(31, 31), maxLevel=5); k = (st[:, 0] == 1) & (s2[:, 0] == 1) & (np.abs(bk - p).max((1, 2)) < 1.5)
        if k.sum() > 12:
            A, inl = cv2.estimateAffinePartial2D(p[k], q[k], ransacReprojThreshold=2.5); r = k.sum() / len(p) * (inl.mean() if inl is not None else 0)
            if A is not None and r > .12: z = np.hypot(A[0, 0], A[1, 0]); ce = A @ np.array([135, 240, 1.]) - [135, 240]; s = np.hypot(*ce) / 270 * 10; z = abs(np.log(z)) * 1000
    S.append(s); Z.append(z); X.append(d)
S, Z, X = map(np.array, (S, Z, X)); n = len(S); lost = np.isnan(S); w = np.where(lost, 9, S); T = n / 10
print("%-14s %.0fs | speed median %.2f p75 %.2f p90 %.2f width/s | zoom median %.1f p90 %.1f %%/s | nearly still (<.03 and zoom<2) %.0f%% | fast >.8 w/s or lost %.0f%% | fast bursts/min %.1f" % (v[-14:], T, np.nanmedian(S), np.nanpercentile(S, 75), np.nanpercentile(S, 90), np.nanmedian(Z), np.nanpercentile(Z, 90), 100 * np.mean((S < .03) & (Z < 2)), 100 * np.mean(w > .8), 60 * np.sum(np.diff((w > .8).astype(int)) == 1) / T), flush=True)
np.save(v.replace("/", "_").replace(":", "")[-20:] + ".npy", np.stack([S, Z, X]))
