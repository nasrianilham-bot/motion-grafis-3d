# Builder model CEO MBG: Pak Bowo, Tono, ayam, set dapur (prosedural).
# Warna KUNCI dari CHARACTER-SHEET.md (DIKUNCI Bos 2 Des 2026 14:26 WIB)
# — JANGAN diubah: Bowo jas navy #1F3A5F, celemek hijau #2E7D32 "MBG";
# Tono topi merah-putih, kaos garis, celemek krem kebesaran.
# Dipakai oleh scene_ep01.py (10 adegan, 9:16, Eevee).
import bpy
from mathutils import Vector

WARNA = {
    "navy": (0.03, 0.09, 0.26, 1.0),       # #1F3A5F jas Bowo (v8: diperdalam lagi)
    "hijau_mbg": (0.06, 0.36, 0.10, 1.0),  # #2E7D32 celemek MBG (v8: diperdalam lagi)
    "kulit": (0.85, 0.62, 0.42, 1.0),      # sawo matang
    "hitam": (0.10, 0.10, 0.10, 1.0),
    "putih": (1.0, 1.0, 1.0, 1.0),
    "merah": (0.85, 0.08, 0.08, 1.0),      # topi Tono (v8: diperdalam lagi)
    "krem": (0.96, 0.90, 0.78, 1.0),       # celemek Tono
    "cokelat": (0.45, 0.30, 0.15, 1.0),
    "abu_baja": (0.62, 0.64, 0.66, 1.0),    # meja/panci dapur
    "abu_gelap": (0.25, 0.25, 0.25, 1.0),
    "kuning": (1.0, 0.85, 0.0, 1.0),
    "oranye": (1.0, 0.55, 0.10, 1.0),      # paruh ayam
    "kuning_telur": (1.0, 0.80, 0.20, 1.0),
    "tempe": (0.62, 0.40, 0.15, 1.0),      # diperdalam lagi (v4 masih krem)
    "hijau_papan": (0.06, 0.28, 0.12, 1.0),  # papan menu (v8: diperdalam)
    "biru": (0.18, 0.53, 1.0, 1.0),
}


def mat(nama, rgba, rough=0.6):
    m = bpy.data.materials.get(nama)
    if m:
        return m
    m = bpy.data.materials.new(name=nama)
    m.use_nodes = True
    bsdf = m.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = rgba
    bsdf.inputs["Roughness"].default_value = rough
    bsdf.inputs["Specular IOR Level"].default_value = 0.6  # v8: kilau plastik
    return m


# ---- v8 PENGHALUSAN (perintah Bos 15:45 WIB: karakter kotak-kotak) ----
# v8.2 (perintah Bos "Perbaiki" 2 Des 2026 17:54 WIB): mulut SENYUM di model
# (dulu oval hitam "O"), kacamata tipis + mata putih/pupil, celemek sempit,
# papan menu naik, karung beras kecil-gelap.
# Penyebab: bola UV 24 segmen + kubus polos tanpa subdivision/smooth/bevel.
# Perbaikan: subdiv + shade smooth untuk bentuk organik, bevel untuk kubus.
def _smooth(obj):
    for p in obj.data.polygons:
        p.use_smooth = True


def subdiv(obj, level=2):
    """Subdivision Surface + smooth shading. Level otomatis: bagian kecil
    (mata, highlight, jengger, hidung, mulut) cukup level 1."""
    max_dim = max(obj.dimensions) if obj.dimensions else 1.0
    lv = 1 if max_dim < 0.25 else level
    mod = obj.modifiers.new("Halus", 'SUBSURF')
    mod.levels = lv
    mod.render_levels = lv
    _smooth(obj)
    return obj


def bevel(obj, width=0.02):
    """Bevel kecil untuk kubus (celemek, papan, meja) — sisi keras jadi
    lembut tanpa mengubah bentuk. Lebar dijaga < 35% sisi terkecil."""
    dims = [d for d in obj.dimensions if d > 0]
    w = min(width, min(dims) * 0.35) if dims else width
    w = max(w, 0.004)
    mod = obj.modifiers.new("Bevel", 'BEVEL')
    mod.width = w
    mod.segments = 2
    return obj


def bola(nama, lokasi, skala, bahan, induk=None):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16, location=lokasi)
    o = bpy.context.active_object
    o.name = nama
    o.scale = skala
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.data.materials.append(bahan)
    subdiv(o, 2)
    if induk:
        o.parent = induk
    return o


