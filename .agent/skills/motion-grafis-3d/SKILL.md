---
name: motion-grafis-3d
description: Buat video 3D motion graphics 60 detik gaya @bukan.guffro / Ustadz Sarkas dari naskah + voice over + video referensi, lewat Blender + FFmpeg, tanpa buka Blender manual. Dipanggil dengan /motion-grafis-3d. Aturan Bos Ilham berlaku penuh.
---

# Motion Grafis 3D — Skill Permanen (ala video @aditputraa, disesuaikan untuk Bos)

Asal: video TikTok @aditputraa, 30 Nov 2026 — 5 langkah Antigravity (install, referensi + install tools, skill permanen, VO + bahan, render otomatis).
Disesuaikan ke aturan Bos yang sudah terbukti: Master Prompt 3D Storytelling 29 Nov 2026, Hybrid Rute C, suara Gufron parodi, subtitle penuh, backsound wajib, QA 2fps.

## Cara pakai

Panggil: `/motion-grafis-3d`

Sebelum jalan, pastikan di `input/` sudah ada:
- `input/referensi/` — 1 video referensi gayanya (mp4, maks 60 detik). Agent analisa: gaya karakter, tempo potongan, gerakan kamera, palet warna.
- `input/vo/narasi.wav` — voice over final, satu file. Kalau belum ada, STOP dan minta Bos kirim / buatkan dulu. Jangan pakai narator biasa diam-diam.
- `input/naskah/naskah.md` — naskah 60 detik, 15-17 baris pendek, 110-120 kata, tiap baris 5-9 kata. Jangan ubah naskah saat produksi.
- `input/storyboard/` — opsional, gambar storyboard dari Canva.

Kalau salah satu wajib belum ada, JANGAN render. Laporkan apa yang kurang.

## Langkah 1 — Analisa referensi (Langkah 2 video)

1. Tonton / analisa video di `input/referensi/` (ekstrak frame tiap 2 detik).
2. Catat di `output/catatan-gaya.md`: gaya karakter, jumlah set, sudut kamera, tempo potongan, warna dominan, jenis gerakan.
3. Samakan dengan kanon Bos: presenter Ustadz (peci hitam, koko putih, sarung cokelat, jenggot rapi) untuk @ustadz.sarkas. Jaket hijau hanya untuk video edukasi umum, bukan sarkas.

## Langkah 2 — Cek tools (Langkah 2 video, otomatis)

Cek dan laporkan versi tiap tool. Kalau belum ada, install dulu, jangan lanjut render:
- Node.js (terverifikasi di VM Muse 30 Nov 2026: v24.22.1) — untuk script build
- Python 3 (v3.12.3) — untuk script Blender / analisa audio
- FFmpeg (v8.1.2) — untuk rakit video, subtitle burn-in, backsound, SFX
- Blender — WAJIB untuk render 3D. Catatan jujur 30 Nov 2026: Blender TIDAK ada di VM Muse saat ini (perintah `blender` tidak ditemukan, instalasi lama hilang saat VM diganti). Install dulu via apt (`sudo apt install blender`) sebelum render, atau render di laptop Bos / Colab GPU. JANGAN klaim render jalan kalau Blender belum terpasang.
- Chrome — Antigravity pakai browser internalnya sendiri untuk verifikasi visual. Chrome sistem tidak wajib.

## Langkah 3 — Naskah jadi adegan (Prinsip #1: NARASI = VISUAL)

1. Pakai template 10 langkah: hook pertanyaan, janji jawaban, angka besar, angka kecil, cek penonton, jawaban, perbandingan lokal, lelucon skala, twist, payoff.
2. Buat tabel Prinsip #1: tiap baris narasi di satu kolom, aksi visual harfiah di detik yang sama di kolom sebelahnya. Target 100% baris punya visual.
3. Mute test: baca storyboard tanpa suara — kalau cerita tidak terbaca dari gambar saja, naskah belum siap.
4. Minimal 3 set per video 60 detik, ganti sudut tiap 3-5 detik, minimal 6 sudut (eye-level, low-angle, high-angle, top-down, OTS, Dutch).
5. Angka jadi benda: angka besar jadi benda besar, angka kecil jadi benda kecil + alat ukur. Angka pasti tampil sebagai teks layar.

