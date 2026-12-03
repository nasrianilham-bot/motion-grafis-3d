# Paket Karakter Budi v10 (v10d) — untuk Laptop (Antigravity)

Versi: v10d, 3 Des 2026 ~16:05 WIB. Ini versi terbaru dari VM Muse.
Isi paket: model karakter (`ceombg_model_budi_v10.py`), script render hero
(`buat-hero-budi-v10.py`), helper (`ceombg_model.py` + `ceombg_model_v10.py`
+ `ceombg_model_tono_v10.py`), scene dasar (`base_scene.blend`), dan contoh
hasil render (`hero-budi-v10.png` + 2 close-up).

Desain Budi: anak SD, 8 tahun; kepala BESAR (1:2, bukan dewasa kecil);
mata besar berbinar; rambut hitam acak (9 duri tipis); kemeja seragam
putih + celana pendek merah + kaos kaki putih + sepatu hitam; ransel biru
di punggung; tangan kecil berjari (tengah terpanjang, kelingking
terpendek). Pose "netral" (senyum kecil) dan "cemberut" (mulut mengerucut
+ alis miring ke dalam + kedua tangan di pinggang) tersedia di model.

## Cara pakai (Windows)

1. Extract ZIP ini ke folder, misalnya `D:\CEO-MBG\karakter-budi\`.
2. Di Antigravity laptop: File > Open Folder > pilih folder itu.
3. Render gambar hero: buka Terminal di Antigravity, pastikan posisi di folder
   paket, lalu jalankan (pakai `&` di depan path — PowerShell butuh itu):
   `& "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" -b --python buat-hero-budi-v10.py`
   Hasilnya: `hero-budi-v10.png` (gambar baru) + `budi-v10.blend` +
   2 close-up di folder yang sama. Satu gambar hero butuh beberapa menit
   di laptop (laptop lebih lambat dari VM).
4. Ubah karakter lewat kode: edit `ceombg_model_budi_v10.py`, lalu render
   ulang (langkah 3). Bisa juga minta tolong agen AI di Antigravity untuk
   mengeditnya.
5. Pahat wajah dengan tangan: buka `budi-v10.blend` di Blender biasa >
   klik kepala Budi > mode Sculpt (tombol mode di kiri atas, pilih
   Sculpt Mode) > bentuk dengan kuas. Kalau sudah puas, simpan .blend-nya.
6. Kalau ada perubahan di laptop, kirim file `ceombg_model_budi_v10.py`
   yang baru ke Muse supaya versi di VM ikut diperbarui. Jangan edit di dua
   tempat sekaligus tanpa kabar — versinya bisa beda.

## Catatan penting

- Render episode penuh JANGAN di laptop — tetap di VM Muse. Laptop hanya
  untuk gambar hero + sculpt tangan.
- File `ceombg_model_v10.py` (Bowo) dan `ceombg_model_tono_v10.py` (Tono)
  ikut disertakan karena model Budi memakai helper dari keduanya (lathe,
  kapsul, _jari_mulus, _tabung_meruncing, _ukur_jalur, _pita_garis).
  Jangan hapus file-file itu.
- `blush_bowo_v10.png` ikut disertakan jaga-jaga (dipakai helper Bowo).
  Tidak perlu diubah.
- Kalau script gagal karena Blender tidak ketemu, ganti path Blender di
  langkah 3 dengan lokasi Blender di laptop Bos (cari di File Explorer).
