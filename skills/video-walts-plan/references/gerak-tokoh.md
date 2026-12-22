# Gerak tokoh dan latar ala Rick (19 Des 2026)
Dasar: 96 potongan dari 24 video, masing-masing 8 gambar berurutan berjarak 0,1 detik (`ricksclips24/motion/strip_01..06.jpg`), dilihat dengan mata. Angka di bawah adalah perkiraan mata kecuali ditulis "terukur".

## Tokoh
1. Tidak pernah beku. Kepala miring atau menoleh, mata, mulut, atau alis berubah sedikit setiap 0,1-0,4 detik. Kedip.
   Terukur (56 potongan wajah, 91 detik, 17 video; alatnya hanya menangkap perubahan jelas): satu perubahan wajah tiap 1 detik, selesai dalam 0,07 detik, isi wajah bergeser 0,05-0,15 lebar kepala.
2. Menoleh = isi wajah (mata, mulut) BERGESER di dalam kepala, bulatan kepalanya hampir tidak berubah.
3. Ganti pose cepat (0,2-0,3 detik), lalu ditahan. Bukan mengalun pelan.
4. Tangan bergerak tepat di kata yang penting (R18 t13,8; R22 t24,6). Saat bicara, mulut buka-tutup (R03 t10,1).
5. Tokoh samping ikut bereaksi, dengan wajah dan waktu yang berbeda.
6. Pengecualian: kerumunan yang jauh hampir diam.
7. Aksi besar memakai pose kuat: membungkuk, jatuh, badan miring (R18 t16,6; R19 t17,0; R20 t25,5).
8. Orang berjalan: kaki jelas melangkah (R19 t23,1; R20 t5,9). Alat: `kit3/walk3d.py`.
9. Keringat muncul tiba-tiba saat cemas.

## Susunan gambar
- Gambar sedang: kepala sekitar 1/4 sampai 1/3 tinggi gambar, tokoh di tengah atau di samping bendanya, sering kelihatan sampai kaki.
- Wajah dan benda penting tidak menyentuh garis teks (71,7% tinggi gambar).

## Latar yang hidup
- Api, kain, awan, daun bergerak. Debu di belakang kaki kuda, percikan, serpihan, berkas cahaya, salju.
- Kamera sering masih berjalan selama semua itu, kadang maju cepat dari wajah ke benda (R02 t0,5 dan t17,2; R23 t25,8).

## Teks layar
Langsung muncul dan langsung ganti. Tidak membesar, tidak memudar (terukur, 6 video: lebar kata sudah 100% di gambar pertama).

## Dipakai di kit
Tiap tokoh dipisah jadi badan, kepala, wajah (bisa bergeser dan diganti), topi, dua lengan bersendi, kaki. Alat: `kit3/rig2d.py`.

> Catatan: gambar, lembar, dan angka mentah yang disebut di atas (`ricksclips24/`, `kamera2/`, `stories/T06-…`) adalah bahan riset di komputer pembuat dan tidak ikut di repo ini.
