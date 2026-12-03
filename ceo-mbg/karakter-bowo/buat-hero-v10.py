# Gambar HERO Bowo v10 — PAHAT dari nol (dipilih Bos 2 Des 2026 20:04 WIB).
# Model BARU ceombg_model_v10.py (torso lathe + kepala berbentuk + rambut
# metaball + tangan berjari kapsul). Pose jempol, latar langit biru +
# gedung sekolah, pencahayaan 3-point + rim. Render 1 frame 720x1280
# ke preview/hero-bowo-v10.png. JALANKAN HANYA SAAT TIDAK ADA BLENDER
# LAIN (cek ps dulu!).
#   ~/workspace/tools/blender-4.0.2-linux-x64/blender -b --python work/buat-hero-v10.py
import bpy
import os
import sys
import time

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))  # LAPTOP: folder paket ini
sys.path.insert(0, SCRIPT_DIR)
from ceombg_model_v10 import make_bowo_v10
from ceombg_model import arahkan_kamera_ke, mat, kubus, bola, silinder

BASE = os.path.join(SCRIPT_DIR, "base_scene.blend")  # LAPTOP: file di folder paket
OUT = os.path.join(SCRIPT_DIR, "hero-bowo-v10.png")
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
scene.eevee.taa_render_samples = 32  # putaran 3 (final): kualitas penuh
scene.view_settings.exposure = -0.85  # TES WARNA 3 Des: Standard -0.85 (AgX bikin pucat; Standard -0.15 gosong di putih, -0.85 jernih)
scene.view_settings.view_transform = "Standard"  # TES WARNA 3 Des: AgX -> Standard (warna sejernih Three.js)
for o in list(bpy.data.objects):
    if o.type == "CAMERA":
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


# r13: pencahayaan LEBIH DRAMATIS supaya pahatan wajah (rahang,
# hidung, dahi) + lembah rambut terbaca lewat bayangan — BARU Key
# dari depan-kanan 45 derajat + Rim diperkuat + Fill dikurangi.
# Wajah tetap terang/ceria seperti referensi (bukan gelap/moody):
# Fill jangan di bawah 50, Key jangan di atas 150 di putaran ini.
area_light("Rim", (0, 2.5, 2.2), 260, 2.0)
area_light("Key_Kanan", (2.2, -2.6, 2.4), 130, 2.0)
area_light("Fill_Kiri", (-2.5, -3.0, 1.8), 55, 2.0)  # r3: 100 -> 70 (wajah pucat)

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

bowo, pb = make_bowo_v10("BowoV10", (0, 0, 0), pose="jempol")
bowo.rotation_euler = HADAP

# Kamera: tampak depan, seluruh badan masuk frame (karakter v10 lebih
# tinggi dari v9: total ~2.25 dengan rambut).
bpy.ops.object.camera_add(location=(0, -2.7, 1.2))
cam = bpy.context.active_object
cam.name = "Kamera_Hero_V10"
cam.data.lens = 30
scene.camera = cam
arahkan_kamera_ke(cam, (0, 0, 1.08))

bpy.ops.wm.save_as_mainfile(filepath=os.path.join(SCRIPT_DIR, "bowo-v10.blend"))  # LAPTOP: simpan .blend untuk sculpt tangan
scene.render.filepath = OUT
t0 = time.time()
bpy.ops.render.render(write_still=True)
print("HERO V10 SELESAI: %s (%.1f dtk)" % (OUT, time.time() - t0))


# r16: CLOSE-UP TANGAN (verifikasi wajib — di hero penuh tangan terlalu
# kecil untuk dinilai). Kamera yang sama dipindah + lensa 50 (zoom).
# Karakter diputar HADAP (0,0,pi): tangan kanan karakter (x +0.40) ada
# di dunia (-0.40, -0.46), tangan kiri (-0.615) di dunia (+0.615, -0.07).
# Pencahayaan/framing hero utama TIDAK diubah — hanya tambahan render.
def render_closeup(nama_file, target, cam_loc, lens=50):
    cam.location = cam_loc
    cam.data.lens = lens
    arahkan_kamera_ke(cam, target)
    scene.render.filepath = nama_file
    t1 = time.time()
    bpy.ops.render.render(write_still=True)
    print("CLOSEUP SELESAI: %s (%.1f dtk)" % (nama_file, time.time() - t1))


render_closeup(
    os.path.join(SCRIPT_DIR, "closeup-tangan-kanan-r16b.png"),
    (-0.40, -0.46, 0.98), (-0.40, -1.45, 1.00))
render_closeup(
    os.path.join(SCRIPT_DIR, "closeup-tangan-kiri-r16b.png"),
    (0.615, -0.07, 0.60), (0.615, -0.92, 0.62))
