# Motion Grafis 3D — Proyek Antigravity Bos

Proyek ini adalah penerapan 5 langkah video @aditputraa di Antigravity IDE yang terpasang di VM Muse (v2.8.0, ~/workspace/antigravity-ide/).

## Cara kerja

- Panggil skill permanen: `/motion-grafis-3d`
- Skill lengkap ada di `.agent/skills/motion-grafis-3d/SKILL.md` — itu satu-satunya acuan produksi.
- Input wajib di `input/` (referensi, vo, naskah). Output di `output/`.

## Aturan Bos yang tidak boleh dilanggar

- Presenter @ustadz.sarkas = Ustadz (peci hitam, koko putih, sarung cokelat).
- Suara narasi = AI gaya Gufron (parodi, berlabel), kering tanpa echo, -18 LUFS.
- Subtitle penuh, teks ikut jendela ucapan asli (bukan batas klip).
- Backsound CC0 wajib di semua video, terdengar di setiap detik.
- QA @2fps seluruh durasi sebelum kirim ke Bos. Jangan posting tanpa persetujuan Bos.
- Jujur soal render: Blender tidak ada di VM ini saat skill ini dibuat (30 Nov 2026). Install dulu atau render di laptop Bos / Colab GPU. Jangan klaim render jalan sebelum Blender terverifikasi.

## Yang belum di proyek ini (update 30 Nov 2026 18:12 WIB)

- Video referensi SUDAH ADA — `input/referensi/menara-penyelamat-tsunami-referensi.mp4` (130,4 dtk, @bukan.guffro, dikirim ulang Bos 30 Nov 18:09).
- Naskah SUDAH ADA + DISETUJUI Bos 30 Nov 18:12 — `input/naskah/naskah.md` = Bendungan + PLTA "Kenapa Tidak Jebol?" (16 baris, 120 kata, ±57 dtk). Salinan draf: `naskah-bendungan-plta.md`.
- Voice over BELUM ADA — taruh di `input/vo/narasi.wav` (Gufron parodi, -18 LUFS).
- Produksi antre satu-satu: render koin masih dicek statusnya sebelum render Bendungan jalan.
- Repo kas-alkhawarizmi (Laravel) adalah proyek TERPISAH — jangan dicampur dengan proyek video 3D ini.
