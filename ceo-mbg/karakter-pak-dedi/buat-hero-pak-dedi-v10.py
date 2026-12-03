# Gambar HERO Pak Dedi v10 — PAHAT dari nol (Bos 3 Des 2026 16:08 WIB:
# "Setuju Budi v10d, lanjut Pak Dedi").
# Model BARU ceombg_model_pak_dedi_v10.py (sopir ~35 th, kacamata hitam
# lensa gelap, kumis tipis, topi biru, kemeja biru #1565C0 + celana
# hitam, senyum nyengir, tangan dewasa berjari). Pose netral, latar
# langit biru + gedung sekolah, pencahayaan SAMA seperti hero
# Bowo/Tono/Bu Sari/Budi (Key depan-kanan 45 derajat + Rim + Fill).
# Render 1 frame 720x1280 ke preview/hero-pak-dedi-v10.png + simpan
# pak-dedi-v10.blend + 2 close-up (wajah + tangan kanan).
# WARNA: Standard + exposure -0.85 (AgX bikin pucat, Standard -0.15
# gosong di putih). JALANKAN HANYA SAAT TIDAK ADA BLENDER LAIN
# (cek ps dulu!).
#   ~/workspace/tools/blender-4.0.2-linux-x64/blender -b --python work/buat-hero-pak-dedi-v10.py
import bpy
import os
import sys
import time

sys.path.insert(0, "/home/hatch/workspace/kerjaan/04-Konten-Video/ceo-mbg/karakter-pak-dedi/work")
sys.path.insert(0, "/home/hatch/workspace/kerjaan/04-Konten-Video/ceo-mbg/episode-01/work")
from ceombg_model_pak_dedi_v10 import make_pak_dedi_v10
from ceombg_model import arahkan_kamera_ke, mat, kubus, bola, silinder

BASE = "/home/hatch/workspace/Muse_3D_Studio/Aset_3D/Lingkungan/base_scene.blend"
OUT = "/home/hatch/workspace/kerjaan/04-Konten-Video/ceo-mbg/karakter-pak-dedi/preview/hero-pak-dedi-v10.png"
BLEND = "/home/hatch/workspace/kerjaan/04-Konten-Video/ceo-mbg/karakter-pak-dedi/preview/pak-dedi-v10.blend"
HADAP = (0, 0, 3.14159)  # wajah (+Y) -> kamera (-Y)

bpy.ops.wm.open_mainfile(filepath=BASE)
scene = bpy.context.scene
scene.render.engine = "BLENDER_EEVEE"
scene.render.resolution_x = 720
scene.render.resolution_y = 1280
scene.render.resolution_percentage = 100
scene.render.fps = 24
scene.frame_start = 1
scene.frame_end = 1
scene.eevee.taa_render_samples = 32
scene.view_settings.exposure = -0.85  # Standard -0.85 jernih (AgX pucat, -0.15 gosong)
scene.view_settings.view_transform = "Standard"
for o in list(bpy.data.objects):
    if o.type in ("CAMERA", "LIGHT"):
        # lampu base_scene DIHAPUS — sumber titik panas radial di lantai
        # (pelajaran hero Tono v10c). Hanya 3 lampu hero di bawah.
        bpy.data.objects.remove(o, do_unlink=True)

# Langit biru cerah — paksa node (base_scene tidak pakai node).
world = scene.world
world.use_nodes = True
bg = None
for n in world.node_tree.nodes:
    if n.bl_idname == "ShaderNodeBackground":
        bg = n
        break
if bg is None:
    bg = world.node_tree.nodes.new("ShaderNodeBackground")
    out = next((n for n in world.node_tree.nodes
                if n.bl_idname == "ShaderNodeOutputWorld"), None)
    if out is not None:
        world.node_tree.links.new(bg.outputs[0], out.inputs[0])
bg.inputs[0].default_value = (0.12, 0.38, 0.95, 1.0)
bg.inputs[1].default_value = 1.0


def area_light(nama, lokasi, energi, ukuran, target=(0, 0, 1.0)):
    bpy.ops.object.light_add(type="AREA", location=lokasi)
    l = bpy.context.active_object
    l.name = nama
    l.data.energy = energi
    l.data.shape = "DISK"
    l.data.size = ukuran
    arahkan_kamera_ke(l, target)
    return l


# Pencahayaan SAMA seperti hero Bowo v10 (r13) / Tono v10d / Bu Sari v10d / Budi v10d.
area_light("Rim", (0, 2.5, 2.2), 260, 2.0)
area_light("Key_Kanan", (2.2, -2.6, 2.4), 130, 2.0)
area_light("Fill_Kiri", (-2.5, -3.0, 1.8), 70, 2.0)

# Lantai MATTE menutupi lantai base_scene (jaminan kedua setelah
# lampu base dihapus — lantai base mengkilap, kilau lampu jadi titik
# panas putih di antara kaki).
m_lantai = mat("Lantai_Matte", (0.66, 0.86, 0.64, 1.0), 0.95)
kubus("Lantai_Matte", (0, 0, 0.003), (20, 20, 0.01), m_lantai)

