# Buat scene dasar Bendungan + PLTA (Tiga Ngarai, skala 1:10) — UJI, bukan final.
# Satu set: lembah + bendungan + waduk + powerhouse + potongan melintang (slice).
# Referensi: skill bendungan-plta §3 (daftar prop) + animasi-turbin.py (pola).
# Output: bendungan-plta-mesin.blend
# Jalankan: ~/workspace/tools/blender-4.0.2-linux-x64/blender -b --factory-startup --python-exit-code 1 -P buat-scene-bendungan.py
import bpy, math, os
from math import radians

PROJ = "/home/hatch/workspace/antigravity-projects/motion-grafis-3d/blender"
OUT = PROJ + "/bendungan-plta-mesin.blend"

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.render.engine = 'BLENDER_EEVEE'
scene.render.resolution_x = 720
scene.render.resolution_y = 1280
scene.render.resolution_percentage = 100
scene.render.fps = 12
scene.frame_start, scene.frame_end = 1, 720
scene.render.image_settings.file_format = 'PNG'
scene.eevee.taa_render_samples = 16

# ---------- world + lampu ----------
world = bpy.data.worlds.new("Langit")
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (0.55, 0.75, 1.0, 1.0)
world.node_tree.nodes["Background"].inputs[1].default_value = 1.0
scene.world = world

sun_data = bpy.data.lights.new("Matahari", 'SUN')
sun_data.energy = 3.0
sun = bpy.data.objects.new("Matahari", sun_data)
scene.collection.objects.link(sun)
sun.rotation_euler = (radians(50), 0, radians(30))
fill_data = bpy.data.lights.new("Fill", 'AREA')
fill_data.energy = 800
fill_data.shape = 'DISK'
fill_data.size = 40
fill = bpy.data.objects.new("Fill", fill_data)
scene.collection.objects.link(fill)
fill.location = (-60, -120, 60)
fill.rotation_euler = (radians(60), 0, radians(20))

# ---------- helpers ----------
def mat_simple(name, color, rough=0.6, emission=0.0, alpha=1.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Roughness"].default_value = rough
    if emission > 0:
        bsdf.inputs["Emission Color"].default_value = (*color, 1.0)
        bsdf.inputs["Emission Strength"].default_value = emission
    if alpha < 1.0:
        bsdf.inputs["Alpha"].default_value = alpha
        m.blend_method = 'BLEND'
    return m

MAT_BETON = mat_simple("Beton", (0.62, 0.62, 0.60), 0.85)
MAT_BETON_GELAP = mat_simple("BetonGelap", (0.45, 0.45, 0.43), 0.9)
MAT_BAJA = mat_simple("Baja", (0.35, 0.38, 0.42), 0.35, 0.0)
MAT_BAJA_GELAP = mat_simple("BajaGelap", (0.22, 0.23, 0.26), 0.4)
MAT_AIR = mat_simple("Air", (0.15, 0.45, 0.75), 0.15, 0.0, 0.75)
MAT_AIR_DALAM = mat_simple("AirDalam", (0.08, 0.30, 0.60), 0.2, 0.0, 0.9)
MAT_TANAH = mat_simple("Tanah", (0.45, 0.55, 0.30), 0.95)
MAT_BUKIT = mat_simple("Bukit", (0.30, 0.45, 0.25), 0.95)
MAT_POHON = mat_simple("Pohon", (0.15, 0.40, 0.15), 0.9)
MAT_BATANG = mat_simple("Batang", (0.45, 0.30, 0.15), 0.9)
MAT_PUTIH = mat_simple("Putih", (0.95, 0.95, 0.93), 0.6)
MAT_MERAH = mat_simple("Merah", (0.70, 0.05, 0.05), 0.5, 0.2)
MAT_KUNING = mat_simple("Kuning", (0.95, 0.80, 0.10), 0.5, 0.4)
MAT_CYAN = mat_simple("Cyan", (0.05, 0.80, 1.0), 0.4, 0.5)
MAT_KULIT = mat_simple("Kulit", (0.85, 0.65, 0.48), 0.7)
MAT_HITAM = mat_simple("Hitam", (0.08, 0.08, 0.08), 0.7)
MAT_SARUNG = mat_simple("SarungCokelat", (0.45, 0.28, 0.12), 0.8)
MAT_BUSA = mat_simple("Busa", (0.95, 0.98, 1.0), 0.4)
MAT_KAYU = mat_simple("Kayu", (0.55, 0.38, 0.18), 0.85)
MAT_LAMPU = mat_simple("Lampu", (1.0, 0.85, 0.30), 0.4, 0.0)  # emisi dianimasikan
MAT_KACA = mat_simple("Kaca", (0.40, 0.65, 0.85), 0.1, 0.0, 0.6)

def add_box(name, loc, dims, mat):
    bpy.ops.mesh.primitive_cube_add(location=loc)
    o = bpy.context.active_object
    o.name = name
    o.dimensions = dims
    if mat:
        o.data.materials.append(mat)
    return o

def add_cyl(name, loc, radius, depth, mat, vertices=24, rot=None):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=depth, location=loc)
    o = bpy.context.active_object
    o.name = name
    if rot:
        o.rotation_euler = rot
    if mat:
        o.data.materials.append(mat)
    return o

