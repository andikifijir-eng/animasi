# Cara transisi Rick (19 Des 2026)
Dasar: 24 video. Alat menemukan 522 titik, lalu SEMUANYA dilihat satu per satu (`ricksclips24/transitions/sheet_01..18.jpg`, enam gambar per titik). Label tiap titik: `transitions/labels.csv`, hitungan: `scripts/joins_label.py`. Label adalah penilaian mata, jadi beberapa kasus di batas bisa berbeda satu-dua.

**Koreksi:** dari 522 titik, hanya **345** yang benar-benar pergantian gambar. 94 ternyata kamera yang terus berjalan di satu adegan, 9 perubahan siang-malam di gambar yang sama, 74 gerakan atau hitungan dobel. Angka lama "88% larut" dan "26 shot per menit" terlalu tinggi.

## Jenisnya
| Jenis | Bagian | Dipakai untuk | Contoh |
|---|---|---|---|
| Larut pendek | 72% (250) | pindah tempat, waktu, atau orang | R12 t24, R16 t48 |
| Potong langsung | 19% (64) | masih di kejadian yang sama: ganti sudut, aksi-reaksi, lelucon | R22 t28, R18 t12 |
| Lewat benda | 9% (31) | kamera masuk/keluar mata, teropong, layar, jendela, pintu, atau asap menutup gambar | R08 t44, R23 t62, R20 t21, R24 t4 |
Tidak ditemukan: memudar ke hitam/putih sebagai pemisah, geser kotak, putar, kartu judul.

## Aturan
1. Larut **0,29 detik** (biasanya 0,17-0,46), campuran lurus. Pakai 8 gambar pada 30 fps.
2. Kamera **tetap bergerak di kedua gambar** saat larut. Paling sering maju lalu maju (81 dari 248 yang terukur).
3. Pergantian jatuh di **awal kalimat/frasa baru**, sekitar 0,16 detik setelah kata pertama mulai. 54% pergantian berada dalam 0,25 detik dari awal frasa; kalau acak hanya 25% (15 video, 200 pergantian).
4. Jarak antar pergantian: tengah **3,0 detik**, biasanya 1,8-5,0. Per menit: tengah 14, paling sedikit 8,5, paling banyak 20,6.
5. Sebelum memotong, tanya dulu: bisakah kamera **berjalan** ke sana? Rick melakukannya 94 kali.
6. Siang ke malam: susunan gambar dibiarkan sama, hanya cahaya/tokoh yang berubah (R22 t18, R24 t14).
7. Potong langsung hanya di tempat atau kejadian yang sama.
8. Lewat benda 1-2 kali per video, dan bendanya punya arti dalam cerita. Lama 0,3-0,75 detik.
9. Jangan menaruh bunyi "whoosh" di setiap pergantian: 11 dari 151 bunyi jatuh di pergantian, secara kebetulan pun 15.

## Alat
`kit3/transisi.py`: `mix` (larut), `through` (masuk/keluar lewat lubang bulat), `pupil` (mencari titik mata di gambar). Contoh dengan gambar kita: `stories/T06-xerxes-tree/contoh_transisi.mp4`.

> Catatan: gambar, lembar, dan angka mentah yang disebut di atas (`ricksclips24/`, `kamera2/`, `stories/T06-…`) adalah bahan riset di komputer pembuat dan tidak ikut di repo ini.
