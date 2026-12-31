"""voice clearness: sharpness (kurtosis) of the voice pulses after LPC; time stretching by phase vocoder smears them = echo / robot sound. Higher = clearer. usage: jernih.py FILE..."""
import sys, subprocess, numpy as np
from scipy.linalg import solve_toeplitz
from scipy.signal import lfilter
SR = 16000
for f in sys.argv[1:]:
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).astype(float); n = 640; K = []; top = np.percentile(np.abs(x), 95)
    for i in range(0, len(x) - n, n // 2):
        s = x[i:i + n] * np.hanning(n)
        if np.sqrt((s ** 2).mean()) < top * .12: continue
        r = np.correlate(s, s, "full")[n - 1:]; p = r[40:230].max() / r[0]
        if p < .5: continue      # voiced only
        a = solve_toeplitz(r[:18] + np.r_[r[0] * 1e-4, np.zeros(17)], r[1:19]); e = lfilter(np.r_[1, -a], 1, x[i:i + n])[20:]; K.append(((e - e.mean()) ** 4).mean() / e.var() ** 2)
    print("%-55s kurtosis p25 %.1f p50 %.1f p75 %.1f  (%d frames)" % (f[-55:], *np.percentile(K, [25, 50, 75]), len(K)))
