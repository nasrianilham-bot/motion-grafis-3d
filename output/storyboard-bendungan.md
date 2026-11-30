# Storyboard — Bendungan + PLTA "Kenapa Tidak Jebol?" (@ustadz.sarkas)

- **Suara:** `input/vo/narasi-halus.wav` — AI gaya Gufron (parodi), 61,81 detik, 16 baris
- **Waktu tiap panel:** dari `input/vo/narasi-halus-timings.json` (jendela ucapan asli)
- **Total video:** 742 frame @12fps ≈ 62 detik, 720x1280
- **Aturan:** label parodi "Suara AI gaya Gufron (parodi)" di 5 detik pertama + caption;
  backsound ukulele CC0 di setiap detik termasuk jeda; subtitle penuh ikut timings;
  teks layar ≤55% lebar frame, margin ≥8% dari tepi.
- **Gambar contoh:** still v4 (`output/test-stills-v4/`) adalah yang berlaku;
  still v2 dipakai hanya untuk panel yang belum ada still v4-nya.

## Ketukan 1 — HOOK: Tembok raksasa, satu retak

### Panel 1 — L01 | 0:00–0:06 (6,0 dtk)
- **Narasi:** "Bayangin tembok 181 meter, nahan danau 660 kilometer."
- **Visual:** Wide shot bendungan dari hilir. Dinding abu-abu raksasa memenuhi
  tengah frame, waduk biru di belakang, awan di langit. Kamera slow push-in.
- **Teks layar:** TEMBOK 181 METER
- **SFX:** Gemuruh air pelan + backsound masuk (fade-in 1 dtk).
- **Gambar contoh:** `output/test-stills-v2/still_0023.png`

### Panel 2 — L02 | 0:06–0:09 (2,9 dtk)
- **Narasi:** "Satu retak saja, bisa sapu satu kota."
- **Visual:** Close-up retak merah zigzag menempel di muka hilir (Cam_Crack,
  lensa 28), kamera turun ke blok-blok kota di kaki bendungan.
- **Teks layar:** SATU RETAK = SATU KOTA
- **SFX:** Bunyi retak (crack) saat retak muncul.
- **Gambar contoh:** `output/test-stills-v4/still_0092.png`

## Ketukan 2 — TANYA: Ustadz bertanya ke penonton

### Panel 3 — L03 | 0:09–0:10 (1,0 dtk)
- **Narasi:** "Betul tidak?"
- **Visual:** Ustadz full body ~55% tinggi frame, peci hitam, koko putih,
  sarung cokelat, menghadap kamera (Cam_Ustadz dekat, ~11 m).
- **Teks layar:** BETUL TIDAK?
- **SFX:** —
- **Gambar contoh:** `output/test-stills-v4/still_0117.png`

### Panel 4 — L04 | 0:10–0:12 (1,9 dtk)
- **Narasi:** "Kenapa bendungan ini tidak jebol?"
- **Visual:** Ustadz yang sama, tangan menunjuk bendungan di belakangnya.
- **Teks layar:** KENAPA TIDAK JEBOL?
- **SFX:** —

## Ketukan 3 — JAWABAN: Bentuknya yang menahan

### Panel 5 — L05 | 0:12–0:18 (5,3 dtk)
- **Narasi:** "Pertama, dasarnya 115 meter, puncaknya cuma 40 meter."
- **Visual:** Potongan melintang (slice prisma trapesium SEJATI), penggaris
  kuning di dasar dan puncak, penstock + generator + runner terlihat.
- **Teks layar:** DASAR 115 METER
- **SFX:** —
- **Gambar contoh:** `output/test-stills-v4/still_0182.png`

### Panel 6 — L06 | 0:18–0:21 (3,4 dtk)
- **Narasi:** "Makin ke bawah makin tebal, kayak segitiga."
- **Visual:** Slice yang sama, garis segitiga menyala mengikuti profil
  trapesium (alas lebar, puncak sempit).
- **Teks layar:** MAKIN KE BAWAH MAKIN TEBAL
- **SFX:** —

### Panel 7 — L07 | 0:21–0:25 (3,2 dtk)
- **Narasi:** "Air mendorong, berat betonnya sendiri yang nahan."
- **Visual:** Panah air mendorong dinding dari waduk; dinding diam tidak
  bergerak. Ustadz kecil di puncak menunjuk ke bawah.
