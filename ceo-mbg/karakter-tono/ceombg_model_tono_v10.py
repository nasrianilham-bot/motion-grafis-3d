# Tono v10 — PAHAT dari nol (Bos 3 Des 2026 11:24 WIB: "Sekarang kita
# buat karakter yng lainnya lagi dulu" — Tono dulu, lawan main Bowo di
# episode 1). Desain DIKUNCI (CHARACTER-SHEET.md): kurus, tinggi, umur
# ±20, topi merah-putih SELALU miring, kaos garis merah-putih HARUS
# kelihatan di kiri-kanan badan, celemek krem kebesaran tapi LEBIH
# SEMPIT dari v8.2, sandal jepit, mata setengah mengantuk, senyum polos.
# Larangan: jangan terlihat pintar/rapi.
#
# Perbaikan atas v8.2 (yang dikeluhkan Bos):
#  (a) celemek v8.2 = papan putih BESAR menutupi kaos garis -> kini
#      cangkang MELENGKUNG (partial lathe) yang menempel di torso,
#      lebar ~0.32 (bukan 0.50) — kaos garis kelihatan di kiri-kanan.
#  (b) lidah topi v8.2 = lempeng gelap -> kini elipsoid PIPIH TIPIS
#      (tebal 0.028), merah, miring ke bawah, ujung membulat.
#  (c) kaki v8.2 = paku meruncing -> kini lathe mengalir (paha-lutut-
#      betis-pergelangan) + telapak kaki + sandal jepit bertali.
#  (d) tangan v8.2 = bola tanpa jari -> kini tangan berjari r20 Bowo:
#      _jari_mulus (satu mesh mulus, radius C1-kontinu, smoothstep,
#      TANPA tonjolan Gaussian di sendi), urutan jari dari sisi jempol
#      (tengah terpanjang, kelingking terpendek), telapak lathe lonjong
#      ramping, thenar pipih menyatu.
# Teknik sama seperti Bowo v10 (ceombg_model_v10.py): lathe, kapsul,
# kepala dideformasi, metaball TIDAK dipakai untuk Tono (rambut hanya
# jambul kecil di bawah topi — topi menutupi sebagian besar kepala).
# File BARU — JANGAN timpa ceombg_model.py (v8.2, fallback) /
# ceombg_model_v9.py / ceombg_model_v10.py (Bowo).
import sys
import math
sys.path.insert(0, "/home/hatch/workspace/kerjaan/04-Konten-Video/ceo-mbg/episode-01/work")
sys.path.insert(0, "/home/hatch/workspace/kerjaan/04-Konten-Video/ceo-mbg/karakter-bowo/work")
from ceombg_model import (mat, kubus, silinder, torus, subdiv, bevel,
                          _smooth, bola, arahkan_kamera_ke)
from ceombg_model_v10 import (lathe, kapsul, _jari_mulus,
                              _tabung_meruncing, _ukur_jalur,
                              mat_sss, mat_gloss)
import bpy
import bmesh
from mathutils import Vector
from mathutils.bvhtree import BVHTree

WARNA_TONO = {
    "kulit": (0.76, 0.46, 0.29, 1.0),        # sawo matang HANGAT
    # (v10c: v10b 0.72/0.47/0.32 terbaca PUCAT di hero — digelapkan +
    # dihangatkan; v10a 0.80/0.55/0.38 seperti bola putih)
    "merah": (0.85, 0.08, 0.08, 1.0),        # merah topi/kaos (WARNA
    # kunci v8, diperdalam)
    "putih": (1.0, 1.0, 1.0, 1.0),
    "krem": (0.92, 0.84, 0.70, 1.0),         # celemek krem (v10b:
    # v10a 0.96/0.90/0.78 terbaca PUTIH POLOS — digelapkan supaya
    # beda dari kaos putih)
    "krem_gelap": (0.85, 0.78, 0.62, 1.0),   # tali celemek
    "celana": (0.22, 0.22, 0.24, 1.0),       # celana gelap
    "cokelat": (0.45, 0.30, 0.15, 1.0),      # sandal jepit
    "rambut": (0.035, 0.035, 0.05, 1.0),     # hitam pekat
    "hitam": (0.08, 0.08, 0.08, 1.0),
    "iris": (0.30, 0.18, 0.08, 1.0),         # iris cokelat
    "mulut": (0.35, 0.08, 0.08, 1.0),        # garis senyum
}

# Tinggi total ~2.32 (topi) — SEDIKIT lebih tinggi dari Bowo (2.25):
# Tono kurus-tinggi, Bowo gemuk-pendek. Kepala pusat z 1.88, r 0.32.
KEPALA_Z = 1.88
KEPALA_R = 0.32


