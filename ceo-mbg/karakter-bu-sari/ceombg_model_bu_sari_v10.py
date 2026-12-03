# Bu Sari v10 — PAHAT dari nol (Bos 3 Des 2026 12:21 WIB: "Lanjut buat
# karakter lagi" — Bu Sari dulu, lalu Budi, Pak Dedi, Bu Ratna).
# Desain DIKUNCI (CHARACTER-SHEET.md): ~40 th, ahli gizi / kepala koki,
# hijab cokelat #8D6E63 (menutupi rambut + leher + bahu), kacamata tipis,
# blus batik cokelat #795548, celemek hijau #2E7D32 TANPA tulisan,
# clipboard di tangan KIRI SELALU (adegan dapur), alis terangkat,
# tegas/serius, bibir tipis tegas, tangan kanan di pinggang.
# Larangan: jangan tersenyum lebar; clipboard tidak boleh hilang.
#
# KEPUTUSAN AWAL (setelah membaca test ep02 bu-sari-test.png):
# model ep02 TIDAK dipakai sebagai dasar — gaya v8.2 (celemek = kubus
# papan hijau, tangan = bola tanpa jari, lengan = paku meruncing,
# clipboard melayang, kacamata torus TIDAK diputar sehingga terbaca
# 2 garis). Yang dipakai ulang dari ep02 hanya nilai warna (sudah
# linear) + proporsi kasar. Model ini BANGUN DARI NOL gaya v10.
# Teknik: lathe (torso/rok/hidung), kepala bola dideformasi, hijab
# massa menyatu + drape cangkang, celemek cangkang melengkung
# (panel_lengkung Tono), jari _jari_mulus Bowo r19/r20 (C1-kontinu,
# tanpa tonjolan Gaussian; urutan dari sisi jempol).
# Kacamata: torus DIPUTAR 90 derajat (pelajaran dari Bowo: torus
# tanpa rotasi terbaca 2 garis hitam di close-up).
# File BARU — JANGAN timpa ceombg_model.py (v8.2) / ceombg_model_v10.py
# (Bowo) / ceombg_model_tono_v10.py (Tono).
# v10a dibangun 3 Des 2026 12:25 WIB — putaran pertama.
# v10b (3 Des 2026 ~12:40 WIB — putaran perbaikan 2/2, TERAKHIR):
# v10a dinilai sendiri: wajah terlalu kecil tenggelam di hijab, mata
# hanya 2 titik putih (sklera terkubur), kacamata tidak kelihatan,
# kulit pucat, celemek masih papan hijau, clipboard terlalu besar,
# close-up wajah hanya berisi hidung (kamera terlalu dekat). Perbaiki:
# wajah r 0.315 + maju, hijab dikecilkan, mata diperbesar + dimajukan
# (sklera y 0.41), kacamata minor 0.008 + digelapkan, kulit digelapkan
# + SSS 0.30, celemek stand-off 0.05 + lipatan 0.05 + busur 0.72,
# clipboard 0.26x0.36, lengan ditebalkan, rok + kelim, kamera close-up
# wajah ditarik mundur (jarak 1.0 m).
# v10c (3 Des 2026 ~12:43 WIB — perbaikan MIKRO, 1 cacat terukur):
# mulut + alis terkubur 0.14 di dalam wajah (bug _ukur_jalur: y LOKAL
# kepala dipakai mentah sebagai y model, padahal objek kepala di
# y=0.14). Perbaiki: +kepala_obj.location.y ke y setiap titik alis +
# mulut yang dikembalikan _ukur_jalur. Sekalian kacamata 0.008->0.010.
# TIDAK ada perubahan lain (wajah, kulit, hijab, celemek, clipboard,
# tangan, lampu, warna semua sudah bagus di v10b).
# v10d (3 Des 2026 ~13:40 WIB — Bos "Perbaiki lagi Bu Sari" 13:35):
# 7 target: (1) hijab TOPI BOTAK -> massa dilebarkan + diturunkan +
# drape berdiri di depan torso + lipatan + warna lebih hangat;
# (2) busur kacamata BERAT -> ring ditipiskan 0.007 + dimajukan +
# dipipihkan vertikal membingkai mata; (3) hidung BOLA -> dikecilkan
# + dipipihkan + sayap menyatu; (4) lengan kanan MENGGANTUNG ->
# siku keluar, tangan bertumpu di pinggang; (5) celemek PAPAN ->
# stand-off 0.065 + lipatan (6, 0.07); (6) tangan kiri TELUR ->
# _tangan_sari SALINAN LOKAL (telapak lebih kecil + pipih, jari
# dilengkungkan ke samping); (7) kulit PUCAT -> dihangatkan.
# Mulut + alis v10c JANGAN dirusak (sudah LOLOS).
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
from ceombg_model_tono_v10 import panel_lengkung
from ceombg_model_tono_v10 import _pita_garis
import bpy
import bmesh
from mathutils import Vector
from mathutils.bvhtree import BVHTree

