"""gabung_geser.py PROJECT STORY [pakai]  : joins uji/geser_*.json of all parts into STORY/geser.json ("pakai" = only tidy the geser.json that is there)"""
import sys, glob, json; H = {}; S = "D:/stick3d/cartoon-kit/rick-match/stories/%s/geser.json" % sys.argv[2]
for f in ([S] if len(sys.argv) > 3 else glob.glob("D:/stick3d/proj/%s/uji/geser_*.json" % sys.argv[1])):
    for n, Q in json.load(open(f)).items():
        for q, L in Q.items(): H.setdefault(n, {}).setdefault(q, []).extend(L)
# the last tenth of a block runs past the cut into the next shot: newest block first, and an empty block where a hand has none
CUT = sorted({round(b[0], 3) for Q in H.values() for L in Q.values() for b in L})
for Q in H.values():
    for L in Q.values(): ada = {round(b[0], 2) for b in L}; L += [[c, .1, [[0.0] * 3] * 2] for c in CUT if round(c, 2) not in ada and not any(b[0] + 1e-6 < c < b[0] + b[1] * (len(b[2]) - 2) for b in L)]; L.sort(key=lambda b: -b[0])
json.dump(H, open(S, "w")); print({n: {q: len(L) for q, L in Q.items()} for n, Q in H.items()})
