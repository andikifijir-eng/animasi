"""does any part of a body cut through a thing, a table, a chair or another person? Every triangle against every triangle (FCL), on the real shapes of every step.
tembus.py PROJECT STORY T0 T1 [step=.1] [from=.02 metres]      e.g. T30-kursi T30-chair 0 20
Line: body part x thing, shot, from-to, how many looks, worst size of the cut (longest distance between points of the cut) and when"""
import os; exec(compile(open(os.path.dirname(os.path.abspath(__file__)) + "/tubuh.py", encoding="utf8").read(), "tubuh.py", "exec"))
P = collections.defaultdict(list); t = T0
while t < T1:
    G["STEP"](t); i = G["shot"](t); sh = G["SH"][i][0]; ro = G["RO"][i]; OR = {n: [(p, benda(x)) for p, x in L if not x.hide_render] for n, L in BG.items()}; OR = {n: L for n, L in OR.items() if L}
    BD = [(o.name.split(".")[0], benda(o)) for o in G["MOV"] if not o.hide_render and getattr(o, "data", None) is not None and len(getattr(o.data, "F", ()))] + kamar(ro)
    for n, L in OR.items():
        for p, a in L:
            for nb, b in BD:
                if p == "body" and (nb in [q for q, _ in KAMAR[ro]] or nb.startswith("kursi")): continue      # a seated body leans on its chair
                s, w = potong(a, b); s > MIN and P[(sh, n, p, nb)].append((s, t, w))
            for n2, L2 in OR.items():
                if n2 == n and p[:4] not in ("hand", "fore"): continue
                for p2, b in L2:
                    if n2 == n and p2 not in ("head", "body") and not (p[-1] == "l" and p2[-1] == "r" and p2[:4] in ("hand", "fore")): continue
                    if n2 < n and p2 != "head" and p != "head": continue
                    s, w = potong(a, b); s > MIN and P[(sh, n, p, (n2 if n2 != n else "own") + " " + p2)].append((s, t, w))
    t += DT
for (sh, n, p, b), L in sorted(P.items()): s, tt, w = max(L, key=lambda q: q[0]); print("%5.2f  %-8s %-12s x %-22s %6.2f-%.2f n=%-3d worst %.3f at %.2f (%.2f %.2f %.2f)" % (sh, n, p, b, L[0][1], L[-1][1], len(L), s, tt, *w))
print("looked", T0, T1)