def add_sphere(name, loc, radius, mat, scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=radius, location=loc)
    o = bpy.context.active_object
    o.name = name
    o.scale = scale
    if mat:
        o.data.materials.append(mat)
    return o

def add_cone(name, loc, r1, r2, depth, mat, rot=None):
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=r1, radius2=r2, depth=depth, location=loc)
    o = bpy.context.active_object
    o.name = name
    if rot:
        o.rotation_euler = rot
    if mat:
        o.data.materials.append(mat)
    return o

# ---------- tanah + sungai + kota di hilir (tanggul di atas sungai) ----------
add_box("Tanah", (0, 0, -1), (340, 260, 2), MAT_TANAH)
add_box("SungaiHilir", (0, -70, 0.4), (300, 110, 0.8), MAT_AIR_DALAM)
# "satu retak = satu kota": kota di hilir, di tanggul y -15..-55 (tidak di sungai)
add_box("DaratanKota", (0, -35, 0.5), (160, 40, 1.0), MAT_TANAH)
MAT_KOTA = [mat_simple("KotaPutih", (0.92, 0.88, 0.80), 0.9),
            mat_simple("KotaKrem", (0.85, 0.72, 0.55), 0.9),
            mat_simple("KotaBata", (0.75, 0.45, 0.30), 0.9),
            mat_simple("KotaBiru", (0.55, 0.65, 0.75), 0.9)]
for i, (x, y, w, d, h) in enumerate([(-70, -30, 7, 6, 5), (-46, -30, 6, 7, 8), (-22, -30, 5, 6, 4),
                                     (26, -30, 7, 6, 6), (50, -30, 6, 5, 4), (70, -30, 5, 6, 7),
                                     (-70, -48, 8, 7, 9), (-46, -48, 6, 6, 5), (-22, -48, 7, 6, 8),
                                     (2, -48, 6, 7, 4), (26, -48, 5, 6, 6), (50, -48, 7, 7, 9),
                                     (70, -48, 6, 5, 5)]):
    add_box("Kota_%02d" % i, (x, y, 1.0 + h / 2), (w, d, h), MAT_KOTA[i % 4])
# klaster kota di kaki bendungan (khusus shot retak L02/L09: retak di atas, rumah di bawah)
for i, (x, y, w, d, h) in enumerate([(-45, -21, 6, 6, 9), (-35, -24, 7, 6, 12),
                                     (-25, -21, 6, 6, 8), (-35, -30, 6, 6, 6)]):
    add_box("KotaC_%d" % i, (x, y, 1.0 + h / 2), (w, d, h), MAT_KOTA[(i + 1) % 4])
# pohon besar di tanggul kota (bukan di sungai)
for i, (x, y) in enumerate([(-78, -40), (78, -40)]):
    add_cyl("PohonBesarBatang_%d" % i, (x, y, 3.0), 0.8, 4, MAT_BATANG, vertices=8)
    add_cone("PohonBesar_%d" % i, (x, y, 11), 5.0, 1.0, 12, MAT_POHON)
add_box("BukitKiri", (-185, 110, 10), (50, 70, 34), MAT_BUKIT)
add_box("BukitKanan", (185, 110, 10), (50, 70, 34), MAT_BUKIT)
# pohon: di atas bukit (alas z=27) + di darat hilir (alas z=0); JANGAN di sungai
# bukit di y 75..145 supaya tidak menutup jalur kamera cutaway (y 0..35)
for i, (x, y, zb) in enumerate([(-178, 125, 27), (-172, 95, 27), (-185, 140, 27),
                                (178, 125, 27), (172, 95, 27), (185, 140, 27),
                                (-80, -135, 0), (80, -135, 0)]):
    add_cyl("PohonBatang_%02d" % i, (x, y, zb + 2), 0.5, 4, MAT_BATANG, vertices=8)
    add_cone("Pohon_%02d" % i, (x, y, zb + 6.5), 3.2, 0.6, 7, MAT_POHON)