- **Teks layar:** BERAT BETON YANG MENAHAN
- **SFX:** Desir air.

## Ketukan 4 — MASALAH BARU: Banjir datang

### Panel 8 — L08 | 0:25–0:29 (4,4 dtk)
- **Narasi:** "Tapi banjir datang, 116 ribu meter kubik air per detik menghantam."
- **Visual:** Wide, air banjir naik dan gelombang menghantam dinding,
  batang kayu hanyut di waduk.
- **Teks layar:** BANJIR 116.000 M³/DETIK
- **SFX:** Gemuruh banjir.
- **Gambar contoh:** `output/test-stills-v2/still_0283.png`

### Panel 9 — L09 | 0:29–0:32 (2,5 dtk)
- **Narasi:** "Kalau ditahan semua, bendungan pasti pecah."
- **Visual:** Cam_Crack kembali ke retak + kota; retak bergetar, kota di
  bawah terasa terancam.
- **Teks layar:** DITAHAN SEMUA = PECAH
- **SFX:** Gemuruh menegang.

## Ketukan 5 — SOLUSI: Pintu pelimpah

### Panel 10 — L10 | 0:32–0:36 (3,6 dtk)
- **Narasi:** "Makanya ada pintu pelimpah, air dibuang ke kolam peredam."
- **Visual:** Pintu pelimpah terangkat, jet air + busa mengalir ke kolam
  peredam (Cam_Spillway). Gerak SUDAH terkonfirmasi di klip uji.
- **Teks layar:** PINTU PELIMPAH
- **SFX:** Deru air jatuh.
- **Klip gerak:** `output/test-clip-bendungan-l10.mp4` (klip bersih v4
  f389–432 belum di-render ulang — buat sebelum render penuh)

### Panel 11 — L11 | 0:36–0:41 (5,1 dtk)
- **Narasi:** "Airnya tidak dibuang sia-sia, dia jatuh 80 meter lewat pipa baja."
- **Visual:** Air jatuh lewat penstock (pipa baja diagonal) dari puncak
  bendungan ke powerhouse di bawah.
- **Teks layar:** JATUH 80 METER
- **SFX:** Desing air di pipa.

## Ketukan 6 — HASIL: Turbin berputar, listrik menyala

### Panel 12 — L12 | 0:41–0:45 (3,9 dtk)
- **Narasi:** "Jatuhan itu memutar turbin Francis, 700 megawatt."
- **Visual:** Close-up runner Francis 6 sudu berputar di dalam rumah turbin
  (Cam_Turbin).
- **Teks layar:** TURBIN 700 MEGAWATT
- **SFX:** Dengung turbin.
- **Gambar contoh:** `output/test-stills-v2/still_0483.png`

### Panel 13 — L13 | 0:45–0:50 (4,7 dtk)
- **Narasi:** "32 turbin jalan bareng, total 22.500 megawatt."
- **Visual:** Powerhouse (8 jendela, 8 lampu menyala, bloom), tiang
  transmisi di belakang.
- **Teks layar:** 22.500 MEGAWATT
- **SFX:** Dengung naik.
- **Gambar contoh:** `output/test-stills-v2/still_0523.png`

### Panel 14 — L14 | 0:50–0:54 (3,1 dtk)
- **Narasi:** "PLTA terbesar di dunia, dari air diam."
- **Visual:** Wide powerhouse + kota di hilir, lampu kota menyala.
- **Teks layar:** PLTA TERBESAR DI DUNIA
- **SFX:** Backsound naik sedikit.

## Ketukan 7 — PAYOFF: Tahu kapan menahan, kapan membuang

### Panel 15 — L15 | 0:54–0:57 (2,9 dtk)
- **Narasi:** "Jadi bendungan tidak jebol bukan karena kuat saja."
- **Visual:** Ustadz kembali, senyum, satu tangan menahan (telapak ke depan).
- **Teks layar:** BUKAN KARENA KUAT SAJA
- **SFX:** —

### Panel 16 — L16 | 0:57–1:01 (4,2 dtk)
- **Narasi:** "Tapi karena dia tahu kapan menahan, kapan membuang. Keprok atuh!"
- **Visual:** Ustadz tepuk tangan ("Keprok atuh!"), cut ke wide bendungan +
  kota aman di bawah langit cerah. Backsound fade-out 2 dtk.
- **Teks layar:** KEPROK ATUH!
- **SFX:** Tepuk tangan.
