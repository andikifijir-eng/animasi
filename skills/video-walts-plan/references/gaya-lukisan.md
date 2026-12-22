# Gaya lukisan detail
Dipilih pengguna karena hasil Three.js sebelumnya "kaya kartun banget". Penyebabnya bukan mesin render (Blender dan Three.js memberi gambar hampir sama), tetapi benda terlalu sederhana, cahaya rata, dan tokoh polos. Jadi perbaiki isinya, bukan ganti alat.

## Yang membuat gambar terasa dilukis
| Bagian | Cara | File (`kode/rick-match/stories/T11-lukis/`) |
|---|---|---|
| Permukaan | tiap tekstur 2048 px tersusun dari ribuan sapuan kuas, bisa disambung tanpa garis | `lukis_tex.py` -> `assets/lk_*` |
| Daun, rumput, bunga | gambar rumpun bertepi tembus pandang, bukan bola hijau | `lukis_daun.py` -> `art/dn_*.png` |
| Gambar datar (layar TV, pemandangan, papan) | sapuan mengikuti bentuk gambarnya | `lukis_gambar.py` |
| Tokoh | rambut per helai, baju rajut dan usang, sarung tangan, sepatu, bayangan lembut; garis luar tinta tebal | `art_lukis.py`, `art_lukis2.py` |
| Tangan | bentuk berbeda untuk biasa, buka, pegang, tunjuk, jempol; tabel `TGN` di `adegan.py` menentukan tangan mana kapan | `art_lukis2.py` |
| Isi ruangan | hiasan di dinding, rak, lantai, luar ruangan; tidak ada bidang besar yang kosong | `ruang.py`, `hiasgudang()` dan `hiasluar()` |

## Cahaya
- Sumber cahaya terlihat (lampu gantung, jendela), bayangan tegas, satu arah.
- Cahaya putih bersih, warna hidup, jangan serba cokelat. Tempat gelap (bengkel, gudang) biasanya perlu dinaikkan.
- Terang berubah pelan di dalam tiap bidikan. `cahaya_gerak.py` menambahkannya setelah render, jadi tidak perlu render ulang.

## Nama bahan
`LK` di `kode/proj/T11-lukis/ekspor/ekspor.py` memetakan nama bahan ke tekstur lukisan, ukurannya, dan warnanya. Bahan baru: tambah satu baris di situ.
