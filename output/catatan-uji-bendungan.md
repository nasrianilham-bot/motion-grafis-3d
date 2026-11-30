# Catatan Uji — Video Bendungan + PLTA (@ustadz.sarkas)

Uji, bukan produksi penuh. Naskah disetujui Bos 30 Nov 2026 18:12 WIB.
JANGAN render penuh tanpa persetujuan Bos. JANGAN posting apa pun.

## 1. VO (narasi)

### v1 — SELESAI, diganti v2 (arsip: `input/vo/narasi.wav`)
- VoxCPM2, referensi `gufron-ref-45s.wav`, 16/16 baris percobaan pertama.
- Durasi 59,90 dtk, bicara berakhir 58,97 dtk, level -18,28 LUFS (target -18).
- Jeda antar-baris 0,30–0,44 dtk, sunyi kering tanpa echo (silencedetect -40 dB).
- ASR (faster-whisper tiny, id): 120/121 kata, ke-16 baris hadir berurutan, tidak ada
  baris hilang/ngelantur. Angka salah dengar model tiny (181→"128 cm",
  22.500→"2-3", "Keprok atuh"→"aproktu") — keterbatasan model, bukan VO.
- CACAT (ditemukan Bos 30 Nov 18:50): ujung kalimat kepotong — tiap baris dipotong
  sunyinya sampai habis lalu ditempel jeda SUNYI DIGITAL, ujung mati mendadak.
  Juga: narasi.wav yang dikirim ke Bos itu VO mentah, backsound belum dicampur,
  jadi jeda terasa kosong.

### v2 HALUS — DIPAKAI untuk perakitan final (dibuat parent agent 30 Nov 18:54 WIB)
- File: `input/vo/narasi-halus.wav` (61,81 dtk, terverifikasi ffprobe)
  + `input/vo/narasi-halus-timings.json`.
- Perbaikan: fade-in/out 120 ms tiap ujung baris, jeda 0,3 → 0,2 dtk.
- Preview campuran `output/preview-narasi-halus.mp3` (mean -18,5 dB) sudah berisi
  backsound di jeda.
- Total video jadi ~62 detik (742 frame @12fps), BUKAN 60 — rekaman baris sedikit
  lebih lambat dari hitungan awal. Jangan paksa potong ke 60 dengan mempercepat suara.
- ASR belum diulang pada v2 (isi baris sama dengan v1, sumber rekaman sama);
  cek dengar Bos tetap jadi gerbang akhir kualitas suara.

## 2. Scene Blender — v4 (final uji)

- File: `blender/bendungan-plta-mesin.blend` (172 objek, 25 material, 7 kamera)
  + `blender/bendungan-plta-animasi.blend` (248 objek).
- Skala 1:10 (bendungan 181 m → 18,1). Eevee 720x1280, 16 sampel, ~9–11 dtk/frame.
- Isi: dinding prisma trapesium (dasar 11,5 m, puncak 4 m), waduk naik, 3 pintu
  pelimpah + chute + kolam peredam + busa + jet, slice potongan melintang
  (prisma trapesium SEJATI + penggaris kuning 115 m/40 m + penstock + spiral case
  + runner Francis 6 sudu + poros + generator + draft tube), powerhouse 8 jendela
  + 8 lampu (menyala L13, bloom), tiang transmisi, kota di hilir (13 blok + 4 blok
  di kaki bendungan), bukit + pohon, perahu, awan, Ustadz stand-in
  (peci hitam, koko putih, sarung cokelat; final pakai `ustadz-karakter.blend`).

### Riwayat perbaikan
- v1: teks terpotong semua frame (target_w 3,4); Cam_Cutaway di dalam bukit;
  framing Wide buruk; banjir tidak terlihat; chute melayang; close-up turbin kacau;
  tiang listrik menghalangi powerhouse; gestur Ustadz tidak terbaca.
- v2: target_w 3,4 → 2,2; bukit/kamera/pohon dipindah; banjir ditinggikan;
  chute ditempel; turbin digeser; Cam_Ustadz baru. Hasil: teks muat, turbin/
  powerhouse/Ustadz close-up lolos.
- v3: bukit ke y 75..145 (cutaway akhirnya terlihat); Wide ditarik mundur;
  banjir + batang kayu diperbesar; bloom lampu. Hasil: cutaway, wide, banjir,
  powerhouse lolos.
- v4 (feedback Bos 30 Nov 18:50 — "animasi jelek, kayak konten sebelumnya"):
  - Teks dihitung per kamera (lebar ≤55% frame, maks 1,6 m) + cek margin analitis
    `blender/cek-teks-bendungan.py` (proyeksi bounding box ke kamera).
    Hasil: ke-16 baris LOLOS, margin minimum 19–26% (syarat Bos ≥8%).
    Catatan jujur: cek analitis pada blend v3 menunjukkan teks v3 sebenarnya
    SUDAH muat (margin 14–21%) — keluhan "terpotong" Bos berasal dari still v1
    (target_w 3,4). v4 tetap mengecilkan lagi supaya aman di layar HP.
  - Retak: dipindah MENEMPEL di muka hilir (sebelumnya melayang 3,5 m di depan
    dinding), zigzag 3 segmen tumpang tindih, merah lebih gelap.
  - KOTA DITAMBAHKAN (sebelumnya tidak ada sama sekali di scene!): 13 blok di
    tanggul hilir + 4 blok di kaki bendungan — "satu retak = satu kota" kini
    ada visualnya.
  - Kamera baru Cam_Crack (lensa 28) close-up retak + kota (L02, L09).
  - Cam_Ustadz didekatkan 29 m → ~11 m (Ustadz 19% → ~48–55% tinggi frame).
  - Ustadz berwajah: mata (2 bola hitam) + jenggot dipindah ke bawah dagu;
    peci/jenggot/mata di-parent ke kepala supaya ikut menoleh (sebelumnya diam
    di tempat saat kepala berputar); tolehan dikurangi 25° → 15°.
  - Isi frame: pagar puncak + rel, 2 lis horizontal di muka hilir, 2 perahu
    tambahan, 2 awan tambahan, 2 pohon besar di tanggul.
  - RE-TIMING ke VO v2: frame per baris kini DIHITUNG dari
    `narasi-halus-timings.json` (bukan tebakan). Temuan: LINES_F lama
    (f1–46 dst) TIDAK cocok dengan timings VO v1 (L01 0–5,65 dtk = f1–68) —
    teks lama muncul ~2 detik LEBIH AWAL dari ucapan. Sudah diperbaiki di v4:
    semua marker kamera, jendela teks, dan event animasi diturunkan dari LINES_F
    baru (L01 f1–72 … L16 f683–732, total 742 frame).