## Langkah 4 — Audio (Langkah 4 video, aturan Bos)

- Narasi: suara AI gaya Gufron (parodi), KERING tanpa echo, jeda antar-kalimat nyaris sunyi (≤ -61 dB), diratakan -18 LUFS per segmen. Label parodi di layar 5 detik pertama + caption: "Suara AI gaya Gufron (parodi, bukan Gufron asli)".
- Alternatif suara kedua (disetujui Bos 28 Nov 2026) hanya kalau Bos minta per video. Default tetap Gufron.
- JANGAN pakai Minimax / Cartesia untuk clone suara orang tanpa izin. Voice cloning hanya suara Bos sendiri atau yang sudah memberi izin, kecuali parodi Gufron berlabel yang sudah diperintahkan Bos.
- Subtitle penuh WAJIB: kata-kata narator persis, bukan hanya kata kunci. Teks layar mengikuti JENDELA UCAPAN asli (ukur dengan silencedetect, noise=-40dB), bukan batas klip. Teks per batas klip ketinggalan 1,3-3,8 detik — itu bug yang sudah dikomplain Bos.
- Backsound WAJIB di SEMUA video: musik CC0, pelan di bawah narasi, fade in/out, terdengar di SETIAP detik termasuk jeda. Tanpa backsound = belum selesai (Bos: "garing").
- SFX per adegan WAJIB: whoosh tiap transisi, impact tiap penekanan, coin clink untuk adegan koin, ambient sesuai set. Volume di bawah narasi.

## Langkah 5 — Render (Langkah 5 video, jujur soal waktu)

1. Render 1 frame test per shot dulu — cek framing, ekspresi, pencahayaan. Papan nama/harga/teks penting wajib terlihat penuh.
2. Pilih tier sebelum render, catat di naskah:
   - Tier DRAF — 576x1024 12fps, hanya untuk uji gerak, bukan hasil akhir.
   - Tier B — 720x1280 24fps + upscale ke 1080p.
   - Tier A — 1080x1920 30fps (target). Di VM ini lambat (Eevee ~63-80 dtk/frame di 1080p, video penuh bisa puluhan jam). Jalan realistis: GPU Colab / Kaggle T4, atau laptop Bos. Ukur 1 shot dulu sebelum janji deadline.
3. Video ini BUKAN 60fps sekali klik. Target Master Prompt adalah 30fps. Klaim "render 60fps otomatis" di video TikTok dilebih-lebihkan — render tetap butuh waktu dan GPU.
4. Rakit dengan FFmpeg: teks = jendela ucapan, subtitle burn-in, backsound + SFX, label parodi, kartu akhir + ajakan komentar di 3 detik terakhir. Narasi mengisi sampai ~detik 57.
5. DILARANG: foto bergerak / slideshow Ken Burns diklaim sebagai video. Video wajib punya gerakan nyata di dalam adegan. Kalau render gagal, LAPORKAN dan TUNDA — jangan tambal dengan still frame.

## QA rilis (gerbang akhir, semua harus ✓)

1. QA @2fps seluruh durasi: 0 frame beku, 0 morph, 0 cairan putih, 0 objek melayang/patah.
2. Teks + subtitle dicek di frame: teks = ucapan di detik itu.
3. Label parodi 0-5 detik muncul dan hilang di detik 6.
4. Audio: narasi -18 LUFS, backsound di semua jeda, tidak ada blok sunyi >2 detik (kecuali jeda sengaja).
5. Karakter konsisten antar shot, ekspresi berubah di momen penting.
6. Kirim ke Bos dulu, JANGAN posting tanpa persetujuan Bos.
