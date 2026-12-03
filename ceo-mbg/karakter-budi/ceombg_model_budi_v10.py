# Budi v10 — PAHAT dari nol (Bos 3 Des 2026 15:07 WIB: "Setuju Bu Sari
# v10d, lanjut Budi" — Budi dulu, lalu Pak Dedi, Bu Ratna).
# Desain DIKUNCI (CHARACTER-SHEET.md): 8 th, anak SD, KECIL, kepala
# BESAR 1:2 (kepala : badan), mata besar, rambut hitam berantakan;
# seragam putih + celana pendek merah + tas ransel biru; ekspresi khas:
# mulut mengerucut saat menolak sayur, mata berbinar saat melihat
# ayam goreng. Larangan: jangan dibuat seperti orang dewasa kecil;
# jangan ganti warna seragam.
#
# KEPUTUSAN AWAL: proyek episode 2 TIDAK punya Budi (tidak ada
# buat-budi.py / budi.blend di antigravity-projects/ceo-mbg-ep02/) —
# jadi BANGUN DARI NOL gaya v10 (file baru, fungsi make_budi_v10,
# pose "netral"/"cemberut").
# Teknik: lathe (torso/celana/kaki/hidung), kepala bola dideformasi
# (wajah BULAT ANAK — rahang hampir tidak meruncing, pipi penuh),
# rambut = massa menyatu + jambul terpisah (tabung meruncing,
# BUKAN rantai kapsul — pelajaran Bowo r4: rantai kapsul = ulat),
# jari _jari_mulus Bowo r19/r20 (C1-kontinu; urutan dari sisi jempol;
# tangan ANAK lebih kecil + lebih bulat).
# Kepala di y=0 (seperti Bowo) — helper _ukur_jalur berasumsi objek
# kepala di y=0, jadi titik alis/mulut bisa dipakai mentah (pelajaran
# bug Bu Sari v10b: kepala di y=0.14 -> mulut/alis terkubur 0.14).
# File BARU — JANGAN timpa ceombg_model.py (v8.2) / ceombg_model_v10.py
# (Bowo) / ceombg_model_tono_v10.py (Tono) / ceombg_model_bu_sari_v10.py.
# v10a dibangun 3 Des 2026 ~15:15 WIB — putaran pertama.
# v10b (3 Des 2026 ~15:25 WIB — putaran perbaikan 2/2, TERAKHIR):
# v10a dinilai sendiri (~82-86%): anak kecil TERBACA (kepala besar
# 1:2, mata besar berbinar, senyum, seragam putih + celana merah),
# TAPI: (1) jambul = TELINGA KELINCI (3 tabung tebal r 0.032 +
# panjang menjulang di atas kepala); (2) tali ransel depan = 2
# TETES BIRU di dada (kapsul r 0.018 menonjol dari kemeja);
# (3) celana merah terbaca ROK (satu massa membulat, tanpa belahan);
# (4) wajah agak pucat di hero; (5) sol sepatu putih menonjol seperti
# ski; (6) telapak tangan agak pipih seperti dayung di close-up.
# Perbaiki: jambul r 0.022 + dipendekkan ~30% + 1 jambul kecil di
# garis rambut; tali ransel r 0.012 + lebih tertanam; belahan celana
# (jahitan merah gelap vertikal di depan bawah); kulit dihangatkan;
# sol diperkecil; telapak dikecilkan sedikit.
# v10c (3 Des 2026 ~15:25 WIB — perbaikan mikro): HAPUS 2 kapsul tali
# ransel DEPAN — 2 tetes biru di dada HILANG. Penilaian ~86-88%.
# v10d (3 Des 2026 — Bos: "Perbaiki lagi Budi" 15:58 WIB): (1) jambul
# DIBANGUN ULANG — 9 duri tipis (r 0.012-0.015), lebih pendek, 4
# titik, SEMUA miring jelas (jambul tengah v10c hampir vertikal ->
# tekukan zigzag); (2) celana: bawah dipersempit + jahitan depan/
# belakang mengikuti permukaan + manset paha per kaki (bukan rok);
# (3) tangan: telapak lebih pendek + bulat, blend pergelangan bulat
# besar, jempol dipanjangkan + dilengkungkan ke samping; (4) "ransel
# hijau mengintip" ternyata PINTU SEKOLAH HIJAU di latar belakang
# (bukan ransel) — ransel TIDAK diubah.
import sys
import math
sys.path.insert(0, "/home/hatch/workspace/kerjaan/04-Konten-Video/ceo-mbg/episode-01/work")
sys.path.insert(0, "/home/hatch/workspace/kerjaan/04-Konten-Video/ceo-mbg/karakter-bowo/work")
sys.path.insert(0, "/home/hatch/workspace/kerjaan/04-Konten-Video/ceo-mbg/karakter-tono/work")
from ceombg_model import (mat, kubus, silinder, torus, subdiv, bevel,
                          _smooth, bola, arahkan_kamera_ke)