WARNA_SARI = {
    "kulit": (0.78, 0.51, 0.31, 1.0),        # v10d: v10b 0.74/0.48/
    # 0.30 terbaca PUCAT/KEABUAN di hero — dihangatkan (lebih merah,
    # sedikit lebih terang); SSS tetap 0.30, TANPA blush Bowo.
    "hijab": (0.30, 0.16, 0.11, 1.0),        # v10d: #8D6E63 linear
    # (0.27/0.16/0.13) terbaca ABU-ABU seperti topi botak — dibuat
    # lebih cokelat hangat (merah naik, hijau/biru turun) supaya
    # jelas terbaca kain hijab, bukan kulit/botak.
    "batik": (0.20, 0.095, 0.068, 1.0),      # #795548 (linear, ep02)
    "celemek": (0.028, 0.21, 0.033, 1.0),    # #2E7D32 (linear, ep02)
    "celemek_gelap": (0.015, 0.13, 0.02, 1.0),  # kelim/tali celemek
    "rok": (0.05, 0.02, 0.017, 1.0),         # #3E2723 (linear, ep02)
    "hitam": (0.02, 0.02, 0.02, 1.0),
    "putih": (1.0, 1.0, 1.0, 1.0),
    "kayu": (0.155, 0.075, 0.055, 1.0),      # #6D4C41 clipboard
    "kaca": (0.14, 0.14, 0.14, 1.0),        # v10d: v10c 0.08 terlalu
    # GELAP — busur atas terbaca seperti eyeliner tebal; diterangkan
    # + ditipiskan (lihat kacamata di bawah).
    "bibir": (0.46, 0.13, 0.07, 1.0),        # #B5654A (linear, ep02)
    "emas": (1.0, 0.60, 0.21, 1.0),          # #FFCC80 motif batik
    "iris": (0.25, 0.15, 0.07, 1.0),         # iris cokelat tua
    "alis": (0.10, 0.07, 0.05, 1.0),         # alis cokelat gelap
}

# Tinggi total ~2.02 (hijab) — LEBIH PENDEK dari Bowo (2.25) dan Tono
# (2.32): Bu Sari ibu-ibu, tidak tinggi. Kepala pusat z 1.72, r 0.30.
KEPALA_Z = 1.72
KEPALA_R = 0.30


def kepala_sari(nama, lokasi, radius, bahan, induk=None):
    """Kepala Bu Sari: bola yang dideformasi — wajah BULAT DEWASA
    (lebih penuh dari Tono yang kurus, tidak segemuk Bowo). Pelajaran
    bug r11 Bowo: mesh bola ada di koordinat LOKAL (pusat (0,0,0)) —
    normalisasi dari koordinat lokal, JANGAN kurangi cz."""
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
        # rahang mengecil SEDIKIT (0.18 — Tono 0.34 kurus, Bowo 0.24):
        # wajah dewasa penuh, dagu tetap terbaca.
        t = max(0.0, min(1.0, (-nz - 0.15) / 0.85))
        s = 1.0 - 0.18 * (t * t)
        nx *= s
        ny *= (1.0 - 0.08 * t)
        # pipi PENUH (0.10, Tono 0.06): ibu-ibu, wajah tidak tirus.
        pipi = math.exp(-(((abs(nx) - 0.55) ** 2) / 0.08 +
                          ((nz + 0.18) ** 2) / 0.12)) if ny > 0 else 0.0
        nx *= (1.0 + 0.10 * pipi)
        ny += 0.05 * pipi
        # dahi sedikit maju di atas
        t2 = max(0.0, min(1.0, (nz - 0.35) / 0.65))
        ny += 0.04 * t2 * t2 * (1.0 if ny > 0 else 0.0)
        if ny > 0:
            # tulang alis KECIL (0.08): alis Bu Sari tipis, tegas dari
            # bentuk alisnya (bukan dari tulang menonjol).
            alis = math.exp(-(((abs(nx) - 0.28) ** 2) / 0.30 +
                              ((nz - 0.58) ** 2) / 0.025))
            ny += 0.08 * alis
            # jembatan hidung lembut
            jembatan = math.exp(-((nx ** 2) / 0.02 +
                                  ((nz - 0.30) ** 2) / 0.10))
            ny += 0.05 * jembatan
            # dagu maju sedikit
            dagu = math.exp(-((nx ** 2) / 0.06 +
                              ((nz + 0.78) ** 2) / 0.04))
            ny += 0.04 * dagu
        # pelipis sedikit masuk
        pelipis = math.exp(-(((abs(nx) - 0.82) ** 2) / 0.02 +
                             ((nz - 0.30) ** 2) / 0.10))
        nx *= (1.0 - 0.03 * pelipis)
        # belakang kepala diratakan (tertutup hijab, tidak terlihat)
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


