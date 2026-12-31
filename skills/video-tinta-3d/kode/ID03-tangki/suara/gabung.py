"""ID03 tangki minyak: python3 gabung.py -> audio/mix.wav"""
import os, sys, re
os.environ.setdefault("MUS", "11.5")
H = os.path.dirname(os.path.abspath(__file__)).replace("\\", "/"); sys.path.insert(0, H + "/../../../kit3/suara"); import aduk2 as aduk; from aduk2 import naik, dentum, denyut, uang
T = 70.6
SHOT = [float(x) for x in re.findall(r'\{ n: "[^"]*", a: ([\d.]+)', open("D:/stick3d/proj/ID03-tangki/src/adegan.js", encoding="utf8").read())]
class Lihat:
    sudut = 0
    def __init__(s, H): s.S = [(t,) for t in SHOT]
    def __call__(s, t, w): return 0.0 if w is None else float(w)
aduk.Lihat = Lihat; aduk.DESIR = [d for d in aduk.DESIR if d[0] != "161415"]
c = lambda k, lv0, d0, nama: (lambda t, lv=lv0, w=0, d=d0, s=None: (k, t, lv, d, nama, s, w))
kain, pop, ding, kertas, desah = c("466796", -14, .3, "cloth"), c("256455", -11, .25, "pop"), c("119448", -12, 1.4, "bell"), c("750276", -12, .35, "paper"), c("870652", -14, 1.0, "gasp")
tutup, meteran, tulis, celup, pipa, benda = c("488221", -10, .9, "hatch"), c("523282", -11, .5, "tape measure"), c("257517", -11, .6, "pen"), c("529383", -9, .9, "bubbles"), c("271170", -13, .6, "pipe hit"), c("397596", -12, .4, "thud")
keran, sembur, tuang, pompa, sendok, tawa = c("870874", -11, .7, "valve"), c("453676", -13, 1.7, "gush"), c("699231", -13, 1.2, "oil"), c("568860", -16, 1.6, "pump"), c("235573", -12, .4, "spoon"), c("752711", -17, .8, "laugh")
langkah = lambda a, b, lv=-17, w=0, d=.36: [("452421", t, lv + (i % 3), .30, "metal step", None, w + .12 * (-1) ** i) for i, t in enumerate(aduk.np.arange(a, b, d).round(3).tolist())]
sepatu = lambda a, b, lv=-15, w=0, d=.34: [("118985", t, lv + (i % 3), .2, "step", None, w + .12 * (-1) ** i) for i, t in enumerate(aduk.np.arange(a, b, d).round(3).tolist())]
celupan = lambda t, w=.15: [meteran(t, -13, w), celup(t + .42, -12, w, .6)]
CUES = [*langkah(.10, 2.7, -17), kain(1.0, -18), tutup(3.30, -12, .1), kain(4.25), meteran(4.5, -9, .1), celup(5.02, -8), dentum(5.42, -11), pop(5.46, -11), kertas(6.02, -14), tulis(6.28, -12, .1, .9), benda(7.02, -16),
    kertas(7.24, -15), kain(8.35, -16), *[uang(9.15 + i * .2, -14) if i == 0 else benda(9.15 + i * .2, -17 + i, .3) for i in range(3)], kertas(9.75, -14, .3), tawa(9.9), kain(10.9, -17), tuang(11.2, -15), ("325195", 11.75, -14, .4, "glass", None, 0), celup(12.2, -14),
    naik(13.0, .7, -15), dentum(13.53, -9), *[pipa(13.6 + i * .16, -20 + (i % 2), -.4 + i * .2, .3) for i in range(5)], pop(14.80, -10), tawa(15.35, -15), kain(15.0, -16), pop(15.40, -13), *celupan(16.60), pop(17.72, -10), ding(17.75, -17), *celupan(18.40), pop(19.08, -10), ding(19.12, -17), *celupan(20.05), pop(20.55, -10), ding(20.6, -17), kertas(21.75, -13), pop(22.05, -13), kain(22.45, -15),
    *[kertas(23.0 + i * .16, -20 + i * .3, -.2 + (i % 3) * .2, .2) for i in range(13)], benda(25.1, -13), desah(24.6, -20), kain(25.75, -16), tuang(25.75, -12, -.3, 1.6), tuang(26.1, -13, .3, 1.6), naik(27.0, .8, -16), dentum(27.6, -10), pop(27.65, -11, .3), pop(28.35, -13, -.3), kain(28.9, -17),
    meteran(30.25, -10), kain(30.6, -17), celup(31.62, -9), naik(31.75, .8, -15), meteran(31.95, -16, 0, .9), celup(32.35, -13, .3), pipa(32.72, -12, 0), dentum(32.75, -9), keran(33.5, -8, .3), pipa(33.85, -15, .3), sembur(34.15, -7, .4, 1.3, 2.44), ("442773", 34.32, -14, .8, "splash", None, .4), desah(34.4, -17),
    sendok(35.35, -11, .2), kain(35.72, -17), sendok(36.0, -13, .2), ("751", 36.3, 0, 0, "", None, 0), celup(36.95, -14), sendok(37.35, -16, .3), pop(37.66, -14), celup(38.2, -15, -.2), naik(38.2, .7, -14),
    dentum(38.95, -7), tutup(39.05, -14), celup(39.6, -14, .3), kain(40.6, -17), pop(41.4, -11), tuang(41.5, -16), celup(42.45, -10), dentum(42.92, -10), celup(43.35, -13, -.3), kain(44.0, -17), meteran(44.72, -10, .1), celup(45.2, -10, .1), pop(45.98, -12), celup(46.4, -14), ding(46.85, -14),
    kain(47.4, -14), pipa(47.95, -17, -.3), pop(48.3, -13), dentum(49.05, -10), celup(49.2, -13), kain(49.75, -17), keran(50.05, -12, 0, .5), pipa(50.2, -11), tuang(50.3, -11, 0, 1.0), pipa(50.62, -13, .2), *langkah(51.45, 54.7, -15, -.1, .36), pompa(53.4, -15, .1, 1.6), tuang(53.5, -14, .3, 1.3), celup(54.25, -13, .4), pop(54.55, -13, .4),
    naik(54.95, .6, -17), *[tutup(55.2 + i * .15, -21 + (i % 3), -.5 + i * .09, .3) for i in range(12)], celup(56.4, -15), pop(57.28, -11), dentum(57.98, -9), pop(58.3, -11), *denyut(58.4, 59.2, -13), naik(59.0, .6, -17),
    benda(59.85, -13), *[pop(60.05 + i * .24, -15, -.5 + i * .25) for i in range(5)], ("324898", 60.45, -17, 1.1, "crowd shock", None, 0), kertas(61.0, -16, .3), dentum(61.32, -11), ("80449", 62.32, -7, 1.3, "cell door", None, 0), dentum(62.92, -9), pipa(62.6, -16, .3), kain(63.75, -16),
    pop(64.32, -13), kain(64.9, -16), *[pipa(65.6 + i * .2, -21, -.4 + i * .16, .3) for i in range(5)], naik(66.5, .7, -15), dentum(67.14, -11), *[x for i in range(4) for x in (meteran(67.3 + i * .36, -13, -.3 + i * .2, .3), celup(67.45 + i * .36, -14, -.3 + i * .2, .4))], ding(68.2, -17), dentum(68.84, -8), pop(68.9, -10), ("450624", 69.35, -13, .5, "gulp", None, 0), meteran(69.8, -14)]