from ceombg_model_v10 import (lathe, kapsul, _jari_mulus,
                              _tabung_meruncing, _ukur_jalur,
                              mat_sss, mat_gloss)
from ceombg_model_tono_v10 import _pita_garis
import bpy
import bmesh
from mathutils import Vector
from mathutils.bvhtree import BVHTree

WARNA_BUDI = {
    "kulit": (0.84, 0.60, 0.42, 1.0),   # kulit anak hangat — v10b:
    # v10a (0.82/0.58/0.40) terbaca agak PUCAT/KEABUAN di hero.
    "rambut": (0.03, 0.03, 0.03, 1.0),  # hitam berantakan
    "putih": (1.0, 1.0, 1.0, 1.0),      # seragam putih
    "merah": (0.60, 0.04, 0.04, 1.0),   # celana pendek merah (#D32F2F linear)
    "merah_gelap": (0.35, 0.02, 0.02, 1.0),  # pinggang celana + kancing
    "biru": (0.01, 0.13, 0.50, 1.0),    # ransel biru (#1565C0 linear)
    "biru_muda": (0.05, 0.28, 0.75, 1.0),  # saku depan ransel + flap
    "hitam": (0.02, 0.02, 0.02, 1.0),   # sepatu sekolah
    "bibir": (0.55, 0.20, 0.12, 1.0),   # bibir anak (merah muda)
    "iris": (0.20, 0.12, 0.05, 1.0),    # iris cokelat tua
    "alis": (0.08, 0.05, 0.03, 1.0),    # alis cokelat gelap tipis
}

# Tinggi total ~1.66 (dengan jambul) — JELAS lebih kecil dari dewasa
# (Bowo 2.25, Tono 2.32, Bu Sari 2.02). Kepala pusat z 1.30, r 0.27:
# diameter kepala 0.54, badan (0..1.08) 1.08 -> rasio 1:2 (DIKUNCI).
KEPALA_Z = 1.30
KEPALA_R = 0.27


def kepala_budi(nama, lokasi, radius, bahan, induk=None):
    """Kepala Budi: bola yang dideformasi — wajah BULAT ANAK (rahang
    hampir tidak meruncing, pipi PENUH, dagu kecil bulat). Pelajaran
    bug r11 Bowo: mesh bola ada di koordinat LOKAL — normalisasi dari
    koordinat lokal, JANGAN kurangi cz. Kepala di y=0 (lokasi
    (0,0,KEPALA_Z)) supaya _ukur_jalur bisa dipakai mentah (pelajaran
    bug Bu Sari v10b)."""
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
        # rahang anak HAMPIR TIDAK meruncing (0.12 — Tono 0.34 kurus,
        # Bowo 0.24, Bu Sari 0.18): wajah bulat, dagu kecil.
        t = max(0.0, min(1.0, (-nz - 0.15) / 0.85))
        s = 1.0 - 0.12 * (t * t)
        nx *= s
        ny *= (1.0 - 0.05 * t)
        # pipi PENUH ANAK (0.16, paling besar dari semua karakter):
        # pipi bulat menonjol di sisi depan bawah.
        pipi = math.exp(-(((abs(nx) - 0.55) ** 2) / 0.08 +
                          ((nz + 0.18) ** 2) / 0.12)) if ny > 0 else 0.0
        nx *= (1.0 + 0.16 * pipi)
        ny += 0.09 * pipi
        # dahi lebar + maju sedikit (anak: dahi besar)
        t2 = max(0.0, min(1.0, (nz - 0.35) / 0.65))
        ny += 0.05 * t2 * t2 * (1.0 if ny > 0 else 0.0)
        if ny > 0:
            # tulang alis KECIL (0.06): alis anak tipis.
            alis = math.exp(-(((abs(nx) - 0.28) ** 2) / 0.30 +
                              ((nz - 0.58) ** 2) / 0.025))
            ny += 0.06 * alis
            # jembatan hidung LEMBUT (anak: hidung kecil, jembatan
            # hampir tidak ada)
            jembatan = math.exp(-((nx ** 2) / 0.02 +
                                  ((nz - 0.30) ** 2) / 0.10))
            ny += 0.03 * jembatan
            # dagu kecil maju sedikit
            dagu = math.exp(-((nx ** 2) / 0.06 +
                              ((nz + 0.78) ** 2) / 0.04))
            ny += 0.03 * dagu
        # pelipis sedikit masuk
        pelipis = math.exp(-(((abs(nx) - 0.82) ** 2) / 0.02 +
                             ((nz - 0.30) ** 2) / 0.10))
        nx *= (1.0 - 0.02 * pelipis)
        # belakang kepala diratakan (tertutup rambut)
        if ny < -0.55:
            ny = -0.55 + (ny + 0.55) * 0.55
        v.co.x = nx * radius
        v.co.y = ny * radius
        v.co.z = nz * radius
    o.data.materials.append(bahan)
    if induk:
        o.parent = induk
    subdiv(o, 2)
    return o