def _tangan_sari(nama, pusat, m_kulit, induk, arah=1, arah_z=1):
    """Tangan Bu Sari — SALINAN LOKAL dari _tangan_tono (Tono v10c),
    BUKAN impor: telapak DIKECILKAN + DIPIPIHKAN (v10c telapak seperti
    TELUR besar di close-up) dan jari DILENGKUNGKAN ke samping lebih
    kuat (pelajaran Bowo r20 `sudut_samping`) supaya ujung jari tidak
    sejajar sempurna. Urutan jari dari SISI JEMPOL (pelajaran r20
    Bowo). Dipakai kedua tangan (kanan di pinggang, kiri di
    clipboard). File Tono TIDAK diubah — fungsi ini hidup di sini."""
    cx, cy, cz = pusat
    az = arah_z
    # telapak lathe: v10d LEBIH KECIL + LEBIH PIPIH dari Tono
    # (rx maks 0.052 -> 0.046, rz maks 0.037 -> 0.031, panjang
    # 0.18 -> 0.16) — v10c telapak terbaca telur besar.
    profil_telapak = sorted([
        (cz - 0.08 * az, 0.020, 0.018, cy),
        (cz - 0.065 * az, 0.032, 0.024, cy),
        (cz - 0.04 * az, 0.042, 0.028, cy),
        (cz - 0.015 * az, 0.046, 0.030, cy),
        (cz + 0.015 * az, 0.045, 0.031, cy),
        (cz + 0.05 * az, 0.042, 0.030, cy),
        (cz + 0.08 * az, 0.036, 0.028, cy),
    ])
    telapak = lathe(nama + "_Telapak", profil_telapak, seg=40,
                    bahan=m_kulit, induk=induk)
    telapak.location.x = cx
    bola(nama + "_PergelanganBlend", (cx, cy, cz + 0.07 * az),
         (0.034, 0.034, 0.018), m_kulit, induk)
    bola(nama + "_Thenar", (cx + arah * 0.042, cy + 0.005, cz - 0.005 * az),
         (0.010, 0.022, 0.036), m_kulit, induk)
    # (dx0, kipas, dz, panjang, jari_r, samping) — v10d: kipas
    # diperbesar (0.16 -> 0.20) + lengkung samping diperkuat supaya
    # ujung jari TIDAK sejajar; jari sedikit lebih tipis.
    jari = [
        (0.044, 0.20, -0.028, [0.055, 0.049, 0.043],
         [0.018, 0.015, 0.010], [14.0, 20.0, 16.0]),
        (0.016, 0.06, -0.024, [0.060, 0.054, 0.047],
         [0.019, 0.016, 0.011], [4.0, 8.0, 6.0]),
        (-0.016, -0.06, -0.029, [0.056, 0.050, 0.044],
         [0.018, 0.015, 0.010], [12.0, 18.0, 14.0]),
        (-0.044, -0.20, -0.034, [0.046, 0.041, 0.036],
         [0.015, 0.012, 0.009], [18.0, 26.0, 20.0]),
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
    # jempol: pangkal lebih masuk (0.045 -> 0.040) + DIPANJANGKAN
    # (total 0.124 -> 0.136) — v10c jempol seperti tabung pendek.
    _jari_mulus(nama + "_Jempol", (cx + arah * 0.040, cy + 0.008, cz + 0.02 * az),
                (arah * 0.10, 0.02, -0.99 * az), [4.0 * az, 6.0 * az, 0.0],
                [0.052, 0.046, 0.038], [0.020, 0.017, 0.013],
                m_kulit, induk,
                sudut_samping=[-6.0 * arah * az, 8.0 * arah * az,
                               4.0 * arah * az])


def make_bu_sari_v10(nama, lokasi, skala=1.0, pose="netral"):
    """Bu Sari v10 (pahat dari nol): hijab menyatu + drape, torso lathe
    batik + rok panjang, celemek hijau cangkang melengkung, tangan
    kanan di pinggang, tangan kiri pegang clipboard, wajah tegas
    (alis terangkat, bibir tipis lurus, kacamata tipis).
    pose: 'netral' (clipboard di depan pinggang) atau 'tegas'
    (clipboard diangkat ke dada)."""
    bpy.ops.object.empty_add(type="PLAIN_AXES", location=lokasi)
    root = bpy.context.active_object
    root.name = nama
    root.scale = (skala, skala, skala)

    m_kulit = mat_sss("SariV10_Kulit", WARNA_SARI["kulit"], 0.30, 0.30)
    m_hijab = mat("SariV10_Hijab", WARNA_SARI["hijab"], 0.55)
    m_batik = mat("SariV10_Batik", WARNA_SARI["batik"], 0.5)
    m_celemek = mat("SariV10_Celemek", WARNA_SARI["celemek"], 0.45)
    m_celemek_gelap = mat("SariV10_CelemekGelap",
                          WARNA_SARI["celemek_gelap"], 0.5)
    m_rok = mat("SariV10_Rok", WARNA_SARI["rok"], 0.6)
    m_hitam = mat_gloss("SariV10_Hitam", WARNA_SARI["hitam"], 0.25)
    m_putih = mat("SariV10_Putih", WARNA_SARI["putih"], 0.3)
    m_kayu = mat("SariV10_Kayu", WARNA_SARI["kayu"], 0.5)
    m_kaca = mat_gloss("SariV10_Kacamata", WARNA_SARI["kaca"], 0.3)
    m_bibir = mat("SariV10_Bibir", WARNA_SARI["bibir"], 0.4)
    m_emas = mat_gloss("SariV10_Emas", WARNA_SARI["emas"], 0.4)
    m_iris = mat("SariV10_Iris", WARNA_SARI["iris"], 0.3)
    m_alis = mat("SariV10_Alis", WARNA_SARI["alis"], 0.5)

    # ---- Sepatu hitam datar (mengintip dari bawah rok) ----
    for sx in (-1, 1):
        bola("%s_Sepatu_%d" % (nama, sx), (sx * 0.13, 0.06, 0.05),
             (0.11, 0.16, 0.06), m_hitam, root)

    # ---- Rok panjang (lathe mengembang, cokelat gelap) ----
    PROFIL_ROK = [
        (0.08, 0.22, 0.185, 0.0),
        (0.20, 0.23, 0.19, 0.0),
        (0.35, 0.25, 0.205, 0.0),
        (0.50, 0.255, 0.21, 0.0),
        (0.62, 0.24, 0.20, 0.0),
    ]
    lathe(nama + "_Rok", PROFIL_ROK, seg=40, bahan=m_rok, induk=root,
          subdiv_lv=2)
    # kelim rok (pita batik di ujung bawah — rok v10a seperti kolom
    # gelap polos)
    _pita_garis(nama + "_RokKelim", 0.16, 0.225, 0.19, 0.0,
                m_batik, root)

    # ---- Badan: torso lathe batik (pinggul-pinggang-dada-bahu) ----
    PROFIL_TORSO = [
        (0.58, 0.235, 0.20, 0.00),   # bawah blus
        (0.68, 0.25, 0.21, 0.005),   # pinggul
        (0.82, 0.225, 0.19, 0.01),   # pinggang
        (0.95, 0.225, 0.19, 0.015),  # pinggang atas
        (1.08, 0.24, 0.20, 0.02),    # dada
        (1.22, 0.235, 0.195, 0.02),  # dada atas
        (1.35, 0.22, 0.185, 0.015),  # dada atas
        (1.45, 0.20, 0.17, 0.01),    # bahu
        (1.52, 0.15, 0.13, 0.00),    # lereng bahu
        (1.58, 0.09, 0.08, 0.00),    # pangkal leher
    ]
    lathe(nama + "_Torso", PROFIL_TORSO, seg=40, bahan=m_batik, induk=root,
          subdiv_lv=2)
    # motif batik emas di sisi blus (kelihatan di kiri-kanan celemek)
    # v10d: motif DIPINDAH ke sisi bawah (z 0.78/0.88, di luar busur
    # celemek 0.72) — motif lama di z 1.05/1.20 kini tertutup drape
    # hijab yang dilebarkan; di sini tetap terbaca sebagai batik.
    # Bola dipipihkan sepanjang X (normal permukaan di sisi badan).
    for (mx, my, mz) in [(-0.21, 0.078, 0.78), (0.21, 0.078, 0.78),
                         (-0.215, 0.064, 0.88), (0.215, 0.064, 0.88)]:
        bola("%s_Motif_%d_%d" % (nama, int(mx * 100), int(mz * 100)),
             (mx, my, mz), (0.012, 0.025, 0.025), m_emas, root)

    # ---- Celemek hijau (cangkang melengkung — pelajaran Tono v10c:
    # STAND-OFF 0.03 dari torso supaya terbaca garmen, BUKAN papan;
    # lipatan kain vertikal; kelim bawah gelap; saku + sendok kayu) ----
    # v10d: stand-off 0.05 -> 0.065 + lipatan (4, 0.05) -> (6, 0.07)
    # — v10c celemek masih terbaca PAPAN HIJAU datar di hero; lipatan
    # lebih dalam + celemek lebih berdiri di depan torso.
    PROFIL_CELEMEK = [
        (0.62, 0.235, 0.20, 0.065),
        (0.75, 0.245, 0.205, 0.065),
        (0.90, 0.25, 0.21, 0.065),
        (1.02, 0.245, 0.21, 0.065),
        (1.12, 0.235, 0.205, 0.065),
    ]
    panel_lengkung(nama + "_Celemek", PROFIL_CELEMEK, 0.72, m_celemek,
                   root, lipatan=(6, 0.07))
    panel_lengkung(nama + "_CelemekKelim", [
        (0.615, 0.24, 0.205, 0.065),
        (0.675, 0.25, 0.21, 0.065),
    ], 0.72, m_celemek_gelap, root)
    # saku celemek (permukaan celemek di z ~0.98: y ~0.26) + sendok
    # v10d: saku + sendok DIMAJUKAN mengikuti celemek yang berdiri
    # 0.015 lebih ke depan (permukaan celemek kini y 0.275, puncak
    # lipatan ~0.294 — saku harus menonjol di depannya).
    kubus(nama + "_CelemekSakuBingkai", (0, 0.288, 0.98),
          (0.16, 0.012, 0.17), m_celemek_gelap, root)
    kubus(nama + "_CelemekSaku", (0, 0.295, 0.97),
          (0.13, 0.03, 0.14), m_celemek, root)
    kapsul(nama + "_CelemekSendokGagang", (0.03, 0.30, 1.06), 0.010,
           0.09, m_kayu, root, arah=(0.0, -0.08, 1.0))
    bola(nama + "_CelemekSendokMangkuk", (0.03, 0.292, 1.11),
         (0.024, 0.012, 0.030), m_kayu, root)
    # tali bahu celemek (2 kapsul tipis ke punggung)
    for sx in (-1, 1):
        kapsul("%s_CelemekTali_%d" % (nama, sx), (sx * 0.12, 0.0, 1.40),
               0.016, 0.30, m_celemek, root, arah=(0.0, -1.0, -0.06))
    # tali pinggang celemek (pita lathe) + simpul belakang
    _pita_garis(nama + "_CelemekTaliPinggang", 0.95, 0.23, 0.195, 0.015,
                m_celemek_gelap, root)
    bola(nama + "_CelemekSimpul", (0, -0.20, 0.95), (0.03, 0.02, 0.035),
         m_celemek_gelap, root)

    # ---- Lengan KANAN (+X): tangan di pinggang (ciri khas) ----
    # v10d: pose TANGAN DI PINGGANG yang benar — v10c lengan
    # menggantung lurus (siku tidak keluar). Kini lengan atas
    # MENYUDUT KE LUAR (siku keluar ke samping), lengan bawah
    # kembali masuk ke pinggang, telapak bertumpu di sisi pinggang.
    bola(nama + "_Bahu_1", (0.235, 0.02, 1.44),
         (0.066, 0.058, 0.055), m_batik, root)
    kapsul(nama + "_LenganAtas_1", (0.29, 0.03, 1.33), 0.062, 0.16,
           m_batik, root, arah=(0.55, 0.03, -0.83))
    bola(nama + "_Siku_1", (0.34, 0.04, 1.22),
         (0.050, 0.050, 0.050), m_kulit, root)
    kapsul(nama + "_LenganBawah_1", (0.305, 0.055, 1.12), 0.048, 0.22,
           m_kulit, root, arah=(-0.33, 0.14, -0.93))
    kapsul(nama + "_Pergelangan_1", (0.27, 0.07, 1.00), 0.038, 0.08,
           m_kulit, root, arah=(-0.33, 0.14, -0.93))
    _tangan_sari(nama + "_Tangan_1", (0.26, 0.08, 0.96), m_kulit, root,
                 arah=-1, arah_z=1)
    lengan_1 = bpy.data.objects[nama + "_LenganAtas_1"]

    # ---- Lengan KIRI (-X): pegang clipboard di depan badan ----
    # pose tegas: clipboard + tangan diangkat 0.13 (ke dada).
    angkat = 0.13 if pose == "tegas" else 0.0
    bola(nama + "_Bahu_-1", (-0.235, 0.02, 1.44),
         (0.066, 0.058, 0.055), m_batik, root)
    kapsul(nama + "_LenganAtas_-1", (-0.25, 0.03, 1.35), 0.062, 0.16,
           m_batik, root, arah=(-0.08, 0.02, -1.0))
    bola(nama + "_Siku_-1", (-0.265, 0.04, 1.22),
         (0.050, 0.050, 0.050), m_kulit, root)
    kapsul(nama + "_LenganBawah_-1", (-0.27, 0.14, 1.12 + angkat), 0.048,
           0.24, m_kulit, root, arah=(-0.02, 0.85, -0.45))
    kapsul(nama + "_Pergelangan_-1", (-0.28, 0.28, 1.04 + angkat), 0.038,
           0.08, m_kulit, root, arah=(0.0, 0.9, -0.3))
    # tangan kiri memegang ujung atas clipboard — jari menggantung di
    # depan kertas (pelajaran ep02: tangan HARUS menyentuh papan,
    # bukan bola menempel di atasnya).
    _tangan_sari(nama + "_Tangan_-1", (-0.28, 0.335, 1.03 + angkat),
                 m_kulit, root, arah=1, arah_z=1)
    lengan_m1 = bpy.data.objects[nama + "_LenganAtas_-1"]

    # ---- Clipboard (papan kayu + kertas + klip + 3 garis) ----
    # VERTIKAL tanpa miring (pelajaran ep02: papan miring membuat
    # kertas menyembul segitiga dari balik papan). Tangan kiri
    # memegang ujung atasnya: jari (y 0.335) di depan kertas
    # (y 0.315) — menempel, bukan melayang.
    # v10b: clipboard DIKECILKAN (v10a 0.30x0.42 menutupi hampir
    # seluruh sisi kiri badan — terlalu dominan).
    cz_clip = 0.82 + angkat
    papan = kubus(nama + "_Clipboard", (-0.28, 0.30, cz_clip),
                  (0.26, 0.025, 0.36), m_kayu, root)
    kubus(nama + "_ClipboardKertas", (-0.28, 0.315, cz_clip - 0.02),
          (0.21, 0.012, 0.30), m_putih, root)
    kubus(nama + "_ClipboardKlip", (-0.28, 0.315, cz_clip + 0.15),
          (0.06, 0.02, 0.035), m_kaca, root)
    for i, gz in enumerate([0.07, 0.005, -0.06]):
        kubus(nama + "_ClipboardGaris_%d" % i,
              (-0.28, 0.322, cz_clip + gz), (0.15, 0.008, 0.012),
              m_rok, root)

    # ---- Leher + kepala ----
    silinder(nama + "_Leher", (0, 0, 1.60), 0.08, 0.14, m_kulit, root)
    kepala_obj = kepala_sari(nama + "_Kepala", (0, 0.14, KEPALA_Z),
                             0.315, m_kulit, root)
    # v10b: wajah DIPERBESAR (r 0.30 -> 0.315) + DIMAJUKAN (y 0.13 ->
    # 0.14) — v10a wajah seperti telur kecil di tengah bola hijab besar,
    # mata hanya 2 titik putih; hijab juga dikecilkan (lihat bawah).
    me_kepala = kepala_obj.data
    tree_kepala = BVHTree.FromPolygons(
        [v.co.copy() for v in me_kepala.vertices],
        [tuple(p.vertices) for p in me_kepala.polygons])
    z_kepala = kepala_obj.location.z

    # ---- Wajah: mata BESAR terbuka + alis TERANGKAT + mulut TEGAS ----
    for sx in (-1, 1):
        # v10b: mata DIPERBESAR + DIMAJUKAN (v10a sklera hampir
        # terkubur di permukaan wajah — hanya 2 titik putih; hitung
        # permukaan wajah di mata y ~0.43, jadi sklera harus di 0.41).
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16,
                                             radius=1.0,
                                             location=(sx * 0.105, 0.41, 1.765))
        mata = bpy.context.active_object
        mata.name = "%s_Mata_%d" % (nama, sx)
        mata.scale = (0.072, 0.032, 0.058)
        bpy.ops.object.transform_apply(location=False, rotation=False,
                                       scale=True)
        mata.data.materials.append(m_putih)
        _smooth(mata)
        mata.parent = root
        bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12,
                                             radius=1.0,
                                             location=(sx * 0.105, 0.425, 1.76))
        iris = bpy.context.active_object
        iris.name = "%s_Iris_%d" % (nama, sx)
        iris.scale = (0.038, 0.016, 0.034)
        bpy.ops.object.transform_apply(location=False, rotation=False,
                                       scale=True)
        iris.data.materials.append(m_iris)
        _smooth(iris)
        iris.parent = root
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10,
                                             radius=1.0,
                                             location=(sx * 0.105, 0.435, 1.76))
        pupil = bpy.context.active_object
        pupil.name = "%s_Pupil_%d" % (nama, sx)
        pupil.scale = (0.019, 0.011, 0.019)
        bpy.ops.object.transform_apply(location=False, rotation=False,
                                       scale=True)
        pupil.data.materials.append(m_hitam)
        _smooth(pupil)
        pupil.parent = root
        # KACAMATA TIPIS — torus DIPUTAR 90 derajat (pelajaran Bowo:
        # torus tanpa rotasi terbaca 2 garis hitam di close-up).
        # v10d: ring DITIPISKAN (0.010 -> 0.007) + DIMAJUKAN ke y 0.44
        # + DIPIPIHKAN vertikal (skala Y lokal 0.85 -> dunia Z) —
        # v10c busur atas terbaca seperti EYELINER TEBAL (terlalu
        # gelap + tebal + mengambang di atas mata); kini ring
        # MEMBINGKAI mata, bukan menggantung di atasnya.
        kacamata = torus("%s_Kacamata_%d" % (nama, sx),
                         (sx * 0.105, 0.44, 1.765), 0.072, 0.007,
                         m_kaca, root)
        kacamata.rotation_euler = (1.5708, 0, 0)
        kacamata.scale = (1.0, 0.85, 1.0)
        # gagang kacamata ke arah hijab (samping kepala) — v10d
        # dipanjangkan (0.20 -> 0.24) supaya menyentuh ring yang
        # dimajukan.
        kapsul("%s_KacamataGagang_%d" % (nama, sx),
               (sx * 0.19, 0.32, 1.765), 0.005, 0.24, m_kaca, root,
               arah=(0.0, -1.0, 0.0))
        # alis TERANGKAT (tegas): ujung DALAM lebih tinggi dari ujung
        # luar — kebalikan dari alis Tono yang turun. Tabung meruncing
        # di permukaan kepala yang sudah dideformasi (pelajaran r11).
        # v10b: r 0.011 -> 0.013 (v10a alis seperti 2 garis tipis).
        jalur_alis = [
            (sx * 0.04, 1.868), (sx * 0.12, 1.872), (sx * 0.19, 1.862),
            (sx * 0.24, 1.848),
        ]
        pusat_alis = _ukur_jalur(tree_kepala, jalur_alis, 0.002,
                                 z_shift=z_kepala)
        # v10c: _ukur_jalur mengembalikan y LOKAL kepala (objek kepala
        # di y=0.14) — tambah offset lokasi objek supaya titik jatuh di
        # permukaan wajah (y model), bukan 0.14 terkubur di dalam.
        if pusat_alis is not None:
            pusat_alis = [Vector((p.x, p.y + kepala_obj.location.y,
                                  p.z)) for p in pusat_alis]
        if pusat_alis is not None:
            _tabung_meruncing("%s_Alis_%d" % (nama, sx), pusat_alis,
                              0.013, m_alis, root, pipih_y=0.7)
        # telinga TERTUTUP HIJAB — sengaja tidak dibuat (hijab
        # menutupi telinga; wajah tetap lengkap: 2 mata, hidung,
        # mulut, alis, kacamata).
    # jembatan kacamata — v10d dimajukan mengikuti ring (y 0.43 -> 0.44)
    kubus(nama + "_JembatanKacamata", (0, 0.44, 1.765),
          (0.075, 0.012, 0.012), m_kaca, root)
    # hidung kecil (lathe tetesan, sumbu ke +Y) — v10d DIKECILKAN +
    # DIPIPIHKAN (v10c hidung BOLA besar + 2 sayap seperti hidung
    # badut): jembatan lebih tegas, ujung lebih kecil, sayap menyatu
    # ke pangkal hidung.
    PROFIL_HIDUNG = [
        (0.00, 0.042, 0.038, 0.0),
        (0.015, 0.040, 0.036, 0.0),
        (0.03, 0.033, 0.030, 0.0),
        (0.045, 0.022, 0.020, 0.0),
        (0.06, 0.010, 0.009, 0.0),
    ]
    hidung = lathe(nama + "_Hidung", PROFIL_HIDUNG, seg=24, bahan=m_kulit,
                   induk=root, subdiv_lv=1)
    hidung.location = (0, 0.425, 1.66)
    hidung.rotation_euler = (-1.72, 0, 0)
    for sx in (-1, 1):
        bola("%s_SayapHidung_%d" % (nama, sx), (sx * 0.028, 0.435, 1.635),
             (0.010, 0.008, 0.009), m_kulit, root)
    # mulut TEGAS: garis tipis HAMPIR LURUS (bukan senyum — Bu Sari
    # tegas; bukan cemberut — sudut tidak diturunkan). Jalur diukur
    # dari permukaan wajah (pelajaran r11 Bowo).
    # v10b: r 0.008 -> 0.011 + dilebarkan (v10a mulut tidak kelihatan
    # di hero).
    jalur_mulut = [
        (-0.065, 1.585), (-0.033, 1.580), (0.0, 1.578),
        (0.033, 1.580), (0.065, 1.582),
    ]
    pusat_mulut = _ukur_jalur(tree_kepala, jalur_mulut, 0.002,
                              z_shift=z_kepala)
    # v10c: koreksi y LOKAL -> y model, sama seperti alis di atas.
    if pusat_mulut is not None:
        pusat_mulut = [Vector((p.x, p.y + kepala_obj.location.y,
                               p.z)) for p in pusat_mulut]
    mulut = None
    if pusat_mulut is not None:
        mulut = _tabung_meruncing(nama + "_Mulut", pusat_mulut, 0.011,
                                  m_bibir, root, pipih_y=0.6)

    # ---- HIJAB: massa menyatu + drape dada + ekor belakang ----
    # Massa: bola besar menutupi kepala (atas/samping/belakang) —
    # wajah (bola kulit di y 0.13) menonjol ke depan dari massa
    # (pusat y -0.02), terbaca sebagai wajah berbingkai hijab.
    # v10d: massa DILEBARKAN (X 0.365 -> 0.395) + DITURUNKAN (z 1.72 ->
    # 1.70, skala z 0.39 -> 0.41) — v10c hijab terbaca TOPI BOTAK:
    # massa hanya sedikit lebih besar dari wajah + drape menempel
    # di torso sehingga tidak terbaca kain. Kini massa membingkai
    # wajah lebih jelas di sisi + jatuh menutupi leher (dagu tetap
    # di depan massa — dihitung: dagu z 1.45 depan y 0.304 vs massa
    # depan y 0.265, tidak tertutup).
    hijab = bola(nama + "_Hijab", (0, -0.02, 1.70),
                 (0.395, 0.36, 0.41), m_hijab, root)
    subdiv(hijab, 1)
    # drape dada: v10d BERDIRI 0.04-0.07 di depan torso + busur
    # 1.05 -> 1.20 + lipatan kain (5, 0.04) + turun sampai z 0.95
    # (menutupi dada atas, ujungnya terselip di balik celemek) —
    # v10c drape menempel di torso (rx = rx torso) sehingga tidak
    # terbaca sebagai kain yang menjuntai.
    panel_lengkung(nama + "_HijabDada", [
        (0.95, 0.27, 0.225, 0.04),
        (1.08, 0.28, 0.23, 0.04),
        (1.20, 0.285, 0.235, 0.04),
        (1.32, 0.28, 0.23, 0.04),
        (1.44, 0.265, 0.22, 0.04),
        (1.50, 0.23, 0.20, 0.04),
    ], 1.20, m_hijab, root, lipatan=(5, 0.04))
    # ekor hijab di punggung (menjuntai sampai tengah punggung)
    ekor = kubus(nama + "_HijabEkor", (0, -0.26, 1.18),
                 (0.34, 0.06, 0.50), m_hijab, root)
    bevel(ekor, 0.02)

    parts = {"root": root, "kepala": kepala_obj, "mulut": mulut,
             "lengan_1": lengan_1, "lengan_-1": lengan_m1,
             "clipboard": papan,
             "tangan_kiri": bpy.data.objects[nama + "_Tangan_-1_Telapak"],
             "tangan_kanan": bpy.data.objects[nama + "_Tangan_1_Telapak"]}
    return root, parts