def kubus(nama, lokasi, ukuran, bahan, induk=None):
    bpy.ops.mesh.primitive_cube_add(location=lokasi)
    o = bpy.context.active_object
    o.name = nama
    o.dimensions = ukuran
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.data.materials.append(bahan)
    bevel(o)
    if induk:
        o.parent = induk
    return o


def silinder(nama, lokasi, radius, tinggi, bahan, induk=None):
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=radius, depth=tinggi, location=lokasi)
    o = bpy.context.active_object
    o.name = nama
    o.data.materials.append(bahan)
    subdiv(o, 1)
    if induk:
        o.parent = induk
    return o


def torus(nama, lokasi, major, minor, bahan, induk=None):
    bpy.ops.mesh.primitive_torus_add(major_radius=major, minor_radius=minor, location=lokasi)
    o = bpy.context.active_object
    o.name = nama
    o.data.materials.append(bahan)
    _smooth(o)
    if induk:
        o.parent = induk
    return o


def senyum(nama, lokasi, lebar=0.09, dalam=0.035, bahan=None, induk=None):
    """Mulut SENYUM: kurva Bezier ber-bevel bentuk 'U' (v8.2, 2 Des 2026:
    perintah Bos 'Perbaiki' — mulut oval hitam 'O' kaget diganti senyum
    yang jelas). Torus Blender 4.0.2 tidak punya parameter arc, jadi
    pakai kurva: 3 titik di bidang XY lokal, objek diputar +90 derajat
    soal X supaya busur menghadap +Y (ke kamera)."""
    import math as _m
    cu = bpy.data.curves.new(nama + "_Data", "CURVE")
    cu.dimensions = "3D"
    cu.bevel_depth = 0.018
    cu.bevel_resolution = 2
    sp = cu.splines.new("BEZIER")
    sp.bezier_points.add(2)
    pts = [(-lebar, dalam, 0), (0, -dalam, 0), (lebar, dalam, 0)]
    for bp, co in zip(sp.bezier_points, pts):
        bp.co = co
        bp.handle_left_type = "AUTO"
        bp.handle_right_type = "AUTO"
    o = bpy.data.objects.new(nama, cu)
    bpy.context.collection.objects.link(o)
    o.location = lokasi
    o.rotation_euler = (_m.pi / 2, 0, 0)
    if bahan is not None:
        o.data.materials.append(bahan)
    if induk:
        o.parent = induk
    return o


def kerucut(nama, lokasi, radius, tinggi, bahan, induk=None):
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=radius, radius2=0.02, depth=tinggi, location=lokasi)
    o = bpy.context.active_object
    o.name = nama
    o.data.materials.append(bahan)
    _smooth(o)
    if induk:
        o.parent = induk
    return o


def teks(nama, isi, lokasi, skala, bahan, induk=None, rot=(1.5708, 0, 0)):
    """Teks menghadap kamera (-Y). rot default (pi/2,0,0) untuk objek yang
    TIDAK diputar induknya. Untuk teks di dada karakter (induk diputar pi
    soal sumbu Z), pakai rot=(pi/2, 0, pi) — teruji render: MBG terbaca benar
    (rot (-pi/2,0,pi) hasilnya terbalik atas-bawah)."""
    bpy.ops.object.text_add(location=lokasi)
    o = bpy.context.active_object
    o.name = nama
    o.data.body = isi
    o.data.align_x = "CENTER"
    o.data.align_y = "CENTER"
    o.scale = (skala, skala, skala)
    o.rotation_euler = rot
    o.data.materials.append(bahan)
    if induk:
        o.parent = induk
    return o


