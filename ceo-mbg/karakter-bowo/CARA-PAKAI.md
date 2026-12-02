# Paket Karakter Bowo v10 (r15a) — untuk Laptop (Antigravity)

Versi: v10 r15a, 3 Des 2026 ~00:01 WIB. Ini versi terbaru dari VM Muse.
Isi paket: model karakter (`ceombg_model_v10.py`), script render hero
(`buat-hero-v10.py`), tekstur blush cat (`blush_bowo_v10.png` + generatornya),
helper (`ceombg_model.py`), scene dasar (`base_scene.blend`), gambar referensi
Pixar + gambar target AI, dan contoh hasil render (`hero-bowo-v10-r13b.png`).

## Cara pakai (Windows)

1. Extract ZIP ini ke folder, misalnya `D:\CEO-MBG\karakter-bowo\`.
2. Di Antigravity laptop: File > Open Folder > pilih folder itu.
3. Render gambar hero: buka Terminal di Antigravity, pastikan posisi di folder
   paket, lalu jalankan (sesuaikan path Blender di laptop Bos):
   `"C:\Program Files\Blender Foundation\Blender 4.0\blender.exe" -b --python buat-hero-v10.py`
   Hasilnya: `hero-bowo-v10.png` (gambar baru) + `bowo-v10.blend` di folder yang sama.
   Satu gambar hero butuh beberapa menit di laptop (laptop lebih lambat dari VM).
4. Ubah karakter lewat kode: edit `ceombg_model_v10.py`, lalu render ulang
   (langkah 3). Bisa juga minta tolong agen AI di Antigravity untuk mengeditnya.
5. Pahat wajah dengan tangan (cara yang paling mendekati lembutnya Pixar):
   buka `bowo-v10.blend` di Blender biasa > klik kepala Bowo > mode Sculpt
   (tombol mode di kiri atas, pilih Sculpt Mode) > bentuk pipi/dagu/dahi
   dengan kuas. Kalau sudah puas, simpan .blend-nya.
6. Kalau ada perubahan di laptop, kirim file `ceombg_model_v10.py` yang baru
   ke Muse supaya versi di VM ikut diperbarui. Jangan edit di dua tempat
   sekaligus tanpa kabar — versinya bisa beda.

## Catatan penting

- Render episode penuh (1104 frame) JANGAN di laptop — tetap di VM Muse.
  Laptop hanya untuk gambar hero + sculpt tangan.
- File `buat-blush-tekstur.py` membuat ulang tekstur blush (butuh Python + PIL).
  Tidak perlu dijalankan kalau tidak mengubah blush.
- Kalau script gagal karena Blender tidak ketemu, ganti path Blender di
  langkah 3 dengan lokasi Blender di laptop Bos (cari di File Explorer).