# ---------- dinding bendungan (prisma trapesium, profil YZ, X -117..117) ----------
# profil: (-5.75,0) (5.75,0) (5.75,18.1) (1.75,18.1)  [y,z]
prof = [(-5.75, 0), (5.75, 0), (5.75, 18.1), (1.75, 18.1)]
verts = [(x, y, z) for x in (-117, 117) for (y, z) in prof]
faces = [(0, 1, 2, 3), (7, 6, 5, 4),  # ujung X
         (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]  # bawah, hulu, puncak, hilir
mesh = bpy.data.meshes.new("DindingBendungan")
mesh.from_pydata(verts, [], faces)
mesh.update()
dam = bpy.data.objects.new("DindingBendungan", mesh)
scene.collection.objects.link(dam)
mesh.materials.append(MAT_BETON)
add_box("JalanPuncak", (0, 3.75, 18.3), (234, 4, 0.5), MAT_BETON_GELAP)
# pagar pengaman tepi hulu puncak + 2 lis horizontal di muka hilir (pecah bidang abu-abu)
for x in range(-114, 115, 12):
    add_box("Pagar_%d" % (x + 114), (x, 5.5, 19.0), (0.2, 0.2, 1.0), MAT_BAJA_GELAP)
add_box("PagarRel", (0, 5.5, 19.5), (234, 0.2, 0.2), MAT_BAJA_GELAP)
for z in (6, 12):
    yf = -5.75 + (z / 18.1) * 7.5 - 0.2
    for cx in (-67.5, 67.5):  # dua segmen, hindari chute pelimpah x -18..18
        led = add_box("LisMuka_%d_%d" % (z, int(cx)), (cx, yf, z), (99, 0.4, 0.6), MAT_BETON_GELAP)
        led.rotation_euler = (radians(22.5), 0, 0)

# ---------- waduk (air hulu, y +6..120) ----------
add_box("AirWadukDalam", (0, 63, 7), (234, 114, 14), MAT_AIR_DALAM)
waduk = add_box("AirWaduk", (0, 63, 15.0), (234, 114, 0.6), MAT_AIR)
# perahu kecil di waduk
add_box("Perahu", (-70, 50, 15.6), (8, 3, 1.2), MAT_KAYU)
add_box("PerahuAtap", (-70, 50, 16.6), (5, 2.4, 1.0), MAT_PUTIH)
add_box("Perahu2", (20, 90, 15.6), (8, 3, 1.2), MAT_KAYU)
add_box("Perahu2Atap", (20, 90, 16.6), (5, 2.4, 1.0), MAT_PUTIH)
add_box("Perahu3", (80, 30, 15.6), (7, 2.6, 1.0), MAT_KAYU)

# ---------- pelimpah (tengah, x -15..15): chute miring menempel muka hilir + 3 pintu + kolam peredam ----------
chute = add_box("PelimpahChute", (0, -2, 9), (30, 1.2, 20), MAT_BETON_GELAP)
chute.rotation_euler = (radians(-22.5), 0, 0)
for i, x in enumerate((-10, 0, 10)):
    add_box("PintuPelimpah_%d" % i, (x, 2.5, 14), (9, 1.2, 9), MAT_BAJA)
add_box("KolamPeredam", (0, -20, 0.8), (36, 12, 1.6), MAT_BETON_GELAP)
add_box("AirKolam", (0, -20, 1.8), (34, 10, 0.6), MAT_AIR)
for i, (x, y) in enumerate([(-12, -18), (-6, -22), (0, -17), (6, -22), (12, -18), (-9, -20), (9, -20)]):
    add_sphere("Busa_%02d" % i, (x, y, 2.4), 1.1, MAT_BUSA)
# semburan air pelimpah (tampak saat pintu dibuka)
for i, x in enumerate((-10, 0, 10)):
    j = add_box("JetPelimpah_%d" % i, (x, -9, 9), (7, 1.0, 12), MAT_AIR)
    j.rotation_euler = (radians(50), 0, 0)

# ---------- powerhouse (hilir kanan) + lampu + transmisi ----------
add_box("Powerhouse", (65, -17, 3.5), (50, 14, 7), MAT_BAJA_GELAP)
add_box("PowerhouseAtap", (65, -17, 7.4), (52, 15, 0.8), MAT_BETON_GELAP)
for i in range(8):
    add_box("JendelaPower_%d" % i, (45 + i * 6, -24.2, 4), (4, 0.4, 3), MAT_KACA)
for i in range(8):
    add_sphere("LampuPower_%d" % i, (45 + i * 6, -17, 8.2), 0.9, MAT_LAMPU)
for j, y in enumerate((-45, -70, -95)):
    add_cyl("TiangListrik_%d" % j, (95, y, 7), 0.5, 14, MAT_BAJA, vertices=8)
    add_box("TiangPalang_%d" % j, (95, y, 12), (10, 0.5, 0.5), MAT_BAJA)

# ---------- POTONGAN MELINTANG (slice) di x 150..156 ----------
# dinding slice: prisma trapesium SEJATI (profil sama dengan dinding bendungan)
prof_s = [(-5.75, 0), (5.75, 0), (5.75, 18.1), (1.75, 18.1)]
verts_s = [(x, y, z) for x in (150, 156) for (y, z) in prof_s]
faces_s = [(0, 1, 2, 3), (7, 6, 5, 4),
           (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]
mesh_s = bpy.data.meshes.new("SliceDinding")
mesh_s.from_pydata(verts_s, [], faces_s)
mesh_s.update()
sl = bpy.data.objects.new("SliceDinding", mesh_s)
scene.collection.objects.link(sl)
mesh_s.materials.append(MAT_BETON)
# interior di muka slice (x ~156-159): penstock miring, spiral, runner, generator
# runner + poros + generator digeser +X (ke arah kamera) supaya tidak tertutup spiral case
pen = add_cyl("Penstock", (157, 2, 9), 1.4, 16, MAT_BAJA, rot=(radians(55), 0, 0))
add_cyl("SpiralCase", (156.5, -6, 3.2), 2.6, 2.2, MAT_BAJA, rot=(radians(90), 0, 0))
runner = add_cyl("RunnerFrancis", (158.5, -6, 3.2), 1.8, 1.0, MAT_BAJA_GELAP, rot=(0, 0, 0))
for i in range(6):
    a = radians(i * 60)
    b = add_box("RunnerSudu_%d" % i, (158.5 + 1.8 * math.cos(a), -6 + 1.8 * math.sin(a), 3.2),
                (1.6, 0.5, 0.9), MAT_BAJA)
    b.rotation_euler = (0, 0, a)
add_cyl("PorosTurbin", (158.5, -6, 6.5), 0.6, 6, MAT_BAJA)
add_cyl("Generator", (158.5, -6, 11), 2.2, 5, MAT_BAJA_GELAP)
add_box("DraftTube", (158.5, -12, 1.2), (3, 10, 1.6), MAT_BETON_GELAP)
# penggaris ukur di slice (L5): batang 115 m (dasar) + 40 m (puncak)
add_box("MistarDasar", (153, 0, 0.4), (6.5, 11.5, 0.5), MAT_KUNING)
add_box("MistarPuncak", (153, 3.75, 18.6), (6.5, 4.0, 0.5), MAT_KUNING)
# segitiga merah overlay (L6): 3 batang membentuk segitiga profil
tri1 = add_box("SegitigaA", (157, 0, 9), (0.5, 11.5, 18.2), MAT_MERAH)
tri2 = add_box("SegitigaB", (157, 0, 0.5), (0.5, 11.5, 0.8), MAT_MERAH)
tri3 = add_box("SegitigaC", (157, -2, 9), (0.5, 1.0, 18.8), MAT_MERAH)
tri3.rotation_euler = (radians(17.6), 0, 0)
# panah L7: biru dorong air (horizontal), abu-abu berat (vertikal)
add_cyl("PanahAir", (157, 30, 12), 0.7, 14, MAT_CYAN, rot=(radians(90), 0, 0))
add_cone("PanahAirKepala", (157, 22, 12), 2.0, 0.0, 4, MAT_CYAN, rot=(radians(-90), 0, 0))
add_cyl("PanahBerat", (157, 0, 26), 0.7, 12, MAT_BAJA_GELAP)
add_cone("PanahBeratKepala", (157, 0, 19.5), 2.0, 0.0, 4, MAT_BAJA_GELAP, rot=(radians(180), 0, 0))

# ---------- banjir (L8): gelombang TINGGI + batang kayu BESAR, posisi awal di hulu jauh ----------
add_box("GelombangBanjir", (0, 95, 18), (180, 20, 12), MAT_AIR)
for i, x in enumerate((-50, 0, 50)):
    lg = add_cyl("BatangBanjir_%d" % i, (x, 95, 20.5), 2.0, 14, MAT_KAYU, rot=(0, radians(90), 0))

# ---------- retak merah (L2, L9) MENEMPEL di muka hilir — zigzag BERKESINAMBUNGAN ----------
# muka hilir: y_face(z) = -5.75 + (z/18.1)*7.5 ; kemiringan 22.5 derajat dari vertikal
# segmen tumpang tindih supaya terbaca satu retak, bukan 3 kartu lepas
for i, (z, x, rz) in enumerate([(4.5, -33, -25), (8, -30, 20), (11.5, -27, -18)]):
    yf = -5.75 + (z / 18.1) * 7.5 - 0.05
    r = add_box("Retak%s" % chr(65 + i), (x, yf, z), (1.6, 0.3, 5.5), MAT_MERAH)
    r.rotation_euler = (radians(22.5), 0, radians(rz))

# ---------- Ustadz sederhana (stand-in uji; final pakai ustadz-karakter.blend) ----------
# posisi di puncak bendungan x=-40, y=3.75, z=18.55
add_cyl("Ustadz_Sarung", (-40, 3.75, 19.1), 0.55, 1.1, MAT_SARUNG, vertices=16)
add_cyl("Ustadz_Koko", (-40, 3.75, 20.2), 0.5, 1.0, MAT_PUTIH, vertices=16)
kepala_u = add_sphere("Ustadz_Kepala", (-40, 3.75, 21.1), 0.35, MAT_KULIT)
peci_u = add_cyl("Ustadz_Peci", (-40, 3.75, 21.45), 0.36, 0.18, MAT_HITAM, vertices=16)
jenggot_u = add_box("Ustadz_Jenggot", (-40, 3.62, 20.78), (0.36, 0.12, 0.3), MAT_HITAM)
mata_l = add_sphere("Ustadz_MataKiri", (-40.15, 3.40, 21.2), 0.06, MAT_HITAM)
mata_r = add_sphere("Ustadz_MataKanan", (-39.85, 3.40, 21.2), 0.06, MAT_HITAM)
# peci + jenggot + mata ikut kepala saat menoleh (sebelumnya diam di tempat)
for ch in (peci_u, jenggot_u, mata_l, mata_r):
    ch.parent = kepala_u
    ch.matrix_parent_inverse = kepala_u.matrix_world.inverted()
# lengan: empty poros bahu + kotak lengan (diputar di script animasi)
for side, x in (("Kanan", -40.55), ("Kiri", -39.45)):
    e = bpy.data.objects.new("Ustadz_Bahu%s" % side, None)
    scene.collection.objects.link(e)
    e.location = (x, 3.75, 20.55)
    arm = add_box("Ustadz_Lengan%s" % side, (x, 3.75, 20.1), (0.18, 0.18, 0.9), MAT_PUTIH)
    arm.parent = e
    arm.location = (0, 0, -0.45)

# ---------- awan kartun ----------
for i, (x, y, z) in enumerate([(-90, 40, 55), (40, 80, 65), (110, -20, 60), (-20, -60, 70), (150, 60, 58),
                               (-150, 0, 60), (60, 120, 70)]):
    add_sphere("Awan_%d" % i, (x, y, z), 6, MAT_BUSA, scale=(2.2, 1.2, 0.7))

# ---------- kamera dasar (posisi diatur di script animasi) ----------
def make_cam(name, loc):
    cd = bpy.data.cameras.new(name)
    cd.lens = 35
    cd.sensor_fit = 'VERTICAL'
    cd.clip_end = 3000
    co = bpy.data.objects.new(name, cd)
    scene.collection.objects.link(co)
    co.location = loc
    return co

make_cam("Cam_Wide", (-95, -125, 32))
make_cam("Cam_Cutaway", (205, 35, 24))
make_cam("Cam_Turbine", (178, 14, 24))
make_cam("Cam_Spillway", (-35, -95, 32))
make_cam("Cam_Power", (15, -80, 25))
make_cam("Cam_Ustadz", (-58, -18, 26))
make_cam("Cam_Crack", (-48, -38, 18))  # close-up retak + kota di hilir (L02, L09)
scene.camera = bpy.data.objects["Cam_Wide"]

bpy.ops.wm.save_as_mainfile(filepath=OUT)
print("SAVED", OUT)
print("Objek:", len(bpy.data.objects), "| Material:", len(bpy.data.materials))
print("Kamera:", [o.name for o in bpy.data.objects if o.type == 'CAMERA'])