def make_bowo(nama, lokasi, skala=1.0):
    """Pak Bowo: gemuk, kepala besar, kacamata bulat, jas navy + celemek
    hijau MBG. Mengembalikan (root, parts). parts: mulut, kacamata, lengan_1."""
    bpy.ops.object.empty_add(type="PLAIN_AXES", location=lokasi)
    root = bpy.context.active_object
    root.name = nama
    root.scale = (skala, skala, skala)
    m_navy = mat("Bowo_Navy", WARNA["navy"], 0.3)
    m_hijau = mat("Bowo_Hijau", WARNA["hijau_mbg"], 0.3)
    m_kulit = mat("Kulit", WARNA["kulit"], 0.3)
    m_hitam = mat("Hitam", WARNA["hitam"], 0.25)
    m_putih = mat("Putih", WARNA["putih"], 0.3)
    m_mulut = mat("Mulut", (0.02, 0.02, 0.02, 1.0), 0.3)  # v8: hitam pekat, bukan abu-abu
    # Sepatu + kaki
    for sx in (-1, 1):
        bola(nama + "_Sepatu_%d" % sx, (sx * 0.18, 0.05, 0.06), (0.13, 0.20, 0.07), m_hitam, root)
        silinder(nama + "_Kaki_%d" % sx, (sx * 0.18, 0, 0.28), 0.09, 0.42, m_navy, root)
    # Badan gemuk (jas) + kemeja putih + celemek hijau
    # PERBAIKAN preview v1: kemeja menembus celemek (oval putih) -> kemeja
    # dikecilkan & dimundurkan, celemek dimajukan, teks MBG di depan celemek.
    # v8.2 (perintah Bos "Perbaiki" 17:54 WIB): celemek DIPERSempit supaya
    # jas navy + kemeja putih terlihat dari depan (dulu celemek menutupi
    # hampir seluruh badan seperti papan iklan); kemeja dimajukan supaya
    # putihnya terlihat di atas celemek; teks MBG diperkecil menyesuaikan.
    badan = bola(nama + "_Badan", (0, 0, 0.95), (0.55, 0.42, 0.55), m_navy, root)
    bola(nama + "_Kemeja", (0, 0.40, 1.12), (0.26, 0.06, 0.30), m_putih, root)
    kubus(nama + "_Celemek", (0, 0.43, 0.98), (0.46, 0.06, 0.58), m_hijau, root)
    for sx in (-1, 1):
        kubus(nama + "_Tali_%d" % sx, (sx * 0.15, 0.43, 1.30), (0.07, 0.05, 0.18), m_hijau, root)
    teks(nama + "_TulisanMBG", "MBG", (0, 0.47, 1.05), 0.20, m_putih, root,
         rot=(1.5708, 0, 3.14159))  # teruji: rot ini MBG terbaca benar
    # Lengan + tangan (tangan anak dari lengan supaya ikut saat lengan diangkat)
    for sx in (-1, 1):
        lengan = silinder(nama + "_Lengan_%d" % sx, (sx * 0.55, 0.05, 0.95), 0.11, 0.55, m_navy, root)
        bola(nama + "_Tangan_%d" % sx, (sx * 0.03, 0, -0.33), (0.11, 0.11, 0.11), m_kulit, lengan)
    # Kepala besar + rambut klimis
    bola(nama + "_Kepala", (0, 0, 1.62), (0.42, 0.38, 0.40), m_kulit, root)
    bola(nama + "_Rambut", (0, -0.06, 1.86), (0.40, 0.36, 0.16), m_hitam, root)
    # Kacamata bulat (2 torus + jembatan) — v8.2: batang DITIPISKAN
    # (minor 0.018 -> 0.012, jembatan 0.03 -> 0.02) supaya mata terlihat.
    # Mata: bola putih (sklera) + pupil hitam di depan (v8.2: dulu mata
    # hitam saja di dalam cincin hitam sehingga tidak terlihat sama sekali).
    for sx in (-1, 1):
        torus(nama + "_Kacamata_%d" % sx, (sx * 0.16, 0.38, 1.66), 0.11, 0.012, m_hitam, root)
        bola(nama + "_Mata_%d" % sx, (sx * 0.16, 0.385, 1.66), (0.055, 0.03, 0.06), m_putih, root)
        bola(nama + "_Pupil_%d" % sx, (sx * 0.16, 0.405, 1.66), (0.028, 0.02, 0.03), m_hitam, root)
        kubus(nama + "_Alis_%d" % sx, (sx * 0.16, 0.39, 1.80), (0.14, 0.03, 0.035), m_hitam, root)
    kubus(nama + "_JembatanKacamata", (0, 0.38, 1.66), (0.10, 0.02, 0.02), m_hitam, root)
    # Hidung + mulut SENYUM (v8.2: dulu bola oval hitam seperti "O" kaget)
    bola(nama + "_Hidung", (0, 0.40, 1.56), (0.06, 0.05, 0.06), m_kulit, root)
    mulut = senyum(nama + "_Mulut", (0, 0.40, 1.45), lebar=0.09, dalam=0.035,
                   bahan=m_hitam, induk=root)
    # Telinga (v8.1, 2 Des 2026: CHARACTER-SHEET mewajibkan wajah lengkap
    # 2 mata + 1 hidung + 2 telinga; model v8 belum punya telinga sama sekali)
    for sx in (-1, 1):
        bola(nama + "_Telinga_%d" % sx, (sx * 0.40, 0, 1.62), (0.05, 0.04, 0.09), m_kulit, root)
    # Topi koki (disembunyikan default, bisa dimunculkan di adegan dapur)
    topi = silinder(nama + "_TopiKoki", (0, 0, 2.02), 0.30, 0.18, m_putih, root)
    bola(nama + "_TopiKokiAtas", (0, 0, 2.14), (0.30, 0.30, 0.14), m_putih, root)
    topi.hide_render = True
    bpy.data.objects[nama + "_TopiKokiAtas"].hide_render = True
    parts = {"badan": badan, "mulut": mulut, "root": root,
             "lengan_1": bpy.data.objects[nama + "_Lengan_1"],
             "lengan_m1": bpy.data.objects[nama + "_Lengan_-1"],
             "topi": topi}
    return root, parts


