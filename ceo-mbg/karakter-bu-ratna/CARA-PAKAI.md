# Paket Karakter Bu Ratna v10 (v10f) — untuk Laptop (Antigravity)

Versi: v10f, 3 Des 2026 ~19:08 WIB. Ini versi terbaru dari VM Muse.
Isi paket: model karakter (`ceombg_model_bu_ratna_v10.py`), script render hero
(`buat-hero-bu-ratna-v10.py`), helper (`ceombg_model.py` + `ceombg_model_v10.py`
+ `ceombg_model_tono_v10.py`), scene dasar (`base_scene.blend`), dan contoh
hasil render (`hero-bu-ratna-v10.png` + 2 close-up).

Desain Bu Ratna: kepala sekolah, ~50 tahun; rambut abu-abu disanggul dengan
RAMBUT BENERAN — sistem hair curves asli Blender (ratusan helai kurva tipis,
disisir ke belakang dari belahan tengah, sanggul gulungan helai, BUKAN tabung
atau tempelan); kacamata KOTAK; alis tegas miring ke dalam (ekspresi
memeriksa); bibir mengerucut "o" (BUKAN senyum — jangan diubah jadi senyum);
iris cokelat + pupil lengkap; kebaya batik UNGU + bros emas + titik emas;
pulpen biru di tangan kanan; tangan berjari (tengah terpanjang, kelingking
terpendek). Pose "netral" dan pose "tegas"/"memeriksa" tersedia di model.

## Cara pakai (Windows)

1. Extract ZIP ini ke folder, misalnya `D:\CEO-MBG\karakter-bu-ratna\`.
2. Di Antigravity laptop: File > Open Folder > pilih folder itu.
3. Render gambar hero: buka Terminal di Antigravity, pastikan posisi di folder
   paket, lalu jalankan (pakai `&` di depan path — PowerShell butuh itu):
   `& "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" -b --python buat-hero-bu-ratna-v10.py`
   Hasilnya: `hero-bu-ratna-v10.png` (gambar baru) + `bu-ratna-v10.blend` +
   2 close-up di folder yang sama. Satu gambar hero butuh beberapa menit
   di laptop (laptop lebih lambat dari VM).
4. Ubah karakter lewat kode: edit `ceombg_model_bu_ratna_v10.py`, lalu render
   ulang (langkah 3). Bisa juga minta tolong agen AI di Antigravity untuk
   mengeditnya.
5. Pahat wajah/rambut dengan tangan: buka `bu-ratna-v10.blend` di Blender
   biasa > klik bagian yang mau diubah > mode Sculpt (tombol mode di kiri
   atas, pilih Sculpt Mode) > bentuk dengan kuas. Rambut kurva ada di objek
   `BuRatnaV10_RambutKurva` (mode Edit/Sculpt khusus kurva). Kalau sudah
   puas, simpan .blend-nya.
6. Kalau ada perubahan di laptop, kirim file `ceombg_model_bu_ratna_v10.py`
   yang baru ke Muse supaya versi di VM ikut diperbarui. Jangan edit di dua
   tempat sekaligus tanpa kabar — versinya bisa beda.

## Catatan penting

- Render episode penuh JANGAN di laptop — tetap di VM Muse. Laptop hanya
  untuk gambar hero + sculpt tangan.
- File `ceombg_model_v10.py` (Bowo) dan `ceombg_model_tono_v10.py` (Tono)
  ikut disertakan karena model Bu Ratna memakai helper dari keduanya (lathe,
  kapsul, _jari_mulus, _pita_garis). Jangan hapus file-file itu.
- `blush_bowo_v10.png` ikut disertakan jaga-jaga (dipakai helper Bowo).
  Bu Ratna sendiri tidak memakai blush. Tidak perlu diubah.
- Rambut hair curves butuh Blender 4.0 atau lebih baru — Blender 5.3 di
  laptop Bos sudah mendukungnya.
- Kalau script gagal karena Blender tidak ketemu, ganti path Blender di
  langkah 3 dengan lokasi Blender di laptop Bos (cari di File Explorer).
