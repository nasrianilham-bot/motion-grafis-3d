# Motion Grafis 3D — Antigravity (VM Muse)

Penerapan workflow 5 langkah dari video TikTok @aditputraa di Antigravity IDE v2.8.0 yang terpasang di VM Muse.

## Isi proyek

- `.agent/skills/motion-grafis-3d/SKILL.md` — skill permanen, panggil dengan `/motion-grafis-3d`
- `AGENTS.md` — aturan proyek untuk agent Antigravity
- `input/referensi/` — taruh 1 video referensi gaya di sini
- `input/vo/` — taruh `narasi.wav` di sini
- `input/naskah/` — taruh `naskah.md` (15-17 baris, 110-120 kata) di sini
- `input/storyboard/` — opsional, storyboard dari Canva
- `output/` — hasil render + `catatan-gaya.md` dari analisa referensi

## Status 30 Nov 2026, 17:50 WIB

- Antigravity IDE VM: terpasang, CLI terverifikasi (1.107.0), GUI jalan di Xvfb.
- Tools: Node v24.22.1 ✓, Python 3.12.3 ✓, FFmpeg 8.1.2 ✓, Blender ✗ (belum terpasang di VM ini), Chrome sistem ✗ (Antigravity pakai browser internal).
- GitHub nasrianilham-bot: terhubung, repo kas-alkhawarizmi ter-clone ke `../kas-alkhawarizmi` — proyek Laravel terpisah, jangan dicampur.
- Skill ini sudah dibuat. Render belum bisa jalan sampai Blender terpasang dan input (referensi + VO + naskah) lengkap.

## Yang masih butuh Bos

1. Video referensi gayanya (kirim 1 video).
2. Naskah + voice over untuk video pertama, atau perintah topiknya.
3. Keputusan: render di VM ini (install Blender dulu), di laptop Bos, atau di Colab GPU.
4. Izin membuka repo kas-alkhawarizmi di Antigravity — konten clone-nya gagal cek risiko eksekusi, jadi saya tahan dulu sampai Bos bilang lanjut.
