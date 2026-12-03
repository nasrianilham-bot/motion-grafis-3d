# Bowo v10 — PAHAT dari nol (dipilih Bos 2 Des 2026 20:04 WIB).
# BUKAN model bola: badan/ kepala/ rambut/ tangan DIBENTUK dari mesh
# yang dipahat lewat kode (lathe profil, deformasi vertex, massa
# metaball, rantai kapsul jari) — cara kreator seperti @si.udin_official:
# karakter dimodelkan benar, bukan dirakit dari bola/silinder.
# Target: gambar AI media-generation-bowo-pixar-test-0-...webp +
# referensi-bowo-pixar.webp. Contoh kualitas (bukan badan): Rain v2.6.
# File BARU — JANGAN timpa ceombg_model.py (v8.2) / ceombg_model_v9.py.
# TAHAP 1 HANYA gambar hero (buat-hero-v10.py).
import sys
import os
import math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # LAPTOP: folder script ini
from ceombg_model import mat, kubus, silinder, torus, subdiv, bevel, senyum, teks, _smooth, bola
import bpy
import bmesh
from mathutils import Vector
from mathutils.bvhtree import BVHTree

WARNA10 = {
    "rompi": (0.008, 0.028, 0.075, 1.0),     # navy GELAP #1F3A5F
    "rompi_gelap": (0.006, 0.020, 0.055, 1.0),
    "kulit": (0.78, 0.52, 0.36, 1.0),         # sawo matang (r3: r1/r2 pucat kena lampu)
    "kulit_gelap": (0.78, 0.55, 0.38, 1.0),
    "pipi": (1.0, 0.58, 0.52, 1.0),           # pipi merona (r12: lebih
    # hangat/jenuh dari r11 (1.0,0.65,0.62) yang terbaca pucat — blush
    # referensi Pixar pink hangat, bukan patch pucat)
    "pipi_wash": (0.82, 0.54, 0.40, 1.0),      # r10b: wash lebih dekat ke warna kulit (r10a 0.86 masih pucat)
    "iris": (0.30, 0.18, 0.08, 1.0),          # iris cokelat
    "rambut": (0.035, 0.035, 0.05, 1.0),      # hitam pekat (r6b: r6a
    # 0.05 terbaca abu-abu kebiruan — digelapkan sedikit, relief tetap
    # terbaca berkat roughness 0.5)
    "hitam": (0.08, 0.08, 0.08, 1.0),
    "putih": (1.0, 1.0, 1.0, 1.0),
    "abu_terang": (0.90, 0.90, 0.90, 1.0),
    "biru_sneaker": (0.15, 0.35, 0.85, 1.0),
    "celana": (0.01, 0.01, 0.015, 1.0),      # hitam pekat (r3: r1/r2 render abu-abu)
    "zip": (0.55, 0.57, 0.60, 1.0),
    "mulut_dalam": (0.42, 0.07, 0.07, 1.0),
    "lidah": (0.95, 0.45, 0.50, 1.0),
    "hijau_logo": (0.10, 0.65, 0.25, 1.0),
    "biru_logo": (0.10, 0.45, 0.90, 1.0),
    "kuning_logo": (1.0, 0.80, 0.10, 1.0),
}

# r13: BLUSH TEKSTUR CAT — pipi kini dilukis sebagai tekstur di
# material kulit kepala (UV "BlushUV" silinder, pusat muka u=0.5),
# BUKAN decal mesh. Kalau hasil render lebih jelek dari pipi r12b,
# set False untuk kembali ke decal r12b (wash/inti/blok atas +
# _pecah_oval — kode decal tetap ada, hanya tidak dijalankan).
BLUSH_TEKSTUR = True
BLUSH_TEX_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "blush_bowo_v10.png")  # LAPTOP: file di folder yang sama


def mat_sss(nama, rgba, rough=0.35, subsurf=0.25):
    """Principled BSDF + Subsurface (kulit hidup, bukan vinyl datar)."""
    m = bpy.data.materials.get(nama)
    if m:
        return m
    m = bpy.data.materials.new(name=nama)
    m.use_nodes = True
    bsdf = m.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = rgba
    bsdf.inputs["Roughness"].default_value = rough
    bsdf.inputs["Specular IOR Level"].default_value = 0.5
    for key in ("Subsurface Weight", "Subsurface"):
        if key in bsdf.inputs:
            bsdf.inputs[key].default_value = subsurf
    if "Subsurface Color" in bsdf.inputs:
        bsdf.inputs["Subsurface Color"].default_value = (0.90, 0.60, 0.45, 1.0)
    return m


def mat_gloss(nama, rgba, rough=0.22, spec=0.8):
    m = bpy.data.materials.get(nama)
    if m:
        return m
    m = bpy.data.materials.new(name=nama)
    m.use_nodes = True
    bsdf = m.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = rgba
    bsdf.inputs["Roughness"].default_value = rough
    bsdf.inputs["Specular IOR Level"].default_value = spec
    return m


def mat_fade(nama, rgba, rough=0.6, subsurf=0.5):
    """r11: Principled + SSS + alpha falloff RADIAL di tepi (blush
    menyatu dengan kulit, bukan oval tegas). Generated -> Separate XYZ
    -> jarak radial di bidang XZ -> ColorRamp (tengah opak, tepi
    transparan) -> Alpha. Material BLEND di EEVEE (bayangan NONE supaya
    tidak ada bayangan keras dari decal)."""
    m = bpy.data.materials.get(nama)
    if m:
        return m
    m = bpy.data.materials.new(name=nama)
    m.use_nodes = True
    nt = m.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = rgba
    bsdf.inputs["Roughness"].default_value = rough
    bsdf.inputs["Specular IOR Level"].default_value = 0.5
    for key in ("Subsurface Weight", "Subsurface"):
        if key in bsdf.inputs:
            bsdf.inputs[key].default_value = subsurf
    if "Subsurface Color" in bsdf.inputs:
        bsdf.inputs["Subsurface Color"].default_value = (0.90, 0.60, 0.45, 1.0)
    tex = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    sub_x = nt.nodes.new("ShaderNodeMath")
    sub_x.operation = 'SUBTRACT'
    sub_x.inputs[1].default_value = 0.5
    sub_z = nt.nodes.new("ShaderNodeMath")
    sub_z.operation = 'SUBTRACT'
    sub_z.inputs[1].default_value = 0.5
    comb = nt.nodes.new("ShaderNodeCombineXYZ")
    comb.inputs[1].default_value = 0.0
    length = nt.nodes.new("ShaderNodeVectorMath")
    length.operation = 'LENGTH'
    mult = nt.nodes.new("ShaderNodeMath")
    mult.operation = 'MULTIPLY'
    mult.inputs[1].default_value = 2.0
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = (1, 1, 1, 1)
    ramp.color_ramp.elements[1].position = 1.0
    ramp.color_ramp.elements[1].color = (0, 0, 0, 1)
    el = ramp.color_ramp.elements.new(0.6)
    el.color = (1, 1, 1, 1)
    nt.links.new(tex.outputs["Generated"], sep.inputs["Vector"])
    nt.links.new(sep.outputs["X"], sub_x.inputs[0])
    nt.links.new(sep.outputs["Z"], sub_z.inputs[0])
    nt.links.new(sub_x.outputs[0], comb.inputs[0])
    nt.links.new(sub_z.outputs[0], comb.inputs[2])
    nt.links.new(comb.outputs["Vector"], length.inputs[0])
    nt.links.new(length.outputs["Value"], mult.inputs[0])
    nt.links.new(mult.outputs[0], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bsdf.inputs["Alpha"])
    m.blend_method = 'BLEND'
    m.shadow_method = 'NONE'
    return m


def _pasang_blush_tekstur(m):
    """r13: tempel tekstur blush cat ke material kulit kepala.
    UV Map "BlushUV" -> Image Texture (blush_bowo_v10.png) -> MixRGB
    (Fac = alpha*0.9) antara warna kulit dasar dan warna tekstur ->
    Principled Base Color. Di luar pipi alpha=0 jadi kulit tidak
    berubah; mesh kulit lain (torso/lengan/tangan/kaki) tidak punya
    layer BlushUV -> UV (0,0) yang transparan di tekstur -> tidak
    berubah. Aman dipanggil 2x (cek node dulu)."""
    nt = m.node_tree
    if "BlushUV" in nt.nodes and "BlushTex" in nt.nodes:
        return
    bsdf = nt.nodes["Principled BSDF"]
    base = bsdf.inputs["Base Color"].default_value
    uv = nt.nodes.new("ShaderNodeUVMap")
    uv.name = "BlushUV"
    uv.uv_map = "BlushUV"
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.name = "BlushTex"
    tex.image = bpy.data.images.load(BLUSH_TEX_PATH)
    tex.interpolation = 'Cubic'
    mult = nt.nodes.new("ShaderNodeMath")
    mult.name = "BlushKuat"
    mult.operation = 'MULTIPLY'
    mult.inputs[1].default_value = 1.0
    mix = nt.nodes.new("ShaderNodeMixRGB")
    mix.name = "BlushMix"
    mix.blend_type = 'MIX'
    mix.inputs[1].default_value = (base[0], base[1], base[2], 1.0)
    nt.links.new(uv.outputs["UV"], tex.inputs["Vector"])
    nt.links.new(tex.outputs["Alpha"], mult.inputs[0])
    nt.links.new(mult.outputs[0], mix.inputs[0])
    nt.links.new(tex.outputs["Color"], mix.inputs[2])
    nt.links.new(mix.outputs[0], bsdf.inputs["Base Color"])


# ------------------------------------------------------------------
# TEKNIK PAHAT 1: lathe — mesh mengalir dari profil (radius vs tinggi).
# Dipakai torso, rompi (cangkang), kaki, hidung. BUKAN bola.
# profil: list (z, rx, rz, yoff) dari bawah ke atas.
# ------------------------------------------------------------------
def lathe(nama, profil, seg=40, bahan=None, induk=None, subdiv_lv=2):
    mesh = bpy.data.meshes.new(nama)
    obj = bpy.data.objects.new(nama, mesh)
    bpy.context.collection.objects.link(obj)
    bm = bmesh.new()
    rings = []
    for (z, rx, rz, yoff) in profil:
        ring = []
        for i in range(seg):
            a = 2.0 * math.pi * i / seg
            ring.append(bm.verts.new((rx * math.cos(a), yoff + rz * math.sin(a), z)))
        rings.append(ring)
    for r in range(len(rings) - 1):
        for i in range(seg):
            j = (i + 1) % seg
            bm.faces.new((rings[r][i], rings[r][j], rings[r + 1][j], rings[r + 1][i]))
    # tutup atas + bawah (kipas ke titik tengah)
    for ring, z, yoff in ((rings[0], profil[0][0], profil[0][3]),
                          (rings[-1], profil[-1][0], profil[-1][3])):
        c = bm.verts.new((0.0, yoff, z))
        for i in range(seg):
            j = (i + 1) % seg
            if ring is rings[0]:
                bm.faces.new((c, ring[j], ring[i]))
            else:
                bm.faces.new((c, ring[i], ring[j]))
    bm.to_mesh(mesh)
    bm.free()
    # normal menghadap keluar (mesh tertutup: hitung dari volume)
    mesh.update()
    for p in mesh.polygons:
        p.use_smooth = True
    if bahan:
        mesh.materials.append(bahan)
    if induk:
        obj.parent = induk
    subdiv(obj, subdiv_lv)
    return obj


def profil_y(profil, z):
    """Interpolasi permukaan depan (y) profil lathe pada tinggi z."""
    if z <= profil[0][0]:
        return profil[0][3] + profil[0][2]
    if z >= profil[-1][0]:
        return profil[-1][3] + profil[-1][2]
    for i in range(len(profil) - 1):
        z0, _, rz0, y0 = profil[i]
        z1, _, rz1, y1 = profil[i + 1]
        if z0 <= z <= z1:
            t = (z - z0) / max(z1 - z0, 1e-6)
            return (y0 + rz0) * (1 - t) + (y1 + rz1) * t
    return profil[-1][3] + profil[-1][2]


