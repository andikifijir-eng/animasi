# animasi

Skill Claude untuk membuat video pendek bergaya **Walt's Plan**: tokoh bergaris tinta di dunia 3D yang terlihat dilukis, dibuat dengan Python, Three.js, dan Remotion.

![Tiga gambar dari contoh](contoh/contoh.jpg)

## Skill terbaru: video-tinta-3d
Tokoh 2D bergaris tinta di dunia 3D yang terlihat nyata (`skills/video-tinta-3d`). Pakai yang ini untuk video baru. Isinya panduan dan kode dua video; bahan foto, model 3D, dan suara tidak disertakan, dan kodenya belum dicoba di komputer lain.

Untuk AI lain seperti GPT atau Codex, buka folder repo ini lalu kirim:
> Buatkan video animasi pendek baru. Baca dulu `skills/video-tinta-3d/SKILL.md` sampai habis, lalu `references/CARA_PAKAI_KODE.md`, dan ikuti aturannya. Cerita: [tulis ceritamu]. Tunggu jawabanku setelah naskah, gambar diam, dan contoh bergerak.

Pasang di Claude Code: `cp -r animasi/skills/video-tinta-3d ~/.claude/skills/`

## Isi skill lama: video-walts-plan
- `skills/video-walts-plan/SKILL.md`: urutan kerja, batas kamera dan cahaya, kesalahan yang harus dihindari
- `skills/video-walts-plan/references/`: panduan cerita, gaya lukisan, kamera, gerak, ekspresi, suara, logika
- `skills/video-walts-plan/kode/`: kode dan gambar lengkap dari satu video contoh

## Pasang
```bash
git clone https://github.com/andikifijir-eng/animasi.git
cp -r animasi/skills/video-walts-plan ~/.claude/skills/
```
Buka sesi Claude Code baru, lalu minta misalnya: "Buat video baru gaya lukisan tentang ...". Pemasangan alat render ada di `skills/video-walts-plan/references/cara-pakai-kode.md`.

## Sumber bahan
- Model 3D (lampu jalan, bangku, peti, semak): [Poly Haven](https://polyhaven.com), CC0.
- Gaya dipelajari dari pengamatan video Rick's Clips. Repo ini tidak memuat video, gambar, atau suara dari channel itu dan tidak berafiliasi dengannya.
- Pengukur kemiripan gaya yang juga dipakai: [ricks-clips-checker](https://github.com/Beerwerd/ricks-clips-checker) (karya orang lain, tidak disalin ke sini).
- Rekaman suara, musik, dan bunyi tidak disertakan.
