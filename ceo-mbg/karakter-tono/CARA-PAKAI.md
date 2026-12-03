# Paket Karakter Tono v10 (v10d) — untuk Laptop (Antigravity)

Versi: v10d, 3 Des 2026 ~11:57 WIB. Ini versi terbaru dari VM Muse.
Isi paket: model karakter (`ceombg_model_tono_v10.py`), script render hero
(`buat-hero-tono-v10.py`), helper (`ceombg_model.py` + `ceombg_model_v10.py`),
scene dasar (`base_scene.blend`), dan contoh hasil render
(`hero-tono-v10.png` + 2 close-up tangan).

Desain Tono: asisten dapur, ~20 tahun; kurus, tinggi, kulit sawo matang
hangat. Topi merah-putih SELALU dipakai agak miring, lidah topi tipis
pipih. Kaos garis merah-putih HARUS kelihatan di kiri-kanan badan —
celemek krem kini cangkang melengkung sempit (bukan papan putih besar
seperti v8.2), dengan saku dada + sendok kayu. Kaki lathe mengalir +
sandal jepit bertali. Mata setengah mengantuk, alis turun, senyum polos
miring. Tangan berjari ramping (tengah terpanjang, kelingking terpendek).
Pose "netral" dan pose "sapa" (garuk kepala, tangan kanan terangkat)
tersedia di model. Jangan buat dia terlihat pintar/rapi — kepolosan
adalah ciri khasnya.

## Cara pakai (Windows)

1. Extract ZIP ini ke folder, misalnya `D:\CEO-MBG\karakter-tono\`.
2. Di Antigravity laptop: File > Open Folder > pilih folder itu.
3. Render gambar hero: buka Terminal di Antigravity, pastikan posisi di folder
   paket, lalu jalankan (pakai `&` di depan path — PowerShell butuh itu):
   `& "C:\Program Files\Blender Foundation\Blender 5.3\blender.exe" -b --python buat-hero-tono-v10.py`
   Hasilnya: `hero-tono-v10.png` (gambar baru) + `tono-v10.blend` +
   2 close-up tangan di folder yang sama. Satu gambar hero butuh beberapa
   menit di laptop (laptop lebih lambat dari VM).
4. Ubah karakter lewat kode: edit `ceombg_model_tono_v10.py`, lalu render
   ulang (langkah 3). Bisa juga minta tolong agen AI di Antigravity untuk
   mengeditnya.
5. Pahat wajah/tangan dengan tangan: buka `tono-v10.blend` di Blender
   biasa > klik bagian yang mau diubah > mode Sculpt (tombol mode di kiri
   atas, pilih Sculpt Mode) > bentuk dengan kuas. Kalau sudah puas,
   simpan .blend-nya.
6. Kalau ada perubahan di laptop, kirim file `ceombg_model_tono_v10.py`
   yang baru ke Muse supaya versi di VM ikut diperbarui. Jangan edit di dua
   tempat sekaligus tanpa kabar — versinya bisa beda.

## Catatan penting

- Render episode penuh JANGAN di laptop — tetap di VM Muse. Laptop hanya
  untuk gambar hero + sculpt tangan.
- File `ceombg_model_v10.py` (Bowo) ikut disertakan karena model Tono memakai
  helper dari Bowo (lathe, kapsul, _jari_mulus, _tabung_meruncing).
  Jangan hapus file itu.
- `blush_bowo_v10.png` ikut disertakan jaga-jaga (dipakai helper Bowo).
  Tono sendiri tidak memakai blush. Tidak perlu diubah.
- Kalau script gagal karena Blender tidak ketemu, ganti path Blender di
  langkah 3 dengan lokasi Blender di laptop Bos (cari di File Explorer).
