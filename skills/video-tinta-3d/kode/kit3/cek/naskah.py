"""Cek naskah sebelum minta persetujuan (EVALUASI_2026-12-27.md).
python3 kit3/cek/naskah.py naskah.txt [kalimat_jawaban]   atau berkas .json berisi [[mulai,selesai,kata],...]
kalimat_jawaban = nomor kalimat (mulai 1) tempat rahasianya terbuka. Tidak menilai menarik atau tidaknya cerita."""
import json, re, sys
KATA_DTK = 3.55                       # tempo suara kita, 213 kata/menit
ANGKA = r"\b(\d[\d,.]*|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|\w+teen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand|million|billion|half|twice)\b"
def ukur(teks, detik=None, jawab=None):
    kal = [k.strip() for k in re.split(r'(?<=[.!?])["\u201d]?\s+', teks.strip()) if re.search(r'\w', k)]
    n = [len(re.findall(r"[\w'$%\u2019-]+", k)) for k in kal]; kata = sum(n); d = detik or kata / KATA_DTK; t = teks.lower()
    per = lambda p: len(re.findall(p, t)) / d * 60
    h = dict(kata=kata, detik=round(d), kalimat=len(kal), kata_per_kalimat=round(kata / max(1, len(kal)), 1),
             but=round(per(r'\bbut\b'), 1), so=round(per(r'\bso\b'), 1), angka=round(per(ANGKA), 1),
             tahun=len(re.findall(r'\b(1[5-9]|20)\d\d\b', t)), akhir_tanya=kal[-1].rstrip('"\u201d ').endswith('?'))
    if jawab: h['jawaban_persen'] = round(100 * sum(n[:jawab - 1]) / kata); h['ekor_detik'] = round(sum(n[jawab:]) / kata * d, 1)
    return h
def nilai(h):
    c = []
    if h['but'] < 1: c.append('hampir tidak ada "but": pastikan ada rintangan (petunjuk lemah)')
    if h['angka'] > 5: c.append('angka terucap di atas 5/menit (petunjuk lemah): pindahkan sebagian ke gambar')
    if h['tahun']: c.append('ada tahun')
    if h['akhir_tanya']: c.append('ditutup pertanyaan: tutup dengan kejadian')
    if h['detik'] > 80: c.append('lebih dari 80 detik')
    if h.get('jawaban_persen', 60) < 60: c.append('jawaban terlalu awal (sasaran 65-85 %)')
    if h.get('ekor_detik', 0) > 8: c.append('ekor sesudah jawaban lebih dari 8 detik')
    return c
if __name__ == '__main__':
    p = sys.argv[1]; j = int(sys.argv[2]) if len(sys.argv) > 2 else None
    if p.endswith('.json'):
        W = json.load(open(p, encoding='utf8')); h = ukur(' '.join(w[2] for w in W), W[-1][1], j)
    else: h = ukur(open(p, encoding='utf8').read(), None, j)
    print(h); c = nilai(h); print('\n'.join('PERIKSA: ' + x for x in c) or 'OK')