def _tangan_budi(nama, pusat, m_kulit, induk, arah=1, arah_z=1):
    """Tangan Budi — SALINAN LOKAL dari pola _tangan_tono/_tangan_sari,
    tapi ANAK: telapak LEBIH KECIL + LEBIH BULAT (rx maks 0.040,
    panjang 0.12), jari LEBIH PENDEK + sedikit lebih gemuk (tengah
    total 0.115, kelingking 0.085). Urutan jari dari SISI JEMPOL
    (pelajaran r20 Bowo). File Tono/Bu Sari TIDAK diubah."""
    cx, cy, cz = pusat
    az = arah_z
    # v10d: telapak LEBIH PENDEK + LEBIH BULAT (dulu 0.12 panjang,
    # ry maks 0.028 — terbaca dayung pipih di close-up). Sekarang
    # panjang 0.10, rx maks 0.034, ry maks 0.031 (hampir bulat).
    profil_telapak = sorted([
        (cz - 0.05 * az, 0.014, 0.013, cy),
        (cz - 0.04 * az, 0.024, 0.021, cy),
        (cz - 0.025 * az, 0.031, 0.028, cy),
        (cz - 0.008 * az, 0.034, 0.031, cy),
        (cz + 0.008 * az, 0.033, 0.030, cy),
        (cz + 0.03 * az, 0.031, 0.028, cy),
        (cz + 0.05 * az, 0.024, 0.022, cy),
    ])
    telapak = lathe(nama + "_Telapak", profil_telapak, seg=40,
                    bahan=m_kulit, induk=induk)
    telapak.location.x = cx
    # v10d: blend pergelangan BULAT BESAR (dulu cakram pipih
    # 0.026/0.014 — tepinya terbaca alur cincin di pergelangan).
    # Sekarang bola 0.032 menyatu dengan lengan bawah (r 0.032)
    # dan atap telapak.
    bola(nama + "_PergelanganBlend", (cx, cy, cz + 0.045 * az),
         (0.032, 0.032, 0.026), m_kulit, induk)
    bola(nama + "_Thenar", (cx + arah * 0.036, cy + 0.004, cz - 0.004 * az),
         (0.008, 0.017, 0.028), m_kulit, induk)
    # (dx0, kipas, dz, panjang, jari_r, samping) — urutan dari sisi
    # jempol: telunjuk, tengah (TERPANJANG), manis, kelingking.
    # v10d: pangkal jari luar dirapatkan (dx 0.036 -> 0.030) supaya
    # tetap tertanam di telapak yang kini lebih sempit (rx maks
    # 0.034, dulu 0.037).
    jari = [
        (0.030, 0.15, -0.022, [0.042, 0.038, 0.033],
         [0.015, 0.013, 0.009], [12.0, 18.0, 14.0]),
        (0.014, 0.05, -0.019, [0.046, 0.041, 0.036],
         [0.016, 0.014, 0.010], [4.0, 8.0, 6.0]),
        (-0.014, -0.05, -0.023, [0.043, 0.039, 0.034],
         [0.015, 0.013, 0.009], [10.0, 16.0, 12.0]),
        (-0.030, -0.15, -0.028, [0.035, 0.031, 0.027],
         [0.013, 0.011, 0.008], [16.0, 24.0, 18.0]),
    ]
    for i, (dx0, kipas0, dz, panjang, jari_r, samping0) in enumerate(jari):
        dx = arah * dx0
        kipas = arah * kipas0
        tanda = 1.0 if dx > 0 else -1.0
        samping = [s * az * tanda for s in samping0]
        _jari_mulus("%s_Jari%d" % (nama, i), (cx + dx, cy + 0.008, cz + dz * az),
                    (kipas, 0.12, -0.99 * az), [10.0 * az, 18.0 * az, 12.0 * az],
                    panjang, jari_r, m_kulit, induk,
                    sudut_samping=samping)
    # v10d: jempol DIPANJANGKAN + DILENGKUNGKAN ke samping (dulu
    # total 0.103 hampir lurus ke bawah — terbaca tab pendek).
    # Sekarang total 0.122, arah keluar 0.32 + lengkung samping
    # lebih kuat — jempol terbaring di sisi telapak (pelajaran
    # Bowo r20).
    _jari_mulus(nama + "_Jempol", (cx + arah * 0.032, cy + 0.006, cz + 0.015 * az),
                (arah * 0.32, 0.05, -0.94 * az), [4.0 * az, 6.0 * az, 0.0],
                [0.048, 0.042, 0.032], [0.016, 0.014, 0.011],
                m_kulit, induk,
                sudut_samping=[-10.0 * arah * az, 14.0 * arah * az,
                               8.0 * arah * az])