def kepala_tono(nama, lokasi, radius, bahan, induk=None):
    """Kepala Tono: bola yang dideformasi — wajah KURUS PANJANG, bukan
    bulat gemuk seperti Bowo. Pelajaran bug r11 Bowo: mesh bola ada di
    koordinat LOKAL (pusat (0,0,0)) — normalisasi dari koordinat lokal,
    JANGAN kurangi cz. Tanpa blush (Tono tidak merona seperti Bowo)."""
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32,
                                         radius=radius, location=lokasi)
    o = bpy.context.active_object
    o.name = nama
    me = o.data
    for v in me.vertices:
        x = v.co.x / radius
        y = v.co.y / radius
        z = v.co.z / radius
        nx, ny, nz = x, y, z
        # rahang/dagu mengecil LEBIH KUAT dari Bowo (0.24 -> 0.34):
        # wajah kurus, dagu sempit.
        t = max(0.0, min(1.0, (-nz - 0.15) / 0.85))
        s = 1.0 - 0.34 * (t * t)
        nx *= s
        ny *= (1.0 - 0.12 * t)
        # kepala lebih SEMPIT (x 0.95, Bowo 1.06): wajah lonjong.
        # pipi SEDIKIT saja (0.06, Bowo 0.18): Tono kurus, pipi tidak
        # penuh — hanya tonjolan halus supaya wajah tidak datar.
        pipi = math.exp(-(((abs(nx) - 0.55) ** 2) / 0.08 +
                          ((nz + 0.18) ** 2) / 0.12)) if ny > 0 else 0.0
        nx *= (1.0 + 0.06 * pipi)
        ny += 0.04 * pipi
        # dahi sedikit maju di atas
        t2 = max(0.0, min(1.0, (nz - 0.35) / 0.65))
        ny += 0.04 * t2 * t2 * (1.0 if ny > 0 else 0.0)
        if ny > 0:
            # tulang alis KECIL (0.10, Bowo 0.16): alis Tono tipis,
            # tidak menonjol — dia polos, bukan tegas.
            alis = math.exp(-(((abs(nx) - 0.28) ** 2) / 0.30 +
                              ((nz - 0.58) ** 2) / 0.025))
            ny += 0.10 * alis
            # jembatan hidung lembut
            jembatan = math.exp(-((nx ** 2) / 0.02 +
                                  ((nz - 0.30) ** 2) / 0.10))
            ny += 0.05 * jembatan
            # dagu maju sedikit + MEMANJANG ke bawah (wajah lonjong):
            # vertex di bawah dagu ditarik ke bawah 0.06.
            dagu = math.exp(-((nx ** 2) / 0.06 +
                              ((nz + 0.78) ** 2) / 0.04))
            ny += 0.05 * dagu
        # pelipis sedikit masuk
        pelipis = math.exp(-(((abs(nx) - 0.82) ** 2) / 0.02 +
                             ((nz - 0.30) ** 2) / 0.10))
        nx *= (1.0 - 0.03 * pelipis)
        # dagu memanjang: z di bawah -0.7 ditarik ke bawah
        if nz < -0.70:
            nz -= 0.06 * (-nz - 0.70)
        # belakang kepala diratakan
        if ny < -0.55:
            ny = -0.55 + (ny + 0.55) * 0.55
        v.co.x = nx * radius * 0.95
        v.co.y = ny * radius
        v.co.z = nz * radius
    o.data.materials.append(bahan)
    if induk:
        o.parent = induk
    subdiv(o, 2)
    return o


def panel_lengkung(nama, profil, setengah_sudut, bahan, induk, seg=28,
                   lipatan=None):
    """Cangkang depan MELENGKUNG (partial lathe) — dipakai celemek:
    mengikuti elips torso, hanya busur depan (theta -sudut..+sudut
    mengitari +Y), tanpa tutup. profil: (z, rx, rz, yoff).
    Jauh lebih baik dari kubus datar v8.2 (papan putih).
    lipatan=(n, amp) — IDE BARU v10c: alur kain vertikal; radius
    dimodulasi sin(n*|th|) supaya SIMETRIS kiri-kanan (sin biasa
    akan miring sebelah). Permukaan tidak lagi datar seperti papan:
    cahaya Key menangkap punggung lipatan + bayangan di lembahnya."""
    mesh = bpy.data.meshes.new(nama)
    obj = bpy.data.objects.new(nama, mesh)
    bpy.context.collection.objects.link(obj)
    bm = bmesh.new()
    rings = []
    for (z, rx, rz, yoff) in profil:
        ring = []
        for i in range(seg + 1):
            th = -setengah_sudut + 2.0 * setengah_sudut * i / seg
            mult = 1.0
            if lipatan is not None:
                n, amp = lipatan
                mult = 1.0 + amp * math.sin(n * abs(th))
            ring.append(bm.verts.new((rx * mult * math.sin(th),
                                      yoff + rz * mult * math.cos(th), z)))
        rings.append(ring)
    for r in range(len(rings) - 1):
        for i in range(seg):
            bm.faces.new((rings[r][i], rings[r][i + 1],
                          rings[r + 1][i + 1], rings[r + 1][i]))
    bm.to_mesh(mesh)
    bm.free()
    for p in mesh.polygons:
        p.use_smooth = True
    if bahan:
        mesh.materials.append(bahan)
    if induk:
        obj.parent = induk
    return obj


