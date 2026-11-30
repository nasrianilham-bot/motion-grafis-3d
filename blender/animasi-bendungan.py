# Animasi 16 baris video Bendungan + PLTA (gaya @bukan.guffro) — UJI v4 + VO v2 HALUS
# Buka bendungan-plta-mesin.blend -> kamera + teks + animasi -> simpan bendungan-plta-animasi.blend
# VO v2: input/vo/narasi-halus.wav (61,81 dtk, fade 120 ms, jeda 0,2 dtk) + narasi-halus-timings.json
# Frame per baris DIHITUNG dari timings asli (bukan tebakan) supaya teks ikut jendela ucapan.
# 61,81 dtk @12fps = 742 frame, 720x1280, Eevee 16 sampel
# Pola dari animasi-turbin.py (terbukti jalan).
import bpy, math, os, json
from math import radians, sin, tan, atan
from mathutils import Vector, Quaternion, Matrix

BLEND_DIR = "/home/hatch/workspace/antigravity-projects/motion-grafis-3d/blender"
VO_DIR = "/home/hatch/workspace/antigravity-projects/motion-grafis-3d/input/vo"
SRC = BLEND_DIR + "/bendungan-plta-mesin.blend"
OUT = BLEND_DIR + "/bendungan-plta-animasi.blend"
FPS = 12

# ---------------- timings VO v2 -> frame per baris ----------------
with open(VO_DIR + "/narasi-halus-timings.json") as f:
    TIM = json.load(f)
LINES_F = {}
for ln in TIM["lines"]:
    lab = ln["label"]  # "L01".."L16"
    LINES_F[lab] = (int(round(ln["start"] * FPS)) + 1, int(round(ln["end"] * FPS)))
TOTAL_S = TIM["total"]
F_START, F_END = 1, int(round(TOTAL_S * FPS))  # 742
print("TIMINGS VO v2:", TOTAL_S, "dtk ->", F_END, "frame")
print("LINES_F:", LINES_F)

def S(line):
    return LINES_F[line][0]

def E(line):
    return LINES_F[line][1]

bpy.ops.wm.open_mainfile(filepath=SRC)
scene = bpy.context.scene
scene.frame_start, scene.frame_end = F_START, F_END
scene.render.fps = FPS
scene.render.engine = 'BLENDER_EEVEE'
scene.render.resolution_x = 720
scene.render.resolution_y = 1280
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = 'PNG'
scene.eevee.taa_render_samples = 16
# bloom: hanya emisi >1.0 (lampu powerhouse 2.5) yang bersinar
scene.eevee.use_bloom = True
scene.eevee.bloom_threshold = 1.0
scene.eevee.bloom_radius = 5.0

