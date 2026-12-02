# Paket Karakter Tono v8.2 — untuk Laptop (Antigravity)

Versi: v8.2, 3 Des 2026 ~00:14 WIB. Model Tono dari episode 1 CEO MBG
(dibangun dari kode yang sama dengan adegan episode 1).

Isi paket: model karakter (`ceombg_model.py` — fungsi `make_tono`),
script render hero (`buat-hero-tono.py`), scene dasar
(`base_scene.blend`), file Blender siap sculpt (`tono.blend`), dan
contoh hasil render (`hero-tono.png`).

## Desain Tono (dikunci Bos 2 Des 2026 14:26 WIB)

Kurus, tinggi, kulit sawo matang. Topi merah-putih selalu dipakai agak
miring. Kaos garis merah-putih + celemek krem kebesaran + sandal jepit.
Mata setengah mengantuk, senyum polos. Jangan buat dia terlihat
pintar/rapi — kepolosan adalah ciri khasnya.

## Cara pakai (Windows)

1. Extract ZIP ini ke folder, misalnya `D:\CEO-MBG\karakter-tono\`.
2. Di Antigravity laptop: File > Open Folder > pilih folder itu.
3. Render gambar hero: buka Terminal di Antigravity, pastikan posisi di folder
   paket, lalu jalankan (sesuaikan path Blender di laptop Bos):
   `"C:\Program Files\Blender Foundation\Blender 4.0\blender.exe" -b --python buat-hero-tono.py`
   Hasilnya: `hero-tono.png` (gambar baru) + `tono.blend` di folder yang sama.
   Satu gambar hero butuh beberapa menit di laptop (laptop lebih lambat dari VM).
4. Ubah karakter lewat kode: edit fungsi `make_tono` di `ceombg_model.py`,
   lalu render ulang (langkah 3). Bisa juga minta tolong agen AI di
   Antigravity untuk mengeditnya.
5. Pahat dengan tangan (cara yang paling mendekati lembutnya Pixar):
   buka `tono.blend` di Blender biasa > klik bagian yang mau dibentuk >
   mode Sculpt (tombol mode di kiri atas, pilih Sculpt Mode) > bentuk
   dengan kuas. Kalau sudah puas, simpan .blend-nya.
6. Kalau ada perubahan di laptop, kirim file `ceombg_model.py` yang baru
   ke Muse supaya versi di VM ikut diperbarui. Jangan edit di dua tempat
   sekaligus tanpa kabar — versinya bisa beda.

## Catatan penting

- Model ini masih gaya v8.2 (dirakit dari bola/silinder, seperti Bowo
  sebelum v10). Kalau Bos mau Tono sehalus Bowo v10 (dipahat dari nol),
  caranya sama seperti Bowo: bangun ulang dengan lathe + deformasi +
  metaball — bisa dikerjakan Muse di VM, atau agen Antigravity di laptop
  Bos dari file `tono.blend` ini.
- Render episode penuh JANGAN di laptop — tetap di VM Muse. Laptop hanya
  untuk gambar hero + sculpt tangan.
- Kalau script gagal karena Blender tidak ketemu, ganti path Blender di
  langkah 3 dengan lokasi Blender di laptop Bos (cari di File Explorer).
