---
name: video-tinta-3d
description: Membuat video pendek vertikal 1080x1920 (sekitar 70 detik) dengan tokoh 2D bergaris tinta di dunia 3D yang terlihat nyata, memakai Three.js, Remotion, Python, dan Blender, dari naskah sampai versi 4K. Pakai saat pengguna minta video atau animasi baru untuk Akal Mada atau Walt's Plan, atau minta memperbaiki tokoh, ruangan, kamera, gerak, atau suara di video semacam itu.
---
# Video tokoh tinta di dunia 3D nyata

Hanya **tokohnya** yang gambar 2D bergaris tinta. Ruangan, bangunan, kendaraan, benda, dan cairan adalah 3D sungguhan dengan bahan foto, bayangan, dan pantulan.

Contoh kerja ada di `kode/`. Untuk video baru, salin contoh ke folder baru, lalu ganti cerita, tempat, dan tokohnya. Jangan mulai dari nol dan jangan mengubah contohnya.
- `kode/ID03-tangki`: luar ruangan, logam, cairan. Contoh terbaru, mulai dari sini.
- `kode/ID02-kantor`: dalam ruangan, orang ramai, cahaya dihitung Blender.

## Baca sesuai kebutuhan
| Sedang mengerjakan | Baca di `references/` |
|---|---|
| Naskah | `CARA_BERCERITA.md`, `KAMERA_CERITA_2D.md` (bagian jenis cerita) |
| Denah tempat dan kamera | `KAMERA_CERITA_2D.md`, `KAMERA_HIDUP.md` |
| Bentuk tokoh dan tampilan | `PATOKAN_2D.md`, `TINTA_ATAU_3D.md` |
| Ekspresi, gerak, suara | `EKSPRESI_SUARA_RICK.md`, `GERAK_RICK.md` |
| Sebelum menunjukkan gambar | `LOGIKA.md` |
| Menjalankan kode | `CARA_PAKAI_KODE.md` |
Kalau panduan saling berbeda, yang menang: aturan di bawah ini, lalu KAMERA_CERITA_2D, lalu yang lain.

## Urutan kerja
1. **Naskah**, 150-230 kata. Kalimat pertama berupa tindakan aneh, tanpa nama dan tahun. Satu tokoh, satu benda besar yang bisa dibelah atau dimasuki kamera. Rahasia dibuka setelah lewat separuh. Cek fakta di sumber asli. Tunggu persetujuan pengguna.
2. **Suara** direkam pengguna. Rapatkan jeda dan catat waktu tiap kata (`kata.json`). Semua gerak menempel pada waktu kata.
3. **Gambar diam** tiap adegan (`foto.sh`). Periksa sendiri dulu, lalu tunggu persetujuan pengguna.
4. **Contoh bergerak** ukuran kecil dengan suara (`kasar.sh`). Tunggu persetujuan pengguna.
5. **Musik dan efek**, lalu **render penuh** (`penuh.sh`), versi 4K, sampul.
6. Lihat file jadi, satu gambar tiap detik. Unggah hanya kalau diminta.

## Aturan dari masukan pengguna
**Tampilan nyata**
- Ruangan: bahan foto, model hasil pindai, noda dan aus kecil, cahaya dihitung Blender. Cahaya rata membuat semuanya terlihat mainan.
- Logam: pelat dengan paku keling, karat, goresan. Cairan: warnanya memudar menurut kedalaman, ada pantulan dan garis batas yang benar.
- Cari foto benda aslinya sebelum membuat modelnya. Tidak ada benda melayang.

**Orang**
- Tiap orang berbeda: badan, wajah, warna kulit, rambut, baju, dan cara bergerak. Kepala dari belakang tetap memperlihatkan leher dan kulit.
- Ekspresi jelas dan berganti; jangan datar.
- Langkah 0,27-0,36 detik. Kepala naik turun sekitar sepertiga tingginya, badan condong ke arah jalan, kaki menapak, lutut melengkung halus.
- Orang berdiri: pindah pose dalam sekitar 0,2 detik, lalu ditahan sekitar 0,8 detik.
- Gerak kecil. Gerak besar hanya di kata kunci, dan orang latar lebih tenang dari tokoh utama.
- Tangan benar-benar memegang bendanya. Badan, rambut, dan tangan tidak menembus benda.

**Kamera**
- Tahan di satu pandangan dengan geseran kecil saat tokoh berakting, lalu terbang 0,4-0,7 detik ke pandangan berikutnya.
- Waktu bergerak cepat 15-22 %, mundur 15-25 %, larut paling banyak 4 kali.
- Sambung tempat lewat lubang, dinding yang dibelah, atau benda yang sama. Kamera tidak boleh menembus benda padat tanpa sengaja.
- Jangan membuat pusing dan jangan kusam.

**Suara**
- Keras -14 LUFS, puncak di bawah -1 dBTP. Narator selalu paling jelas, tanpa gema dan tanpa ubah nada.
- Musik mengikuti cerita, tidak ada jeda sunyi panjang, tiap aksi yang terlihat punya bunyi. Pakai bunyi CC0 atau CC BY dan catat kreditnya.

**Cara bekerja**
- Pesan pendek, gambar uji sedikit dan kecil, beberapa perbaikan per sekali cek.
- Laporkan jujur apa yang sudah dan belum diperiksa. Lolos angka belum berarti bagus: lihat gambarnya.

## Pemeriksaan wajib
| Alat | Yang harus terjadi |
|---|---|
| `tabrak.sh NAMA dari sampai langkah` | tidak ada badan atau kamera menembus benda. Tulis `0.35`, jangan `.35` |
| `orang.sh NAMA 0` dan `3` | cara jalan terlihat wajar dari depan dan samping |
| `gerak.sh` | angka kamera masuk target di atas |
| lihat gambar tiap detik | tidak ada benda muncul, hilang, atau berganti warna; teks tidak menutupi tulisan penting |
| `penuh.sh` | N = lama x 60, B = N / 12, diganti di tiap video baru |
