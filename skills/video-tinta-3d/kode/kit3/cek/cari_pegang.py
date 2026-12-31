"""cari_pegang.py PROJECT STORY  what=person=object=t[,t2] ...   tries ways to hold a sheet (height, slope of the hands, side of the thumb) and prints the ones with the smallest cuts (see tahan() in isiNN.txt)"""
import sys, itertools
L = sys.argv[3:]; sys.argv = sys.argv[:3] + ["0", "1"]
from tubuh import *
S = G["STEP"]; D = G["STEP"].__globals__; PG = D["PG"]
for w in L:
    apa, org, ob, ts = w.split("="); o = D["NM"][org]; H = []
    for v, e, m in itertools.product((-.2, -.12, -.05, .05), (-.4, 0, .4, .9), (1, -1)):
        PG[apa] = (v, e, m); q = 0
        for t in ts.split(","):
            S(float(t)); X = [x for x in D[ob].all if not x.hide_render] if hasattr(D[ob], "all") else [D[ob]]
            for nm, x in bagian_(o):
                if x.hide_render or nm == "body": continue
                a = benda(x); q += sum(potong(a, benda(y))[0] for y in X)
        H.append((round(q, 3), v, e, m))
    PG.pop(apa); print(apa, sorted(H)[:5], "worst", max(H))