def _pita_garis(nama, z_tengah, rx, rz, yoff, bahan, induk):
    """Pita garis kaos: lathe 4 cincin — ujung MENYEMPIT ke dalam
    torso (rx-0.012 < rx torso) supaya tutup kipasnya tersembunyi di
    dalam badan, hanya tonjolan tengah (rx+0.006) yang tampak sebagai
    garis. JANGAN pakai torus: penampang torso elips, torus bulat
    akan melayang di depan/belakang."""
    profil = [(z_tengah - 0.028, rx - 0.012, rz - 0.012, yoff),
              (z_tengah - 0.012, rx + 0.006, rz + 0.006, yoff),
              (z_tengah + 0.012, rx + 0.006, rz + 0.006, yoff),
              (z_tengah + 0.028, rx - 0.012, rz - 0.012, yoff)]
    return lathe(nama, profil, seg=40, bahan=bahan, induk=induk,
                 subdiv_lv=1)


def _tangan_tono(nama, pusat, m_kulit, induk, arah=1, arah_z=1):
    """Tangan Tono: RAMPING + JARI PANJANG (bukan gemuk seperti Bowo).
    Telapak lathe lonjong ramping (rx maks 0.064, Bowo 0.088), jari
    lebih panjang + lebih tipis. Urutan jari dari SISI JEMPOL
    (pelajaran r20 Bowo: urutan terbalik = cacat anatomi) + _jari_mulus
    C1-kontinu (pelajaran r19: tanpa tonjolan Gaussian di sendi).
    arah: 1 = tangan kiri karakter (-X), -1 = tangan kanan (+X).
    arah_z: 1 = jari ke bawah (netral), -1 = jari ke atas (pose sapa/
    garuk kepala) — sudut + samping ikut dibalik supaya lengkung
    tetap mengarah ke telapak."""
    cx, cy, cz = pusat
    az = arah_z
    # telapak lathe ramping: sempit di pergelangan, melebar ke buku
    # jari, menutup membulat di bawah tempat jari keluar. Profil
    # diurutkan menaik (z) supaya normal lathe tetap keluar — untuk
    # arah_z=-1 profilnya cermin, lalu di-sort.
    # v10c (pelajaran r18/r20 Bowo): telapak DIBENTUK ULANG — v10b
    # telapak seperti TELUR (simetris atas-bawah) + pangkal jari di
    # ujung SEMPIT (dz -0.033..-0.047, di luar siluet telapak) -> jari
    # terbaca MENEMPEL dengan CELAH LATAR di antaranya. Kini: ujung
    # atas LEBIH LEBAR dari lengan bawah (rx 0.040 > 0.038) supaya
    # sambungan pergelangan TERTELAN; pangkal jari DINAIKKAN ke zona
    # lebar (dz -0.025..-0.037) + dx DIPERSEMPIT (±0.048) supaya
    # pangkal jari TERTANAM di dalam telapak, tanpa celah.
    profil_telapak = sorted([
        (cz - 0.09 * az, 0.022, 0.020, cy),
        (cz - 0.075 * az, 0.036, 0.028, cy),
        (cz - 0.05 * az, 0.047, 0.033, cy),
        (cz - 0.02 * az, 0.052, 0.036, cy),
        (cz + 0.01 * az, 0.051, 0.037, cy),
        (cz + 0.05 * az, 0.047, 0.037, cy),
        (cz + 0.09 * az, 0.040, 0.035, cy),
    ])
    telapak = lathe(nama + "_Telapak", profil_telapak, seg=40,
                    bahan=m_kulit, induk=induk)
    telapak.location.x = cx
    # blend pergelangan DIKECILKAN + DIPIPIHKAN (pelajaran r19 Bowo:
    # bola blend yang digemukkan jadi GULUNGAN — v10b 0.038 masih
    # terbaca jahitannya; kini 0.034 + pipih 0.018 + digeser ke
    # cz+0.07 supaya menutup sambungan tanpa menggembung)
    bola(nama + "_PergelanganBlend", (cx, cy, cz + 0.07 * az),
         (0.034, 0.034, 0.018), m_kulit, induk)
    # thenar pipih panjang menyatu (pelajaran r20a Bowo: bukan bola
    # terpisah) — v10c digeser KE DALAM (x 0.058 -> 0.048) + dipipihkan
    # supaya tidak menonjol sendiri di sisi telapak
    bola(nama + "_Thenar", (cx + arah * 0.048, cy + 0.005, cz - 0.005 * az),
         (0.010, 0.022, 0.036), m_kulit, induk)
    # Urutan dari sisi jempol: telunjuk, tengah (TERPANJANG), manis,
    # kelingking (TERPENDEK). (dx0, kipas, dz, panjang, jari_r, samping)
    # v10c: pangkal jari DINAIKKAN + DIPERSEMPIT (lihat di atas) —
    # v10b: dx ±0.060 + dz -0.033..-0.047 = pangkal di LUAR siluet
    # telapak -> celah latar antar jari. Panjang + lengkung + ujung
    # runcing tetap dari v10b.
    jari = [
        (0.048, 0.16, -0.030, [0.055, 0.049, 0.043],
         [0.019, 0.016, 0.011], [8.0, 12.0, 10.0]),
        (0.018, 0.05, -0.025, [0.060, 0.054, 0.047],
         [0.020, 0.017, 0.012], [0.0, 4.0, 2.0]),
        (-0.018, -0.05, -0.031, [0.056, 0.050, 0.044],
         [0.019, 0.016, 0.011], [8.0, 12.0, 10.0]),
        (-0.048, -0.16, -0.037, [0.046, 0.041, 0.036],
         [0.016, 0.013, 0.010], [12.0, 18.0, 14.0]),
    ]
    for i, (dx0, kipas0, dz, panjang, jari_r, samping0) in enumerate(jari):
        dx = arah * dx0
        kipas = arah * kipas0
        tanda = 1.0 if dx > 0 else -1.0
        samping = [s * az * tanda for s in samping0]
        _jari_mulus("%s_Jari%d" % (nama, i), (cx + dx, cy + 0.01, cz + dz * az),
                    (kipas, 0.12, -0.99 * az), [10.0 * az, 18.0 * az, 12.0 * az],
                    panjang, jari_r, m_kulit, induk,
                    sudut_samping=samping)
    # jempol ramping di sisi telapak — v10c: pangkal MASUK KE DALAM
    # telapak (pelajaran r18 Bowo: jempol di bidang tengah telapak,
    # setengah tertanam, mengikuti siluet telapak) + DIPANJANGKAN
    # (total 0.106 -> 0.124): v10b pangkal di x 0.064 (DI LUAR telapak
    # rx 0.058) -> jempol menggantung bebas + pendek -> terbaca CAKRAM
    # OVAL PIPIH di close-up. Kini pangkal x 0.045 (di dalam telapak)
    # + arah keluar kecil (0.14 -> 0.10) supaya jempol KELUAR dari
    # sisi telapak dan berbaring mengikutinya, bukan ditempel.
    _jari_mulus(nama + "_Jempol", (cx + arah * 0.045, cy + 0.008, cz + 0.02 * az),
                (arah * 0.10, 0.02, -0.99 * az), [4.0 * az, 6.0 * az, 0.0],
                [0.048, 0.042, 0.034], [0.020, 0.017, 0.013],
                m_kulit, induk,
                sudut_samping=[-6.0 * arah * az, 8.0 * arah * az,
                               4.0 * arah * az])


