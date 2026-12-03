# Paket Karakter Pak Dedi v10 (v10d) — untuk Laptop (Antigravity)

Versi: v10d, 3 Des 2026 ~17:23 WIB. Ini versi terbaru dari VM Muse.
Isi paket: model karakter (`ceombg_model_pak_dedi_v10.py`), script render hero
(`buat-hero-pak-dedi-v10.py`), helper (`ceombg_model.py` + `ceombg_model_v10.py`
+ `ceombg_model_tono_v10.py`), scene dasar (`base_scene.blend`), dan contoh
hasil render (`hero-pak-dedi-v10.png` + 2 close-up).

Desain Pak Dedi: sopir pengantar makanan MBG, ~35 tahun; kacamata hitam
lensa gelap SELALU dipakai; kumis tipis di bawah hidung; topi biru MIRING
(lidah diagonal terbaca visor); kemeja sopir biru #1565C0 + saku dada kiri
+ pulpen putih + epolet bahu; celana hitam berkaki dua; sabuk cokelat +
gesper logam; sepatu hitam; tangan dewasa berjari (tengah terpanjang,
kelingking terpendek). Pose "netral" (senyum nyengir) dan "angkat-bahu"
(senyum angkat bahu "bukan salah saya") tersedia di model.

## Cara pakai (Windows)

1. Extract ZIP ini ke folder, misalnya `D:\CEO-MBG\karakter-pak-dedi\`.
2. Di Antigravity laptop: File > Open Folder > pilih folder itu.
3. Render gambar hero: buka Terminal di Antigravity, pastikan posisi di folder
   paket, lalu jalankan (pakai `&` di depan path — PowerShell butuh itu):
   `& "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" -b --python buat-hero-pak-dedi-v10.py`
   Hasilnya: `hero-pak-dedi-v10.png` (gambar baru) + `pak-dedi-v10.blend` +
   2 close-up di folder yang sama. Satu gambar hero butuh beberapa menit
   di laptop (laptop lebih lambat dari VM).
4. Ubah karakter lewat kode: edit `ceombg_model_pak_dedi_v10.py`, lalu render
   ulang (langkah 3). Bisa juga minta tolong agen AI di Antigravity untuk
   mengeditnya.
5. Pahat wajah dengan tangan: buka `pak-dedi-v10.blend` di Blender biasa >
   klik kepala Pak Dedi > mode Sculpt (tombol mode di kiri atas, pilih
   Sculpt Mode) > bentuk dengan kuas. Kalau sudah puas, simpan .blend-nya.
6. Kalau ada perubahan di laptop, kirim file `ceombg_model_pak_dedi_v10.py`
   yang baru ke Muse supaya versi di VM ikut diperbarui. Jangan edit di dua
   tempat sekaligus tanpa kabar — versinya bisa beda.

## Catatan penting

- Render episode penuh JANGAN di laptop — tetap di VM Muse. Laptop hanya
  untuk gambar hero + sculpt tangan.
- File `ceombg_model_v10.py` (Bowo) dan `ceombg_model_tono_v10.py` (Tono)
  ikut disertakan karena model Pak Dedi memakai helper dari keduanya (lathe,
  kapsul, _jari_mulus, _tabung_meruncing, _ukur_jalur, _pita_garis).
  Jangan hapus file-file itu.
- `blush_bowo_v10.png` ikut disertakan jaga-jaga (dipakai helper Bowo).
  Tidak perlu diubah.
- Truk putih "MBG" hijau TIDAK ada di paket ini — truk dibangun terpisah
  sebagai properti adegan episode, bukan bagian dari hero karakter.
- Kalau script gagal karena Blender tidak ketemu, ganti path Blender di
  langkah 3 dengan lokasi Blender di laptop Bos (cari di File Explorer).
