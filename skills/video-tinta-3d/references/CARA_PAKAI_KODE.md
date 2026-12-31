# Cara memakai kode
**Di laptop ini** proyek aslinya sudah siap jalan di `D:\stick3d\proj\ID03-tangki` dan `ID02-kantor`. Salin foldernya ke nama baru di `D:\stick3d\proj\`, ganti nama lama di semua `.sh`, lalu kerja di salinan itu.

**Di komputer lain** kode ini belum pernah dicoba. Alamat `D:\stick3d` tertulis di skrip dan harus diganti. Butuh Node.js, Python 3 (numpy, Pillow), ffmpeg, Git Bash, Blender 5.3 untuk cahaya ruangan, dan sebaiknya kartu NVIDIA. Pasang paket dengan `npm install`. Isi `aset-ID03.zip` ditaruh sebagai folder `public` di `ID03-tangki`.

## Isi
| File | Isinya |
|---|---|
| `src/adegan.js` | urutan adegan, pose, jalur kamera, semua menurut detik cerita |
| `src/tangki.js`, `gedung.js`, `ruang.js`, `dunia.js` | tempat dan bangunan |
| `src/cair.js` | logam tua, minyak, air |
| `src/tokoh.js`, `orang2.js`, `ramai.js` | tokoh utama, orang lain, keramaian |
| `src/bahan.js`, `mesin.js` | bahan foto, bayangan, pantulan, mesin gambar |
| `src/panggang.js`, `panggang/` | kirim ruangan ke Blender untuk dihitung cahayanya |
| `suara/` | `gabung.py` (daftar musik dan efek) dan `aduk2.py` (pencampur) |
| `kit3/` | alat bantu dan pemeriksa Python |

## Perintah
```bash
bash foto.sh coba 4 3 .5 2.0 13.5 28.4   # gambar diam: nama, kualitas, kolom, ukuran, detik
bash kasar.sh coba 3 .4 24               # video kecil
bash tabrak.sh cek 0 70 0.35             # badan atau kamera menembus benda
bash orang.sh jalan 3                    # lembar cara jalan dari samping
bash penuh.sh 16                         # video penuh, 12 bagian, bisa dilanjutkan
```
Jalankan satu render saja dalam satu waktu. Render yang dihentikan saat membuat `bundel` meninggalkan folder rusak: pindahkan folder itu lalu ulangi.

## Tidak disertakan
Rekaman suara narator, file musik dan efek, serta video contoh milik channel lain.