def make_tono(nama, lokasi, skala=1.0):
    """Tono: kurus, tinggi, topi merah-putih miring, kaos garis, celemek
    krem kebesaran. Mengembalikan (root, parts)."""
    bpy.ops.object.empty_add(type="PLAIN_AXES", location=lokasi)
    root = bpy.context.active_object
    root.name = nama
    root.scale = (skala, skala, skala)
    m_merah = mat("Tono_Merah", WARNA["merah"], 0.3)
    m_putih = mat("Putih", WARNA["putih"], 0.3)
    m_krem = mat("Tono_Krem", WARNA["krem"], 0.35)
    m_kulit = mat("Kulit", WARNA["kulit"], 0.3)
    m_hitam = mat("Hitam", WARNA["hitam"], 0.25)
    m_abu = mat("Abu_Gelap", WARNA["abu_gelap"], 0.4)
    m_cokelat = mat("Cokelat", WARNA["cokelat"], 0.45)
    m_mulut = mat("Mulut", (0.02, 0.02, 0.02, 1.0), 0.3)
    # Sandal + kaki kurus
    for sx in (-1, 1):
        kubus(nama + "_Sandal_%d" % sx, (sx * 0.13, 0.05, 0.03), (0.16, 0.30, 0.05), m_cokelat, root)
        silinder(nama + "_Kaki_%d" % sx, (sx * 0.13, 0, 0.30), 0.06, 0.55, m_abu, root)
    # Badan kurus (kaos garis: putih + 3 cincin merah)
    badan = bola(nama + "_Badan", (0, 0, 1.00), (0.30, 0.23, 0.42), m_putih, root)
    for i, z in enumerate([0.82, 1.00, 1.18]):
        t = torus(nama + "_Garis_%d" % i, (0, 0, z), 0.28, 0.035, m_merah, root)
        t.rotation_euler = (0, 0, 0)
    # Celemek krem kebesaran (sampai lutut)
    kubus(nama + "_Celemek", (0, 0.26, 0.85), (0.50, 0.06, 0.90), m_krem, root)
    # Lengan kurus + tangan (tangan anak dari lengan supaya ikut saat lengan diangkat)
    for sx in (-1, 1):
        lengan = silinder(nama + "_Lengan_%d" % sx, (sx * 0.32, 0.05, 1.00), 0.06, 0.50, m_kulit, root)
        bola(nama + "_Tangan_%d" % sx, (sx * 0.01, 0, -0.28), (0.07, 0.07, 0.07), m_kulit, lengan)
    # Kepala + rambut berantakan
    bola(nama + "_Kepala", (0, 0, 1.55), (0.32, 0.29, 0.32), m_kulit, root)
    for dx, dz in [(-0.18, 1.78), (0.18, 1.78), (0, 1.82), (-0.28, 1.62), (0.28, 1.62)]:
        bola(nama + "_Rambut_%d_%d" % (int(dx * 100), int(dz * 100)), (dx, -0.05, dz),
             (0.08, 0.07, 0.09), m_hitam, root)
    # Mata setengah mengantuk (pipih) + alis turun
    for sx in (-1, 1):
        bola(nama + "_Mata_%d" % sx, (sx * 0.12, 0.28, 1.58), (0.045, 0.025, 0.035), m_hitam, root)
        kubus(nama + "_Alis_%d" % sx, (sx * 0.12, 0.29, 1.68), (0.11, 0.02, 0.025), m_hitam, root)
    bola(nama + "_Hidung", (0, 0.30, 1.50), (0.045, 0.04, 0.045), m_kulit, root)
    mulut = bola(nama + "_Mulut", (0, 0.30, 1.42), (0.08, 0.02, 0.03), m_mulut, root)
    # Telinga (v8.1, 2 Des 2026: CHARACTER-SHEET mewajibkan wajah lengkap)
    for sx in (-1, 1):
        bola(nama + "_Telinga_%d" % sx, (sx * 0.30, 0, 1.55), (0.045, 0.035, 0.08), m_kulit, root)
    # Topi merah-putih (miring)
    topi = silinder(nama + "_Topi", (0, 0, 1.84), 0.33, 0.12, m_merah, root)
    topi.rotation_euler = (0.08, 0, 0.15)
    pita = silinder(nama + "_TopiPita", (0, 0, 1.79), 0.335, 0.05, m_putih, root)
    pita.rotation_euler = (0.08, 0, 0.15)
    kubus(nama + "_TopiLidah", (0, 0.32, 1.80), (0.40, 0.22, 0.03), m_merah, root)
    bpy.data.objects[nama + "_TopiLidah"].rotation_euler = (0.08, 0, 0.15)
    parts = {"badan": badan, "mulut": mulut, "root": root,
             "lengan_1": bpy.data.objects[nama + "_Lengan_1"],
             "lengan_m1": bpy.data.objects[nama + "_Lengan_-1"],
             "kepala": bpy.data.objects[nama + "_Kepala"]}
    return root, parts


