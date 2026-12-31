"""times at which something switches (t < 12.3, t >= 12.3, pilih tables, lists of steps) that lie within .11 s of a cut are moved exactly to the cut; else a thing changes some pictures before or after it (a blink)
rapikan_waktu.py STORY NN"""
import re, sys
d, n = sys.argv[1:3]; f = "D:/stick3d/cartoon-kit/rick-match/stories/%s/isi%s.txt" % (d, n); s = open(f, encoding="utf8").read(); a = open(f.replace("isi", "bagian"), encoding="utf8").read() if 0 else s
i = s.index("\nSH = ["); L = s[i:]; L = L[:re.search(r"\]\n(?=\S)", L).end()]; C = [float(x) for x, dd in re.findall(r"\((\d+\.?\d*), (\.?\d+\.?\d*), [\w\"]+, \w+, ", L) if float(dd) == 0]; print(len(C), "cuts"); N = []
def ke(x, asal):
    v = float(x); c = min(C, key=lambda c: abs(c - v)); 
    if v > 0 and 1e-6 < abs(c - v) < .11: N.append("%s->%s" % (x, c)); return "%.2f" % c
    return x
T = s.replace(L, "\0") 
T = re.sub(r"(\bt\s*(?:<=|>=|<|>)\s*)(\d+\.?\d*)", lambda m: m[1] + ke(m[2], 0), T); T = re.sub(r"(?<![\w.])(\d+\.?\d*)(\s*(?:<=|<)\s*t\b)", lambda m: ke(m[1], 0) + m[2], T)
T = re.sub(r"pilih\(t, (.*?)\)\]|^(?:GTAHAP|LETAK|[A-Z]+) = \[\(0, .*$", lambda m: re.sub(r"\((\d+\.?\d*), ", lambda q: "(" + ke(q[1], 0) + ", ", m[0]), T, flags=re.M)
open(f, "w", encoding="utf8").write(T.replace("\0", L)); print(" ".join(N))