# ---------------- helpers (dari animasi-turbin.py) ----------------
def mat_simple(name, color, rough=0.5, emission=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Roughness"].default_value = rough
    if emission > 0:
        bsdf.inputs["Emission Color"].default_value = (*color, 1.0)
        bsdf.inputs["Emission Strength"].default_value = emission
    return m

MAT_TXT_W = mat_simple("TeksPutih", (1, 1, 1), 0.4)
MAT_TXT_C = mat_simple("TeksCyan", (0.05, 0.8, 1.0), 0.4, emission=0.5)
MAT_TXT_B = mat_simple("TeksHitam", (0, 0, 0), 1.0)
MAT_AIR_ALIR = mat_simple("AirAlir", (0.3, 0.65, 1.0), 0.2, 0.3)
MAT_AIR_ALIR.blend_method = 'BLEND'
MAT_AIR_ALIR.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = 0.7
MAT_BAJA = bpy.data.materials.get("BajaGelap")

def load_bold_font():
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"]:
        if os.path.exists(p):
            try:
                f = bpy.data.fonts.load(p)
                print("FONT bold:", p)
                return f
            except Exception as e:
                print("FONT gagal:", p, e)
    print("FONT: pakai default Bfont")
    return None

FONT_BOLD = load_bold_font()

def set_linear(obj, data_path):
    if obj.animation_data and obj.animation_data.action:
        for fc in obj.animation_data.action.fcurves:
            if fc.data_path == data_path:
                for kp in fc.keyframe_points:
                    kp.interpolation = 'LINEAR'

def set_vis(objs, f0, f1):
    for o in objs:
        if f0 > 1:
            o.hide_render = True
            o.keyframe_insert(data_path="hide_render", frame=f0 - 1)
        o.hide_render = False
        o.keyframe_insert(data_path="hide_render", frame=f0)
        o.hide_render = False
        o.keyframe_insert(data_path="hide_render", frame=f1)
        if f1 < F_END:
            o.hide_render = True
            o.keyframe_insert(data_path="hide_render", frame=f1 + 1)

def set_vis_ranges(obj, ranges):
    """Tampilkan obj hanya pada ranges [(f0,f1), ...]."""
    obj.hide_render = True
    obj.keyframe_insert(data_path="hide_render", frame=1)
    for (f0, f1) in ranges:
        obj.hide_render = False
        obj.keyframe_insert(data_path="hide_render", frame=f0)
        obj.hide_render = False
        obj.keyframe_insert(data_path="hide_render", frame=f1)
        if f1 < F_END:
            obj.hide_render = True
            obj.keyframe_insert(data_path="hide_render", frame=f1 + 1)

def add_box(name, loc, dims, mat):
    bpy.ops.mesh.primitive_cube_add(location=loc)
    o = bpy.context.active_object
    o.name = name
    o.dimensions = dims
    if mat:
        o.data.materials.append(mat)
    return o

def add_target(cam, target_loc):
    tgt = bpy.data.objects.new(cam.name + "_Target", None)
    scene.collection.objects.link(tgt)
    tgt.location = target_loc
    tgt.empty_display_type = 'PLAIN_AXES'
    con = cam.constraints.new('TRACK_TO')
    con.target = tgt
    con.track_axis = 'TRACK_NEGATIVE_Z'
    con.up_axis = 'UP_Y'
    return tgt

# ---------------- kamera + target ----------------
cam_wide = bpy.data.objects["Cam_Wide"]
cam_cut = bpy.data.objects["Cam_Cutaway"]
cam_turb = bpy.data.objects["Cam_Turbine"]
cam_spill = bpy.data.objects["Cam_Spillway"]
cam_pow = bpy.data.objects["Cam_Power"]
cam_ust = bpy.data.objects["Cam_Ustadz"]
cam_crack = bpy.data.objects["Cam_Crack"]
cam_wide.data.lens = 28
cam_crack.data.lens = 28  # lensa lebar supaya retak + kota muat satu frame
add_target(cam_wide, (0, 0, 10))
add_target(cam_cut, (154, 0, 9))
add_target(cam_turb, (158, -6, 3.5))
add_target(cam_spill, (0, -12, 8))
add_target(cam_pow, (55, -17, 4))
add_target(cam_ust, (-40, 3.75, 20.5))
add_target(cam_crack, (-28, -3, 8))
cam_wide.location = (-110, -145, 40)
cam_cut.location = (205, 35, 24)
cam_turb.location = (178, 14, 24)
cam_spill.location = (-35, -95, 32)
cam_pow.location = (15, -80, 25)
# Ustadz LEBIH DEKAT (v4): jarak ~11 m, Ustadz ~48% tinggi frame (dulu 29 m, 19%)
cam_ust.location = (-47, -5, 22)
cam_crack.location = (-65, -55, 26)

def set_marker(frame, cam):
    m = scene.timeline_markers.new("K_%d" % frame, frame=frame)
    m.camera = cam

set_marker(1, cam_wide)
set_marker(S("L02"), cam_crack)
set_marker(S("L03"), cam_ust)
set_marker(S("L04"), cam_wide)
set_marker(S("L05"), cam_cut)
set_marker(S("L07"), cam_wide)
set_marker(S("L09"), cam_crack)
set_marker(S("L10"), cam_spill)
set_marker(S("L11"), cam_cut)
set_marker(S("L12"), cam_turb)
set_marker(S("L13"), cam_pow)
set_marker(S("L14"), cam_wide)
set_marker(S("L15"), cam_ust)

# dolly-in Wide L01 + dolly-out L14
cam_wide.keyframe_insert(data_path="location", frame=1)
cam_wide.location = (-95, -125, 34)
cam_wide.keyframe_insert(data_path="location", frame=E("L01"))
cam_wide.keyframe_insert(data_path="location", frame=S("L14"))
cam_wide.location = (-110, -145, 40)
cam_wide.keyframe_insert(data_path="location", frame=E("L14"))
# goyang kamera L08 (banjir): jitter kecil di lokasi
base_wide = (-95, -125, 34)
f08 = S("L08")
for f, dx, dz in [(f08, 0, 0), (f08 + 15, 1.5, 1.0), (f08 + 30, -1.5, -1.0),
                  (f08 + 45, 1.2, -0.8), (E("L08"), 0, 0)]:
    cam_wide.location = (base_wide[0] + dx, base_wide[1], base_wide[2] + dz)
    cam_wide.keyframe_insert(data_path="location", frame=f)

# ---------------- visibilitas kelompok ----------------
def objs(*names):
    return [bpy.data.objects[n] for n in names if n in bpy.data.objects]

slice_objs = objs("SliceDinding", "Penstock", "SpiralCase",
                  "RunnerFrancis", "PorosTurbin", "Generator", "DraftTube",
                  *[("RunnerSudu_%d" % i) for i in range(6)])
for o in slice_objs:
    set_vis_ranges(o, [(S("L05"), E("L06")), (S("L11"), E("L12"))])
for o in objs("MistarDasar", "MistarPuncak"):
    set_vis([o], S("L05"), E("L05"))
for o in objs("SegitigaA", "SegitigaB", "SegitigaC"):
    set_vis([o], S("L06"), E("L06"))
for o in objs("PanahAir", "PanahAirKepala", "PanahBerat", "PanahBeratKepala"):
    set_vis([o], S("L07"), E("L07"))
for o in objs("RetakA", "RetakB", "RetakC"):
    set_vis_ranges(o, [(S("L02"), E("L02")), (S("L09"), E("L09"))])
for o in objs("GelombangBanjir", "BatangBanjir_0", "BatangBanjir_1", "BatangBanjir_2"):
    set_vis([o], S("L08"), E("L08"))
for o in objs("JetPelimpah_0", "JetPelimpah_1", "JetPelimpah_2",
              *[("Busa_%02d" % i) for i in range(7)]):
    set_vis([o], S("L10"), E("L10"))
print("VIS slice:", len(slice_objs), "objek")

# ---------------- waduk naik L05 ----------------
waduk = bpy.data.objects["AirWaduk"]
waduk.location = (0, 63, 15.0)
waduk.keyframe_insert(data_path="location", frame=S("L05"))
waduk.location = (0, 63, 16.2)
waduk.keyframe_insert(data_path="location", frame=E("L05"))
waduk_dalam = bpy.data.objects["AirWadukDalam"]
waduk_dalam.scale = (1, 1, 1)
waduk_dalam.keyframe_insert(data_path="scale", frame=S("L05"))
waduk_dalam.scale = (1, 1, 1.08)
waduk_dalam.keyframe_insert(data_path="scale", frame=E("L05"))

# ---------------- banjir mendekat L08 ----------------
banjir = bpy.data.objects["GelombangBanjir"]
banjir.location = (0, 95, 18)
banjir.keyframe_insert(data_path="location", frame=S("L08"))
banjir.location = (0, 8, 18)
banjir.keyframe_insert(data_path="location", frame=E("L08"))
set_linear(banjir, "location")
for i in range(3):
    lg = bpy.data.objects["BatangBanjir_%d" % i]
    x0 = lg.location.x
    lg.location = (x0, 95, 20.5)
    lg.keyframe_insert(data_path="location", frame=S("L08"))
    lg.location = (x0, 8, 20.5)
    lg.keyframe_insert(data_path="location", frame=E("L08"))
    set_linear(lg, "location")

# ---------------- pintu pelimpah naik L10, turun lagi L16 ----------------
for i in range(3):
    g = bpy.data.objects["PintuPelimpah_%d" % i]
    g.location = (g.location.x, 2.5, 14)
    g.keyframe_insert(data_path="location", frame=S("L10"))
    g.location = (g.location.x, 2.5, 17)
    g.keyframe_insert(data_path="location", frame=S("L10") + 31)
    g.keyframe_insert(data_path="location", frame=S("L16"))
    g.location = (g.location.x, 2.5, 14)
    g.keyframe_insert(data_path="location", frame=S("L16") + 30)

# ---------------- aliran penstock L11: 6 kotak air bergerak ----------------
streaks = []
for i in range(6):
    s = add_box("AlirPenstock_%d" % i, (157, 5, 14), (1.2, 1.2, 2.5), MAT_AIR_ALIR)
    s.location = (157, 5, 14)
    s.keyframe_insert(data_path="location", frame=S("L11") + i * 8)
    s.location = (157, -6, 3.5)
    s.keyframe_insert(data_path="location", frame=S("L11") + 29 + i * 8)
    set_linear(s, "location")
    set_vis([s], S("L11") + i * 8, S("L11") + 29 + i * 8)
    streaks.append(s)
print("STREAKS penstock:", len(streaks))

# ---------------- runner berputar L12-L13 ----------------
spin = bpy.data.objects.new("RunnerSpin", None)
scene.collection.objects.link(spin)
spin.location = (158.5, -6, 3.2)
spin.empty_display_type = 'PLAIN_AXES'
bpy.context.view_layer.update()
for name in ["RunnerFrancis"] + ["RunnerSudu_%d" % i for i in range(6)]:
    ch = bpy.data.objects[name]
    ch.parent = spin
    ch.matrix_parent_inverse = spin.matrix_world.inverted()
theta = 0.0
for f in range(S("L12"), E("L13") + 1):
    theta += 6.0  # ~6 derajat/frame
    if (f - S("L12")) % 6 == 0 or f == E("L13"):
        spin.rotation_euler = (0, 0, radians(theta % 360))
        spin.keyframe_insert(data_path="rotation_euler", frame=f)
print("RUNNER theta akhir:", theta)

# ---------------- lampu powerhouse menyala L13 ----------------
mat_lampu = bpy.data.materials["Lampu"]
bsdf = mat_lampu.node_tree.nodes["Principled BSDF"]
bsdf.inputs["Emission Strength"].default_value = 0.0
bsdf.inputs["Emission Strength"].keyframe_insert(data_path="default_value", frame=S("L13") - 1)
bsdf.inputs["Emission Strength"].default_value = 2.5
bsdf.inputs["Emission Strength"].keyframe_insert(data_path="default_value", frame=E("L13"))

# ---------------- Ustadz: gestur ----------------
bahu_k = bpy.data.objects["Ustadz_BahuKanan"]
bahu_l = bpy.data.objects["Ustadz_BahuKiri"]
kepala = bpy.data.objects["Ustadz_Kepala"]
# L01 menunjuk ke waduk (lengan kanan ke +Y)
bahu_k.rotation_euler = (0, 0, 0)
bahu_k.keyframe_insert(data_path="rotation_euler", frame=1)
bahu_k.rotation_euler = (radians(90), 0, 0)
bahu_k.keyframe_insert(data_path="rotation_euler", frame=24)
bahu_k.keyframe_insert(data_path="rotation_euler", frame=48)
bahu_k.rotation_euler = (0, 0, 0)
bahu_k.keyframe_insert(data_path="rotation_euler", frame=E("L01"))
# L03 menoleh ke kamera (15 derajat saja — 25 derajat membuat jenggot terayun ke samping)
kepala.rotation_euler = (0, 0, 0)
kepala.keyframe_insert(data_path="rotation_euler", frame=S("L03"))
kepala.rotation_euler = (0, 0, radians(15))
kepala.keyframe_insert(data_path="rotation_euler", frame=(S("L03") + E("L03")) // 2)
kepala.rotation_euler = (0, 0, 0)
kepala.keyframe_insert(data_path="rotation_euler", frame=E("L03"))
# L15 angkat jari (lengan kanan ke atas)
bahu_k.rotation_euler = (0, 0, 0)
bahu_k.keyframe_insert(data_path="rotation_euler", frame=S("L15"))
bahu_k.rotation_euler = (radians(160), 0, 0)
bahu_k.keyframe_insert(data_path="rotation_euler", frame=S("L15") + 14)
bahu_k.keyframe_insert(data_path="rotation_euler", frame=S("L15") + 26)
bahu_k.rotation_euler = (0, 0, 0)
bahu_k.keyframe_insert(data_path="rotation_euler", frame=E("L15"))
# L16 tepuk tangan: dua lengan ke atas, goyang kecil
for bahu in (bahu_k, bahu_l):
    bahu.rotation_euler = (0, 0, 0)
    bahu.keyframe_insert(data_path="rotation_euler", frame=S("L16"))
    bahu.rotation_euler = (radians(150), 0, 0)
    bahu.keyframe_insert(data_path="rotation_euler", frame=S("L16") + 15)
for f, deg in [(S("L16") + 25, 140), (S("L16") + 35, 160),
               (S("L16") + 45, 140), (S("L16") + 55, 160)]:
    for bahu in (bahu_k, bahu_l):
        bahu.rotation_euler = (radians(deg), 0, 0)
        bahu.keyframe_insert(data_path="rotation_euler", frame=f)
for bahu in (bahu_k, bahu_l):
    bahu.rotation_euler = (0, 0, 0)
    bahu.keyframe_insert(data_path="rotation_euler", frame=F_END)

# ---------------- teks layar per baris (putih + kata kunci cyan) ----------------
def visible_w_at(cam, dist=8.0):
    """Lebar frame yang terlihat pada jarak dist (m) dari kamera ini."""
    lens = cam.data.lens
    vfov = 2 * atan(12.0 / lens)
    hfov = 2 * atan(tan(vfov / 2) * (720 / 1280))
    return 2 * dist * tan(hfov / 2)

def make_text_raw(name, body, mat):
    cu = bpy.data.curves.new(name, 'FONT')
    cu.body = body
    cu.align_x = 'CENTER'
    cu.align_y = 'CENTER'
    cu.size = 1.0
    if FONT_BOLD:
        cu.font = FONT_BOLD
    cu.materials.append(mat)
    o = bpy.data.objects.new(name, cu)
    scene.collection.objects.link(o)
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    w = o.evaluated_get(dg).dimensions.x
    return o, (w if w and w > 0 else len(body) * 0.6)

def text_block(beat, cam_name, lines, f0, f1, y0=1.2, pitch=0.75):
    # v4: ukuran teks dihitung per kamera supaya lebar <= 55% frame (margin >= 22%),
    # maksimal 1,6 m — jauh di atas syarat margin aman 8% Bos.
    cam = bpy.data.objects[cam_name]
    target_w = min(0.55 * visible_w_at(cam), 1.6)
    made = []
    maxw = 0.0
    for body, mat in lines:
        o, w = make_text_raw("Teks_%s_%s" % (beat, body[:6].replace(" ", "_")
                                             .replace(",", "").replace(":", "").replace(".", "")),
                             body, mat)
        made.append((o, body))
        maxw = max(maxw, w)
    s = target_w / maxw
    n = len(lines)
    objs = []
    for i, (o, body) in enumerate(made):
        y = y0 + ((n - 1) / 2 - i) * pitch
        o.parent = cam
        o.location = (0, y, -8)
        o.scale = (s, s, s)
        objs.append(o)
        ol, _ = make_text_raw(o.name + "_OL", body, MAT_TXT_B)
        ol.parent = cam
        ol.location = (0, y, -8.04)
        ol.scale = (s * 1.05, s * 1.05, s * 1.05)
        objs.append(ol)
    set_vis(objs, f0, f1)
    print("TEKS", beat, "target_w:", round(target_w, 2), "skala:", round(s, 3), "frame:", f0, "-", f1)
    return objs

W, C = MAT_TXT_W, MAT_TXT_C
text_block("L01", "Cam_Wide", [("TEMBOK", W), ("181 METER", C)], *LINES_F["L01"])
text_block("L02", "Cam_Crack", [("SATU RETAK =", W), ("SATU KOTA", C)], *LINES_F["L02"])
text_block("L03", "Cam_Ustadz", [("BETUL TIDAK?", C)], *LINES_F["L03"])
text_block("L04", "Cam_Wide", [("KENAPA", W), ("TIDAK JEBOL?", C)], *LINES_F["L04"])
text_block("L05", "Cam_Cutaway", [("DASAR", W), ("115 METER", C)], *LINES_F["L05"])
text_block("L06", "Cam_Cutaway", [("KAYAK", W), ("SEGITIGA", C)], *LINES_F["L06"])
text_block("L07", "Cam_Wide", [("BERAT BETON", W), ("MENAHAN", C)], *LINES_F["L07"])
text_block("L08", "Cam_Wide", [("BANJIR", W), ("116.000 M³/DETIK", C)], *LINES_F["L08"])
text_block("L09", "Cam_Crack", [("DITAHAN SEMUA =", W), ("PECAH", C)], *LINES_F["L09"])
text_block("L10", "Cam_Spillway", [("PINTU PELIMPAH", W), ("DIBUKA", C)], *LINES_F["L10"])
text_block("L11", "Cam_Cutaway", [("JATUH", W), ("80 METER", C)], *LINES_F["L11"])
text_block("L12", "Cam_Turbine", [("TURBIN", W), ("700 MEGAWATT", C)], *LINES_F["L12"])
text_block("L13", "Cam_Power", [("22.500", W), ("MEGAWATT", C)], *LINES_F["L13"])
text_block("L14", "Cam_Wide", [("PLTA", W), ("TERBESAR", C)], *LINES_F["L14"])
text_block("L15", "Cam_Ustadz", [("BUKAN CUMA", W), ("KUAT", C)], *LINES_F["L15"])
text_block("L16", "Cam_Ustadz", [("TAHU KAPAN", W), ("MEMBUANG", C)], *LINES_F["L16"])

# ---------------- simpan ----------------
bpy.ops.wm.save_as_mainfile(filepath=OUT)
print("SAVED", OUT)
print("Frame range:", scene.frame_start, "-", scene.frame_end, "@", scene.render.fps, "fps")
print("Marker:", [(m.name, m.frame, m.camera.name if m.camera else None)
                  for m in scene.timeline_markers])
print("Objek:", len(bpy.data.objects))
