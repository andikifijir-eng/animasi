"""our own music+effects against the voice, with the same formulas as stem_look.py (Rick: bed -22 [-17..-30], hits 21/min [0..45], hit -12 [-6..-18], silent 0-0.6 %)"""
import sys, numpy as np; sys.path.insert(0, '.'); O = sys.argv[1]; sys.argv = ['g', 'x', O]
import gabung; G = gabung.G
from scipy.signal import find_peaks
keep = {}; w0 = G.wavfile.write
src = open('../T10-fine-print/gabung.py', encoding='utf-8').read(); a = src.index('def sound(wav)'); b = src.index('def captions'); body = src[a:b].replace('y = vo + fx + (m + .4 * b) * steps();', 'y = vo + fx + (m + .4 * b) * steps(); keep.update(vo=vo, fx=fx, m=(m + .4 * b) * steps());'); assert 'keep.update' in body
G.keep = keep; exec(compile(body, 's', 'exec'), G.__dict__); G.sound(O)
SR, H = G.SR, 1114; db = lambda x: 20 * np.log10(np.maximum(x, 1e-7)); n = len(keep['vo']) // H
rms = lambda x: np.sqrt((x[:n * H].reshape(n, H) ** 2).mean(1)) + 1e-7
V = rms(keep['vo']); sp = V > np.percentile(V, 95) * .12; lv = db(np.sqrt((V[sp] ** 2).mean()))
for name, bed in (('music+fx', keep['fx'] + keep['m']), ('music only', keep['m'])):
    B = rms(bed); e = db(np.sqrt(np.convolve(B ** 2, np.ones(3) / 3, 'same'))); med = np.array([np.median(e[max(0, i - 43):i + 44]) for i in range(n)]); pk, _ = find_peaks(e - med, height=8, distance=int(.35 * SR / H))
    print(name, 'bed %.1f' % (db(np.median(B)) - lv), 'hits/min %.1f' % (60 * len(pk) / (n * H / SR)), 'hit vs voice %.1f' % (np.median(e[pk]) - lv if len(pk) else 0), 'silent %.1f%%' % (100 * np.mean(e < lv - 45)), 'sixths', ' '.join('%.0f' % (np.median(e[int(i * n / 6):int((i + 1) * n / 6)]) - lv) for i in range(6)))
    if name[5] == '+': print(' '.join('%.2f(%.0f)' % (p * H / SR, e[p] - lv) for p in pk))
F = rms(keep['fx']); M = rms(keep['m']); print('cues: name time level over music (dB) / against voice at that moment')
for k, at, l, d, what, st in G.CUES: i = int(at * SR / H); s = slice(max(0, i - 1), i + max(3, int(min(d, .4) * SR / H))); print('%-22s %.2f  +%.0f  %.0f' % (what, at, db(F[s].max()) - db(np.median(M[s])), db(F[s].max()) - lv))