def make_tono_v10(nama, lokasi, skala=1.0, pose="netral"):
    """Tono v10 (pahat dari nol): torso lathe kurus + kaos garis
    (pita lathe) + celemek cangkang melengkung SEMPIT + kaki lathe +
    sandal jepit + kepala kurus + topi miring (lidah tipis) + tangan
    berjari ramping. pose: 'netral' (lengan menggantung) atau 'sapa'
    (tangan kanan terangkat garuk kepala)."""
    bpy.ops.object.empty_add(type="PLAIN_AXES", location=lokasi)
    root = bpy.context.active_object
    root.name = nama
    root.scale = (skala, skala, skala)

    m_kulit = mat_sss("TonoV10_Kulit", WARNA_TONO["kulit"], 0.30, 0.40)
    m_merah = mat_gloss("TonoV10_Merah", WARNA_TONO["merah"], 0.35, 0.5)
    m_putih = mat("TonoV10_Putih", WARNA_TONO["putih"], 0.35)
    m_krem = mat("TonoV10_Krem", WARNA_TONO["krem"], 0.55)
    m_krem_gelap = mat("TonoV10_KremGelap", WARNA_TONO["krem_gelap"], 0.55)
    m_celana = mat("TonoV10_Celana", WARNA_TONO["celana"], 0.7)
    m_cokelat = mat("TonoV10_Cokelat", WARNA_TONO["cokelat"], 0.6)
    m_rambut = mat_gloss("TonoV10_Rambut", WARNA_TONO["rambut"], 0.5, 0.5)
    m_hitam = mat_gloss("TonoV10_Hitam", WARNA_TONO["hitam"], 0.25)
    m_iris = mat("TonoV10_Iris", WARNA_TONO["iris"], 0.3)
    m_mulut = mat("TonoV10_Mulut", WARNA_TONO["mulut"], 0.5)

    # ---- Kaki: lathe mengalir kurus (paha-lutut-betis-pergelangan) ----
    PROFIL_KAKI = [
        (0.05, 0.045, 0.040, 0.0),
        (0.12, 0.055, 0.048, 0.002),
        (0.25, 0.068, 0.058, 0.005),
        (0.38, 0.058, 0.050, 0.008),
        (0.50, 0.072, 0.062, 0.005),
        (0.62, 0.075, 0.065, 0.0),
        (0.72, 0.080, 0.068, 0.0),
    ]
    for sx in (-1, 1):
        kaki = lathe("%s_Kaki_%d" % (nama, sx), PROFIL_KAKI, seg=28,
                     bahan=m_celana, induk=root, subdiv_lv=2)
        kaki.location.x = sx * 0.11
        # telapak kaki (kulit, pipih) + sandal jepit
        bola("%s_TelapakKaki_%d" % (nama, sx), (sx * 0.11, 0.06, 0.055),
             (0.055, 0.13, 0.035), m_kulit, root)
        sol = kubus("%s_Sandal_%d" % (nama, sx), (sx * 0.11, 0.06, 0.025),
                    (0.13, 0.30, 0.03), m_cokelat, root)
        bevel(sol, 0.012)
        # tali sandal (2 pita melintang + tiang jempol)
        kubus("%s_SandalTali1_%d" % (nama, sx), (sx * 0.11, 0.12, 0.062),
              (0.12, 0.02, 0.014), m_cokelat, root)
        kubus("%s_SandalTali2_%d" % (nama, sx), (sx * 0.11, 0.17, 0.062),
              (0.12, 0.02, 0.014), m_cokelat, root)
        silinder("%s_SandalTiang_%d" % (nama, sx), (sx * 0.11, 0.16, 0.06),
                 0.008, 0.03, m_cokelat, root)

    # ---- Badan: torso lathe kurus (kaos garis) ----
    PROFIL_TORSO = [
        (0.68, 0.19, 0.16, 0.00),    # pinggul bawah
        (0.78, 0.20, 0.165, 0.005),  # pinggul
        (0.90, 0.195, 0.16, 0.01),   # pinggang
        (1.02, 0.21, 0.17, 0.02),    # perut/dada bawah
        (1.15, 0.215, 0.175, 0.02),  # dada
        (1.30, 0.21, 0.17, 0.015),   # dada atas
        (1.45, 0.20, 0.16, 0.01),    # bahu
        (1.55, 0.16, 0.13, 0.00),    # lereng bahu
        (1.62, 0.10, 0.09, 0.00),    # pangkal leher
    ]
    lathe(nama + "_Torso", PROFIL_TORSO, seg=40, bahan=m_putih, induk=root,
          subdiv_lv=2)
    # garis merah kaos (4 pita, rx/rz diukur dari profil torso)
    for i, (zt, rx, rz, yoff) in enumerate([
            (0.86, 0.197, 0.162, 0.012),
            (1.04, 0.210, 0.171, 0.020),
            (1.22, 0.213, 0.174, 0.020),
            (1.40, 0.205, 0.165, 0.012)]):
        _pita_garis("%s_Garis_%d" % (nama, i), zt, rx, rz, yoff,
                    m_merah, root)

    # ---- Celemek krem (cangkang melengkung, lebar ~0.32) ----
    # v10c — PEROMBAKAN STRUKTUR (bukan utak-atik angka): v10b
    # cangkang MENEMPEL di torso (depan hanya 0.01 menonjol, ujung
    # atas malah TERKUBUR di dada) -> terbaca PAPAN PUTIH. Kini:
    # (1) STAND-OFF: depan celemek 0.03 di depan torso — garmen
    # terpisah, bukan pelat; (2) LIPATAN KAIN vertikal (panel_lengkung
    # lipatan=(4, 0.035)); (3) BUSUR LEBIH LEBAR (40 -> 49 derajat)
    # membungkus badan — ujung tidak lagi garis vertikal keras di
    # depan; (4) UJUNG ATAS DIPENDEKKAN ke z 1.16 (di bawah garis
    # 1.22 — garis merah dada TETAP kelihatan penuh); (5) KELIM bawah
    # krem gelap; (6) SAKU DADA JELAS: bingkai jahitan + saku menonjol
    # 0.025 + SENDOK KAYU di dalam saku (ciri asisten dapur).
    PROFIL_CELEMEK = [
        (0.60, 0.20, 0.155, 0.03),
        (0.70, 0.215, 0.165, 0.03),
        (0.85, 0.225, 0.175, 0.03),
        (1.00, 0.23, 0.19, 0.03),
        (1.10, 0.225, 0.195, 0.03),
        (1.16, 0.22, 0.195, 0.03),
    ]
    panel_lengkung(nama + "_Celemek", PROFIL_CELEMEK, 0.85, m_krem, root,
                   lipatan=(4, 0.035))
    # kelim bawah celemek (pita krem gelap di ujung bawah)
    panel_lengkung(nama + "_CelemekKelim", [
        (0.595, 0.205, 0.16, 0.03),
        (0.665, 0.22, 0.17, 0.03),
    ], 0.85, m_krem_gelap, root)
    # saku dada (permukaan celemek di z 1.01-1.02: y ~0.22):
    # bingkai jahitan krem gelap + saku krem menonjol + sendok kayu
    # tegak di dalam saku (gagang masuk saku, mangkuk di atas saku,
    # di bawah garis merah 1.22)
    kubus(nama + "_CelemekSakuBingkai", (0, 0.222, 1.02), (0.16, 0.014, 0.17),
          m_krem_gelap, root)
    kubus(nama + "_CelemekSaku", (0, 0.23, 1.01), (0.13, 0.03, 0.14),
          m_krem, root)
    kapsul(nama + "_CelemekSendokGagang", (0.035, 0.235, 1.11), 0.011, 0.10,
           m_cokelat, root, arah=(0.0, -0.08, 1.0))
    bola(nama + "_CelemekSendokMangkuk", (0.035, 0.227, 1.168),
         (0.026, 0.013, 0.034), m_cokelat, root)
    # tali bahu celemek (2 kapsul tipis dari ujung atas ke punggung)
    for sx in (-1, 1):
        kapsul("%s_CelemekTali_%d" % (nama, sx), (sx * 0.13, 0.0, 1.45),
               0.018, 0.32, m_krem, root, arah=(0.0, -1.0, -0.06))
    # tali pinggang celemek (pita lathe mengelilingi pinggang) + simpul
    _pita_garis(nama + "_CelemekTaliPinggang", 0.98, 0.205, 0.168, 0.014,
                m_krem_gelap, root)
    bola(nama + "_CelemekSimpul", (0, -0.20, 0.98), (0.03, 0.02, 0.035),
         m_krem_gelap, root)

    # ---- Lengan kurus (lengan pendek putih + lengan bawah kulit) ----
    def _lengan_netral(sx):
        # v10b: bahu DIKECILKAN (v10a bola bahu seperti bantalan
        # epolet: 0.075 -> 0.065)
        bola("%s_Bahu_%d" % (nama, sx), (sx * 0.235, 0.02, 1.50),
             (0.065, 0.058, 0.055), m_putih, root)
        kapsul("%s_LenganAtas_%d" % (nama, sx), (sx * 0.25, 0.03, 1.42),
               0.062, 0.14, m_putih, root, arah=(sx * 0.10, 0.02, -1.0))
        torus("%s_LenganGaris_%d" % (nama, sx), (sx * 0.255, 0.035, 1.36),
              0.064, 0.011, m_merah, root)
        bola("%s_Siku_%d" % (nama, sx), (sx * 0.265, 0.04, 1.28),
             (0.05, 0.05, 0.05), m_kulit, root)
        kapsul("%s_LenganBawah_%d" % (nama, sx), (sx * 0.27, 0.045, 1.15),
               0.048, 0.26, m_kulit, root, arah=(sx * 0.06, 0.02, -1.0))
        kapsul("%s_LenganBawah2_%d" % (nama, sx), (sx * 0.28, 0.05, 0.95),
               0.042, 0.20, m_kulit, root, arah=(sx * 0.05, 0.02, -1.0))
        kapsul("%s_Pergelangan_%d" % (nama, sx), (sx * 0.28, 0.05, 0.84),
               0.038, 0.10, m_kulit, root, arah=(0.0, 0.0, -1.0))
        return (sx * 0.28, 0.05, 0.76)

    lengan_1 = None
    lengan_m1 = None
    if pose == "sapa":
        # kiri tetap menggantung
        px, py, pz = _lengan_netral(-1)
        _tangan_tono(nama + "_Tangan_-1", (px, py, pz), m_kulit, root,
                     arah=1, arah_z=1)
        lengan_m1 = bpy.data.objects[nama + "_LenganAtas_-1"]
        # kanan TERANGKAT garuk kepala (ciri khas Tono)
        bola("%s_Bahu_1" % nama, (0.235, 0.02, 1.50),
             (0.065, 0.058, 0.055), m_putih, root)
        kapsul("%s_LenganAtas_1" % nama, (0.25, 0.03, 1.42), 0.062, 0.14,
               m_putih, root, arah=(0.10, 0.02, -1.0))
        torus("%s_LenganGaris_1" % nama, (0.255, 0.035, 1.36), 0.064,
              0.011, m_merah, root)
        bola("%s_Siku_1" % nama, (0.30, 0.06, 1.32),
             (0.05, 0.05, 0.05), m_kulit, root)
        kapsul("%s_LenganBawah_1" % nama, (0.305, 0.14, 1.47), 0.048,
               0.26, m_kulit, root, arah=(0.10, 0.45, 0.88))
        kapsul("%s_LenganBawah2_1" % nama, (0.32, 0.24, 1.66), 0.042,
               0.20, m_kulit, root, arah=(0.08, 0.40, 0.90))
        kapsul("%s_Pergelangan_1" % nama, (0.33, 0.30, 1.80), 0.038,
               0.10, m_kulit, root, arah=(0.05, 0.35, 0.93))
        _tangan_tono(nama + "_Tangan_1", (0.33, 0.31, 1.88), m_kulit,
                     root, arah=-1, arah_z=-1)
        lengan_1 = bpy.data.objects[nama + "_LenganAtas_1"]
    else:
        for sx in (-1, 1):
            px, py, pz = _lengan_netral(sx)
            _tangan_tono(nama + "_Tangan_%d" % sx, (px, py, pz), m_kulit,
                         root, arah=1 if sx < 0 else -1, arah_z=1)
        lengan_1 = bpy.data.objects[nama + "_LenganAtas_1"]
        lengan_m1 = bpy.data.objects[nama + "_LenganAtas_-1"]

    # ---- Leher + kepala kurus ----
    silinder(nama + "_Leher", (0, 0, 1.66), 0.085, 0.16, m_kulit, root)
    kepala_obj = kepala_tono(nama + "_Kepala", (0, 0, KEPALA_Z), KEPALA_R,
                             m_kulit, root)
    me_kepala = kepala_obj.data
    tree_kepala = BVHTree.FromPolygons(
        [v.co.copy() for v in me_kepala.vertices],
        [tuple(p.vertices) for p in me_kepala.polygons])
    z_kepala = kepala_obj.location.z

    # ---- Wajah: mata SETENGAH MENGANTUK + alis turun + senyum polos ----
    for sx in (-1, 1):
        # sklera pipih (mata setengah tertutup) — v10b DIPERBESAR
        # (v10a mata seperti titik kecil di wajah besar: 0.058 ->
        # 0.068, iris 0.030 -> 0.036, pupil 0.016 -> 0.019)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16,
                                             radius=1.0,
                                             location=(sx * 0.11, 0.285, 1.93))
        mata = bpy.context.active_object
        mata.name = "%s_Mata_%d" % (nama, sx)
        mata.scale = (0.068, 0.032, 0.040)
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        mata.data.materials.append(m_putih)
        _smooth(mata)
        mata.parent = root
        # iris cokelat kecil + pupil
        bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12,
                                             radius=1.0,
                                             location=(sx * 0.11, 0.30, 1.925))
        iris = bpy.context.active_object
        iris.name = "%s_Iris_%d" % (nama, sx)
        iris.scale = (0.036, 0.016, 0.032)
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        iris.data.materials.append(m_iris)
        _smooth(iris)
        iris.parent = root
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10,
                                             radius=1.0,
                                             location=(sx * 0.11, 0.312, 1.925))
        pupil = bpy.context.active_object
        pupil.name = "%s_Pupil_%d" % (nama, sx)
        pupil.scale = (0.019, 0.011, 0.019)
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        pupil.data.materials.append(m_hitam)
        _smooth(pupil)
        pupil.parent = root
        # kelopak ATAS menutupi setengah mata (mata mengantuk) — v10b
        # ikut diperbesar (mata membesar) + dinaikkan sedikit (z 1.945
        # -> 1.95) supaya ujung atas mata tidak mengintip di atas kelopak.
        bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12,
                                             radius=1.0,
                                             location=(sx * 0.11, 0.29, 1.95))
        kelopak = bpy.context.active_object
        kelopak.name = "%s_Kelopak_%d" % (nama, sx)
        kelopak.scale = (0.072, 0.032, 0.026)
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        kelopak.data.materials.append(m_kulit)
        _smooth(kelopak)
        kelopak.parent = root
        # alis TIPIS yang ujung luarnya TURUN (polos/ngantuk, bukan
        # tegas) — tabung meruncing di permukaan kepala yang sudah
        # dideformasi (pelajaran r11 Bowo: ukur dari permukaan).
        jalur_alis_xz = [
            (sx * 0.05, 2.008), (sx * 0.12, 2.012), (sx * 0.19, 2.008),
            (sx * 0.24, 1.998),
        ]
        pusat_alis = _ukur_jalur(tree_kepala, jalur_alis_xz, 0.002,
                                 z_shift=z_kepala)
        if pusat_alis is not None:
            _tabung_meruncing("%s_Alis_%d" % (nama, sx), pusat_alis, 0.013,
                              m_rambut, root, pipih_y=0.7)
        # telinga kecil menempel
        bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12,
                                             radius=1.0,
                                             location=(sx * 0.295, 0, 1.88))
        tel = bpy.context.active_object
        tel.name = "%s_Telinga_%d" % (nama, sx)
        tel.scale = (0.030, 0.024, 0.055)
        tel.rotation_euler = (0, -sx * 0.12, 0)
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        tel.data.materials.append(m_kulit)
        _smooth(tel)
        tel.parent = root
    # hidung kecil (lathe tetesan, sumbu ke +Y) — v10b DIPERBESAR
    # ~15% (v10a hampir tidak terlihat di hero)
    PROFIL_HIDUNG = [
        (0.00, 0.062, 0.054, 0.0),
        (0.02, 0.057, 0.050, 0.0),
        (0.04, 0.048, 0.043, 0.0),
        (0.06, 0.034, 0.030, 0.0),
        (0.075, 0.014, 0.012, 0.0),
    ]
    hidung = lathe(nama + "_Hidung", PROFIL_HIDUNG, seg=24, bahan=m_kulit,
                   induk=root, subdiv_lv=1)
    hidung.location = (0, 0.29, 1.845)
    hidung.rotation_euler = (-1.72, 0, 0)
    for sx in (-1, 1):
        bola("%s_SayapHidung_%d" % (nama, sx), (sx * 0.04, 0.31, 1.815),
             (0.016, 0.013, 0.014), m_kulit, root)
    # mulut SENYUM POLOS TERTUTUP (garis melengkung tipis di permukaan
    # wajah, ujung kanan sedikit naik — senyum miring polos) — v10b
    # DILEBARKAN (x +-0.055 -> +-0.065) + DITEBALKAN (r 0.008 ->
    # 0.011): v10a senyum hampir tidak kelihatan di hero.
    jalur_senyum = [
        (-0.065, 1.795), (-0.035, 1.782), (0.0, 1.778),
        (0.035, 1.782), (0.065, 1.799),
    ]
    pusat_senyum = _ukur_jalur(tree_kepala, jalur_senyum, 0.002,
                               z_shift=z_kepala)
    mulut = None
    if pusat_senyum is not None:
        mulut = _tabung_meruncing(nama + "_Mulut", pusat_senyum, 0.011,
                                  m_mulut, root, pipih_y=0.6)

    # v10d: bayangan pipi DIHAPUS — v10c menaruh 2 bola pipih di pipi
    # (niatnya teduh lembut) tapi di render terbaca 2 OVAL PUCAT
    # seperti stiker menempel di pipi (bola menonjol menangkap cahaya
    # Key -> lebih terang dari kulit). REGRESI, bukan perbaikan.
    # Wajah hangat cukup dari warna kulit v10c (0.76/0.46/0.29).

    # ---- Rambut berantakan (jambul kecil mengintip dari bawah topi) ----
    for (hx, hy, hz, s) in [
            (-0.29, -0.03, 2.00, (0.05, 0.045, 0.06)),
            (0.29, -0.03, 1.99, (0.05, 0.045, 0.06)),
            (-0.08, -0.27, 1.98, (0.07, 0.05, 0.06)),
            (0.10, -0.26, 1.99, (0.06, 0.05, 0.05)),
            (0.09, 0.26, 2.00, (0.05, 0.03, 0.04)),
            (-0.06, 0.27, 2.005, (0.04, 0.03, 0.035))]:
        bola("%s_Rambut_%d_%d" % (nama, int(hx * 100), int(hz * 100)),
             (hx, hy, hz), s, m_rambut, root)

    # ---- Topi merah-putih MIRING (grup miring, lidah TIPIS) ----
    # v8.2: topi silinder tegak + lidah kubus tebal seperti lempeng.
    # Kini: mahkota lathe berkubah + pita putih + lidah elipsoid pipih
    # (tebal 0.028), semuanya di bawah satu empty yang dimiringkan
    # (rotasi x 0.06 + z 0.20) supaya topi miring sebagai satu kesatuan.
    bpy.ops.object.empty_add(type="PLAIN_AXES", location=(0, 0, 1.98))
    topi = bpy.context.active_object
    topi.name = nama + "_Topi"
    topi.rotation_euler = (0.06, 0, 0.20)
    topi.parent = root
    PROFIL_TOPI = [
        (0.00, 0.34, 0.34, 0.0),
        (0.05, 0.335, 0.335, 0.0),
        (0.10, 0.315, 0.315, 0.0),
        (0.15, 0.28, 0.28, 0.0),
        (0.19, 0.225, 0.225, 0.0),
        (0.22, 0.16, 0.16, 0.0),
        (0.25, 0.09, 0.09, 0.0),
        (0.26, 0.02, 0.02, 0.0),
    ]
    lathe(nama + "_TopiMahkota", PROFIL_TOPI, seg=40, bahan=m_merah,
          induk=topi, subdiv_lv=2)
    # pita putih di pangkal mahkota (torus, penampang mahkota bulat)
    pita = torus(nama + "_TopiPita", (0, 0, 0.02), 0.325, 0.022, m_putih,
                 topi)
    pita.location = (0, 0, 0.02)
    # lidah TIPIS: elipsoid pipih (bukan kubus) — merah, ujung membulat,
    # sedikit menunduk
    lidah_topi = bola(nama + "_TopiLidah", (0, 0.37, 0.01),
                      (0.17, 0.11, 0.014), m_merah, topi)
    lidah_topi.location = (0, 0.37, 0.01)
    lidah_topi.rotation_euler = (0.10, 0, 0)
    # kancing kecil di puncak
    kancing = bola(nama + "_TopiKancing", (0, 0, 0.26), (0.03, 0.03, 0.02),
                   m_merah, topi)
    kancing.location = (0, 0, 0.26)

    parts = {"root": root, "kepala": kepala_obj, "mulut": mulut,
             "lengan_1": lengan_1, "lengan_-1": lengan_m1}
    return root, parts