# Gedung sekolah sederhana di belakang karakter (+Y) + pohon + awan.
m_dinding = mat("Sekolah_Dinding", (0.95, 0.90, 0.75, 1.0), 0.7)
m_atap = mat("Sekolah_Atap", (0.26, 0.045, 0.022, 1.0), 0.6)
m_jendela = mat("Sekolah_Jendela", (0.25, 0.55, 0.85, 1.0), 0.3)
m_pintu = mat("Sekolah_Pintu", (0.30, 0.45, 0.20, 1.0), 0.6)
m_batang = mat("Sekolah_Batang", (0.35, 0.22, 0.10, 1.0), 0.7)
m_daun = mat("Sekolah_Daun", (0.25, 0.60, 0.25, 1.0), 0.7)
m_tiang = mat("Sekolah_Tiang", (0.95, 0.95, 0.95, 1.0), 0.4)
m_awan = mat("Sekolah_Awan", (1.0, 1.0, 1.0, 1.0), 0.8)
kubus("Sekolah_Gedung", (0, 3.6, 1.35), (5.6, 1.0, 2.7), m_dinding)
kubus("Sekolah_Atap", (0, 3.6, 2.85), (6.0, 1.3, 0.25), m_atap)
for _x in (-2.4, -1.7, 1.7, 2.4):
    kubus("Sekolah_JendelaAtas_%s" % _x, (_x, 3.08, 1.85), (0.7, 0.06, 0.9), m_jendela)
for _x in (-2.4, 2.4):
    kubus("Sekolah_JendelaBawah_%s" % _x, (_x, 3.08, 0.85), (0.7, 0.06, 0.9), m_jendela)
kubus("Sekolah_Pintu", (0, 3.08, 0.6), (0.9, 0.06, 1.2), m_pintu)
silinder("Sekolah_Tiang", (-2.2, 3.6, 3.4), 0.03, 1.2, m_tiang)
kubus("Sekolah_Bendera", (-2.02, 3.6, 3.85), (0.36, 0.03, 0.22), m_atap)
silinder("Pohon1_Batang", (-2.5, 3.0, 0.7), 0.09, 1.4, m_batang)
bola("Pohon1_Daun", (-2.5, 3.0, 1.8), (0.55, 0.55, 0.55), m_daun)
silinder("Pohon2_Batang", (2.5, 3.0, 0.7), 0.09, 1.4, m_batang)
bola("Pohon2_Daun", (2.5, 3.0, 1.8), (0.55, 0.55, 0.55), m_daun)
bola("Awan1", (-2.5, 7.0, 4.2), (0.9, 0.5, 0.4), m_awan)
bola("Awan2", (1.5, 8.0, 4.8), (1.0, 0.55, 0.45), m_awan)
bola("Awan3", (3.0, 6.5, 3.8), (0.7, 0.45, 0.35), m_awan)

# TRUK DIHAPUS dari hero v10b — v10a: truk terpotong di tepi kiri,
# terbaca kotak putih acak, tulisan MBG tidak kelihatan. Karakter
# prioritas utama; truk dibangun ulang terpisah sebagai properti adegan
# episode (bukan di hero).

dedi, pt = make_pak_dedi_v10("PakDediV10", (0, 0, 0), pose="netral")
dedi.rotation_euler = HADAP

# Kamera: tampak depan, seluruh badan masuk frame (Pak Dedi total
# ~2.15 dengan topi — di antara Bu Sari 2.02 dan Bowo 2.25, jadi
# kamera y -2.6, bukan -2.2 seperti Budi).
bpy.ops.object.camera_add(location=(0, -2.6, 1.05))
cam = bpy.context.active_object
cam.name = "Kamera_Hero_PakDediV10"
cam.data.lens = 30
scene.camera = cam
arahkan_kamera_ke(cam, (0, 0, 1.00))

scene.render.filepath = OUT
t0 = time.time()
bpy.ops.render.render(write_still=True)
print("HERO PAK DEDI V10 SELESAI: %s (%.1f dtk)" % (OUT, time.time() - t0))
bpy.ops.wm.save_as_mainfile(filepath=BLEND)
print("BLEND PAK DEDI V10 SELESAI: %s" % BLEND)


# CLOSE-UP (verifikasi wajib — di hero penuh wajah/tangan terlalu
# kecil untuk dinilai). Kamera yang sama dipindah + lensa 50 (zoom).
# Karakter diputar HADAP (0,0,pi): wajah di dunia (0, ~-0.28, 1.78);
# tangan kanan karakter (lokal x +0.25, y 0.02) ada di dunia
# (-0.25, -0.02, 1.02). Pencahayaan/framing hero utama TIDAK diubah.
def render_closeup(nama_file, target, cam_loc, lens=50):
    cam.location = cam_loc
    cam.data.lens = lens
    arahkan_kamera_ke(cam, target)
    scene.render.filepath = nama_file
    t1 = time.time()
    bpy.ops.render.render(write_still=True)
    print("CLOSEUP SELESAI: %s (%.1f dtk)" % (nama_file, time.time() - t1))


render_closeup(
    "/home/hatch/workspace/kerjaan/04-Konten-Video/ceo-mbg/karakter-pak-dedi/preview/closeup-wajah-v10.png",
    (0, -0.28, 1.80), (0, -1.15, 1.83))
render_closeup(
    "/home/hatch/workspace/kerjaan/04-Konten-Video/ceo-mbg/karakter-pak-dedi/preview/closeup-tangan-kanan-v10.png",
    (-0.25, -0.02, 1.02), (-0.25, -0.95, 1.06))