## 3. Test render — stills v4 (ketukan 2, 3, 5)

Folder: `output/test-stills-v4/` — f92 (L02), f117 (L03), f182 (L05).

| Ketukan | Hasil | Keterangan |
|---|---|---|
| L02 f92 — retak + kota | LOLOS | Teks "SATU RETAK = / SATU KOTA" muat, margin 24%. Retak merah zigzag berkesinambungan menempel di dinding, kota (blok-blok besar) terlihat di kaki bendungan. Catatan: blok kota terdekat sangat besar di foreground; segmen retak masih berbayang tipis. |
| L03 f117 — Ustadz "Betul tidak?" | LOLOS | Teks "BETUL TIDAK?" muat, margin 24%. Ustadz full body ~55% tinggi frame, menghadap kamera, mata + jenggot di bawah dagu terbaca. Catatan: perahu di waduk tampak seperti balok melayang kecil di latar belakang kiri. |
| L05 f182 — potongan melintang | LOLOS | Teks "DASAR / 115 METER" muat, margin 24%. Profil trapesium kini tegas (alas lebar, puncak sempit), penggaris kuning dasar+puncak terlihat, penstock + generator + runner + draft tube terbaca. Catatan: dinding slice sangat terang (nyaris putih); penstock diagonal mendominasi frame. |

Stills v2/v3 yang sudah lolos sebelumnya (turbin, powerhouse, banjir, wide, spillway)
tetap berlaku — v4 tidak mengubah kamera/shot itu kecuali penomoran frame
(akibat re-timing VO v2).

## 4. Klip gerak — TERKONFIRMASI (dari frame v1)

- Klip `output/test-clip-bendungan-l10.mp4` (5,0 dtk, 720x1280 @12fps,
  VO L10 + backsound ukulele + label parodi, 131 KB).
- Gerak pintu pelimpah TERKONFIRMASI: f349 pintu tertutup → f374 pintu terangkat
  + jet + busa mengalir. 0 frame beku di 60 frame (f349–408).
- Catatan: ekor klip (f401–408) memakai cutaway v1 yang rusak (layar hijau) —
  klip itu dari blend lama. Gerak pintu sudah terbukti; klip bersih dari blend v4
  (L10 kini f389–432) BELUM di-render ulang — lakukan sebelum render penuh
  kalau Bos mau lihat gerak pelimpah dari scene final.
- Nit kecil: jet muncul di f349 (saat pintu masih tertutup) — pop-in 0,3 dtk
  sebelum pintu terangkat.

## 5. Estimasi render penuh

- 742 frame @12fps, Eevee 720x1280 16 sampel, ~9–11 dtk/frame → **≈ 2 jam**.
- Satu Blender dalam satu waktu. Render koin TETAP DITAHAN (frame 952, resume
  dari 953, cron nonaktif) — jangan sentuh.

## 6. Yang masih harus dilakukan sebelum render penuh

1. Bos lihat stills v4 (f92, f117, f182) + dengar `narasi-halus.wav` / preview
   campuran — setujui atau minta revisi.
2. Render ulang klip gerak L10 bersih dari blend v4 (f389–432) + cek gerak @2fps.
3. Perakitan final (setelah render penuh): gabung frame + `narasi-halus.wav`
   (BUKAN narasi.wav lama) + subtitle penuh ikut timings v2 + backsound CC0
   di SETIAP detik termasuk jeda + label parodi 5 detik pertama + caption.
4. QA @2fps seluruh durasi sebelum kirim ke Bos.

## 7. File penting

- Naskah: `input/naskah/naskah.md` (disetujui Bos 18:12 WIB)
- VO final: `input/vo/narasi-halus.wav` + `input/vo/narasi-halus-timings.json`
- VO v1 (arsip): `input/vo/narasi.wav` + `input/vo/narasi-timings.json`
- Scene: `blender/buat-scene-bendungan.py`, `blender/animasi-bendungan.py`,
  `blender/bendungan-plta-mesin.blend`, `blender/bendungan-plta-animasi.blend`
- Cek teks: `blender/cek-teks-bendungan.py`
- Stills: `output/test-stills/` (v1), `output/test-stills-v2/`, `output/test-stills-v3/`,
  `output/test-stills-v4/` (f92, f117, f182 — yang berlaku)
- Klip: `output/test-clip/frame_0349..0408.png` (v1), `output/test-clip-bendungan-l10.mp4`
