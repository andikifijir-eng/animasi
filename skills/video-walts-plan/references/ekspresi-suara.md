# Ekspresi, efek suara, dan musik Rick (19 Des 2026)
## Ekspresi (dilihat dari sekitar 1.000 potongan wajah, 24 video: `ricksclips24/faces/faces_1..6.jpg`; alatnya kadang salah ambil benda bulat)
1. Wajah biasa: kelopak setengah turun, mulut kecil, datar. Ini yang paling sering, juga saat kejadiannya gila. Di situ letak lucunya.
2. Kosakata tetap: setengah tertutup, mata lingkaran (kaget/takut), lengkung tertutup (senang), garis (kedip/tidur), > < (sakit), gigi kotak-kotak (tegang), mulut terbuka (bicara/teriak), sungut turun, tetes keringat, air mata tawa. Simbol khusus jarang: mata emas (R18 t30), wajah ungu + asap (R16), pipi merah.
3. Ganti wajah langsung, tidak meleleh pelan: 78% pergantian selesai dalam 1-2 gambar (40 potongan, 60 detik; hitungan ini termasuk kedip, mulut bicara, dan sedikit salah baca). Lalu ditahan.
4. Mulut bergerak hanya saat tokoh mengucapkan kutipan. Narasi biasa: mulut diam.
5. Kaget = mata lingkaran + keringat, badan tetap di tempat. Kepala sering miring 5-15 derajat.
6. Tiap tokoh di satu gambar punya wajah berbeda: satu beraksi, satu bereaksi.
Alat: `stories/T06-xerxes-tree/art_faces.py` (14 wajah baru) + `art_cast.py` (6). Semua: `wajah_lengkap.jpg`.

## Suara (diukur dari audio 24 video: `ricksclips24/sound/bed.csv`, `hits.txt`)
Saya tidak bisa mendengar; ini dari ukuran. Sejak 19 Des suara dipisah dengan Demucs (`ricksclips24/stems/`, angka `sound/stems.csv`, waktu bunyi `sound/stems_hits.txt`), jadi bunyi di bawah suara narator sekarang terlihat.
1. Musik/latar jalan terus dari awal sampai akhir, tidak pernah hening, tengah 22 dB di bawah narator (24 video).
2. Musik mengalun, nada cenderung minor, ketukan tidak terbaca.
3. Musik hampir tidak pernah berhenti untuk lelucon (19 dari 24 video tidak punya satu pun jeda).
4. Efek suara tengah 21 per menit (0 sampai 45), tengah 12 dB di bawah narator, yang besar -6 (24 video).
5. Efek jatuh tepat saat ada KEJADIAN FISIK (benda jatuh, kaki menghentak, orang tersandung, mesiu). Tidak mengikuti potongan gambar.
6. Narator punya jeda napas pendek: sekitar 37 per menit, masing-masing sekitar 0,19 detik. VO tes T06 terlalu rapat: 0 jeda. Sisakan jeda.
7. Hasil akhir -14 LUFS, hampir mono.

> Catatan: gambar, lembar, dan angka mentah yang disebut di atas (`ricksclips24/`, `kamera2/`, `stories/T06-…`) adalah bahan riset di komputer pembuat dan tidak ikut di repo ini.
