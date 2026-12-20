![Motion Alpha](docs/motion-alpha.svg)

**Dua skill Codex untuk menyunting video narator vertikal.** Paper News menjelaskan ide lewat benda dan tekstur cetak. Cinematic Documentary mengarahkan perhatian lewat cahaya, tipografi dan ritme potongan gambar.

## Satu cerita, dua gaya

> Tiga loket, masih antre? Cuma satu yang buka.

| [Paper News](skills/motion-papernews/SKILL.md) | [Cinematic Documentary](skills/motion-cinematic-documentary/SKILL.md) |
| :---: | :---: |
| ![Tiga karcis terbentang. Dua dicap tutup, satu buka.](skills/motion-papernews/references/preview.gif) | ![Dua tirai loket turun. Kamera mendekati loket tengah yang tetap menyala.](skills/motion-cinematic-documentary/references/preview.gif) |
| Karcis menyebar. Stempel memberi jawaban. | Tirai turun. Cahaya menuntun mata ke loket yang buka. |

Dua studi gerak tanpa audio ini menggunakan cerita fiktif. Kode pembuatnya ada di [examples/preview.py](examples/preview.py).

## Pasang

Unduh ZIP repo ini dan ekstrak. Salin satu atau kedua folder di dalam `skills/` ke `.agents/skills/` di proyek yang akan kamu sunting. Pertahankan isi setiap folder, termasuk `agents`, `references` dan `scripts`. Jika skill dengan nama yang sama sudah ada, bandingkan dulu perubahan lokalmu.

```text
proyek-video/
└── .agents/
    └── skills/
        ├── motion-papernews/
        │   └── SKILL.md
        └── motion-cinematic-documentary/
            └── SKILL.md
```

Buka proyek di Codex, lampirkan video sumber, lalu panggil skill yang kamu pilih. Pakai rekaman, musik dan aset yang boleh kamu gunakan. Siapkan FFmpeg dan ffprobe untuk ekspor serta pemeriksaan video. Transkripsi mengikuti alat yang tersedia di lingkungan kerjamu.

## Coba dengan klipmu

**Paper News** cocok untuk menjelaskan proses, rutinitas atau perubahan angka. Skill ini membandingkan konsep dengan klip terdahulu jika tersedia.

```text
Pakai $motion-papernews untuk edit klip ini jadi video 60 detik.
Buka dengan masalah yang paling terasa dalam 3 detik pertama.
Tunjukkan apa yang berubah lewat satu benda dari cerita.
Pertahankan suara asli dan buat MP4 vertikal serta SRT.
```

**Cinematic Documentary** cocok untuk wawancara, cerita personal atau penjelasan yang mengandalkan ekspresi dan suasana.

```text
Pakai $motion-cinematic-documentary untuk edit wawancara ini.
Tahan ekspresi narator saat dia mengambil keputusan.
Gunakan B-roll untuk memperlihatkan akibatnya.
Buat MP4 vertikal, cover JPG dan SRT.
```

Kedua skill memandu Codex menyusun adegan, menyelaraskan gerak dengan suara, dan memeriksa hasil. Untuk membahas konsep dulu, tambahkan “Buat rencana adegan saja” pada prompt.

## Jalankan demo lokal

Dari direktori utama repo, gunakan Python 3.10 atau lebih baru dengan lingkungan virtual aktif.

```sh
python -m pip install -r requirements.txt
python examples/preview.py
```

Perintah ini membuat ulang dua `references/preview.gif` dalam folder skill. Demo memakai Pillow dan NumPy serta font lokal. Tampilan huruf bisa berbeda antarperangkat. Jika font tidak ditemukan, atur kamus `fonts` di [cinematic.py](skills/motion-cinematic-documentary/scripts/cinematic.py) sebelum menjalankan demo. Gunakan jalur absolut untuk font sans tebal (`s`, `h`, `c`), serif miring (`i`) dan monospace (`m`).

Modul [paper.py](skills/motion-papernews/scripts/paper.py) dan [cinematic.py](skills/motion-cinematic-documentary/scripts/cinematic.py) juga dapat diimpor terpisah untuk menggambar lapisan pada kanvas RGB 1080 × 1920. Contoh pemakaian ada di setiap `SKILL.md`. Pemilihan adegan, pengolahan audio dan perakitan video penuh mengikuti rekaman yang kamu berikan.