def make_ayam(nama, lokasi, skala=1.0):
    """Ayam putih sederhana: badan + kepala + paruh + jengger + ekor.
    Satu bentuk dipakai ulang (50 ekor = 50 instance root)."""
    bpy.ops.object.empty_add(type="PLAIN_AXES", location=lokasi)
    root = bpy.context.active_object
    root.name = nama
    root.scale = (skala, skala, skala)
    m_putih = mat("Ayam_Putih", WARNA["putih"], 0.3)
    m_oranye = mat("Ayam_Paruh", WARNA["oranye"], 0.3)
    m_merah = mat("Tono_Merah", WARNA["merah"], 0.3)
    m_hitam = mat("Hitam", WARNA["hitam"], 0.25)
    badan = bola(nama + "_Badan", (0, 0, 0.28), (0.30, 0.25, 0.27), m_putih, root)
    bola(nama + "_Kepala", (0, 0.18, 0.55), (0.16, 0.15, 0.16), m_putih, root)
    # Paruh oranye (kerucut menghadap +Y)
    paruh = bpy.ops.mesh.primitive_cone_add(vertices=16, radius1=0.07, radius2=0.01,
                                            depth=0.16, location=(0, 0.36, 0.53))
    p = bpy.context.active_object
    p.name = nama + "_Paruh"
    p.rotation_euler = (1.5708, 0, 0)
    p.data.materials.append(m_oranye)
    _smooth(p)
    p.parent = root
    # Jengger merah (3 bola kecil)
    for i, dx in enumerate([-0.07, 0, 0.07]):
        bola(nama + "_Jengger_%d" % i, (dx, 0.18, 0.70), (0.045, 0.04, 0.06), m_merah, root)
    for sx in (-1, 1):
        bola(nama + "_Mata_%d" % sx, (sx * 0.07, 0.30, 0.58), (0.025, 0.015, 0.025), m_hitam, root)
        bola(nama + "_Sayap_%d" % sx, (sx * 0.28, 0, 0.30), (0.06, 0.16, 0.14), m_putih, root)
        silinder(nama + "_Kaki_%d" % sx, (sx * 0.10, 0, 0.08), 0.02, 0.16, m_oranye, root)
    # Ekor: 3 kerucut pipih ke atas-belakang
    for i, dx in enumerate([-0.10, 0, 0.10]):
        e = kerucut(nama + "_Ekor_%d" % i, (dx, -0.26, 0.42), 0.08, 0.30, m_putih, root)
        e.rotation_euler = (-0.6, 0, 0)
    return root, {"badan": badan, "root": root}


def make_tempe(nama, lokasi, skala=1.0):
    """Balok tempe: kotak krem kecokelatan (diperbesar: render v1 tipis/pucat)."""
    bpy.ops.object.empty_add(type="PLAIN_AXES", location=lokasi)
    root = bpy.context.active_object
    root.name = nama
    root.scale = (skala, skala, skala)
    kubus(nama + "_Balok", (0, 0, 0.15), (0.70, 0.45, 0.35), mat("Tempe", WARNA["tempe"], 0.45), root)
    return root


