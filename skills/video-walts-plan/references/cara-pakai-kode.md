# Cara memakai kode
Semua jalur di bawah dihitung dari `kode/`. Kode menemukan foldernya sendiri, jadi boleh ditaruh di mana saja. Skrip `.sh` dijalankan dengan Bash (Windows: Git Bash).

## Pasang sekali
Butuh Python 3.11+ (perintah `python3`), Node.js 20+, ffmpeg, dan Google Chrome (untuk menggambar tokoh). Kartu grafis NVIDIA sangat dianjurkan.
```bash
pip install -r requirements.txt
cd proj/T11-lukis && npm ci
```
Remotion mengunduh browsernya sendiri saat pertama dipakai. Pengaturan opsional: `WALT_BROWSER` = chrome-headless-shell yang sudah ada, `WALT_CHROME` = letak Google Chrome kalau bukan di tempat biasa.

## Jalankan contohnya
Dari `proj/T11-lukis`:
```bash
bash uji.sh coba 16 3 2 30 56.7     # nama, sampel, kolom, lalu detik cerita -> uji/coba.jpg
bash kecil.sh                       # seluruh cerita, ukuran setengah -> uji/kecil.mp4
bash penuh.sh 48                    # kualitas penuh -> uji/penuh.mp4
bash tambal.sh 688-748              # render ulang satu bagian saja
python3 cahaya_gerak.py uji/penuh.mp4 uji/jadi.mp4      # butuh public/suara.wav
bash ../../rick-match/kit3/salinan.sh uji/jadi.mp4 "uji/JUDUL"   # versi 4K dan HP
```
`penuh.sh` memakai ekspor terakhir. Setelah `uji.sh`, ekspornya hanya berisi beberapa gambar, jadi jalankan `kecil.sh` dulu.

RTX 3050: ekspor sekitar 1 menit, render penuh 2.106 gambar sekitar 20 menit. Baris `SIAP` di `uji/*.log` menyebut kartu grafis yang dipakai. Kalau tertulis Intel, hasilnya sama tetapi jauh lebih lambat; laptop sering mematikan kartu NVIDIA saat tidak dicas.

Pemeriksa logika, dari `rick-match/stories/T11-lukis`: `python3 dbg/logika_lk.py .1`. Contoh T11 memberi beberapa catatan yang sudah dilihat dan wajar; pada cerita baru, periksa setiap catatan dengan mata.

## Alurnya
```
adegan.py + ruang.py + kamera.py    cerita sebagai fungsi waktu
  -> ekspor/ekspor.py               menjalankannya dengan "bpy" tiruan, tanpa Blender
  -> public/                        bentuk, gerak, bahan, lampu
  -> src/mesin.js                   Three.js menggambar: bayangan, pantulan, buram gerak
  -> Remotion                       gambar + teks + suara jadi MP4
```

## Cerita baru
1. Salin `rick-match/stories/T11-lukis` dan `proj/T11-lukis` ke nama baru. Ganti nama lama di `ekspor.py`, `gabung.py`, `cahaya_gerak.py`, dan `dbg/`: `grep -rn "T11-lukis" .`
2. Jumlah gambar 2106 dan durasi 70,2 detik tertulis di `src/index.jsx`, `kecil.sh`, `tambal.sh`, `gabung.py`, `cahaya_gerak.py`, `dbg/logika_lk.py`. Ganti semuanya.
3. Rekaman suara: `audio/vo.mp3`, naskah: `vo.txt`. Hasilnya `audio/vo.wav` dan `audio/vo_words.json`. `align.py` butuh `pip install openai-whisper`.
4. Tokoh: `python3 art_lukis.py`, `python3 art_lukis2.py`. Kode lama yang dipakainya ada di `stories/T06…T10`.
5. Ruangan: `ruang.py`. Bagian yang khusus per ruangan ada di `src/mesin.js` (cari `HB`, `RX`).
6. Bunyi: `gabung.py`, daftar `CUES` = bunyi, detik, dB, lama, aksi yang terlihat.

## Yang tidak ikut
- **Rekaman suara narator dan file musik/bunyi.** Tanpa `public/suara.wav`, `kecil.sh` dan `penuh.sh` tetap jalan tanpa suara; `cahaya_gerak.py` dan `gabung.py` membutuhkannya. `gabung.py` mencari bunyi di `kode/sfx_library/**/<nomor freesound>_*.mp3`; nomor dan pembuatnya tercantum di `CUES` dan `unggah.txt`.
- **Foto langit HDRI dan gambar sumber lama** untuk membuat ulang langit dan layar TV (`art_tv.py`, `lukis_gambar.py`). Hasil jadinya sudah ada di `art/`.
- **`ekspor/ambil.py`** hanya untuk mengambil model `.blend` baru dan butuh Blender serta model Poly Haven di `kode/polyhaven/`. Hasil untuk contoh ini sudah ada di `ambil.npz`.
