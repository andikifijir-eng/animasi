# LOGIKA: semua harus masuk akal (aturan pengguna, 2026-12-21)
Pengguna menemukan wajah di tengah meja dan kartu terselip di bawah bibir meja (T09). "aku gamau ada bug2 seperti ini ... semuanya harus selogis mungkin".
WAJIB untuk setiap video, SEBELUM pengguna melihat gambar apa pun, dan lagi sebelum render penuh:
1. `kit3/logika.py` (tanpa render, ~30 detik untuk 68 detik video). Cerita memberi `LOGIKA` (contoh: T09 adegan.py). Harus "LOGIKA PASS", atau tiap FAULT dijelaskan di script.md.
   Yang dicari: tokoh di luar tempatnya, orang yang sama muncul dua kali, kepala/tangan masuk meja, kartu/koin menembus meja atau terselip di bibir meja, benda saling menembus, benda melayang diam, tumpukan di luar tepi, kamera masuk benda, satu benda menutupi gambar.
2. Lihat sendiri gambar tiap 0,6 detik (lembar dengan jarak putih antar gambar).
3. Logika cerita, dengan mata: benda tidak muncul dari udara (selalu dari tangan/tumpukan), yang memegang benda terlihat memegangnya, pemain tidak menunjukkan kartu tertutupnya ke lawan, jumlah benda berlanjut dari adegan ke adegan, orang yang berdiri punya kaki, yang tidak ikut main tidak ikut bergerak seperti pemain.
Penyebab bug T09: tokoh cadangan (dunia "dalam kepala") tidak disembunyikan saat dunia lain tampil. Setiap tokoh/benda dunia lain: sembunyikan secara jelas tiap gambar.

> Catatan: gambar, lembar, dan angka mentah yang disebut di atas (`ricksclips24/`, `kamera2/`, `stories/T06-…`) adalah bahan riset di komputer pembuat dan tidak ikut di repo ini.
