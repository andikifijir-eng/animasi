# Tinta atau 3D: aturan sebelum membuat gambar

Sumber: 24 video Rick, 48 frame besar (`ref/ricksclips24/watch/ink/ink_01..06.jpg`) + frame pohon dan rumput (R08, R23, R03). Penilaian mata, bukan ukuran. Buka tabel ini SEBELUM membuat set atau benda baru.

**Koreksi pengguna 2026-12-21 (kotak ajaib masih seperti kartun): tanpa garis sama sekali pada perabot, bangunan, dan benda penting 3D (kotak, kartu, koin), juga saat dipegang. Garis hanya tokoh, baju, topi, dan benda gambar kecil di tangan. Pakai tekstur foto, bayangan tegas, warna bahan asli. Contoh: T09/ruang.py.**

## 1. Selalu gambar bergaris tinta (24 dari 24 video)
- Semua tokoh, dekat maupun jauh, termasuk kerumunan dan pasukan. Juga tokoh di dalam mobil dan set 3D.
- Yang dipakai atau dipegang tokoh: topi, baju, zirah, senjata, kertas, cangkir.
- Tanda ekspresi: keringat, air mata, muka merah.
- Binatang yang berperan (kuda R04).

## 2. Latar: tentukan dulu tempatnya
| Tempat atau benda | Teknik | Bukti |
|---|---|---|
| Ruang dalam: kantor, toko, gudang, sel, bengkel, tenda | **3D** (KOREKSI 2026-12-20, dulu salah ditulis Tinta): ruang punya sudut dan kedalaman, lantai bertekstur, satu arah cahaya, bayangan tokoh jatuh di lantai dan dinding; garis hitam tipis boleh di benda, garis tebal hanya di tokoh | R02_t36 R10_t33 R12_t14 R14_t33 R18_t09 R21_t03 R24_t11; R06_t08 juga ruang berkedalaman |
| Bangunan luar ruangan (serambi, rumah, kuil), permintaan pengguna 2026-12-19 | **3D** (`portico3d.py`), tidak boleh terlihat kartun | T06 |
| Bangunan dan kota sebagai panggung depan pada video Rick (hasil pengamatan) | Tinta; untuk video kita pakai baris di atas | R01 R06 R11 R15 R19 R20 |
| Laut dan kapal bergaya buku cerita | **Tinta** | R05 (R17 campuran) |
| Tanaman kecil sebagai hiasan di latar tinta | **Tinta**, mengikuti latarnya | R05 R06 R11 R15 R20 |
| Pohon yang jadi pusat cerita | **3D** | R08 R23 |
| Rumput atau tanah dekat kamera di alam terbuka | **3D** | R03 R08 R18 |
| Bukit, lembah, ladang dilihat dari ketinggian | **3D** | R03 |
| Mobil, jalan raya, rel, kereta luncur, pesawat luar angkasa | **3D** | R08 R13 R14 R16 R22 R24 |
| Ruang sempit atau mesin yang dilewati kamera | **3D** | R13 R24 |
| Kota nyata dilihat dari atas, kamera terbang | **3D** | R22 |
| Kota atau tambang zaman dulu, penampang tanah | **Campuran**: bentuk 3D, garis tinta tipis di tekstur | R02 R04 R21 |
| Langit | **Lukisan tanpa garis**, dipakai di kedua teknik | semua adegan luar |
| Asap, debu, api, cahaya | **Lembut tanpa garis** | R01 R04 R08 R22 R23 |
| Tulisan dan papan nama | Gambar datar, ditempel di benda | R02 R04 R08 R22 |

## 3. Kalau ragu
1. Apakah ini tokoh atau dipegang tokoh? Ya -> tinta.
2. Apakah alam, kendaraan, atau mesin yang jadi pusat gambar atau dekat kamera? Ya -> 3D.
3. Apakah ruang dalam? Ya -> 3D dengan bayangan nyata (koreksi 2026-12-20). Bangunan di luar ruangan -> 3D.
   Hewan tetap tinta, tetapi harus mencengkeram atau berdiri di sesuatu dan punya bayangan. Tidak ada benda yang melayang.
4. Selain itu: ikuti teknik latar gambar itu. Jangan mencampur benda tinta dan 3D yang sejenis dalam satu gambar (misalnya satu pohon 3D dan satu pohon tinta).
5. Masih ragu: cari frame Rick dengan isi yang sama di `shot_types/` atau `watch/`, taruh di samping gambar kita, baru putuskan.

Rick hampir selalu memakai satu teknik latar per video. (Kalimat lama "cerita di ruang dalam -> tinta semua" salah, lihat koreksi di tabel.) Pengecualian harus dicatat di naskah.

## 4. T06 per shot
Pengecualian yang disengaja: T06 memakai dua teknik, karena ruang raja versi tinta sudah disukai dan pusat ceritanya pohon.
| Shot | Tempat | Latar | Catatan |
|---|---|---|---|
| 1, 19 | ruang raja | Tinta | `hall2d.py` |
| 2, 3, 4, 10, 13 | pasukan di alam | 3D | prajurit, bendera, payung tinta; kereta raja (4) 3D |
| 5-9, 11, 12, 14, 22 | pohon | 3D | emas dan tangga 3D; raja, pengawal, pelayan tinta |
| 15, 16 | pohon malam hari | 3D | bulan dan langit lukisan; api tanpa garis; tupai tinta |
| 17, 18 | serambi Yunani, laut, pantai | 3D | bangunan dan alam luar ruangan |
| 20 | kamar komponis | Tinta | harpsichord ikut tinta |
| 21 | panggung opera | Tinta | pohonnya dekor panggung, jadi memang gambar |

## 5. Alat
- Tinta: `kit3/svgkit.py` (gambar) + `kit3/stage2d.py` (susun di Blender)
- 3D alam: `kit3/nature3d.py`; langit: `kit3/sky_paint.py`
- Contoh: `stories/T06-xerxes-tree/hall2d.py` (tinta), `out3d.py` (3D + tokoh tinta)

## 6. Tokoh berjalan (permintaan user 19 Des 2026: jangan seperti diseret)
- Kaki harus terlihat di gambar: ujung jubah atau rok dinaikkan (raja 1715, prajurit 1610 pada kanvas 2040), rumput tidak menutupi kaki, jalan di tanah.
- Telapak yang menapak diam di tanah; kaki lain menekuk ke belakang, terangkat, lalu maju. Sekitar 0,4 detik per langkah (R19 t22-24, R06 t44).
- Badan condong ke arah jalan dan naik turun, kepala telat sedikit, lengan berlawanan dengan kaki.
- Jangan pernah menggeser gambar tokoh tanpa langkah. Kalau kakinya di luar gambar, badan tetap naik turun mengikuti langkah.
- Alat: `kit3/walk3d.py` (`Walker`), lapisan `art_walk.py`, contoh `walk_test.py`. `slip()` harus 0 mm.
