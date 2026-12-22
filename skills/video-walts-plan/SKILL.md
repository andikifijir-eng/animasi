---
name: video-walts-plan
description: Membuat video pendek vertikal (YouTube Shorts, 60-70 detik) bergaya Walt's Plan / Rick's Clips dengan "gaya lukisan detail" - tokoh bergaris tinta di dunia 3D bertekstur kuas - memakai Python, Three.js, dan Remotion, dari ide cerita sampai versi 4K siap unggah. Pakai skill ini setiap kali pengguna minta video atau animasi baru untuk channelnya, cerita "tindakan aneh lalu rahasianya", gaya T11, gaya lukisan, Rick's Clips, stickman 3D, atau minta memperbaiki kamera, cahaya, tokoh, transisi, suara, atau logika adegan pada video semacam itu, walaupun nama skill ini tidak disebut.
---

# Video Walt's Plan, gaya lukisan detail

Hasil akhirnya: video 1080x1920, 30 gambar per detik, 60-70 detik, dengan suara narator, musik pelan, satu bunyi per aksi, teks per kata, ditambah salinan 4K untuk YouTube.

Contoh lengkapnya adalah T11 ("kardus TV") di `kode/`. **Untuk video baru, salin contoh itu dan ganti cerita, ruangan, dan tokohnya.** Mesin render, kamera, dan pemeriksanya tetap.

## Baca sesuai kebutuhan
| Sedang mengerjakan | Baca |
|---|---|
| Memilih atau menulis cerita | `references/cerita-laku.md`, `references/cerita-pola.md` |
| Ruangan, benda, tekstur, gambar tokoh | `references/gaya-lukisan.md`, `references/tinta-atau-3d.md` |
| Gerak kamera dan pergantian gambar | `references/kamera.md` (berlaku di atas `references/transisi.md`) |
| Gerak dan wajah tokoh, bunyi | `references/gerak-tokoh.md`, `references/ekspresi-suara.md` |
| Sebelum menunjukkan gambar apa pun | `references/logika.md` |
| Menjalankan kode, memasang alat, membuat cerita baru | `references/cara-pakai-kode.md` |

## Urutan kerja
1. **Cerita.** Kalimat pertama berupa tindakan aneh, tanpa tahun atau nama. Orang lain tidak percaya. Rahasianya bisa dilihat dan dimengerti dalam satu kalimat. 161-258 kata, bahasa Inggris. Cek faktanya; tandai bagian yang karangan di keterangan video.
2. **Suara.** Pengguna merekam narasi. `vo_tight.py` atau `align.py` merapatkan jeda dan mencatat waktu tiap kata. Semua gerak menempel pada waktu kata ini, jadi jangan menyusun adegan sebelum suara ada.
3. **Tokoh dan tekstur.** Gambar tokoh lewat kode SVG, tekstur dari ribuan sapuan kuas.
4. **Ruangan dan adegan.** Satu dunia 3D tersambung, semua posisi adalah fungsi waktu.
5. **Gambar uji** (`uji.sh`) di momen penting. Lihat dengan mata, bandingkan dengan contoh.
6. **Pemeriksa logika**, lalu lihat gambar tiap 0,5 detik.
7. **Versi kecil bersuara** (`kecil.sh`). Ukur kamera dan cahaya. Tunjukkan ini ke pengguna.
8. **Render penuh** (`penuh.sh 48`), perubahan cahaya (`cahaya_gerak.py`), lalu salinan 4K dan HP (`kit3/salinan.sh`).
9. **Lihat hasil akhirnya sekali lagi** dari file jadi, bukan dari gambar uji.

Pengguna ingin sekali jadi. Memperbaiki di langkah 5-7 butuh menit; setelah langkah 8 harus render ulang.

## Batas yang disetujui
Angka ini dari masukan penonton: di atas batas kamera orang pusing, di bawah batas cahaya gambarnya kusam.

| Ukuran | Target | Alat |
|---|---|---|
| Gerakan kamera cepat | 25-40 per menit | `kode/alat/gerak.py VIDEO` |
| Bidikan baru | tiap 1,2-2 detik, terbang 0,5-0,8 detik, mulai dan berhenti halus | daftar `VIEWS` di `adegan.py` |
| Kamera diam | hampir tidak pernah; saat berhenti tetap bergeser pelan | `gerak.py` |
| Terang rata-rata | 105-130 | `kode/rick-match/kit3/cahaya.py VIDEO` |
| Kekuatan warna | 24 ke atas | `cahaya.py` |
| Keras suara | -14 LUFS, musik sekitar 20-22 dB di bawah narator | `gabung.py` |

Lolos angka belum berarti bagus. Keputusan akhir selalu dari melihat gambarnya.

## Kesalahan yang pernah terjadi
- Benda muncul dari udara atau melayang: uang dan ponsel harus terlihat **digenggam**, tangan digambar di depannya.
- Benda kecil tergeletak di lantai sejak detik 0 karena belum disembunyikan. Sembunyikan semua bagiannya sampai gilirannya.
- Tanaman hilang di ruangan kedua karena salinannya berbagi satu bentuk. Bentuk dipisah per ruangan (`perruang()` di `ekspor.py`).
- Papan nama tertutup tiang. Periksa tulisan dari sudut kamera sebenarnya.
- Gambar di layar TV, jendela, dan ponsel harus dari render terbaru supaya cocok dengan dunianya.
- Wajah datar. Tiap tokoh dalam satu gambar perlu ekspresi yang berbeda dan berganti cepat.
- Orang meluncur tanpa langkah. Pakai `Walker` di `kit3/walk3d.py`.

## Mengunggah
Unggah versi 4K. Keterangan memuat kredit bunyi CC BY dan catatan bagian yang karangan. Pengaturan "tidak dibuat untuk anak-anak". Mengunggah, menjadwalkan, mengganti, atau menghapus video hanya kalau pengguna memintanya.
