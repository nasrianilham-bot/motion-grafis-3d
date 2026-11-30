# Cek margin teks layar secara analitis (tanpa render): proyeksikan bounding box
# tiap objek teks ke kamera aktif di tiap frame, laporkan margin % dari tepi frame.
# Syarat Bos: margin aman minimal 8% dari tepi frame 720x1280.
# Jalankan: blender -b --factory-startup --python-exit-code 1 bendungan-plta-animasi.blend -P cek-teks-bendungan.py
import bpy
from bpy_extras.object_utils import world_to_camera_view

FRAMES = [36, 92, 117, 137, 182, 237, 279, 327, 371, 410, 465, 521, 575, 624, 663, 707]  # tengah tiap baris, VO v2 halus
MIN_MARGIN = 0.08

scene = bpy.context.scene
dg = bpy.context.evaluated_depsgraph_get()

# kamera aktif per frame dari timeline marker (marker tertinggi <= frame)
markers = sorted([(m.frame, m.camera) for m in scene.timeline_markers if m.camera],
                 key=lambda t: t[0])

def cam_at(frame):
    cam = None
    for f, c in markers:
        if f <= frame:
            cam = c
        else:
            break
    return cam

print("=== CEK MARGIN TEKS (syarat: margin >= 8%% tiap sisi) ===")
all_ok = True
for f in FRAMES:
    scene.frame_set(f)
    cam = cam_at(f)
    if cam is None:
        print("f%-4d TANPA KAMERA" % f)
        continue
    # objek teks yang terlihat di frame ini (hide_render sudah dievaluasi frame_set)
    texts = [o for o in bpy.data.objects
             if o.name.startswith("Teks_") and not o.hide_render
             and not o.name.endswith("_OL")]
    if not texts:
        print("f%-4d %-12s TIDAK ADA TEKS" % (f, cam.name))
        continue
    xs, ys = [], []
    for o in texts:
        for corner in o.bound_box:
            world = o.matrix_world @ __import__("mathutils").Vector(corner)
            p = world_to_camera_view(scene, cam, world)
            xs.append(p.x)
            ys.append(p.y)
    minx, maxx = min(xs), max(xs)
    miny, maxy = min(ys), max(ys)
    # y Blender: 0=bawah, 1=atas
    margins = {"kiri": minx, "kanan": 1 - maxx, "bawah": miny, "atas": 1 - maxy}
    worst = min(margins.values())
    ok = worst >= MIN_MARGIN
    all_ok = all_ok and ok
    print("f%-4d %-12s teks:%-28s lebar %.0f%% margin min %.1f%% %s %s"
          % (f, cam.name, ",".join(t.name.replace("Teks_", "") for t in texts)[:28],
             (maxx - minx) * 100, worst * 100,
             "LOLOS" if ok else "GAGAL!",
             {k: "%d%%" % round(v * 100) for k, v in margins.items()}))
print("=== HASIL: %s ===" % ("SEMUA LOLOS" if all_ok else "ADA YANG GAGAL - KECILKAN TEKS"))