CUES = [q for q in CUES if q[0] != "751"]
ATAP = [("413334", -30, 5000, 5), ("835521", -38, 3000, 12)]; BNK = [("675171", -28, 6000, 5), ("152435", -33, 5000, 0)]; DALAM = [("504641", -22, 6000, 3)]; WAR = [("509950", -29, 6000, 5)]; SEL = [("152435", -29, 2500, 0)]
TEMPAT = [(0, ATAP, .4, -24), (5.45, DALAM, 1.2, -16), (6.05, ATAP, .4, -24), (7.23, BNK, .7, -20), (12.95, ATAP, .4, -24), (25.35, BNK, .7, -20), (29.52, ATAP, .4, -24), (31.75, DALAM, 1.3, -16), (33.15, ATAP, .4, -24), (35.05, WAR, .5, -22), (38.9, ATAP, .5, -22), (59.8, BNK, .7, -20), (62.1, SEL, 1.2, -16), (63.72, ATAP, .4, -24)]
REDAM = [(38.6, 38.9, -4), (32.4, 32.72, -5), (66.8, 67.14, -4)]
CA, HA, HB, MP, NG, DR = "covert_affair", "hidden_agenda", "hard_boiled", "marty_gots_a_plan", "no_good_layabout", "deadly_roulette"
LAGU = [(0, 7.15, MP, 8, -17, .005, .08), (7.25, 12.80, NG, 10, -17, .02, .08), (12.85, 22.90, MP, 30, -16.5, .02, .08), (23.0, 29.45, HA, 20, -17, .02, .08), (29.55, 33.05, CA, 12, -17, .02, .08), (33.2, 38.80, NG, 40, -17, .02, .06),
    (38.92, 47.30, CA, 40, -16.5, .01, .08), (47.4, 54.85, HB, 20, -17, .02, .08), (54.95, 59.75, HA, 50, -17, .01, .08), (59.85, 63.65, DR, 15, -17, .02, .08), (63.75, 67.08, HA, 80, -18, .02, .06), (67.16, T, MP, "putar", -16.5, .01, .004)]
if __name__ == "__main__": aduk.akhir(aduk.campur(H, T, CUES, TEMPAT, LAGU, REDAM, "ID03"), [H + "/audio/mix.wav"], H + "/audio/mix.mp3")