def make_dapur(nama="Dapur"):
    """Set dapur MBG: dinding putih, meja baja + kompor, panci besar,
    papan menu hijau, karung beras, kandang ayam (pintu terbuka), meja tempe."""
    bpy.ops.object.empty_add(type="PLAIN_AXES", location=(0, 0, 0))
    root = bpy.context.active_object
    root.name = nama
    m_putih = mat("Dapur_Putih", WARNA["putih"], 0.45)
    m_baja = mat("Baja", WARNA["abu_baja"], 0.25)
    m_gelap = mat("Abu_Gelap", WARNA["abu_gelap"], 0.4)
    m_papan = mat("Papan_Hijau", WARNA["hijau_papan"], 0.4)
    m_krem = mat("Karung", (0.72, 0.60, 0.40, 1.0), 0.55)
    # Dinding belakang + samping
    kubus(nama + "_Dinding", (0, 3.0, 1.6), (9.0, 0.2, 3.2), m_putih, root)
    kubus(nama + "_DindingKiri", (-4.5, 0, 1.6), (0.2, 7.0, 3.2), m_putih, root)
    # Meja baja + kompor + panci besar
    kubus(nama + "_Meja", (0, 1.8, 0.45), (3.6, 1.0, 0.9), m_baja, root)
    kubus(nama + "_Kompor", (-0.8, 1.8, 0.95), (1.2, 0.8, 0.10), m_gelap, root)
    for sx in (-1, 1):
        silinder(nama + "_Tungku_%d" % sx, (-0.8 + sx * 0.3, 1.8, 1.02), 0.14, 0.04, m_gelap, root)
    silinder(nama + "_Panci", (0.9, 1.8, 1.25), 0.50, 0.60, m_baja, root)
    silinder(nama + "_PanciTutup", (0.9, 1.8, 1.58), 0.52, 0.06, m_gelap, root)
    # Papan menu hijau + tulisan — v8.2 (perintah Bos "Perbaiki" 17:54 WIB):
    # papan + teks DINAIKKAN 0.25 supaya tidak tertutup kepala Bowo
    # (dulu "MENU" terbaca "MEN U" karena garis pandang kamera ke teks
    # melewati tepat puncak kepala di z~2.01).
    kubus(nama + "_PapanMenu", (0, 2.88, 2.35), (2.0, 0.08, 1.2), m_papan, root)
    teks(nama + "_TeksMenu", "MENU", (0, 2.83, 2.60), 0.28, m_putih, root)
    teks(nama + "_TeksAyam", "AYAM GORENG", (0, 2.83, 2.20), 0.16, m_putih, root)
    # Karung beras — v8.2: DIPERKECIL + DIGELAPKAN + dipindah ke lantai
    # (dulu bola pucat besar di dekat meja, terlihat seperti melayang)
    bola(nama + "_KarungBeras", (-1.0, 1.0, 0.20), (0.30, 0.28, 0.20),
         mat("Karung_Gelap", (0.45, 0.35, 0.20, 1.0), 0.6), root)
    # Kandang ayam (pintu terbuka 70 derajat)
    kubus(nama + "_Kandang", (2.6, 2.2, 0.6), (1.6, 1.2, 1.2), mat("Kandang_Kayu", WARNA["cokelat"], 0.5), root)
    for i in range(5):
        silinder(nama + "_Jeruji_%d" % i, (1.9 + i * 0.35, 1.62, 0.6), 0.025, 1.1,
                 mat("Jeruji", WARNA["abu_gelap"], 0.4), root)
    pintu = kubus(nama + "_PintuKandang", (1.85, 1.55, 0.6), (0.7, 0.05, 1.1),
                  mat("Kandang_Kayu", WARNA["cokelat"], 0.5), root)
    pintu.rotation_euler = (0, 0, 1.2)
    # Meja kecil + tempe
    kubus(nama + "_MejaTempe", (1.6, 0.2, 0.45), (1.0, 0.7, 0.08), mat("Meja_Kayu", WARNA["cokelat"], 0.45), root)
    for dx, dy in [(-0.4, -0.25), (0.4, -0.25), (-0.4, 0.25), (0.4, 0.25)]:
        silinder(nama + "_MejaTempeKaki_%d_%d" % (int(dx * 10), int(dy * 10)),
                 (1.6 + dx, 0.2 + dy, 0.22), 0.04, 0.45,
                 mat("Meja_Kayu", WARNA["cokelat"], 0.45), root)
    return root


def arahkan_kamera_ke(cam, target):
    d = Vector(target) - cam.location
    cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