# ------------------------------------------------------------------
# TEKNIK PAHAT 2: kapsul — silinder + 2 ujung setengah bola (1 mesh).
# Dipakai lengan, jari, jempol. BUKAN bola.
# ------------------------------------------------------------------
def kapsul(nama, lokasi, r, panjang, bahan, induk=None, arah=None):
    """Kapsul sumbu Z; arah = Vector arah memanjang (diputar ke arah itu)."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=20, radius=r, depth=panjang,
                                        location=lokasi)
    c = bpy.context.active_object
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=10, radius=r,
                                         location=(lokasi[0], lokasi[1],
                                                   lokasi[2] + panjang / 2.0))
    s1 = bpy.context.active_object
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=10, radius=r,
                                         location=(lokasi[0], lokasi[1],
                                                   lokasi[2] - panjang / 2.0))
    s2 = bpy.context.active_object
    bpy.ops.object.select_all(action="DESELECT")
    for o in (c, s1, s2):
        o.select_set(True)
    bpy.context.view_layer.objects.active = c
    bpy.ops.object.join()
    o = bpy.context.active_object
    o.name = nama
    if arah is not None:
        d = Vector(arah).normalized()
        o.rotation_mode = "QUATERNION"
        o.rotation_quaternion = d.to_track_quat("Z", "Y")
    o.data.materials.append(bahan)
    _smooth(o)
    if induk:
        o.parent = induk
    return o


def _jari_mulus(nama, pangkal, arah_awal, sudut, panjang, jari_r, bahan, induk,
                sudut_samping=None):
    """r19a: Jari SATU mesh mulus dengan profil radius C1-KONTINU.

    PENYEBAB alur cincin r18 (terlihat jelas di close-up r18b, seperti
    ruas bambu): (a) tonjolan Gaussian sigma 0,055 di sendi = punggung
    sempit + bayangan di kedua sisinya; (b) interpolasi radius
    PIECEWISE-LINEAR antar ruas = titik patah (diskontinu C1) tepat
    di sendi. Keduanya DIHAPUS di r19a — radius kini smoothstep antar
    nilai kontrol (turunan 0 di tiap titik kontrol), ujung membulat
    kuadratik, plus moving-average jendela 5 ring. Sendi tetap terbaca
    lewat LENGKUNG kurva Catmull-Rom, bukan lewat radius.

    r20a: `sudut_samping` (BARU, opsional) — daftar 3 sudut (derajat)
    yang memutar arah jari mengitari sumbu Y di tiap sendi, jadi jari
    melengkung LATERAL di bidang X-Z — terlihat dari depan. Tanpa ini
    jari hanya membengkok di bidang Y-Z (sumbu X, `sudut`) yang dari
    kamera depan TIDAK terlihat: jari terbaca lurus sempurna seperti
    lilin (cacat utama close-up r19b). Tanda + = ujung bergerak ke -X."""
    # titik sendi — dihitung persis seperti rantai_jari dulu
    p0 = Vector(pangkal)
    d = Vector(arah_awal).normalized()
    sumbu = Vector((1.0, 0.0, 0.0))
    sumbu_y = Vector((0.0, 1.0, 0.0))
    sendi = [p0.copy()]
    p = p0.copy()
    for i, L in enumerate(panjang):
        p = p + d * L
        sendi.append(p.copy())
        d = d.copy()
        d.rotate(Quaternion(sumbu, math.radians(sudut[i])))
        if sudut_samping is not None:
            d.rotate(Quaternion(sumbu_y, math.radians(sudut_samping[i])))
    Ltot = sum(panjang)
    t1 = panjang[0] / Ltot
    t2 = (panjang[0] + panjang[1]) / Ltot

    def _ss(u):
        # smoothstep C1: nilai 0->1, turunan 0 di kedua ujung
        u = min(max(u, 0.0), 1.0)
        return u * u * (3.0 - 2.0 * u)

    def _r_jari(t):
        # r19a: radius C1-KONTINU — smoothstep antar nilai kontrol
        # (t=0 -> jari_r[0], t1 -> jari_r[1], t2 -> jari_r[2]), lalu
        # membulat kuadratik ke 75% di ujung (turunan 0 di t2).
        # TANPA tonjolan Gaussian di sendi (dihapus — itu punggung
        # sempit yang menimbulkan cincin + bayangan).
        if t < t1:
            r = jari_r[0] + (jari_r[1] - jari_r[0]) * _ss(t / max(t1, 1e-6))
        elif t < t2:
            r = jari_r[1] + (jari_r[2] - jari_r[1]) * _ss((t - t1) / max(t2 - t1, 1e-6))
        else:
            u = (t - t2) / max(1.0 - t2, 1e-6)
            r = jari_r[2] * (1.0 - 0.25 * u * u)
        return max(r, 0.004)

    pts = _catmull_rom(sendi, n_per_seg=8)
    n = len(pts)
    # parameter t per ring dari panjang busur (bukan indeks)
    jarak = [0.0]
    for i in range(1, n):
        jarak.append(jarak[-1] + (pts[i] - pts[i - 1]).length)
    tot = max(jarak[-1], 1e-6)
    ts = [j / tot for j in jarak]
    # r19a: smoothing pass pada radius ring (moving average jendela
    # 5 ring) — membunuh sisa faceting/riak sebelum membangun vertex.
    rs = [_r_jari(t) for t in ts]
    rs = [sum(rs[max(0, i - 2):min(n, i + 3)]) /
          len(rs[max(0, i - 2):min(n, i + 3)]) for i in range(n)]
    seg_ring = 12
    mesh = bpy.data.meshes.new(nama)
    obj = bpy.data.objects.new(nama, mesh)
    bpy.context.collection.objects.link(obj)
    bm = bmesh.new()
    rings = []
    for i, p in enumerate(pts):
        if i == 0:
            tang = (pts[1] - pts[0]).normalized()
        elif i == n - 1:
            tang = (pts[-1] - pts[-2]).normalized()
        else:
            tang = (pts[i + 1] - pts[i - 1]).normalized()
        up = Vector((0, 0, 1))
        if abs(tang.dot(up)) > 0.95:
            up = Vector((0, 1, 0))
        n1 = tang.cross(up).normalized()
        n2 = tang.cross(n1).normalized()
        r = rs[i]
        ring = []
        for j in range(seg_ring):
            a = 2.0 * math.pi * j / seg_ring
            off = n1 * (math.cos(a) * r) + n2 * (math.sin(a) * r)
            ring.append(bm.verts.new(p + off))
        rings.append(ring)
    for i in range(n - 1):
        for j in range(seg_ring):
            k = (j + 1) % seg_ring
            bm.faces.new((rings[i][j], rings[i][k], rings[i + 1][k],
                          rings[i + 1][j]))
    for ring, idx in ((rings[0], 0), (rings[-1], -1)):
        c = bm.verts.new(pts[idx])
        for j in range(seg_ring):
            k = (j + 1) % seg_ring
            if idx == 0:
                bm.faces.new((c, ring[k], ring[j]))
            else:
                bm.faces.new((c, ring[j], ring[k]))
    bm.to_mesh(mesh)
    bm.free()
    for p in mesh.polygons:
        p.use_smooth = True
    if bahan:
        mesh.materials.append(bahan)
    if induk:
        obj.parent = induk
    return obj


# r5: _untaian DIHAPUS — rantai kapsul untuk kunci rambut GAGAL visual
# (terbaca seperti ulat/cacing). Rambut kini satu massa bergelombang saja.


def Quaternion(axis, angle):
    from mathutils import Quaternion as Q
    return Q(axis, angle)


# ------------------------------------------------------------------
# TEKNIK PAHAT 3: kepala berbentuk — bola yang dideformasi halus.
# Rahang mengecil ke dagu, pipi penuh, dahi maju, belakang diratakan.
# ------------------------------------------------------------------
def kepala_berbentuk(nama, lokasi, radius, bahan, induk=None):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32,
                                         radius=radius, location=lokasi)
    o = bpy.context.active_object
    o.name = nama
    me = o.data
    for v in me.vertices:
        # BUG r11 (ditemukan 2 Des 22:15 WIB): mesh bola ada di koordinat
        # LOKAL (pusat (0,0,0), objek di lokasi) — v.co.z ada di
        # [-radius, +radius], BUKAN di sekitar cz=1.74. Kode lama
        # menghitung z = (v.co.z - cz)/radius -> nz ~ -5.35..-3.35,
        # sehingga SEMUA Gaussian (pipi, tulang alis, jembatan hidung,
        # dagu, pelipis, dahi) bernilai ~0 alias TIDAK PERNAH JALAN —
        # inilah kenapa tulang alis gagal 4 putaran dan wajah tetap
        # datar seperti telur. Perbaikan: normalisasi dari koordinat
        # lokal (tanpa cx/cy/cz), tulis-balik juga lokal.
        x = v.co.x / radius
        y = v.co.y / radius
        z = v.co.z / radius
        nx, ny, nz = x, y, z
        # rahang/dagu mengecil: makin ke bawah makin sempit (halus)
        # r6: 0.22 -> 0.26 (rahang lebih tegas, wajah tidak bulat telur)
        # r12: 0.26 -> 0.24 (dagu sedikit lebih bulat/lembut seperti
        # referensi Pixar — r11 dagu agak runcing; langkah kecil, jangan
        # sampai wajah kembali bulat telur)
        t = max(0.0, min(1.0, (-nz - 0.15) / 0.85))
        s = 1.0 - 0.24 * (t * t)
        nx *= s
        ny *= (1.0 - 0.10 * t)
        # kepala sedikit lebih lebar (putaran 2: r1 terlalu lonjong)
        # pipi penuh: tonjolan halus di sisi depan bawah
        # r8: tulang pipi SEDIKIT lebih tegas lagi (0.16/0.10 -> 0.18/
        # 0.11) — pipi r7 masih kurang terpahat.
        pipi = math.exp(-(((abs(nx) - 0.55) ** 2) / 0.08 +
                          ((nz + 0.18) ** 2) / 0.12)) if ny > 0 else 0.0
        nx *= (1.0 + 0.18 * pipi)
        ny += 0.11 * pipi
        # dahi sedikit maju di atas
        # r12: 0.05 -> 0.06 (dahi referensi Pixar lebar + maju; langkah
        # kecil, verifikasi di render — jangan sampai dahi menonjol)
        t2 = max(0.0, min(1.0, (nz - 0.35) / 0.65))
        ny += 0.06 * t2 * t2 * (1.0 if ny > 0 else 0.0)
        # r6: tulang alis (tonjolan halus di atas mata) + dagu maju
        # (struktur rahang bawah) + pelipis sedikit masuk (wajah oval,
        # bukan bola). Semua halus, tetap kartun — pipi/mulut/hidung
        # r4 TIDAK diubah, hanya dimensi di sekitarnya.
        if ny > 0:
            # r10: tonjolan alis diubah jadi PUNGGUNG MEMANJANG
            # (bukan benjolan bulat): sigma X LEBAR (0.30) + sigma Z
            # SEMPIT (0.03) + amplitudo 0.13 — punggung horizontal di
            # atas mata, seperti tulang alis. Gaussian bulat r9b
            # (0.20/0.10) hanya memberi highlight samar; punggung
            # tabung r9a jadi benjolan pucat — JANGAN ulangi keduanya.
            # r10b: r10a punggung terbaca tapi masih samar — amplitudo
            # 0.13 -> 0.16 + sigma Z dipersempit (0.03 -> 0.025) supaya
            # punggung lebih tegas; kalau jadi garis kerut di dahi,
            # kembalikan ke 0.13/0.03.
            alis = math.exp(-(((abs(nx) - 0.28) ** 2) / 0.30 +
                              ((nz - 0.58) ** 2) / 0.025))
            ny += 0.16 * alis
            # r8: jembatan hidung — punggung hidung lembut dari dahi ke
            # hidung (wajah r7 masih datar di tengah; tonjolan halus,
            # tetap kartun — pipi/mulut/hidung r4 TIDAK diubah).
            # r8b: 0.05 -> 0.065 (r8a jembatan masih terlalu samar).
            jembatan = math.exp(-((nx ** 2) / 0.02 +
                                  ((nz - 0.30) ** 2) / 0.10))
            ny += 0.065 * jembatan
            dagu = math.exp(-((nx ** 2) / 0.06 +
                              ((nz + 0.78) ** 2) / 0.04))
            ny += 0.06 * dagu  # r6b: 0.05 -> 0.06
        pelipis = math.exp(-(((abs(nx) - 0.82) ** 2) / 0.02 +
                             ((nz - 0.30) ** 2) / 0.10))
        nx *= (1.0 - 0.03 * pelipis)
        # belakang kepala diratakan
        if ny < -0.55:
            ny = -0.55 + (ny + 0.55) * 0.55
        v.co.x = nx * radius * 1.06
        v.co.y = ny * radius
        v.co.z = nz * radius
    # r13: UV layer "BlushUV" untuk tekstur blush cat — proyeksi
    # silinder dari koordinat LOKAL (pusat muka +Y -> u=0.5; v dari
    # tinggi z). Dihitung dari posisi vertex SETELAH deformasi, jadi
    # peta UV mengikuti wajah yang sudah dipahat. Subdiv (di bawah)
    # menginterpolasi UV ini dengan halus. Jahitan u=0/1 ada di
    # BELAKANG kepala (-Y), jauh dari pipi (u~0.39/0.61).
    uv_blush = me.uv_layers.new(name="BlushUV")
    for loop in me.loops:
        vc = me.vertices[loop.vertex_index].co
        u = 0.5 + math.atan2(vc.x, vc.y) / (2.0 * math.pi)
        vv = (vc.z + radius) / (2.0 * radius)
        uv_blush.data[loop.index].uv = (u, vv)
    o.data.materials.append(bahan)
    if induk:
        o.parent = induk
    subdiv(o, 2)
    return o


# ------------------------------------------------------------------
# TEKNIK PAHAT 4: rambut massa mengalir — metaball menyatu -> mesh,
# lalu gelombang halus. BUKAN bola-bola terpisah.
# ------------------------------------------------------------------
# r15: GARIS LEMBAH rambut (x, z) — dipakai DUA tempat: ukiran lembah
# di rambut_metaball (di bawah) + tabung alur/bayang di _ombak_rambut.
# Satu sumber supaya keduanya tidak pernah bergeser sendiri-sendiri.
ALUR_XZ = [
    [(0.36, 2.105), (0.19, 2.135), (0.00, 2.135), (-0.20, 2.075),
     (-0.39, 1.99)],
    [(0.39, 1.955), (0.20, 1.985), (0.00, 1.985), (-0.20, 1.93),
     (-0.41, 1.87)],
]
def rambut_metaball(nama, induk, m_rambut):
    mb_data = bpy.data.metaballs.new(nama)
    mb = bpy.data.objects.new(nama, mb_data)
    bpy.context.collection.objects.link(mb)
    mb.parent = induk
    # massa disapu: mahkota besar + sapuan kiri/kanan + poni + belakang
    # (pelajaran debug: resolusi kasar 0.32 + threshold 0.6 = mesh KOSONG;
    # resolusi 0.1 + threshold 0.3 + stiffness 1.5 = massa menyatu)
    # r3: massa r2 seperti helm/mangkuk (garis dahi lurus + sisi menggantung
    # sampai telinga) — poni DINAIKKAN, sisi DIPERKECIL + DINAIKKAN,
    # mahkota disapu ke -X supaya tidak simetris seperti topi.
    # r4: garis dahi r3 terlalu lurus (seperti helm) — elemen depan
    # DINAIKKAN + diperkecil supaya garis rambut melengkung ke atas,
    # sisi DIPERKECIL + DINAIKKAN supaya tidak menggantung ke telinga.
    elemen = [
        (-0.04, -0.05, 2.00, 0.43),  # r14: mahkota lebih besar
        (-0.30, 0.00, 2.04, 0.28),  # r14: sisi lebih bervolume
        (0.24, 0.00, 2.02, 0.28),
        (-0.02, 0.16, 1.99, 0.24),
        (-0.34, -0.06, 1.90, 0.16),
        (0.34, -0.06, 1.90, 0.16),
        (0.00, -0.30, 1.90, 0.28),  # r14: belakang lebih bervolume
        (-0.24, 0.22, 1.97, 0.12),
        (0.20, 0.22, 1.95, 0.12),
        (0.00, 0.28, 1.93, 0.11),
        (-0.38, -0.10, 1.80, 0.10),
        (0.38, -0.10, 1.80, 0.10),
        # r5: sapuan samping -X (rambut tersapu ke satu sisi seperti
        # referensi) — massa memanjang ke samping, bukan helm simetris.
        (-0.44, -0.02, 1.92, 0.15),  # r14: sapuan -X lebih panjang
        (-0.46, 0.06, 1.84, 0.11),
        # r5b: perpanjangan sapuan (di belakang bidang telinga supaya
        # tidak menutupi telinga) + 2 tonjolan kecil di garis dahi
        # supaya garis rambut bergelombang, bukan lurus seperti helm.
        (-0.48, -0.08, 1.82, 0.11),  # r14: sapuan -X lebih panjang
        (-0.14, 0.25, 1.94, 0.08),
        (0.10, 0.25, 1.96, 0.07),
    ]
    for (x, y, z, r) in elemen:
        el = mb_data.elements.new(type="BALL")
        el.co = (x, y, z)
        el.radius = r
        el.stiffness = 1.5
    mb_data.resolution = 0.1
    mb_data.render_resolution = 0.1
    mb_data.threshold = 0.3
    bpy.context.view_layer.objects.active = mb
    mb.select_set(True)
    bpy.ops.object.convert(target="MESH")
    o = bpy.context.active_object
    o.name = nama + "_Mesh"
    o.data.materials.append(m_rambut)
    # gelombang halus sepanjang permukaan (tekstur ombak, bukan bola)
    # r3: amplitudo dinaikkan supaya ombak TERLIHAT (r1/r2 terlalu halus)
    # r5: ombak DIPERKUAT + pola diagonal tersapu ke -X supaya tonjolan
    # gelombang berjalan dari depan-atas ke belakang-bawah seperti
    # sapuan rambut referensi (bukan pola simetris seperti helm).
    # r5b: r5a masih terlalu halus (subdiv meratakan gelombang) —
    # amplitudo DINAIKKAN lagi + frekuensi diturunkan supaya tonjolan
    # lebih lebar dan terbaca di kamera.
    for v in o.data.vertices:
        x, y, z = v.co
        ang = math.atan2(y, x)
        g = 0.055 * math.sin(ang * 2.0 + z * 4.0 - x * 2.0) \
            + 0.028 * math.sin(ang * 5.0 - z * 7.0 + y * 2.5) \
            + 0.012 * math.sin(z * 12.0)
        n = Vector((x, y, z - 1.95)).normalized()
        v.co.x += n.x * g
        v.co.y += n.y * g
        v.co.z += n.z * g
    # r15: LEMBAH DIUKIR GEOMETRIS — dorong permukaan massa ke DALAM
    # sepanjang garis lembah ALUR_XZ (kedalaman maks 0.020, lebar
    # ~0.055, hanya sisi depan y > 0.10). IDE BARU: semua putaran
    # sebelumnya hanya menumpuk tabung/alur/bayang DI ATAS massa —
    # lembahnya sendiri tidak pernah diukir, jadi punggung dan lembah
    # tetap satu permukaan yang sama. Ukiran ini membuat lembah
    # benar-benar cekung dan menangkap bayangan Key. Tabung ombak
    # diukur SETELAH ukiran (raycast permukaan yang sudah diukir),
    # jadi alur/bayang ikut turun ke dasar lembah.
    for v in o.data.vertices:
        x, y, z = v.co
        if y < 0.10:
            continue
        dmin = 10.0
        for jalur in ALUR_XZ:
            for a, b in zip(jalur, jalur[1:]):
                ax, az = a
                bx, bz = b
                dx, dz = bx - ax, bz - az
                L2 = dx * dx + dz * dz
                t = 0.0 if L2 == 0 else max(0.0, min(1.0, ((x - ax) * dx + (z - az) * dz) / L2))
                px, pz = ax + t * dx, az + t * dz
                d = math.hypot(x - px, z - pz)
                if d < dmin:
                    dmin = d
        if dmin < 0.055:
            f = (1.0 - dmin / 0.055) ** 2
            n = Vector((x, y, z - 1.95)).normalized()
            v.co.x -= n.x * 0.020 * f
            v.co.y -= n.y * 0.020 * f
            v.co.z -= n.z * 0.020 * f
    _smooth(o)
    subdiv(o, 1)
    return o


# ------------------------------------------------------------------
# TEKNIK PAHAT r6: ombak rambut sebagai LAPISAN tabung meruncing yang
# menyatu dengan permukaan massa rambut. BUKAN kunci kapsul (_untaian
# r4 GAGAL seperti ulat — JANGAN dihidupkan lagi) dan BUKAN tonjolan
# metaball (r5 GAGAL tampil — diratakan subdiv + material glossy).
# Jalur ombak DIUKUR LANGSUNG dari permukaan massa (raycast BVH dari
# +Y) supaya tabung tidak pernah mengambang: pusat tabung 0.012 di
# bawah permukaan, menonjol ~0.03, meruncing di kedua ujung.
# ------------------------------------------------------------------
def _catmull_rom(pts, n_per_seg=6):
    """Interpolasi halus (Catmull-Rom) lewat titik-titik jalur."""
    out = []
    P = [pts[0]] + list(pts) + [pts[-1]]
    for i in range(len(P) - 3):
        p0, p1, p2, p3 = P[i], P[i + 1], P[i + 2], P[i + 3]
        for j in range(n_per_seg):
            t = j / n_per_seg
            t2 = t * t
            t3 = t2 * t
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t +
                              (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 +
                              (-p0 + 3 * p1 - 3 * p2 + p3) * t3))
    out.append(pts[-1])
    return out


def _tabung_meruncing(nama, pusat, r_maks, bahan, induk, seg_ring=10,
                     pipih_y=1.0):
    """Tabung halus mengikuti daftar titik pusat, meruncing di kedua
    ujung (r ~ sin(pi*t)^0.6) — SATU mesh mulus tanpa sambungan.
    pipih_y < 1.0: pipihkan penampang ke arah Y (untuk tonjolan yang
    menempel di permukaan dahi/wajah — r9 tulang alis)."""
    pts = _catmull_rom(pusat)
    n = len(pts)
    mesh = bpy.data.meshes.new(nama)
    obj = bpy.data.objects.new(nama, mesh)
    bpy.context.collection.objects.link(obj)
    bm = bmesh.new()
    rings = []
    for i, p in enumerate(pts):
        t = i / (n - 1)
        if i == 0:
            tang = (pts[1] - pts[0]).normalized()
        elif i == n - 1:
            tang = (pts[-1] - pts[-2]).normalized()
        else:
            tang = (pts[i + 1] - pts[i - 1]).normalized()
        up = Vector((0, 0, 1))
        if abs(tang.dot(up)) > 0.95:
            up = Vector((0, 1, 0))
        n1 = tang.cross(up).normalized()
        n2 = tang.cross(n1).normalized()
        r = max(r_maks * (math.sin(math.pi * t) ** 0.6), 0.002)
        ring = []
        for j in range(seg_ring):
            a = 2.0 * math.pi * j / seg_ring
            off = n1 * (math.cos(a) * r) + n2 * (math.sin(a) * r)
            off.y *= pipih_y  # r9: pipihkan ke arah Y (tonjolan dahi)
            ring.append(bm.verts.new(p + off))
        rings.append(ring)
    for i in range(n - 1):
        for j in range(seg_ring):
            k = (j + 1) % seg_ring
            bm.faces.new((rings[i][j], rings[i][k], rings[i + 1][k],
                          rings[i + 1][j]))
    for ring, idx in ((rings[0], 0), (rings[-1], -1)):
        c = bm.verts.new(pts[idx])
        for j in range(seg_ring):
            k = (j + 1) % seg_ring
            if idx == 0:
                bm.faces.new((c, ring[k], ring[j]))
            else:
                bm.faces.new((c, ring[j], ring[k]))
    bm.to_mesh(mesh)
    bm.free()
    for p in mesh.polygons:
        p.use_smooth = True
    mesh.materials.append(bahan)
    if induk:
        obj.parent = induk
    return obj


def _ukur_jalur(tree, jalur, offset, z_shift=0.0):
    """Ukur jalur (x, z) ke permukaan massa rambut (raycast BVH dari
    +Y); pusat tabung `offset` di bawah permukaan. Titik yang gagal
    diisi interpolasi tetangga. Kembalikan None kalau <3 titik valid.
    r11: z_shift — mesh kepala ada di koordinat LOKAL (objek di
    (0,0,z_shift)); raycast dalam koordinat lokal, titik kembali dalam
    koordinat model (y lokal = y model karena lokasi objek y=0). Untuk
    massa rambut (koordinat absolut) z_shift=0 seperti biasa."""
    pusat = []
    for (x, z) in jalur:
        hit = tree.ray_cast(Vector((x, 2.0, z - z_shift)), Vector((0, -1, 0)), 3.0)
        if hit[0] is None:
            pusat.append(None)
            continue
        pusat.append(Vector((x, hit[0].y - offset, z)))
    valid = [i for i, p in enumerate(pusat) if p is not None]
    if len(valid) < 3:
        return None
    for i, p in enumerate(pusat):
        if p is None:
            kiri = max([j for j in valid if j < i], default=None)
            kanan = min([j for j in valid if j > i], default=None)
            if kiri is not None and kanan is not None:
                t = (i - kiri) / (kanan - kiri)
                pusat[i] = pusat[kiri].lerp(pusat[kanan], t)
            elif kiri is not None:
                pusat[i] = pusat[kiri].copy()
            else:
                pusat[i] = pusat[kanan].copy()
    return pusat


def _ombak_rambut(nama, induk, m_rambut, m_gelap, rambut_obj, m_bayang=None):
    """r6 — tonjolan gelombang sebagai tabung meruncing yang menyatu
    dengan permukaan massa (lihat _tabung_meruncing) — BUKAN kunci
    kapsul (_untaian r4 GAGAL seperti ulat — JANGAN dihidupkan lagi).
    r7 — kunci DIPERDALAM: 3 kunci depan (bukan 4) dengan jarak lebih
    lebar (~0.13, r6: 0.10 — terlalu rapat, lembah tidak terbaca) +
    radius +20% + pusat tabung 0.012 di bawah permukaan (lebih
    menonjol), + 2 ALUR GELAP (garis pemisah tipis, material lebih
    gelap) di tengah lembah — kunci terbaca TERPISAH seperti pita
    referensi, tetap SATU mesh mulus tanpa sambungan.
    r8 — lembah DIPERDALAM LAGI: jarak kunci 0.13 -> 0.15 (R1 naik
    0.02, R3 turun 0.02 — lembah lebih lega) + radius kunci +8%
    (0.058-0.060 -> 0.064-0.066) + pusat tabung 0.012 -> 0.008 di bawah
    permukaan (tonjolan ~0.056, r7: ~0.046) + alur gelap DIPERLEBAR
    (0.016 -> 0.020) + pusat alur 0.002 -> 0.004 di bawah permukaan
    (kontras punggung/lembah ~0.040, r7: ~0.032) — kunci terbaca
    sebagai pita TERPISAH dengan lembah dalam seperti referensi.
    r9 — lembah DIPERDALAM + BERBAYANG: radius kunci +9%
    (0.064-0.066 -> 0.070-0.072, sapuan 0.056/0.052 -> 0.060/0.056) +
    pusat tabung 0.008 -> 0.006 (tonjolan ~0.064) + alur gelap
    DIPERLEBAR lagi (0.020 -> 0.026) + DIGELAPKAN + pusat 0.004 ->
    0.002 (garis pemisah lebih lebar + lebih gelap) + BARU: ALUR
    BAYANG — pita gelap lembut yang LEBIH LEBAR di bawah tiap alur
    (r 0.038, pusat 0.012 di bawah permukaan, material abu gelap
    sedang) supaya lembah terbaca sebagai BAYANGAN DALAM, bukan
    sekadar garis gelap — seperti kunci Pixar referensi. Jangan
    berlebihan sampai terlihat seperti alur plastik.
    r10 — lembah DIPERDALAM + BERBAYANG KUAT: radius kunci +8%
    (0.070-0.072 -> 0.076-0.078, sapuan 0.060/0.056 -> 0.064/0.060) +
    pusat tabung 0.006 -> 0.004 (tonjolan ~0.072) + alur gelap
    DIPERLEBAR (0.026 -> 0.030) + DIGELAPKAN (0.006 -> 0.003) +
    pusat 0.002 -> 0.001 (garis pemisah lebih lebar + lebih gelap) +
    ALUR BAYANG DIPERLEBAR (0.038 -> 0.046) + DIGELAPKAN (0.022 ->
    0.014) + pusat 0.012 -> 0.010 — kontras punggung/lembah ~0.058
    (r9: ~0.040). Hati-hati: jangan sampai terlihat seperti alur
    plastik atau garis hitam kasar — tetap mengalir.
    r13 — LEBIH SEMPIT LAGI secukupnya (lanjut r12): radius kunci
    -5% (0.070-0.072 -> 0.067-0.069, sapuan 0.060/0.056 ->
    0.057/0.053) + alur gelap 0.030 -> 0.032 + alur bayang 0.052 ->
    0.056 + bayang digelapkan (0.008 -> 0.006 di m_rambut_bayang)
    + punggung kunci 0.07 -> 0.08. Jangan lebih sempit: kunci
    terlalu tipis terbaca seperti ulat (pelajaran r4).
    r14 — lembah LEBIH DALAM + GELAP: radius kunci +~6%
    (0.067-0.069 -> 0.071-0.073, sapuan 0.057/0.053 -> 0.060/0.056)
    + alur gelap 0.032 -> 0.036 + alur bayang 0.056 -> 0.062 +
    punggung kunci 0.08 -> 0.09; massa rambut LEBIH BERVOLUME
    (mahkota 0.40 -> 0.43, sisi/belakang 0.26 -> 0.28, sapuan -X
    lebih panjang) supaya siluet tersapu seperti referensi."""
    me = rambut_obj.data
    tree = BVHTree.FromPolygons([v.co.copy() for v in me.vertices],
                                [tuple(p.vertices) for p in me.polygons])
    RIDGES = [
        ([(0.34, 2.19), (0.18, 2.22), (0.00, 2.22), (-0.20, 2.16),
          (-0.38, 2.06)], 0.071),  # r14: kunci lebih tebal
        ([(0.38, 2.03), (0.20, 2.06), (0.00, 2.06), (-0.20, 2.00),
          (-0.40, 1.93)], 0.073),  # r14: kunci lebih tebal
        ([(0.40, 1.87), (0.20, 1.90), (0.00, 1.90), (-0.20, 1.85),
          (-0.42, 1.80)], 0.071),  # r14: kunci lebih tebal
        ([(-0.30, 2.06), (-0.42, 1.98), (-0.46, 1.88), (-0.44, 1.78),
          (-0.38, 1.70)], 0.060),  # r14
        ([(0.34, 2.00), (0.42, 1.92), (0.44, 1.82), (0.40, 1.72)], 0.056),  # r14
    ]
    # r7: alur gelap di tengah lembah antar-kunci (garis pemisah) —
    # tabung tipis material GELAP, pusat 0.002 di bawah permukaan
    # (hanya garis gelap yang tampak, seperti bayangan pemisah kunci).
    # r7b: garis DIPERTEBAL (0.013 -> 0.016) — r7a garisnya terlalu halus.
    # r8: alur DIPERLEBAR (0.016 -> 0.020) + pusat 0.002 -> 0.004 di
    # bawah permukaan (garis pemisah lebih lebar + lebih gelap, lembah
    # terbaca lebih dalam); jalur digeser ke titik tengah lembah baru.
    # r9: alur DIPERLEBAR lagi (0.020 -> 0.026) + DIGELAPKAN + pusat
    # 0.004 -> 0.002 (garis pemisah lebih lebar + lebih gelap, menonjol
    # ~0.024 dari permukaan) + ALUR BAYANG di bawahnya (pita gelap
    # lembut yang lebih lebar, r 0.038, pusat 0.012 di bawah permukaan)
    # supaya lembah terbaca sebagai BAYANGAN DALAM, bukan garis saja.
    # r10: alur DIPERLEBAR (0.026 -> 0.030) + DIGELAPKAN (0.006 ->
    # 0.003) + pusat 0.002 -> 0.001 + ALUR BAYANG DIPERLEBAR (0.038 ->
    # 0.046) + DIGELAPKAN (0.022 -> 0.014) + pusat 0.012 -> 0.010 —
    # lembah BERBAYANG KUAT seperti kunci Pixar referensi.
    # r15: jalur alur dari ALUR_XZ (satu sumber dengan ukiran lembah).
    ALUR = [(pts, 0.036) for pts in ALUR_XZ]  # r14: alur lebih lebar
    for ri, (jalur, r_maks) in enumerate(RIDGES):
        pusat = _ukur_jalur(tree, jalur, 0.004)
        if pusat is None:
            continue
        _tabung_meruncing("%s_%d" % (nama, ri), pusat, r_maks, m_rambut, induk)
    # r13: ALUR BAYANG DIPERLEBAR (0.052 -> 0.056) — lembah berbayang
    # lebih lebar (lihat r12 di atas).
    if m_bayang is not None:
        for bi, (jalur, r_maks) in enumerate(ALUR):
            pusat = _ukur_jalur(tree, jalur, 0.010)
            if pusat is None:
                continue
            _tabung_meruncing("%s_Bayang_%d" % (nama, bi), pusat, 0.062,  # r14: bayang lebih lebar
                              m_bayang, induk)
    for ai, (jalur, r_maks) in enumerate(ALUR):
        pusat = _ukur_jalur(tree, jalur, 0.001)
        if pusat is None:
            continue
        _tabung_meruncing("%s_Alur_%d" % (nama, ai), pusat, r_maks, m_gelap,
                          induk)


# ------------------------------------------------------------------
# PROFIL BADAN Bowo (gemuk, bahu lebar, perut menonjol ke depan).
# Satu profil dipakai torso kulit + cangkang rompi (diskalakan).
# ------------------------------------------------------------------
PROFIL_TORSO = [
    (0.72, 0.42, 0.30, 0.00),   # pinggul bawah
    (0.80, 0.46, 0.33, 0.01),   # pinggul
    (0.90, 0.50, 0.36, 0.03),   # perut bawah
    (1.00, 0.53, 0.38, 0.05),   # perut maksimal
    (1.10, 0.52, 0.37, 0.04),   # perut/dada
    (1.20, 0.50, 0.35, 0.02),   # dada
    (1.30, 0.48, 0.33, 0.01),   # dada atas
    (1.38, 0.46, 0.30, 0.00),   # bahu
    (1.44, 0.38, 0.26, 0.00),   # lereng bahu
    (1.48, 0.20, 0.18, 0.00),   # pangkal leher
    (1.52, 0.16, 0.15, 0.00),   # leher atas
]


def _tangan_jempol_v10(nama, pusat, m_kulit, m_kulit_gelap, induk):
    """r16: Kepalan jempol BULAT (bukan balok): telapak massa bulat +
    gulungan jari melintang di depan + 4 buku jari + jempol TEBAL
    PANJANG terangkat jelas di sisi luar. Pelajaran r15: telapak kubus
    (0.20x0.16x0.17) terbaca seperti BALOK yang dipegang, 4 jari
    terlipat hanya tonjolan kecil di atas kotak, jempol lama (total
    0.145) terlalu pendek + menempel lengan sehingga tidak terbaca.
    Target AI: kepalan bulat gemuk, gulungan jari melintang di depan,
    jempol tebal panjang berdiri sendiri di sisi luar."""
    cx, cy, cz = pusat
    # telapak: massa BULAT (bola skala), bukan kubus
    bola(nama + "_Telapak", (cx, cy, cz), (0.115, 0.095, 0.105),
         m_kulit, induk)
    # r20b: gulungan DITENGGELAMKAN LAGI (cy+0,068 -> cy+0,060, r
    # 0,028 -> 0,026). Pelajaran r20a: masih terbaca sebagai sosis
    # melintang di depan kepalan. Kini punggungnya masuk ke dalam
    # permukaan kepalan di tengah dan hanya muncul sebagai punggung
    # halus di sisi — seperti jari terlipat yang membungkus kepalan.
    kapsul(nama + "_GulunganJari", (cx, cy + 0.060, cz + 0.01), 0.026,
           0.15, m_kulit, induk, arah=(1.0, 0.0, 0.0))
    # 4 buku jari di atas gulungan (satu per jari) — diturunkan +
    # diperkecil mengikuti gulungan (cy+0,075 -> cy+0,068; r 0,030 ->
    # 0,027) supaya menonjol ~0,02 saja, bukan deretan manik.
    for i, dx in enumerate([-0.06, -0.02, 0.02, 0.06]):
        bola("%s_BukuJari%d" % (nama, i), (cx + dx, cy + 0.068, cz + 0.045),
             (0.027, 0.025, 0.024), m_kulit, induk)
    # pangkal jempol (thenar): gundukan bulat di sisi luar kepalan
    bola(nama + "_PangkalJempol", (cx + 0.095, cy + 0.04, cz + 0.01),
         (0.05, 0.045, 0.05), m_kulit, induk)
    # r20b: jempol sedikit LEBIH PENDEK lagi (total 0,155 -> 0,145).
    # r20a sudah membaik (tidak lagi seperti tiang), tapi di close-up
    # masih agak panjang untuk kepalan segemuk ini.
    _jari_mulus(nama + "_Jempol", (cx + 0.095, cy + 0.04, cz + 0.04),
                (0.18, 0.08, 0.98), [8.0, 12.0, 0.0],
                [0.055, 0.049, 0.041], [0.033, 0.029, 0.024],
                m_kulit, induk, sudut_samping=[3.0, 4.0, 2.0])


def _tangan_santai_v10(nama, pusat, m_kulit, m_kulit_gelap, induk, arah=1):
    """r16: Tangan santai BULAT (bukan papan): telapak massa bulat +
    4 jari TEBAL yang TERPISAH + panjang bervariasi + lengkung alami
    + jempol menempel di sisi telapak. Pelajaran r15: telapak kubus =
    PAPAN datar bersudut; jari r 0.021 dengan jarak antar-pangkal 0.04
    SALING MENEMPEL (diameter 0.042 > jarak 0.04) jadi dayung; jempol
    lama menjulur diagonal 45 derajat seperti ranting lepas. Target
    AI: telapak bulat gemuk, jari tebal pendek dengan celah jelas,
    jempol menempel di sisi telapak mengarah ke bawah."""
    cx, cy, cz = pusat
    # r18a: telapak LATHE BERBENTUK SENDIRI (bukan bola skala).
    # Pelajaran r17: pengecilan bola 2x tidak cukup — bola yang
    # diskala tetaplah bola (lebar maksimal di tengah, mengecil
    # simetris ke dua ujung). Profil lathe (urut z rendah -> tinggi,
    # seperti PROFIL_TORSO): SEMPIT di pergelangan, MELEBAR ke arah
    # buku jari, menutup membulat di bawah tempat jari keluar.
    # lathe() memusatkan cincin di x=0 -> geser ke cx setelah jadi.
    # r20a: telapak LEBIH LONJONG (bukan bola). Pelajaran r19b: lebar
    # 0,198 vs tinggi 0,23 = hampir bulat, jari menempel seperti stik
    # pada bola. Kini rx maks 0,099 -> 0,088 dan bawah dipanjangkan
    # (cz-0,115 -> cz-0,125): lebar 0,176 vs tinggi 0,24 = oval jelas.
    profil_telapak = [
        (cz - 0.125, 0.030, 0.030, cy),  # ujung bawah (tutup)
        (cz - 0.105, 0.066, 0.046, cy),  # bawah, tempat jari keluar
        (cz - 0.075, 0.086, 0.048, cy),  # pangkal jari
        (cz - 0.040, 0.088, 0.048, cy),  # buku jari — TERLEBAR
        (cz + 0.020, 0.082, 0.048, cy),  # tengah telapak
        (cz + 0.075, 0.064, 0.050, cy),  # atas telapak
        (cz + 0.115, 0.050, 0.046, cy),  # pergelangan — TERSEMPIT
    ]
    telapak = lathe(nama + "_Telapak", profil_telapak, seg=40,
                    bahan=m_kulit, induk=induk)
    telapak.location.x = cx
    # r17: blend pergelangan — bola kecil di sambungan pergelangan
    # (r 0.06) dengan atas telapak; menutup garis jahitan yang
    # terlihat di close-up kiri r16b (tabung pergelangan sedikit
    # lebih lebar dari permukaan telapak di titik sambung).
    # r19b: blend pergelangan DIKECILKAN + DIPIPIHKAN (0,068 ->
    # 0,059, z 0,055 -> 0,038) — r19a menggembung jadi gulungan/ban
    # gemuk melintang di sambungan pergelangan-telapak (close-up
    # kiri); 0,059 masih menutup anak tangga kapsul r 0,06 vs puncak
    # telapak rx 0,052 tanpa menggembung keluar.
    bola(nama + "_PergelanganBlend", (cx, cy, cz + 0.11),
         (0.059, 0.059, 0.038), m_kulit, induk)
    # r20a: thenar BUKAN bola terpisah lagi — tonjolan PIPIH PANJANG
    # yang menempel di sisi telapak. Pelajaran r19b: bola (0,028,
    # 0,036, 0,042) di x 0,056 terbaca sebagai telur kecil yang
    # ditempel di sisi telapak. Kini pusat lebih ke luar (0,078) tapi
    # jauh lebih tipis (rx 0,016) dan panjang di Z (0,050): hanya
    # ~0,010 yang menonjol dari permukaan telapak = gundukan lembut
    # yang menyatu, bukan telur terpisah.
    bola(nama + "_Thenar", (cx + arah * 0.078, cy + 0.005, cz - 0.005),
         (0.016, 0.030, 0.050), m_kulit, induk)
    # r20a: URUTAN JARI BENAR SECARA ANATOMI. Daftar didefinisikan
    # dari SISI JEMPOL ke luar (telunjuk, tengah, manis, kelingking)
    # lalu DICERMINKAN dengan `arah` supaya berlaku untuk tangan kiri
    # (arah=1) dan kanan (arah=-1). Pelajaran r19b: daftar lama
    # ditulis untuk tangan kanan dan dipakai mentah untuk tangan kiri
    # — akibatnya di tangan kiri jari TERPENDEK (kelingking) duduk di
    # samping jempol dan jari terpanjang di sisi luar: urutan terbalik,
    # terbaca cacat. Tiap jari: (offset_x, kipas, dz_pangkal, panjang,
    # jari_r, samping). dz bervariasi = BUSUR BUKU JARI (tengah
    # tertinggi, kelingking terendah) supaya ujung jari tidak sejajar.
    # `samping` = lengkung lateral per sendi (derajat, tanda + = ujung
    # ke -X): ujung jari sedikit mengarah ke tengah telapak, jadi jari
    # mengipas lalu melengkung halus — tidak lagi sejajar seperti lilin.
    jari = [
        # telunjuk: di sisi jempol, panjang kedua
        (0.084, 0.10, -0.072, [0.048, 0.042, 0.036],
         [0.023, 0.021, 0.018], [4.0, 6.0, 5.0]),
        # tengah: TERPANJANG, pangkal TERTINGGI (puncak busur)
        (0.028, 0.03, -0.065, [0.052, 0.046, 0.040],
         [0.024, 0.022, 0.019], [0.0, 2.0, 1.0]),
        # manis: sedikit lebih pendek dari tengah
        (-0.028, -0.03, -0.074, [0.049, 0.043, 0.037],
         [0.023, 0.021, 0.018], [4.0, 6.0, 5.0]),
        # kelingking: JELAS terpendek, pangkal TERENDAH, paling melengkung
        (-0.084, -0.10, -0.080, [0.040, 0.035, 0.030],
         [0.019, 0.017, 0.014], [6.0, 9.0, 7.0]),
    ]
    for i, (dx0, kipas0, dz, panjang, jari_r, samping0) in enumerate(jari):
        dx = arah * dx0
        kipas = arah * kipas0
        # lengkung lateral mengarah ke tengah telapak (tanda berlawanan
        # dengan sisi dx): jari di sisi +X melengkung ke -X, sebaliknya.
        tanda = 1.0 if dx > 0 else -1.0
        samping = [s * tanda for s in samping0]
        _jari_mulus("%s_Jari%d" % (nama, i), (cx + dx, cy + 0.01, cz + dz),
                    (kipas, 0.12, -0.99), [10.0, 18.0, 12.0],
                    panjang, jari_r, m_kulit, induk,
                    sudut_samping=samping)
    # r20b: jempol LEBIH TERLIHAT (pangkal x 0,075 -> 0,082: kini
    # tepat di permukaan sisi telapak, bukan tersembunyi di dalam
    # siluetnya) + sedikit LEBIH PANJANG (total 0,082 -> 0,094) supaya
    # terbaca sebagai jempol yang berbaring di sisi telapak, bukan
    # tab kecil yang mengintip. Tetap berawal dari tonjolan thenar.
    _jari_mulus(nama + "_Jempol", (cx + arah * 0.082, cy + 0.005, cz + 0.02),
                (arah * 0.08, 0.02, -0.99), [4.0, 6.0, 0.0],
                [0.036, 0.032, 0.026], [0.023, 0.021, 0.018],
                m_kulit, induk,
                sudut_samping=[-6.0 * arah, 8.0 * arah, 4.0 * arah])


def _sneaker_v10(nama, sx, induk, m_putih, m_biru, m_abu):
    """Sneakers putih-biru yang dibentuk: sol membulat + badan + ujung
    biru + garis sisi + tali. sx: +1 kanan, -1 kiri."""
    x = sx * 0.19  # r6: ikut jarak kaki baru (0.18 -> 0.19)
    kubus("%s_Sol" % nama, (x, 0.04, 0.022), (0.21, 0.36, 0.04), m_abu, induk)
    kubus("%s_Badan" % nama, (x, 0.05, 0.075), (0.19, 0.32, 0.10), m_putih, induk)
    # ujung depan membulat biru (r3: r1/r2 terlalu besar mendominasi sepatu)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12,
                                         radius=1.0, location=(x, 0.20, 0.07))
    ujung = bpy.context.active_object
    ujung.name = "%s_Ujung" % nama
    ujung.scale = (0.06, 0.04, 0.035)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    ujung.data.materials.append(m_biru)
    _smooth(ujung)
    ujung.parent = induk
    # garis biru sisi luar
    kubus("%s_Garis" % nama, (x + sx * 0.095, 0.05, 0.075), (0.015, 0.20, 0.045),
          m_biru, induk)
    # tali (3 garis putih melintang)
    for i, y in enumerate([0.08, 0.12, 0.16]):
        kubus("%s_Tali_%d" % (nama, i), (x, y, 0.128), (0.13, 0.018, 0.012),
              m_abu, induk)


def make_bowo_v10(nama, lokasi, skala=1.0, pose="jempol"):
    """Pak Bowo v10 (pahat dari nol): torso lathe mengalir + kepala
    berbentuk + rambut metaball + tangan berjari kapsul + rompi navy
    gelap + sneakers. pose: 'jempol' atau 'netral'."""
    bpy.ops.object.empty_add(type="PLAIN_AXES", location=lokasi)
    root = bpy.context.active_object
    root.name = nama
    root.scale = (skala, skala, skala)

    m_rompi = mat_gloss("BowoV10_Rompi", WARNA10["rompi"], 0.5, 0.35)
    m_rompi_gelap = mat("BowoV10_RompiGelap", WARNA10["rompi_gelap"], 0.4)
    # r13: kulit LEBIH LEMBUT — SSS 0.25 -> 0.40 + roughness 0.35 ->
    # 0.30 (wajah referensi Pixar lembut, bukan plastik; kalau jadi
    # terlalu merah/lilin di render, kembalikan ke 0.35/0.25).
    m_kulit = mat_sss("BowoV10_Kulit", WARNA10["kulit"], 0.30, 0.40)
    m_kulit_gelap = mat_sss("BowoV10_KulitGelap", WARNA10["kulit_gelap"], 0.30, 0.40)
    # r13: blush TEKSTUR CAT di material kulit (lihat _pasang_blush_
    # tekstur) — ganti decal mesh r12b. Kalau render lebih jelek,
    # set BLUSH_TEKSTUR=False di atas untuk kembali ke decal.
    if BLUSH_TEKSTUR:
        _pasang_blush_tekstur(m_kulit)
    # r11: pipi pakai mat_fade (alpha radial di tepi) — blush menyatu
    # dengan kulit, bukan oval tegas (tuas BARU, bukan geometri).
    m_pipi = mat_fade("BowoV10_Pipi", WARNA10["pipi"], 0.6, 0.5)
    m_pipi_wash = mat_fade("BowoV10_PipiWash", WARNA10["pipi_wash"], 0.7, 0.5)
    m_rambut = mat_gloss("BowoV10_Rambut", WARNA10["rambut"], 0.5, 0.5)
    # r11: material KUNCI — punggung kunci LEBIH TERANG + LEBIH GLOSSY
    # dari massa (kilau menangkap cahaya) supaya kunci terbaca terpisah
    # lewat KONTRAS MATERIAL, bukan kedalaman geometri (geometri sudah
    # mendatar 4 putaran). Massa tetap gelap + matte.
    # r13: punggung kunci SEDIKIT LEBIH TERANG (0.07 -> 0.08) supaya
    # kilau menangkap cahaya lebih kuat — kontras kilau punggung vs
    # matte lembah makin tegas (rough/spec TETAP 0.32/0.8).
    m_rambut_kunci = mat_gloss("BowoV10_RambutKunci",
                               (0.09, 0.09, 0.11, 1.0), 0.32, 0.8)  # r14: kilau punggung +
    # r9: material GELAP untuk alur pemisah antar-kunci rambut.
    # r10: DIGELAPKAN lagi (0.006 -> 0.003) — garis pemisah lebih tegas.
    # r11: lembah LEBIH MATTE (rough 0.6 -> 0.85, spec 0.3 -> 0.15)
    # supaya bayangan lebih dalam — kontras kilau punggung vs matte
    # lembah.
    # r12: DIGELAPKAN lagi (0.003 -> 0.0015) — garis pemisah antar-kunci
    # lebih tegas, lembah lebih dalam.
    m_rambut_gelap = mat_gloss("BowoV10_RambutGelap", (0.0015, 0.0015, 0.004, 1.0),
                               0.85, 0.15)
    # r9: material BAYANG lembut untuk pita bayangan lembah rambut.
    # r10: DIGELAPKAN (0.022 -> 0.014) + bayang DIPERLEBAR — lembah
    # berbayang lebih kuat.
    # r11: LEBIH MATTE (rough 0.7 -> 0.9, spec 0.2 -> 0.1).
    # r13: DIGELAPKAN (0.008 -> 0.006) — pita bayangan lembah lebih
    # dalam (dipakai dengan radius 0.056 yang lebih lebar).
    m_rambut_bayang = mat_gloss("BowoV10_RambutBayang",
                                (0.006, 0.006, 0.012, 1.0), 0.9, 0.1)
    # r11: material BAYANGAN KULIT — garis bayangan di bawah alis
    # (matte, sedikit lebih gelap dari kulit, bukan hitam).
    m_bayang_kulit = mat_gloss("BowoV10_BayangKulit",
                               (0.52, 0.34, 0.25, 1.0), 0.85, 0.15)
    m_hitam = mat_gloss("BowoV10_Hitam", WARNA10["hitam"], 0.25)
    m_putih = mat("BowoV10_Putih", WARNA10["putih"], 0.35)
    m_celana = mat("BowoV10_Celana", WARNA10["celana"], 0.7)
    m_biru = mat_gloss("BowoV10_Biru", WARNA10["biru_sneaker"], 0.3)
    m_abu = mat("BowoV10_Abu", WARNA10["abu_terang"], 0.4)
    m_zip = mat("BowoV10_Zip", WARNA10["zip"], 0.3)
    m_iris = mat("BowoV10_Iris", WARNA10["iris"], 0.3)
    m_dalam = mat("BowoV10_MulutDalam", WARNA10["mulut_dalam"], 0.5)
    m_lidah = mat("BowoV10_Lidah", WARNA10["lidah"], 0.4)
    m_hijau = mat("BowoV10_HijauLogo", WARNA10["hijau_logo"], 0.4)
    m_biru_logo = mat("BowoV10_BiruLogo", WARNA10["biru_logo"], 0.4)
    m_kuning = mat("BowoV10_KuningLogo", WARNA10["kuning_logo"], 0.4)

    # ---- Kaki: lathe mengalir (paha - lutut - betis - pergelangan) ----
    # r5: kaki dibentuk (paha - lutut - betis mengalir, bukan tabung
    # lurus): pergelangan sempit, betis mengembang, lutut sedikit
    # menyempit, paha lebar; betis sedikit maju ke depan.
    # r5b: r5a masih terlalu samar di kamera — kontras bentuk DIPERKUAT
    # (paha lebih lebar, lutut lebih sempit, betis lebih mengembang).
    # r6: kontras bentuk DIPERKUAT (r5 masih terbaca tabung lurus dari
    # depan): pergelangan lebih sempit, betis lebih mengembang, lutut
    # lebih sempit + sedikit maju, paha lebih lebar; jarak kaki 0.19.
    PROFIL_KAKI = [
        (0.06, 0.070, 0.062, 0.0),
        (0.18, 0.095, 0.085, 0.008),
        (0.34, 0.150, 0.130, 0.015),
        (0.48, 0.088, 0.080, 0.020),
        (0.62, 0.175, 0.155, 0.005),
        (0.78, 0.150, 0.135, 0.0),
    ]
    for sx in (-1, 1):
        kaki = lathe("%s_Kaki_%d" % (nama, sx), PROFIL_KAKI, seg=28,
                     bahan=m_celana, induk=root, subdiv_lv=2)
        kaki.location.x = sx * 0.19
        _sneaker_v10("%s_Sepatu_%d" % (nama, sx), sx, root, m_putih, m_biru, m_abu)

    # ---- Badan: torso kulit lathe + rompi cangkang lathe ----
    lathe(nama + "_Torso", PROFIL_TORSO, seg=40, bahan=m_kulit, induk=root,
          subdiv_lv=2)
    profil_rompi = [(z, rx * 1.055, rz * 1.055, yoff) for (z, rx, rz, yoff)
                    in PROFIL_TORSO if z <= 1.46]
    lathe(nama + "_Rompi", profil_rompi, seg=40, bahan=m_rompi, induk=root,
          subdiv_lv=2)
    # Kerah kemeja (r4b: r4a sayap masih membentuk dasi kupu-kupu —
    # sayap DITEGAKKAN (ujung menunjuk ke bawah-luar seperti kerah
    # kemeja sungguhan), segitiga kemeja dipersempit + diturunkan supaya
    # terbaca sebagai V kemeja, bukan simpul dasi)
    tri = kubus(nama + "_SegitigaKemeja", (0, 0.36, 1.28), (0.10, 0.015, 0.11),
                m_putih, root)
    tri.rotation_euler = (0.18, 0, 0)
    # r5: sayap kerah r4b masih terbaca seperti dasi kupu-kupu — DIGANTI
    # satu pita kerah pipih lurus di leher (bukan dua sayap bertemu di
    # tengah). Segitiga kemeja di bawahnya tetap.
    pita = kubus(nama + "_PitaKerah", (0, 0.335, 1.385), (0.34, 0.015, 0.05),
                 m_putih, root)
    pita.rotation_euler = (0.35, 0, 0)
    for sx in (-1, 1):
        k2 = kubus("%s_KerahRompi_%d" % (nama, sx), (sx * 0.14, 0.32, 1.34),
                   (0.18, 0.04, 0.08), m_rompi, root)
        k2.rotation_euler = (0, 0, -sx * 0.35)
    # Ritsleting tengah (permukaan depan rompi dihitung dari profil)
    y_zip = profil_y(profil_rompi, 1.05) + 0.012
    kubus(nama + "_Zip", (0, y_zip, 1.02), (0.045, 0.02, 0.52), m_zip, root)
    kubus(nama + "_ZipTarik", (0, y_zip + 0.005, 0.78), (0.05, 0.02, 0.08),
          m_zip, root)
    # Kantong bawah (2, dengan flap)
    for sx in (-1, 1):
        y_k = profil_y(profil_rompi, 0.88) + 0.012
        kubus("%s_Kantong_%d" % (nama, sx), (sx * 0.27, y_k, 0.88),
              (0.22, 0.03, 0.16), m_rompi_gelap, root)
        kubus("%s_KantongFlap_%d" % (nama, sx), (sx * 0.27, y_k + 0.005, 0.97),
              (0.22, 0.035, 0.05), m_rompi, root)
    # Name tag "BOWO / CEO / MBG" (dada kanan = +X) — posisi dari profil
    # supaya teks TIDAK pernah ditelan permukaan (pelajaran v9).
    y_nt = profil_y(profil_rompi, 1.16) + 0.015
    kubus(nama + "_NameTag", (0.27, y_nt, 1.16), (0.32, 0.02, 0.20),
          m_rompi_gelap, root)
    teks(nama + "_TeksNameTag", "BOWO\nCEO\nMBG", (0.27, y_nt + 0.025, 1.16),
         0.042, m_putih, root, rot=(1.5708, 0, 3.14159))
    # Logo MBG (dada kiri): 3 titik + teks MBG
    y_lg = profil_y(profil_rompi, 1.16) + 0.015
    kubus(nama + "_LogoPatch", (-0.27, y_lg, 1.16), (0.21, 0.02, 0.16),
          m_rompi_gelap, root)
    for i, (dx, m_dot) in enumerate([(-0.035, m_hijau), (0.0, m_biru_logo),
                                     (0.035, m_kuning)]):
        bpy.ops.mesh.primitive_uv_sphere_add(
            segments=16, ring_count=10, radius=0.02,
            location=(-0.27 + dx, y_lg + 0.018, 1.20))
        d = bpy.context.active_object
        d.name = "%s_LogoDot_%d" % (nama, i)
        d.scale = (1.0, 0.6, 1.0)
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        d.data.materials.append(m_dot)
        d.parent = root
    teks(nama + "_TeksLogo", "MBG", (-0.27, y_lg + 0.025, 1.11), 0.05,
         m_putih, root, rot=(1.5708, 0, 3.14159))

    # ---- Lengan (r4): BUKAN pipa putih — lengan pendek putih (bahu +
    # lengan atas) + lengan bawah KULIT meruncing + siku bulat.
    # Target: kemeja putih lengan pendek seperti referensi, lengan bawah
    # kulit terlihat, bentuk mengalir bahu -> siku -> pergelangan.
    # Kiri: menggantung di luar siluet + jam tangan gelang torus.
    bola(nama + "_Bahu_-1", (-0.52, 0.03, 1.35), (0.13, 0.11, 0.10), m_putih,
         root)
    kapsul(nama + "_LenganAtas_-1", (-0.565, 0.045, 1.27), 0.105, 0.14,
           m_putih, root, arah=(0.12, 0.02, -1.0))
    kapsul(nama + "_LenganBawah_-1", (-0.585, 0.05, 1.16), 0.095, 0.10,
           m_putih, root, arah=(0.10, 0.02, -1.0))
    bola(nama + "_Siku_-1", (-0.595, 0.055, 1.08), (0.07, 0.07, 0.07),
         m_kulit, root)
    kapsul(nama + "_LenganBawahKulit_-1", (-0.60, 0.06, 0.97), 0.072, 0.16,
           m_kulit, root, arah=(0.03, 0.02, -1.0))
    kapsul(nama + "_LenganBawahKulit2_-1", (-0.61, 0.065, 0.83), 0.062, 0.15,
           m_kulit, root, arah=(0.03, 0.02, -1.0))
    kapsul(nama + "_Pergelangan_-1", (-0.615, 0.07, 0.72), 0.06, 0.10, m_kulit,
           root, arah=(0.0, 0.0, -1.0))
    # r20a: gelang jam DIPINDAH KE BAWAH (z 0,75 -> 0,73) + DIKECILKAN
    # (mayor 0,069 -> 0,064). Pelajaran r19b: di z 0,75 kapsul
    # pergelangan sudah mengecil ke arah tutup ujungnya, jadi tepi
    # dalam torus (0,069-0,013=0,056) tidak menyentuh pergelangan —
    # terbaca melayang dengan celah. Di z 0,73 pergelangan masih
    # penuh r 0,06 dan tepi dalam torus kini 0,064-0,013=0,051 < 0,06:
    # gelang MENEMBUS pergelangan 0,009 = menempel, tanpa celah.
    torus(nama + "_JamTangan", (-0.615, 0.07, 0.73), 0.064, 0.013, m_hitam, root)
    _tangan_santai_v10(nama + "_Tangan_-1", (-0.615, 0.07, 0.58), m_kulit,
                       m_kulit_gelap, root, arah=1)
    if pose == "jempol":
        # Kanan TERTEKUK jempol: lengan pendek putih + lengan bawah kulit
        # tertekuk ke depan dada + kepalan + jempol ke atas (referensi).
        bola(nama + "_Bahu_1", (0.52, 0.03, 1.35), (0.13, 0.11, 0.10),
             m_putih, root)
        kapsul(nama + "_LenganAtas_1", (0.565, 0.045, 1.27), 0.105, 0.14,
               m_putih, root, arah=(-0.12, 0.02, -1.0))
        kapsul(nama + "_LenganBawah_1", (0.585, 0.05, 1.16), 0.095, 0.10,
               m_putih, root, arah=(-0.10, 0.02, -1.0))
        bola(nama + "_Siku_1", (0.595, 0.06, 1.08), (0.075, 0.075, 0.075),
             m_kulit, root)
        kapsul(nama + "_LenganBawahKulit_1", (0.52, 0.20, 1.02), 0.07, 0.20,
               m_kulit, root, arah=(-0.44, 0.85, -0.30))
        kapsul(nama + "_LenganBawahKulit2_1", (0.45, 0.33, 0.97), 0.06, 0.16,
               m_kulit, root, arah=(-0.44, 0.85, -0.30))
        kapsul(nama + "_Pergelangan_1", (0.42, 0.40, 0.94), 0.06, 0.12,
               m_kulit, root, arah=(-0.25, 0.92, -0.28))
        _tangan_jempol_v10(nama + "_Tangan_1", (0.40, 0.46, 0.92), m_kulit,
                           m_kulit_gelap, root)
    else:
        bola(nama + "_Bahu_1", (0.52, 0.03, 1.35), (0.13, 0.11, 0.10),
             m_putih, root)
        kapsul(nama + "_LenganAtas_1", (0.565, 0.045, 1.27), 0.105, 0.14,
               m_putih, root, arah=(-0.12, 0.02, -1.0))
        kapsul(nama + "_LenganBawah_1", (0.585, 0.05, 1.16), 0.095, 0.10,
               m_putih, root, arah=(-0.10, 0.02, -1.0))
        bola(nama + "_Siku_1", (0.595, 0.055, 1.08), (0.07, 0.07, 0.07),
             m_kulit, root)
        kapsul(nama + "_LenganBawahKulit_1", (0.60, 0.06, 0.97), 0.072, 0.16,
               m_kulit, root, arah=(-0.03, 0.02, -1.0))
        kapsul(nama + "_LenganBawahKulit2_1", (0.61, 0.065, 0.83), 0.062, 0.15,
               m_kulit, root, arah=(-0.03, 0.02, -1.0))
        kapsul(nama + "_Pergelangan_1", (0.615, 0.07, 0.72), 0.06, 0.10,
               m_kulit, root, arah=(0.0, 0.0, -1.0))
        _tangan_santai_v10(nama + "_Tangan_1", (0.615, 0.07, 0.58), m_kulit,
                           m_kulit_gelap, root, arah=-1)

    # ---- Leher + kepala berbentuk ----
    silinder(nama + "_Leher", (0, 0, 1.48), 0.13, 0.22, m_kulit, root)
    kepala_obj = kepala_berbentuk(nama + "_Kepala", (0, 0, 1.74), 0.40,
                                 m_kulit, root)
    # r11: pohon BVH permukaan kepala (untuk mengukur jalur alis +
    # garis bayangan dari permukaan — seperti ombak rambut). Mesh
    # kepala berkoordinat LOKAL (objek di (0,0,1.74)) — _ukur_jalur
    # dipanggil dengan z_shift = lokasi z objek.
    me_kepala = kepala_obj.data
    tree_kepala = BVHTree.FromPolygons(
        [v.co.copy() for v in me_kepala.vertices],
        [tuple(p.vertices) for p in me_kepala.polygons])
    z_kepala = kepala_obj.location.z
    rambut_obj = rambut_metaball(nama + "_Rambut", root, m_rambut)
    # r6: ombak rambut sebagai lapisan tabung meruncing yang menyatu
    # dengan permukaan massa (lihat _ombak_rambut) — BUKAN kunci kapsul.
    # r7: kunci diperdalam (3 kunci + alur gelap pemisah).
    # r11: punggung kunci pakai m_rambut_kunci (terang + glossy) —
    # kontras material, bukan geometri.
    _ombak_rambut(nama + "_Ombak", root, m_rambut_kunci, m_rambut_gelap,
                  rambut_obj, m_bayang=m_rambut_bayang)
    # r5: KUNCI KAPSUL DIHAPUS TOTAL — pendekatan _untaian r4 GAGAL
    # (sambungan antar-kapsul terbaca seperti ulat/cacing, satu untaian
    # menjulur seperti antena). Rambut kini SATU massa bergelombang:
    # ombak dipahat langsung ke dalam massa metaball (lihat
    # rambut_metaball) + sapuan samping — tanpa untaian terpisah.

    # ---- Wajah: mata besar beriris + alis + pipi + hidung + mulut ----
    for sx in (-1, 1):
        torus("%s_Kacamata_%d" % (nama, sx), (sx * 0.16, 0.375, 1.80),
              0.12, 0.012, m_hitam, root)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16,
                                             radius=1.0,
                                             location=(sx * 0.16, 0.36, 1.80))
        mata = bpy.context.active_object
        mata.name = "%s_Mata_%d" % (nama, sx)
        mata.scale = (0.085, 0.035, 0.09)
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        mata.data.materials.append(m_putih)
        _smooth(mata)
        mata.parent = root
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16,
                                             radius=1.0,
                                             location=(sx * 0.16, 0.385, 1.80))
        iris = bpy.context.active_object
        iris.name = "%s_Iris_%d" % (nama, sx)
        iris.scale = (0.05, 0.02, 0.053)
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        iris.data.materials.append(m_iris)
        _smooth(iris)
        iris.parent = root
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10,
                                             radius=1.0,
                                             location=(sx * 0.16, 0.40, 1.80))
        pupil = bpy.context.active_object
        pupil.name = "%s_Pupil_%d" % (nama, sx)
        pupil.scale = (0.027, 0.015, 0.029)
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        pupil.data.materials.append(m_hitam)
        _smooth(pupil)
        pupil.parent = root
        bpy.ops.mesh.primitive_uv_sphere_add(segments=12, ring_count=8,
                                             radius=1.0,
                                             location=(sx * 0.145, 0.41, 1.825))
        kilat = bpy.context.active_object
        kilat.name = "%s_Kilat_%d" % (nama, sx)
        kilat.scale = (0.013, 0.01, 0.013)
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        kilat.data.materials.append(m_putih)
        _smooth(kilat)
        kilat.parent = root
        # r11: alis DIUKUR dari permukaan kepala (raycast, seperti
        # ombak rambut) — jalur y lama diukur dari kepala yang SALAH
        # (bug koordinat r11: permukaan tidak pernah dideformasi,
        # jadi alis melayang ~0.07 di depan dahi). Kini alis menempel
        # di permukaan yang SUDAH dideformasi (tulang alis aktif).
        # Radius + material TETAP seperti r8b (tipis, melengkung,
        # meruncing — sudah terbaca sebagai alis).
        # r11b: r11a ujung luar alis MENJUNTAI ke bawah (ekspresi
        # murung, bukan percaya diri) — jalur DIRATAKAN: ujung dalam +
        # luar DINAIKKAN (z 1.922 -> 1.928/1.931), puncak sedikit
        # diturunkan — busur lebih datar, alis percaya diri.
        jalur_alis_xz = [
            (sx * 0.07, 1.928), (sx * 0.14, 1.939), (sx * 0.21, 1.941),
            (sx * 0.26, 1.936), (sx * 0.28, 1.931),
        ]
        pusat_alis = _ukur_jalur(tree_kepala, jalur_alis_xz, 0.004,
                                 z_shift=z_kepala)
        if pusat_alis is not None:
            _tabung_meruncing("%s_Alis_%d" % (nama, sx), pusat_alis, 0.013,
                              m_rambut, root)
        # r11: GARIS BAYANGAN di bawah alis — ide BARU untuk tulang
        # alis (4 pendekatan tonjolan gagal). Bukan tonjolan: tabung
        # tipis material bayangan kulit di lipatan bawah alis — trik
        # yang sama dengan alur gelap rambut (tabung gelap sedikit di
        # bawah permukaan terbaca sebagai garis bayangan). Garis ini
        # membuat punggung di atasnya terbaca sebagai tulang alis.
        # z 0.028 di bawah alis (di atas mata, tidak menutupi iris).
        # r11b: r11a garis terlalu samar — DIPERKUAT sedikit (radius
        # 0.012 -> 0.013, pusat 0.002 -> 0.001 di bawah permukaan).
        jalur_bayang_alis = [
            (sx * 0.07, 1.900), (sx * 0.14, 1.911), (sx * 0.21, 1.913),
            (sx * 0.26, 1.908), (sx * 0.28, 1.903),
        ]
        pusat_bayang = _ukur_jalur(tree_kepala, jalur_bayang_alis, 0.001,
                                   z_shift=z_kepala)
        if pusat_bayang is not None:
            _tabung_meruncing("%s_BayangAlis_%d" % (nama, sx),
                              pusat_bayang, 0.013, m_bayang_kulit, root)
        # r15: LIPATAN DAHI di atas alis — ide BARU untuk tulang alis
        # (5 pendekatan tonjolan gagal + garis bayangan r11 di BAWAH
        # alis hanya samar). Bukan tonjolan: garis gelap tipis DI ATAS
        # alis, cermin garis bayangan bawah — pita di antara kedua
        # garis terbaca sebagai tulang alis, seperti kerut dahi di
        # referensi. Diukur dari permukaan kepala seperti alis.
        jalur_lipat_dahi = [
            (sx * 0.07, 1.958), (sx * 0.14, 1.969), (sx * 0.21, 1.971),
            (sx * 0.26, 1.966), (sx * 0.28, 1.961),
        ]
        pusat_lipat = _ukur_jalur(tree_kepala, jalur_lipat_dahi, 0.001,
                                  z_shift=z_kepala)
        if pusat_lipat is not None:
            _tabung_meruncing("%s_LipatDahi_%d" % (nama, sx),
                              pusat_lipat, 0.011, m_bayang_kulit, root)
        # r9b: PUNGGUNG TULANG ALIS DIHAPUS — r9a punggung tabung kulit
        # di atas alis terbaca seperti DUA BENJOLAN pucat di dahi
        # (bukan tulang alis), jadi dibuang total; dimensi dahi kini
        # hanya dari tonjolan Gaussian yang DIPERLEBAR di
        # kepala_berbentuk (lihat atas). Alis r8 TIDAK diubah.
        # pipi merona (r4: r3 bola menempel seperti stiker — kini pipih,
        # lebar, dan hampir rata dengan permukaan wajah: hanya kubah
        # dangkal yang tampak, menyatu dengan tonjolan pipi kepala)
        # r6: permukaan pipi maju ~0.03 karena tulang pipi ditegaskan —
        # decal DIGESER keluar (y 0.30 -> 0.33) supaya tetap di permukaan.
        # r9: pipi r8 masih oval pink datar seperti stiker — DILEMBUTKAN:
        # warna lebih lembut + kubah LEBIH PIPIH + LEBIH LEBAR (hanya
        # kubah dangkal yang tampak) + sapuan wash LEBIH BESAR di
        # bawahnya (warna antara kulit dan pink, sangat pipih) supaya
        # tepi pipi bergradasi menyatu dengan wajah, bukan oval tegas.
        # r9b: r9a malah jadi cakram PUCAT BESAR (wash terlalu lebar +
        # terlalu pucat, mendominasi wajah bawah) — DIPERKECIL: wash
        # lebih kecil + lebih dekat ke warna kulit + lebih tenggelam,
        # inti blush lebih kecil + sedikit lebih pink + lebih tenggelam
        # (hanya kubah sangat dangkal yang tampak).
        # r10: GANTI DECAL DATAR dengan MESH BERKUBAH — inti blush kini
        # bola yang DITENGGELAMKAN DALAM ke wajah (pusat y 0.306, skala
        # Y 0.034): hanya kubah lembut yang menonjol ~0.01 dari
        # permukaan, tepinya menyatu dengan wajah (bukan oval tegas
        # tempel). Kalau malah memburuk seperti wash r9a, kembalikan ke
        # pipi r9b (wash 0.105/0.006/0.078 di y 0.324 + inti
        # 0.082/0.010/0.060 di y 0.327).
        # r10b: r10a kubah membantu sedikit tapi pipi masih oval — kubah
        # DIPERTEBAL (Y 0.034 -> 0.040, pusat 0.306 -> 0.304, menonjol
        # ~0.013) + wash DIPERKECIL (0.110 -> 0.095, supaya tidak
        # melebihi kubah — halo pucat di sekeliling inti yang bikin
        # tepi oval terbaca) + wash lebih tenggelam (y 0.320 -> 0.318).
        # r12: BENTUK OVAL DIPATAHKAN — blush referensi Pixar BUKAN oval:
        # sapuan lembut miring mengikuti tulang pipi (ujung luar lebih
        # tinggi), tidak simetris. (a) inti DIPERKECIL (0.092/0.068 ->
        # 0.075/0.052) + DINAIKKAN (z 1.60 -> 1.635, tepat di bawah mata
        # seperti referensi) + DIMIRINGKAN (rotasi Y -sx*0.45: ujung luar
        # naik); (b) BLOK KEDUA kecil di diagonal atas-luar (0.042/
        # 0.032 di (sx*0.285, 1.68)) yang menyatu dengan inti — gabungan
        # dua kubah + fade radial TIDAK lagi membentuk oval bersih;
        # (c) wash DIPERKECIL + dimiringkan mengikuti inti; (d) warna
        # inti lebih hangat (lihat WARNA10 pipi). Kalau malah memburuk,
        # kembalikan ke pipi r10b (wash 0.095/0.008/0.070 di y 0.318 +
        # inti 0.092/0.040/0.068 di y 0.304, tanpa miring).
        # r12b: MODULASI OUTLINE — r12a membuktikan kubah elips, walau
        # dimiringkan + diperkecil, TETAP terbaca oval dari kamera depan
        # (elips yang dimiringkan tetap elips). Tuas BARU: outline kubah
        # dibuat BERGELOMBANG — radius tiap vertex dimodulasi sudut
        # (1 + 0.22*sin(3t) + 0.10*sin(5t), fase beda tiap patch) supaya
        # siluetnya splat tidak beraturan, bukan oval bersih. Mesh tetap
        # kubah tenggelam yang sama (duduk di permukaan wajah tidak
        # berubah); hanya outline-nya yang tidak beraturan. Dipakai ke
        # wash + inti + blok atas (fase beda supaya ketiganya tidak
        # membentuk pola yang sama). Kalau malah terlihat bercak
        # bergerigi, kembalikan ke pipi r12a (tanpa modulasi).
        def _pecah_oval(obj, fase):
            for v in obj.data.vertices:
                t = math.atan2(v.co.z, v.co.x)
                f = (1.0 + 0.22 * math.sin(3 * t + fase) +
                     0.10 * math.sin(5 * t + fase * 1.7))
                v.co.x *= f
                v.co.z *= f
        # r13: decal wash TIDAK dibuat kalau blush tekstur aktif
        # (BLUSH_TEKSTUR=True) — pipi kini dilukis di material kulit.
        if not BLUSH_TEKSTUR:
            bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12,
                                                 radius=1.0,
                                                 location=(sx * 0.24, 0.318, 1.625))
            wash = bpy.context.active_object
            wash.name = "%s_PipiWash_%d" % (nama, sx)
            wash.scale = (0.085, 0.008, 0.058)
            bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
            _pecah_oval(wash, 0.3)
            wash.rotation_euler = (0, -sx * 0.40, 0)
            wash.data.materials.append(m_pipi_wash)
            _smooth(wash)
            wash.parent = root
        if not BLUSH_TEKSTUR:
            bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12,
                                                 radius=1.0,
                                                 location=(sx * 0.235, 0.302, 1.635))
            pipi = bpy.context.active_object
            pipi.name = "%s_Pipi_%d" % (nama, sx)
            pipi.scale = (0.075, 0.040, 0.052)
            bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
            _pecah_oval(pipi, 0.7)
            pipi.rotation_euler = (0, -sx * 0.45, 0)
            pipi.data.materials.append(m_pipi)
            _smooth(pipi)
            pipi.parent = root
        if not BLUSH_TEKSTUR:
            bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10,
                                                 radius=1.0,
                                                 location=(sx * 0.285, 0.304, 1.68))
            pipi2 = bpy.context.active_object
            pipi2.name = "%s_PipiAtas_%d" % (nama, sx)
            pipi2.scale = (0.042, 0.028, 0.032)
            bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
            _pecah_oval(pipi2, 1.9)
            pipi2.rotation_euler = (0, -sx * 0.45, 0)
            pipi2.data.materials.append(m_pipi)
            _smooth(pipi2)
            pipi2.parent = root
        # telinga (pipih + lekuk dalam)
        # r7: telinga r6 seperti gagang kecil (menjulur keluar, terlalu
        # besar) — DIPERKECIL + DIRAPATKAN ke kepala + ujung atas
        # dimiringkan ke arah kepala supaya menempel, bukan menjulur.
        # r11: mahkota MELEBAR setelah bug koordinat diperbaiki (radius
        # X di z=1.74 jadi 0.424, dulu 0.314) — telinga DIGESER keluar
        # (x 0.405 -> 0.46) supaya tidak tertelan kepala.
        bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12,
                                             radius=1.0,
                                             location=(sx * 0.46, -0.01, 1.74))
        tel = bpy.context.active_object
        tel.name = "%s_Telinga_%d" % (nama, sx)
        tel.scale = (0.038, 0.028, 0.068)
        tel.rotation_euler = (0, -sx * 0.15, 0)
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        tel.data.materials.append(m_kulit)
        _smooth(tel)
        tel.parent = root
    # jembatan + gagang kacamata
    kubus(nama + "_JembatanKacamata", (0, 0.375, 1.80), (0.09, 0.02, 0.02),
          m_hitam, root)
    for sx in (-1, 1):
        t = silinder("%s_GagangKacamata_%d" % (nama, sx), (sx * 0.28, 0.28, 1.80),
                     0.012, 0.28, m_hitam, root)
        t.rotation_euler = (1.5708, 0, 0)
    # hidung menonjol: lathe tetesan, sumbu diputar ke +Y (maju), ujung
    # sedikit ke bawah (r2: r1 terlalu kecil, hampir tidak terlihat)
    PROFIL_HIDUNG = [
        (0.00, 0.070, 0.060, 0.0),
        (0.02, 0.065, 0.055, 0.0),
        (0.05, 0.055, 0.048, 0.0),
        (0.08, 0.040, 0.035, 0.0),
        (0.10, 0.015, 0.012, 0.0),
    ]
    hidung = lathe(nama + "_Hidung", PROFIL_HIDUNG, seg=24, bahan=m_kulit,
                   induk=root, subdiv_lv=1)
    hidung.location = (0, 0.37, 1.66)
    hidung.rotation_euler = (-1.72, 0, 0)
    # r4: hidung r3 tonjolan sederhana — diperbesar 1.3x + sayap lubang
    # hidung supaya bentuknya tegas (bukan sekadar benjolan bulat).
    bpy.context.view_layer.objects.active = hidung
    hidung.scale = (1.3, 1.3, 1.3)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    for sx in (-1, 1):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10,
                                             radius=1.0,
                                             location=(sx * 0.055, 0.42, 1.62))
        sayap = bpy.context.active_object
        sayap.name = "%s_SayapHidung_%d" % (nama, sx)
        sayap.scale = (0.022, 0.018, 0.02)
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        sayap.data.materials.append(m_kulit)
        _smooth(sayap)
        sayap.parent = root
    # mulut SENYUM TERBUKA (r4: r3 oval merah menempel seperti stiker —
    # kini semua bagian dipasang RATA dengan permukaan wajah: hanya
    # penampang yang tampak, terbaca sebagai lubang senyum, bukan stiker)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=1.0,
                                         location=(0, 0.32, 1.562))
    mulut = bpy.context.active_object
    mulut.name = nama + "_MulutDalam"
    mulut.scale = (0.115, 0.028, 0.048)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    mulut.data.materials.append(m_dalam)
    _smooth(mulut)
    mulut.parent = root
    # sudut senyum terangkat (2 titik gelap di ujung mulut, sedikit naik)
    for sx in (-1, 1):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10,
                                             radius=1.0,
                                             location=(sx * 0.105, 0.335, 1.578))
        sudut = bpy.context.active_object
        sudut.name = "%s_SudutMulut_%d" % (nama, sx)
        sudut.scale = (0.018, 0.018, 0.018)
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        sudut.data.materials.append(m_dalam)
        _smooth(sudut)
        sudut.parent = root
    # gigi atas: strip putih tipis, depan rata dengan permukaan wajah
    kubus(nama + "_Gigi", (0, 0.345, 1.588), (0.13, 0.016, 0.032), m_putih, root)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=10, radius=1.0,
                                         location=(0, 0.315, 1.535))
    lidah = bpy.context.active_object
    lidah.name = nama + "_Lidah"
    lidah.scale = (0.065, 0.02, 0.028)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    lidah.data.materials.append(m_lidah)
    _smooth(lidah)
    lidah.parent = root

    parts = {"root": root}
    return root, parts
