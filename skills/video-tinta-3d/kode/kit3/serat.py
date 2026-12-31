"""real surfaces for people and things (user, 29 Dec 2026: skin, hair, clothes and background had too little texture).
ubah(name, spec) is called by ekspor.py for every material: cloth gets a scanned fabric in a scale whose threads are seen (about 7 mm a thread on these big-headed figures), skin gets pores and uneven colour, hair single strands, leather grain, painted things small unevenness."""
KAIN = dict(cord=("ribbed_corduroy", 1.15, .30), rajut=("knitted_fleece", 1.55, .30), wol=("poly_wool_herringbone", 1.10, .38), tebal=("caban", .95, .55), jogging=("jogging_melange", 1.15, .36), jeans=("denim_fabric_04", 1.0, .42), celana=("terlenka", 1.0, .40), linen=("rough_linen", .85, .32), katun=("cotton_jersey", .80, .30), jerami=("hessian_380", .95, .50), beludru=("velour_velvet", .55, .7))
AWAL = (("kemeja", "katun"), ("km9", "katun"), ("hd", "jogging"), ("fed30", "jerami"), ("jas31k", "cord"), ("cl30kml", "jeans"), ("cl32bpk", "jeans"), ("clq0", "jeans"), ("cl", "celana"), ("dasi", "wol"), ("trk", "tebal"), ("pet", "wol"))
TEX = dict(knitted_fleece="rajut", poly_wool_herringbone="wol", rough_linen="linen", velour_velvet="tebal")
def ubah(n, s):
    k = s["k"]
    if k == "real" and s.get("foto") and "tint" in s:
        q = next((v for a, v in AWAL if n.startswith(a)), None) or TEX.get(s["tex"])
        if q and s["size"] <= .6:
            t, z, b = KAIN[q]; z = z * (.55 if n.startswith("dasi") else 1); return dict(s, tex=t, size=z, bump=b, lipat=0 if n.startswith(('dasi', 'kr')) else 1)
    if k == "cat":
        if n.startswith(("kl_", "kt_", "wj_", "mmk_")): return dict(s, serat=1, coat=min(s.get("coat", 0), .06))
        if n.startswith("mrb_"): return dict(s, serat=2, coat=.08, cr=.42, rough=.50)
        if n.startswith(("sp3", "spq", "petl", "sp2")): return dict(s, serat=3)
        if not s.get("wj") and not s.get("png"): return dict(s, serat=5)
    if k == "flat" and not s.get("glow") and n not in ("ink",): return dict(s, serat=4)
    return s
