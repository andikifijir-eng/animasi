# Kamera hidup (permintaan pengguna 2026-12-21). BACA SEBELUM merencanakan adegan. Mengalahkan aturan kecepatan lama dan "72 % dissolve" di transisi.md.
**BATAS ATAS (pengguna 2026-12-21: kamera T10 terlalu kencang, penonton pusing): 25-40 gerakan cepat per menit, bidikan baru tiap 1,2-2 dtk, terbang 0,5-0,8 dtk. T10 = 74, T09 = 59, video asli Rick = 13-28.**
Acuan: `kamera2/A.mp4` (babi dan kastil, 63 dtk) dan `B.mp4` (tembok melengkung, 58 dtk), ditonton utuh 6 gambar per detik: `A_p0..3.jpg`, `B_p0..3.jpg`. Ukur dengan `python3 gerak.py VIDEO` (rekaman layar: tambah kata `c`).

| Ukuran (10 gambar per detik) | A | B | T06 | T07 | T08 pratinjau | Target |
|---|---|---|---|---|---|---|
| Gerakan cepat per menit | 39 | 44 | 9 | 10 | 6 | 25-40 |
| Waktu kamera terbang cepat | 22 % | 34 % | 5 % | 4 % | 3 % | 10-22 % |
| Kecepatan p75 (lebar gambar per detik) | .28 | .51 | .14 | .15 | .09 | .20-.30 |

Penyebab kaku: satu adegan = satu set terpisah + satu dorongan pelan + dissolve. Bukan kurang "bergerak", tetapi kurang BERPINDAH.

## Aturan
1. Satu dunia tersambung. Semua tempat satu babak dibangun dalam satu scene 3D, supaya kamera bisa terbang dari satu tempat ke tempat lain. Rencanakan denah dulu.
2. Irama: terbang 0,5-0,8 dtk, lalu berhenti di bidikan baru 1-1,5 dtk sambil tetap bergeser pelan, lalu terbang lagi. Bidikan baru kira-kira tiap 1,2-2 dtk, di kata kunci narasi.
3. Kontras ukuran: muka memenuhi gambar -> seluruh kastil -> muka lagi (A 3,5-4,8; 10,3-10,8).
4. Kontras sudut: dari atas lurus (B 12,2), dari tanah, di bawah tameng (B 14,5-16), lewat bahu, menyusur dinding. Jangan selalu setinggi mata.
5. Kamera mengikuti benda yang bergerak: batu katapel terbang, memantul, jatuh ke meja raja (A 4,7-7,5); panah (B 18,8-20); batu jatuh di tembok (B 25-28).
6. Perpindahan = gerak kamera, bukan efek. Cara: terbang; menembus lantai atau celah (A 27,7-28,7; 48,5-48,8); benda memenuhi gambar lalu membuka tempat baru (B 49,5-50); tameng menutup lalu kamera sudah di bawahnya (B 14,2-15); sapuan lengkung antara dua bentuk sama, perosotan = tembok (B 40,7 dan 45,2). Dissolve hanya untuk lompat waktu atau tempat jauh: 2-3 per video.
7. Saat kamera berhenti, gambarnya tetap hidup: tiap 0,5-1 dtk ada kejadian (muka berubah warna, jatuh, pecahan terbang, babi lewat di depan).
8. Benda dekat kamera di depan (babi, balok, tangga) memberi kedalaman saat terbang.
9. Cahaya berubah bersama cerita (siang -> gelap, lampu hangat).
10. Terbang selalu dipercepat lalu direm halus (easing), dengan buram gerak saat cepat. Tidak ada lompatan tanpa sebab.

## Gerbang sebelum render penuh
Versi kecil semua gambar (bukan tiap gambar ke-3 untuk bagian terbang) diukur `gerak.py`. Di bawah ATAU di atas target = belum boleh dirender.

> Catatan: gambar, lembar, dan angka mentah yang disebut di atas (`ricksclips24/`, `kamera2/`, `stories/T06-…`) adalah bahan riset di komputer pembuat dan tidak ikut di repo ini.