def make_budi_v10(nama, lokasi, skala=1.0, pose="netral"):
    """Budi v10 (pahat dari nol): kepala besar 1:2, mata besar
    berbinar, rambut acak (massa + jambul), seragam putih + celana
    pendek merah + ransel biru, tangan kecil berjari.
    pose: 'netral' (senyum kecil, lengan menggantung) atau 'cemberut'
    (mulut mengerucut + alis miring ke dalam + kedua tangan di
    pinggang)."""
    bpy.ops.object.empty_add(type="PLAIN_AXES", location=lokasi)
    root = bpy.context.active_object
    root.name = nama
    root.scale = (skala, skala, skala)

    m_kulit = mat_sss("BudiV10_Kulit", WARNA_BUDI["kulit"], 0.30, 0.30)
    m_rambut = mat_gloss("BudiV10_Rambut", WARNA_BUDI["rambut"], 0.35)
    m_putih = mat("BudiV10_Putih", WARNA_BUDI["putih"], 0.35)
    m_merah = mat("BudiV10_Merah", WARNA_BUDI["merah"], 0.45)
    m_merah_gelap = mat("BudiV10_MerahGelap", WARNA_BUDI["merah_gelap"], 0.5)
    m_biru = mat("BudiV10_Biru", WARNA_BUDI["biru"], 0.45)
    m_biru_muda = mat("BudiV10_BiruMuda", WARNA_BUDI["biru_muda"], 0.45)
    m_hitam = mat_gloss("BudiV10_Hitam", WARNA_BUDI["hitam"], 0.25)
    m_bibir = mat("BudiV10_Bibir", WARNA_BUDI["bibir"], 0.4)
    m_iris = mat("BudiV10_Iris", WARNA_BUDI["iris"], 0.3)
    m_alis = mat("BudiV10_Alis", WARNA_BUDI["alis"], 0.5)

    cemberut = (pose == "cemberut")

    # ---- Sepatu hitam + sol putih ----
    for sx in (-1, 1):
        bola("%s_Sepatu_%d" % (nama, sx), (sx * 0.09, 0.06, 0.05),
             (0.075, 0.13, 0.05), m_hitam, root)
        kubus("%s_SepatuSol_%d" % (nama, sx), (sx * 0.09, 0.06, 0.015),
              (0.13, 0.20, 0.03), m_putih, root)

    # ---- Kaki pendek (lathe kulit) + kaos kaki putih ----
    for sx in (-1, 1):
        PROFIL_KAKI = [
            (0.16, 0.052, 0.048, 0.0),
            (0.28, 0.055, 0.050, 0.0),
            (0.40, 0.058, 0.052, 0.0),
            (0.50, 0.062, 0.055, 0.0),
        ]
        kaki = lathe("%s_Kaki_%d" % (nama, sx), PROFIL_KAKI, seg=28,
                     bahan=m_kulit, induk=root, subdiv_lv=1)
        kaki.location.x = sx * 0.09
        PROFIL_KAOS = [
            (0.07, 0.055, 0.050, 0.0),
            (0.12, 0.058, 0.053, 0.0),
            (0.17, 0.056, 0.051, 0.0),
        ]
        kaos = lathe("%s_KaosKaki_%d" % (nama, sx), PROFIL_KAOS, seg=28,
                     bahan=m_putih, induk=root, subdiv_lv=1)
        kaos.location.x = sx * 0.09

    # ---- Celana pendek merah (lathe, pinggang-paha) ----
    # v10d: bawah celana DIPERSEMPIT (dulu rx 0.155/0.175 — massa
    # membulat seperti rok) + manset paha per kaki (lihat bawah).
    PROFIL_CELANA = [
        (0.46, 0.148, 0.128, 0.0),
        (0.55, 0.168, 0.143, 0.0),
        (0.64, 0.185, 0.155, 0.0),
        (0.70, 0.180, 0.150, 0.0),
        (0.73, 0.175, 0.145, 0.0),
    ]
    lathe(nama + "_Celana", PROFIL_CELANA, seg=40, bahan=m_merah,
          induk=root, subdiv_lv=2)
    _pita_garis(nama + "_CelanaPinggang", 0.70, 0.182, 0.152, 0.0,
                m_merah_gelap, root)
    bola(nama + "_CelanaKancing", (0, 0.156, 0.70),
         (0.012, 0.008, 0.012), m_putih, root)
    # belahan celana (v10d): jahitan mengikuti permukaan — DUA garis
    # tabung merah gelap (depan + belakang) yang menempel di
    # permukaan celana (v10b: kubus lurus 0.012 — terlalu subtil,
    # permukaan melengkung jadi kubus tenggelam di ujungnya).
    # Permukaan celana: z 0.47 y ~0.130, z 0.53 y ~0.140,
    # z 0.60 y ~0.150 — titik jahitan di atasnya.
    _tabung_meruncing(nama + "_CelanaBelahanDepan",
                      [Vector((0.004, 0.130, 0.47)),
                       Vector((0.0, 0.140, 0.53)),
                       Vector((-0.004, 0.150, 0.60))],
                      0.008, m_merah_gelap, root)
    _tabung_meruncing(nama + "_CelanaBelahanBelakang",
                      [Vector((0.004, -0.130, 0.47)),
                       Vector((0.0, -0.140, 0.53)),
                       Vector((-0.004, -0.150, 0.60))],
                      0.008, m_merah_gelap, root)
    # manset paha (v10d): tabung merah pendek di sekeliling tiap
    # paha di bawah kelim celana — ujung atasnya tertanam di dalam
    # massa celana, ujung bawahnya (z 0.36) menonjol di bawah kelim
    # (z 0.46) — kaki celana TERPISAH, bukan satu rok. Paha kulit
    # rx 0.052-0.062 di z 0.36-0.52; manset rx 0.070-0.078.
    for sx in (-1, 1):
        PROFIL_MANSET = [
            (0.36, 0.070, 0.068, 0.0),
            (0.44, 0.076, 0.074, 0.0),
            (0.52, 0.078, 0.076, 0.0),
        ]
        manset = lathe("%s_CelanaManset_%d" % (nama, sx), PROFIL_MANSET,
                       seg=28, bahan=m_merah, induk=root, subdiv_lv=1)
        manset.location.x = sx * 0.09

    # ---- Torso: kemeja putih (lathe) ----
    PROFIL_TORSO = [
        (0.70, 0.175, 0.150, 0.0),
        (0.78, 0.168, 0.145, 0.005),
        (0.88, 0.165, 0.145, 0.010),
        (0.96, 0.172, 0.150, 0.015),
        (1.02, 0.168, 0.148, 0.015),
        (1.06, 0.150, 0.130, 0.010),
        (1.10, 0.100, 0.085, 0.0),
        (1.13, 0.060, 0.050, 0.0),
    ]
    lathe(nama + "_Torso", PROFIL_TORSO, seg=40, bahan=m_putih,
          induk=root, subdiv_lv=2)
    # kerah kemeja (pita di leher) + 2 kancing (di permukaan dada:
    # permukaan di z 0.98 y ~0.164, di z 0.88 y ~0.155)
    _pita_garis(nama + "_Kerah", 1.10, 0.115, 0.095, 0.0, m_putih, root)
    bola(nama + "_Kancing_98", (0, 0.162, 0.98),
         (0.011, 0.007, 0.011), m_merah_gelap, root)
    bola(nama + "_Kancing_88", (0, 0.153, 0.88),
         (0.011, 0.007, 0.011), m_merah_gelap, root)

    # ---- Ransel biru (punggung) ----
    # Punggung torso di z 0.88: y ~-0.135 — ransel depan di -0.145,
    # menempel 0.01 di belakang badan. Sisi ransel (lebar 0.30) sedikit
    # mengintip di kiri-kanan badan dari depan.
    ransel = kubus(nama + "_Ransel", (0, -0.21, 0.88),
                   (0.30, 0.13, 0.36), m_biru, root)
    bevel(ransel, 0.03)
    saku = kubus(nama + "_RanselSaku", (0, -0.285, 0.80),
                 (0.22, 0.04, 0.16), m_biru_muda, root)
    bevel(saku, 0.015)
    flap = kubus(nama + "_RanselFlap", (0, -0.21, 1.06),
                 (0.30, 0.13, 0.06), m_biru_muda, root)
    bevel(flap, 0.02)
    # tali bahu (v10c: tali DEPAN dihapus — ujung kapsul menonjol dari
    # kemeja jadi 2 tetes biru di dada; hanya tali belakang yang ada,
    # ransel tetap di punggung untuk adegan belakang/3-4).
    for sx in (-1, 1):
        kapsul("%s_RanselTaliBelakang_%d" % (nama, sx),
               (sx * 0.10, -0.11, 0.99), 0.012, 0.20, m_biru, root,
               arah=(0.0, -0.92, -0.30))

    # ---- Lengan (lengan pendek putih + lengan bawah kulit) ----
    lengan_1 = None
    lengan_m1 = None
    if cemberut:
        # kedua tangan di pinggang (pose cemberut): lengan atas
        # menyudut keluar (siku ke samping), lengan bawah kembali
        # masuk ke pinggang — geometri seperti lengan kanan Bu Sari
        # v10d, diskalakan ke badan anak.
        for sx in (-1, 1):
            arah = -sx
            bola("%s_Bahu_%d" % (nama, sx), (sx * 0.165, 0.0, 1.03),
                 (0.055, 0.048, 0.048), m_putih, root)
            kapsul("%s_LenganAtas_%d" % (nama, sx),
                   (sx * 0.21, 0.015, 0.955), 0.048, 0.18, m_putih, root,
                   arah=(sx * 0.53, 0.17, -0.83))
            bola("%s_Siku_%d" % (nama, sx), (sx * 0.26, 0.03, 0.88),
                 (0.040, 0.040, 0.040), m_kulit, root)
            kapsul("%s_LenganBawah_%d" % (nama, sx),
                   (sx * 0.225, 0.04, 0.805), 0.038, 0.17, m_kulit, root,
                   arah=(-sx * 0.42, 0.12, -0.90))
            kapsul("%s_Pergelangan_%d" % (nama, sx),
                   (sx * 0.19, 0.05, 0.73), 0.032, 0.06, m_kulit, root,
                   arah=(-sx * 0.42, 0.12, -0.90))
            _tangan_budi("%s_Tangan_%d" % (nama, sx),
                         (sx * 0.185, 0.05, 0.69), m_kulit, root,
                         arah=arah, arah_z=1)
            if sx == 1:
                lengan_1 = bpy.data.objects[nama + "_LenganAtas_1"]
            else:
                lengan_m1 = bpy.data.objects[nama + "_LenganAtas_-1"]
    else:
        # lengan menggantung (netral)
        for sx in (-1, 1):
            arah = -sx
            bola("%s_Bahu_%d" % (nama, sx), (sx * 0.165, 0.0, 1.03),
                 (0.055, 0.048, 0.048), m_putih, root)
            kapsul("%s_LenganAtas_%d" % (nama, sx),
                   (sx * 0.185, 0.0, 0.96), 0.048, 0.12, m_putih, root,
                   arah=(sx * 0.15, 0.0, -1.0))
            bola("%s_Siku_%d" % (nama, sx), (sx * 0.20, 0.0, 0.89),
                 (0.040, 0.040, 0.040), m_kulit, root)
            kapsul("%s_LenganBawah_%d" % (nama, sx),
                   (sx * 0.205, 0.01, 0.81), 0.038, 0.14, m_kulit, root,
                   arah=(sx * 0.05, 0.05, -1.0))
            kapsul("%s_Pergelangan_%d" % (nama, sx),
                   (sx * 0.21, 0.015, 0.73), 0.032, 0.06, m_kulit, root,
                   arah=(sx * 0.05, 0.05, -1.0))
            _tangan_budi("%s_Tangan_%d" % (nama, sx),
                         (sx * 0.21, 0.02, 0.68), m_kulit, root,
                         arah=arah, arah_z=1)
            if sx == 1:
                lengan_1 = bpy.data.objects[nama + "_LenganAtas_1"]
            else:
                lengan_m1 = bpy.data.objects[nama + "_LenganAtas_-1"]

    # ---- Leher + kepala ----
    silinder(nama + "_Leher", (0, 0, 1.13), 0.055, 0.10, m_kulit, root)
    kepala_obj = kepala_budi(nama + "_Kepala", (0, 0, KEPALA_Z),
                             KEPALA_R, m_kulit, root)
    me_kepala = kepala_obj.data
    tree_kepala = BVHTree.FromPolygons(
        [v.co.copy() for v in me_kepala.vertices],
        [tuple(p.vertices) for p in me_kepala.polygons])
    z_kepala = kepala_obj.location.z

    # ---- Wajah: mata BESAR berbinar ----
    for sx in (-1, 1):
        # Mata BESAR anak (sklera x 0.068 = 25% radius kepala; dewasa
        # ~23%): permukaan wajah di mata y ~0.262 (dihitung dari
        # deformasi pipi); sklera di 0.245 (tertimbun 0.017), iris
        # 0.258, pupil 0.264 — tiap lapis 0.002-0.006 di depan
        # sebelumnya supaya terbaca jelas, tanpa z-fighting.
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16,
                                             radius=1.0,
                                             location=(sx * 0.095, 0.245, 1.335))
        mata = bpy.context.active_object
        mata.name = "%s_Mata_%d" % (nama, sx)
        mata.scale = (0.068, 0.025, 0.055)
        bpy.ops.object.transform_apply(location=False, rotation=False,
                                       scale=True)
        mata.data.materials.append(m_putih)
        _smooth(mata)
        mata.parent = root
        bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12,
                                             radius=1.0,
                                             location=(sx * 0.095, 0.258, 1.333))
        iris = bpy.context.active_object
        iris.name = "%s_Iris_%d" % (nama, sx)
        iris.scale = (0.036, 0.014, 0.033)
        bpy.ops.object.transform_apply(location=False, rotation=False,
                                       scale=True)
        iris.data.materials.append(m_iris)
        _smooth(iris)
        iris.parent = root
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10,
                                             radius=1.0,
                                             location=(sx * 0.095, 0.264, 1.333))
        pupil = bpy.context.active_object
        pupil.name = "%s_Pupil_%d" % (nama, sx)
        pupil.scale = (0.018, 0.010, 0.018)
        bpy.ops.object.transform_apply(location=False, rotation=False,
                                       scale=True)
        pupil.data.materials.append(m_hitam)
        _smooth(pupil)
        pupil.parent = root
        # KILAU putih (mata berbinar — ciri khas Budi saat melihat
        # ayam goreng): bola kecil di atas-luar iris, menonjol
        # 0.007 dari permukaan iris.
        bola("%s_Kilau_%d" % (nama, sx), (sx * 0.108, 0.270, 1.348),
             (0.009, 0.006, 0.009), m_putih, root)
        # telinga kecil (anak — tidak tertutup rambut/hijab)
        bola("%s_Telinga_%d" % (nama, sx), (sx * 0.26, -0.01, 1.30),
             (0.028, 0.018, 0.045), m_kulit, root)
        # alis tipis anak: netral = busur lembut; cemberut = miring
        # ke dalam-bawah (ujung dalam lebih rendah — menolak sayur).
        if cemberut:
            jalur_alis = [
                (sx * 0.04, 1.425), (sx * 0.10, 1.440), (sx * 0.16, 1.455),
            ]
        else:
            jalur_alis = [
                (sx * 0.04, 1.448), (sx * 0.10, 1.452), (sx * 0.16, 1.445),
            ]
        pusat_alis = _ukur_jalur(tree_kepala, jalur_alis, 0.002,
                                 z_shift=z_kepala)
        # Kepala di y=0 -> titik _ukur_jalur (y LOKAL) = y model,
        # dipakai mentah (pelajaran bug Bu Sari v10b — JANGAN tambah
        # offset kalau kepala di y=0).
        if pusat_alis is not None:
            _tabung_meruncing("%s_Alis_%d" % (nama, sx), pusat_alis,
                              0.009, m_alis, root, pipih_y=0.7)
    # hidung kecil (lathe tetesan, sumbu ke +Y, sedikit ke bawah) —
    # TANPA sayap terpisah (pelajaran Bu Sari: sayap bola terbaca
    # seperti hidung badut di close-up).
    PROFIL_HIDUNG = [
        (0.00, 0.028, 0.026, 0.0),
        (0.012, 0.026, 0.024, 0.0),
        (0.024, 0.020, 0.018, 0.0),
        (0.035, 0.010, 0.009, 0.0),
    ]
    hidung = lathe(nama + "_Hidung", PROFIL_HIDUNG, seg=24, bahan=m_kulit,
                   induk=root, subdiv_lv=1)
    hidung.location = (0, 0.255, 1.27)
    hidung.rotation_euler = (-1.72, 0, 0)
    # mulut: netral = senyum kecil; cemberut = mengerucut (torus "o")
    mulut = None
    if cemberut:
        # mulut mengerucut (menolak sayur): cincin kecil menonjol di
        # depan wajah + bola bibir di tengahnya.
        mulut = torus(nama + "_Mulut", (0, 0.272, 1.185), 0.022, 0.009,
                      m_bibir, root)
        mulut.rotation_euler = (1.5708, 0, 0)
        bola(nama + "_MulutTengah", (0, 0.270, 1.185),
             (0.014, 0.006, 0.010), m_bibir, root)
    else:
        # senyum kecil anak: ujung naik (jalur diukur dari permukaan
        # wajah — pelajaran r11 Bowo; kepala di y=0, pakai mentah).
        jalur_mulut = [
            (-0.050, 1.195), (-0.025, 1.188), (0.0, 1.186),
            (0.025, 1.188), (0.050, 1.195),
        ]
        pusat_mulut = _ukur_jalur(tree_kepala, jalur_mulut, 0.002,
                                  z_shift=z_kepala)
        if pusat_mulut is not None:
            mulut = _tabung_meruncing(nama + "_Mulut", pusat_mulut, 0.009,
                                      m_bibir, root, pipih_y=0.6)

    # ---- Rambut: massa menyatu + jambul acak ----
    # Massa: bola pipih menutupi atas/belakang kepala — wajah (bola
    # kulit) menonjol ke depan dari massa, terbaca sebagai wajah
    # berbingkai rambut. Garis rambut di dahi ~z 1.47 (dihitung:
    # depan massa y 0.202 vs wajah y 0.194 di z 1.50; di z 1.44 wajah
    # 0.244 masih di depan massa 0.231 — mata + alis aman).
    rambut = bola(nama + "_Rambut", (0, -0.04, 1.38),
                  (0.29, 0.28, 0.24), m_rambut, root)
    subdiv(rambut, 1)
    # jambul acak (v10d — DIBANGUN ULANG): 9 duri, LEBIH TIPIS
    # (r 0.012-0.015, dulu 0.022), LEBIH PENDEK (ujung hanya
    # ~0.04-0.06 di atas permukaan massa, dulu sampai 0.09),
    # 4 titik per duri (dulu 3 — kurva lebih halus), dan SEMUA
    # duri MIRING JELAS. Akar masalah tekukan v10c: jambul tengah
    # hampir vertikal — tangen |dot up| ~0.96 > 0.95 memicu
    # pergantian frame di _tabung_meruncing (cincin terpelintir
    # jadi zigzag). Pangkal tertanam ~0.03 di dalam massa supaya
    # duri muncul dengan ketebalan penuh, bukan melayang.
    # (r, [p0, p1, p2, p3])
    jambul = [
        (0.013, [(-0.14, 0.14, 1.50), (-0.16, 0.15, 1.53),
                 (-0.17, 0.16, 1.55), (-0.19, 0.17, 1.58)]),
        (0.013, [(-0.05, 0.18, 1.51), (-0.06, 0.19, 1.54),
                 (-0.07, 0.20, 1.56), (-0.08, 0.21, 1.58)]),
        (0.013, [(0.06, 0.17, 1.51), (0.07, 0.18, 1.54),
                 (0.08, 0.19, 1.56), (0.09, 0.20, 1.58)]),
        (0.013, [(0.15, 0.12, 1.51), (0.17, 0.13, 1.54),
                 (0.18, 0.14, 1.56), (0.20, 0.15, 1.58)]),
        (0.015, [(-0.10, 0.05, 1.56), (-0.11, 0.06, 1.59),
                 (-0.12, 0.07, 1.61), (-0.13, 0.08, 1.62)]),
        (0.015, [(0.00, 0.08, 1.57), (0.01, 0.10, 1.60),
                 (0.01, 0.11, 1.62), (0.02, 0.12, 1.63)]),
        (0.015, [(0.11, 0.06, 1.55), (0.12, 0.07, 1.58),
                 (0.13, 0.08, 1.60), (0.14, 0.09, 1.62)]),
        (0.012, [(0.22, -0.02, 1.50), (0.24, -0.03, 1.52),
                 (0.26, -0.04, 1.54), (0.27, -0.05, 1.55)]),
        (0.012, [(-0.21, -0.04, 1.51), (-0.23, -0.05, 1.53),
                 (-0.25, -0.07, 1.55), (-0.26, -0.08, 1.56)]),
    ]
    for i, (r_jambul, pts) in enumerate(jambul):
        _tabung_meruncing("%s_Jambul_%d" % (nama, i),
                          [Vector(p) for p in pts], r_jambul, m_rambut, root)

    parts = {"root": root, "kepala": kepala_obj, "mulut": mulut,
             "lengan_1": lengan_1, "lengan_-1": lengan_m1}
    return root, parts
