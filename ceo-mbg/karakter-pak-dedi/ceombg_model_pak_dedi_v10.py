# Pak Dedi v10 — PAHAT dari nol (Bos 3 Des 2026 16:08 WIB: "Setuju Budi
# v10d, lanjut Pak Dedi" — Pak Dedi dulu, lalu Bu Ratna).
# Desain DIKUNCI (CHARACTER-SHEET.md): ~35 th, sopir pengantar makanan;
# kacamata hitam SELALU (lensa gelap); kumis tipis; kemeja sopir biru
# #1565C0 + topi biru + celana hitam; ekspresi khas: senyum nyengir,
# bahu terangkat ("bukan salah saya"), menunjuk ke arah jalan; properti
# tetap: truk putih bertuliskan "MBG" hijau (properti latar di hero,
# bukan bagian model).
#
# KEPUTUSAN AWAL: proyek episode 2 TIDAK punya Pak Dedi (tidak ada
# buat-pak-dedi.py / pak-dedi.blend di antigravity-projects/ceo-mbg-ep02/
# — dicek lewat find, kosong) — jadi BANGUN DARI NOL gaya v10 (file
# baru, fungsi make_pak_dedi_v10, pose "netral"/"angkat-bahu").
# Teknik: lathe (torso/celana/kaki/hidung), kepala bola dideformasi
# (wajah DEWASA PRIA — rahang tegas 0.20, pipi sedang 0.10, jembatan
# hidung tegas), topi biru (kubiah pipih + lidah tipis), kacamata hitam
# = LENSA GELAP MENUTUPI mata (bukan ring tipis — pelajaran Bu Sari:
# ring tipis terbaca garis; di sini lensa elipsoid gelap mengkilap),
# kumis tipis via _ukur_jalur, jari _jari_mulus Bowo r19/r20
# (C1-kontinu; urutan dari sisi jempol; tangan DEWASA).
# Kepala di y=0 (seperti Bowo/Budi) — helper _ukur_jalur berasumsi objek
# kepala di y=0, jadi titik alis/kumis/mulut bisa dipakai mentah
# (pelajaran bug Bu Sari v10b: kepala di y=0.14 -> mulut/alis terkubur
# 0.14). Mata tetap dibuat di balik kacamata (sklera/iris/pupil) supaya
# adegan tanpa kacamata tetap aman — hero memakai kacamata.
# File BARU — JANGAN timpa ceombg_model.py (v8.2) / ceombg_model_v10.py
# (Bowo) / ceombg_model_tono_v10.py (Tono) / ceombg_model_bu_sari_v10.py
# / ceombg_model_budi_v10.py (Budi).
# v10a dibangun 3 Des 2026 ~16:15 WIB — putaran pertama.
# v10b (3 Des 2026 ~16:25 WIB — putaran perbaikan 2/2, TERAKHIR):
# v10a dinilai sendiri (~80-84%): Pak Dedi TERBACA (topi biru,
# kacamata hitam, kemeja biru + saku + pulpen, celana hitam, sabuk +
# gesper, warna jernih), TAPI: (1) TRUK di hero terpotong di tepi kiri
# — terbaca kotak putih acak, tulisan MBG tidak kelihatan; (2) lidah
# topi biru gelap terbaca PITA melintang di tengah topi; (3) kumis
# terbaca PITA HITAM TEBAL menumpuk hidung; (4) hidung bola besar di
# close-up; (5) lensa kacamata dua oval hitam raksasa di close-up;
# (6) alis balok hitam lurus berat; (7) CELAH antara ujung celana dan
# sepatu — sepatu terbaca melayang; (8) blend pergelangan menonjol
# seperti cincin gemuk; (9) kulit agak pucat di close-up.
# Perbaiki: truk DIHAPUS dari hero (karakter prioritas; truk dibangun
# ulang terpisah sebagai properti adegan episode); kubiah dipipihkan +
# lidah dipersempit + warna sama dengan kubiah; kumis ditipiskan +
# dipendekkan + diturunkan; hidung dikecilkan; lensa dikecilkan; alis
# ditipiskan + lebih melengkung; kaki celana turun ke z 0.06; blend
# pergelangan dikecilkan; kulit dihangatkan.
# v10c (3 Des 2026 ~16:23 WIB — Bos: "Perbaiki lagi Pak Dedi"):
# v10b dinilai sendiri (~85-87%): sopir TERBACA, TAPI: (1) kumis garis
# lurus tipis tepat di atas senyum pink terbaca GARIS MULUT KEDUA;
# (2) pinggul celana satu massa balon 0.45 tinggi selebar dada, terbaca
# ROK di skala hero; (3) tangan: gulungan di pergelangan, telapak
# panjang seperti telur, jari luar menggantung di luar siluet telapak
# (pangkal dx +-0.042 > telapak bawah rx 0.034); (4) lidah topi dari
# depan terbaca pita kepala. Perbaiki: kumis JELAS kumis (tengah naik
# menempel hidung, ujung menunduk, lebih lebar dari mulut, r 0.0095)
# + mulut lengkung diperkuat + digeser ke bawah; pinggul dipersempit +
# dipendekkan (bawah 0.55 -> 0.72) + kaki celana naik ke z 0.78 +
# jahitan belahan depan/belakang; telapak dipendekkan + ujung atas
# diperlebar + pangkal jari masuk zona lebar + kipas lateral diperkuat
# + jempol dipanjangkan; lidah topi dimiringkan ke bawah di depan.
# v10d (3 Des 2026 ~17:17 WIB — Bos: "Perbaiki lagi Pak Dedi" LAGI):
# v10c dinilai agen utama (~87-88%): kumis/celana/tangan LOLOS, TAPI:
# (1) lidah topi dari depan MASIH seperti pita (simetris + sejajar
# dahi — satu-satunya cacat skala hero); (2) jempol masih agak kecil;
# (3) ujung jari agak rapat bertemu di satu titik; (4) hidung masih
# agak bulat. Perbaiki: SELURUH TOPI jadi satu grup yang dimiringkan
# 0.12 rad mengelilingi sumbu Y (seperti topi miring Tono) — lidah
# jadi DIAGONAL di tampak depan, bukan pita datar; kubiah sedikit
# diperkecil + lidah menjorok lebih jauh + ujung melengkung ke bawah
# lebih kuat; jempol dipanjangkan/ditebalkan; lengkung lateral ujung
# jari dikurangi + kipas diperlebar supaya ujung jari merenggang;
# hidung dikecilkan/dipipihkan ujungnya. Kacamata TIDAK disentuh
# (desain dikunci).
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

WARNA_DEDI = {
    "kulit": (0.80, 0.54, 0.34, 1.0),   # kulit dewasa hangat — v10b:
    # v10a (0.78/0.52/0.33) terbaca agak PUCAT/KEABUAN di close-up.
    "rambut": (0.05, 0.04, 0.03, 1.0),  # rambut pendek gelap (di bawah topi)
    "biru": (0.01, 0.13, 0.50, 1.0),    # kemeja + topi sopir (#1565C0 linear)
    "biru_gelap": (0.005, 0.07, 0.30, 1.0),  # kerah, saku, epolet, lidah topi
    "hitam": (0.02, 0.02, 0.02, 1.0),   # celana + sepatu
    "kacamata": (0.015, 0.015, 0.018, 1.0),  # lensa hitam mengkilap
    "kumis": (0.04, 0.03, 0.02, 1.0),   # kumis tipis cokelat gelap
    "bibir": (0.45, 0.16, 0.10, 1.0),   # bibir (senyum nyengir)
    "iris": (0.10, 0.07, 0.04, 1.0),    # iris cokelat gelap (di balik kacamata)
    "alis": (0.06, 0.04, 0.02, 1.0),    # alis cokelat gelap tipis
    "putih": (1.0, 1.0, 1.0, 1.0),      # kancing + pulpen + gigi
    "cokelat": (0.10, 0.08, 0.06, 1.0),  # sabuk kulit
    "logam": (0.70, 0.70, 0.70, 1.0),   # gesper sabuk
}

# Tinggi total ~2.15 (dengan topi) — dewasa tegap (Bowo 2.25, Tono
# 2.32, Bu Sari 2.02, Budi 1.66). Kepala pusat z 1.78, r 0.29:
# diameter kepala 0.58, badan (0..1.55) 1.55 -> rasio ~1:2.7 (dewasa).
KEPALA_Z = 1.78
KEPALA_R = 0.29


def kepala_dedi(nama, lokasi, radius, bahan, induk=None):
    """Kepala Pak Dedi: bola yang dideformasi — wajah DEWASA PRIA
    (rahang tegas 0.20, pipi sedang 0.10, dahi maju, jembatan hidung
    tegas 0.05, dagu 0.04). Salinan lokal pola kepala_budi (angka
    disesuaikan dewasa). Pelajaran bug r11 Bowo: mesh bola ada di
    koordinat LOKAL — normalisasi dari koordinat lokal, JANGAN kurangi
    cz. Kepala di y=0 (lokasi (0,0,KEPALA_Z)) supaya _ukur_jalur bisa
    dipakai mentah (pelajaran bug Bu Sari v10b)."""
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
        # rahang DEWASA tegas (0.20 — Budi 0.12 anak, Tono 0.34 kurus,
        # Bowo 0.24, Bu Sari 0.18): wajah pria, dagu tegas.
        t = max(0.0, min(1.0, (-nz - 0.15) / 0.85))
        s = 1.0 - 0.20 * (t * t)
        nx *= s
        ny *= (1.0 - 0.08 * t)
        # pipi SEDANG (0.10 — tidak penuh seperti anak, tidak cekung
        # seperti Tono): pipi menonjol di sisi depan bawah.
        pipi = math.exp(-(((abs(nx) - 0.55) ** 2) / 0.08 +
                          ((nz + 0.18) ** 2) / 0.12)) if ny > 0 else 0.0
        nx *= (1.0 + 0.10 * pipi)
        ny += 0.07 * pipi
        # dahi lebar + maju sedikit
        t2 = max(0.0, min(1.0, (nz - 0.35) / 0.65))
        ny += 0.05 * t2 * t2 * (1.0 if ny > 0 else 0.0)
        if ny > 0:
            # tulang alis (0.05)
            alis = math.exp(-(((abs(nx) - 0.28) ** 2) / 0.30 +
                              ((nz - 0.58) ** 2) / 0.025))
            ny += 0.05 * alis
            # jembatan hidung TEGAS (0.05 — pria dewasa, lebih tegas
            # dari Budi 0.03)
            jembatan = math.exp(-((nx ** 2) / 0.02 +
                                  ((nz - 0.30) ** 2) / 0.10))
            ny += 0.05 * jembatan
            # dagu tegas maju sedikit
            dagu = math.exp(-((nx ** 2) / 0.06 +
                              ((nz + 0.78) ** 2) / 0.04))
            ny += 0.04 * dagu
        # pelipis sedikit masuk
        pelipis = math.exp(-(((abs(nx) - 0.82) ** 2) / 0.02 +
                             ((nz - 0.30) ** 2) / 0.10))
        nx *= (1.0 - 0.02 * pelipis)
        # belakang kepala diratakan (tertutup rambut + topi)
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


def _tangan_dedi(nama, pusat, m_kulit, induk, arah=1, arah_z=1):
    """Tangan Pak Dedi — SALINAN LOKAL pola _tangan_budi/_tangan_tono,
    tapi DEWASA: telapak LEBIH BESAR (rx maks 0.048, panjang 0.16),
    jari LEBIH PANJANG (tengah total 0.150, kelingking 0.117). Urutan
    jari dari SISI JEMPOL (pelajaran r20 Bowo). File Tono/Bu Sari/Budi
    TIDAK diubah."""
    cx, cy, cz = pusat
    az = arah_z
    # Telapak lathe: PENDEK + BULAT (v10c — pelajaran Budi v10d:
    # telapak v10b 0.16 terbaca panjang seperti telur di close-up;
    # ujung atas DIPERLEBAR 0.034 -> 0.038 supaya blend pergelangan
    # tidak menonjol seperti gulungan). Panjang 0.14, rx maks 0.050.
    profil_telapak = sorted([
        (cz - 0.065 * az, 0.028, 0.024, cy),
        (cz - 0.045 * az, 0.040, 0.034, cy),
        (cz - 0.02 * az, 0.048, 0.041, cy),
        (cz + 0.005 * az, 0.050, 0.042, cy),
        (cz + 0.03 * az, 0.048, 0.040, cy),
        (cz + 0.055 * az, 0.044, 0.038, cy),
        (cz + 0.075 * az, 0.038, 0.032, cy),
    ])
    telapak = lathe(nama + "_Telapak", profil_telapak, seg=40,
                    bahan=m_kulit, induk=induk)
    telapak.location.x = cx
    # Blend pergelangan BULAT (pelajaran Budi v10d — cakram pipih
    # terbaca alur cincin). v10c: 0.042 -> 0.044 + digeser ke
    # cz+0.06 — v10b masih terbaca GULUNGAN di pergelangan karena
    # blend (0.042) lebih besar dari ujung atas telapak (0.034)
    # sementara kapsul pergelangan 0.040 — urutan radius 0.048 ->
    # 0.040 -> 0.042 -> 0.034 = pinggang + tonjolan. Kini ujung atas
    # telapak 0.038 + blend 0.044 = transisi mulus.
    bola(nama + "_PergelanganBlend", (cx, cy, cz + 0.06 * az),
         (0.044, 0.044, 0.038), m_kulit, induk)
    bola(nama + "_Thenar", (cx + arah * 0.052, cy + 0.006, cz - 0.006 * az),
         (0.012, 0.024, 0.040), m_kulit, induk)
    # (dx0, kipas, dz, panjang, jari_r, samping) — urutan dari sisi
    # jempol: telunjuk, tengah (TERPANJANG), manis, kelingking.
    # v10c: pangkal DIPINDAH ke zona lebar telapak (dx +-0.042 ->
    # +-0.034, dz -0.032..-0.040 -> -0.016..-0.026) — v10b jari luar
    # menggantung DI LUAR siluet telapak (telapak bawah rx 0.034 <
    # dx pangkal 0.042) sehingga terbaca celah di antara jari dan
    # telapak. Kipas lateral DIPERKUAT (sudut_samping naik) supaya
    # jari tidak paralel sempurna seperti lilin.
    # v10d: lengkung lateral di UJUNG jari DIKURANGI + kipas
    # DIPERLEBAR — v10c ujung-ujung jari bertemu di satu titik (jari
    # luar membengkok ke dalam terlalu kuat di sendi ke-3). Kini ujung
    # jari merenggang, ada celah antar ujung.
    jari = [
        (0.034, 0.18, -0.020, [0.052, 0.047, 0.041],
         [0.019, 0.017, 0.012], [16.0, 20.0, 8.0]),
        (0.016, 0.06, -0.016, [0.056, 0.050, 0.044],
         [0.020, 0.018, 0.013], [6.0, 8.0, 4.0]),
        (-0.016, -0.06, -0.022, [0.052, 0.047, 0.041],
         [0.019, 0.017, 0.012], [12.0, 16.0, 6.0]),
        (-0.034, -0.18, -0.026, [0.044, 0.039, 0.034],
         [0.016, 0.014, 0.010], [22.0, 24.0, 10.0]),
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
    # Jempol: v10c total 0.146 -> 0.164 + pangkal keluar 0.044 ->
    # 0.048 + arah keluar 0.32 -> 0.38 — v10b jempol terbaca tab
    # kecil di sisi telapak (pelajaran Bowo r20).
    # v10d: total 0.164 -> 0.180 + DITEBALKAN (r 0.020/0.018/0.014 ->
    # 0.022/0.020/0.016) + pangkal keluar 0.048 -> 0.052 + arah keluar
    # 0.38 -> 0.42 — v10c jempol masih agak kecil untuk tangan dewasa.
    _jari_mulus(nama + "_Jempol", (cx + arah * 0.052, cy + 0.008, cz + 0.02 * az),
                (arah * 0.42, 0.05, -0.94 * az), [4.0 * az, 6.0 * az, 0.0],
                [0.072, 0.061, 0.047], [0.022, 0.020, 0.016],
                m_kulit, induk,
                sudut_samping=[-12.0 * arah * az, 18.0 * arah * az,
                               10.0 * arah * az])


def make_pak_dedi_v10(nama, lokasi, skala=1.0, pose="netral"):
    """Pak Dedi v10 (pahat dari nol): sopir ~35 th, kacamata hitam
    (lensa gelap menutupi mata), kumis tipis, topi biru, kemeja sopir
    biru #1565C0 + celana hitam, senyum nyengir, tangan dewasa berjari.
    pose: 'netral' (senyum, lengan menggantung) atau 'angkat-bahu'
    (bahu terangkat + lengan menyudut keluar — ekspresi "bukan salah
    saya"; telapak tetap menghadap bawah, jempol/sisi tangan tidak
    diputar — putar telapak butuh orientasi grup tangan, belum
    diimplementasikan)."""
    bpy.ops.object.empty_add(type="PLAIN_AXES", location=lokasi)
    root = bpy.context.active_object
    root.name = nama
    root.scale = (skala, skala, skala)

    m_kulit = mat_sss("DediV10_Kulit", WARNA_DEDI["kulit"], 0.30, 0.30)
    m_rambut = mat_gloss("DediV10_Rambut", WARNA_DEDI["rambut"], 0.35)
    m_biru = mat("DediV10_Biru", WARNA_DEDI["biru"], 0.45)
    m_biru_gelap = mat("DediV10_BiruGelap", WARNA_DEDI["biru_gelap"], 0.5)
    m_hitam = mat_gloss("DediV10_Hitam", WARNA_DEDI["hitam"], 0.25)
    m_kacamata = mat_gloss("DediV10_Kacamata", WARNA_DEDI["kacamata"], 0.08)
    m_kumis = mat("DediV10_Kumis", WARNA_DEDI["kumis"], 0.5)
    m_bibir = mat("DediV10_Bibir", WARNA_DEDI["bibir"], 0.4)
    m_iris = mat("DediV10_Iris", WARNA_DEDI["iris"], 0.3)
    m_alis = mat("DediV10_Alis", WARNA_DEDI["alis"], 0.5)
    m_putih = mat("DediV10_Putih", WARNA_DEDI["putih"], 0.35)
    m_cokelat = mat("DediV10_Cokelat", WARNA_DEDI["cokelat"], 0.6)
    m_logam = mat_gloss("DediV10_Logam", WARNA_DEDI["logam"], 0.3)
    m_jahitan = mat("DediV10_Jahitan", (0.07, 0.07, 0.07, 1.0), 0.6)

    angkat_bahu = (pose == "angkat-bahu")

    # ---- Sepatu hitam + sol ----
    for sx in (-1, 1):
        bola("%s_Sepatu_%d" % (nama, sx), (sx * 0.11, 0.06, 0.05),
             (0.085, 0.14, 0.055), m_hitam, root)
        kubus("%s_SepatuSol_%d" % (nama, sx), (sx * 0.11, 0.06, 0.015),
              (0.15, 0.22, 0.03), m_hitam, root)

    # ---- Kaki celana hitam (lathe per kaki — dua kaki TERPISAH,
    # pelajaran Budi v10d: satu massa = rok) ----
    for sx in (-1, 1):
        PROFIL_KAKI = [
            # v10b: kaki turun sampai z 0.06 (dulu 0.12) — v10a ada
            # CELAH kelihatan antara ujung celana dan sepatu (sepatu
            # atas z 0.105, celana bawah 0.12 — sepatu terbaca melayang).
            # v10c: kaki DIPERPANJANG ke atas sampai z 0.78 (dulu
            # 0.60) — kaki terpisah LEBIH TINGGI, pinggul bukan lagi
            # satu massa sampai lutut; tepi luar kaki (0.11+0.086 =
            # 0.196) menonjol 0.011 dari pinggul (0.185) = lipatan
            # pemisah terbaca di sisi.
            (0.06, 0.080, 0.075, 0.0),
            (0.30, 0.085, 0.080, 0.0),
            (0.45, 0.088, 0.082, 0.0),
            (0.60, 0.088, 0.082, 0.0),
            (0.72, 0.086, 0.080, 0.0),
            (0.78, 0.082, 0.078, 0.0),
        ]
        kaki = lathe("%s_KakiCelana_%d" % (nama, sx), PROFIL_KAKI, seg=28,
                     bahan=m_hitam, induk=root, subdiv_lv=1)
        kaki.location.x = sx * 0.11

    # ---- Pinggang/paha celana hitam (lathe) + sabuk cokelat ----
    # v10c: pinggul DIPERSEMPIT (rx maks 0.215 -> 0.196) + DIPENDEKKAN
    # (bawah 0.55 -> 0.72) — v10b pinggul satu massa balon 0.45 tinggi
    # selebar dada, terbaca rok di skala hero (pelajaran Budi v10d).
    PROFIL_CELANA = [
        (0.72, 0.185, 0.158, 0.0),
        (0.80, 0.192, 0.162, 0.0),
        (0.88, 0.196, 0.165, 0.0),
        (0.95, 0.192, 0.162, 0.0),
        (1.00, 0.186, 0.156, 0.0),
    ]
    lathe(nama + "_Celana", PROFIL_CELANA, seg=40, bahan=m_hitam,
          induk=root, subdiv_lv=2)
    # Jahitan belahan celana depan + belakang (pelajaran Budi v10d):
    # garis tabung tipis mengikuti permukaan pinggul, z 0.72 -> 0.96
    # — celana terbaca berkaki dua, bukan rok. Warna abu gelap (0.07)
    # matte, sedikit menonjol dari permukaan hitam (0.02) supaya
    # terbaca lewat perbedaan kilau.
    for _sisi in (1, -1):
        _tabung_meruncing(
            "%s_CelanaBelahan_%s" % (nama, "Depan" if _sisi > 0 else "Belakang"),
            [Vector((0, _sisi * 0.156, 0.72)), Vector((0, _sisi * 0.161, 0.80)),
             Vector((0, _sisi * 0.164, 0.88)), Vector((0, _sisi * 0.161, 0.96))],
            0.006, m_jahitan, root, pipih_y=0.6)
    _pita_garis(nama + "_Sabuk", 1.00, 0.212, 0.178, 0.0, m_cokelat, root)
    kubus(nama + "_Gesper", (0, 0.205, 1.00),
          (0.05, 0.012, 0.035), m_logam, root)

    # ---- Torso: kemeja sopir biru (lathe) ----
    PROFIL_TORSO = [
        (1.00, 0.205, 0.170, 0.0),
        (1.10, 0.210, 0.172, 0.005),
        (1.20, 0.208, 0.170, 0.010),
        (1.30, 0.212, 0.175, 0.015),
        (1.40, 0.208, 0.172, 0.015),
        (1.48, 0.195, 0.160, 0.010),
        (1.54, 0.160, 0.135, 0.0),
        (1.57, 0.100, 0.085, 0.0),
    ]
    lathe(nama + "_Torso", PROFIL_TORSO, seg=40, bahan=m_biru,
          induk=root, subdiv_lv=2)
    # kerah biru gelap + kaos putih mengintip di leher
    _pita_garis(nama + "_KerahPutih", 1.52, 0.105, 0.090, 0.0, m_putih, root)
    _pita_garis(nama + "_Kerah", 1.55, 0.115, 0.095, 0.0, m_biru_gelap, root)
    # 3 kancing putih di depan (permukaan dada z 1.42 y ~0.205,
    # z 1.32 y ~0.208, z 1.22 y ~0.205)
    for _z, _y in ((1.42, 0.203), (1.32, 0.206), (1.22, 0.203)):
        bola("%s_Kancing_%d" % (nama, int(_z * 100)), (0, _y, _z),
             (0.011, 0.007, 0.011), m_putih, root)
    # saku dada kiri + pulpen putih (ciri sopir)
    saku = kubus(nama + "_SakuDada", (-0.11, 0.20, 1.38),
                 (0.09, 0.025, 0.11), m_biru_gelap, root)
    bevel(saku, 0.008)
    silinder(nama + "_Pulpen", (-0.13, 0.205, 1.45), 0.008, 0.06,
             m_putih, root)
    # epolet bahu (papan bahu sopir) — di atas bahu, z 1.53
    for sx in (-1, 1):
        ep = kubus("%s_Epolet_%d" % (nama, sx), (sx * 0.20, 0.0, 1.53),
                   (0.14, 0.11, 0.025), m_biru_gelap, root)
        bevel(ep, 0.008)

    # ---- Lengan (lengan pendek biru + lengan bawah kulit) ----
    lengan_1 = None
    lengan_m1 = None
    if angkat_bahu:
        # bahu TERANGKAT + lengan menyudut keluar (ekspresi "bukan
        # salah saya"): bahu naik z 1.47 -> 1.52, lengan atas keluar
        # 0.55, lengan bawah maju ke depan-bawah.
        for sx in (-1, 1):
            arah = -sx
            bola("%s_Bahu_%d" % (nama, sx), (sx * 0.21, 0.0, 1.52),
                 (0.070, 0.060, 0.060), m_biru, root)
            kapsul("%s_LenganAtas_%d" % (nama, sx),
                   (sx * 0.28, 0.02, 1.44), 0.062, 0.16, m_biru, root,
                   arah=(sx * 0.55, 0.10, -0.82))
            bola("%s_Siku_%d" % (nama, sx), (sx * 0.35, 0.05, 1.36),
                 (0.050, 0.050, 0.050), m_kulit, root)
            kapsul("%s_LenganBawah_%d" % (nama, sx),
                   (sx * 0.36, 0.10, 1.28), 0.048, 0.15, m_kulit, root,
                   arah=(sx * 0.10, 0.45, -0.88))
            kapsul("%s_Pergelangan_%d" % (nama, sx),
                   (sx * 0.37, 0.16, 1.19), 0.040, 0.06, m_kulit, root,
                   arah=(sx * 0.10, 0.45, -0.88))
            _tangan_dedi("%s_Tangan_%d" % (nama, sx),
                         (sx * 0.37, 0.18, 1.13), m_kulit, root,
                         arah=arah, arah_z=1)
            if sx == 1:
                lengan_1 = bpy.data.objects[nama + "_LenganAtas_1"]
            else:
                lengan_m1 = bpy.data.objects[nama + "_LenganAtas_-1"]
    else:
        # lengan menggantung (netral)
        for sx in (-1, 1):
            arah = -sx
            bola("%s_Bahu_%d" % (nama, sx), (sx * 0.205, 0.0, 1.47),
                 (0.070, 0.060, 0.060), m_biru, root)
            kapsul("%s_LenganAtas_%d" % (nama, sx),
                   (sx * 0.225, 0.0, 1.38), 0.062, 0.14, m_biru, root,
                   arah=(sx * 0.15, 0.0, -1.0))
            bola("%s_Siku_%d" % (nama, sx), (sx * 0.24, 0.0, 1.30),
                 (0.050, 0.050, 0.050), m_kulit, root)
            kapsul("%s_LenganBawah_%d" % (nama, sx),
                   (sx * 0.245, 0.01, 1.20), 0.048, 0.16, m_kulit, root,
                   arah=(sx * 0.05, 0.05, -1.0))
            kapsul("%s_Pergelangan_%d" % (nama, sx),
                   (sx * 0.25, 0.015, 1.10), 0.040, 0.06, m_kulit, root,
                   arah=(sx * 0.05, 0.05, -1.0))
            _tangan_dedi("%s_Tangan_%d" % (nama, sx),
                         (sx * 0.25, 0.02, 1.02), m_kulit, root,
                         arah=arah, arah_z=1)
            if sx == 1:
                lengan_1 = bpy.data.objects[nama + "_LenganAtas_1"]
            else:
                lengan_m1 = bpy.data.objects[nama + "_LenganAtas_-1"]

    # ---- Leher + kepala ----
    silinder(nama + "_Leher", (0, 0, 1.58), 0.065, 0.12, m_kulit, root)
    kepala_obj = kepala_dedi(nama + "_Kepala", (0, 0, KEPALA_Z),
                             KEPALA_R, m_kulit, root)
    me_kepala = kepala_obj.data
    tree_kepala = BVHTree.FromPolygons(
        [v.co.copy() for v in me_kepala.vertices],
        [tuple(p.vertices) for p in me_kepala.polygons])
    z_kepala = kepala_obj.location.z

    # ---- Wajah: mata (dibuat lengkap di balik kacamata) ----
    # Permukaan wajah di mata y ~0.27 (r 0.29, deformasi pipi);
    # sklera tertimbun 0.008, iris +0.013, pupil +0.019 — tiap lapis
    # di depan sebelumnya supaya terbaca kalau kacamata dilepas.
    for sx in (-1, 1):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16,
                                             radius=1.0,
                                             location=(sx * 0.105, 0.262, 1.825))
        mata = bpy.context.active_object
        mata.name = "%s_Mata_%d" % (nama, sx)
        mata.scale = (0.062, 0.028, 0.052)
        bpy.ops.object.transform_apply(location=False, rotation=False,
                                       scale=True)
        mata.data.materials.append(m_putih)
        _smooth(mata)
        mata.parent = root
        bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12,
                                             radius=1.0,
                                             location=(sx * 0.105, 0.275, 1.823))
        iris = bpy.context.active_object
        iris.name = "%s_Iris_%d" % (nama, sx)
        iris.scale = (0.034, 0.015, 0.032)
        bpy.ops.object.transform_apply(location=False, rotation=False,
                                       scale=True)
        iris.data.materials.append(m_iris)
        _smooth(iris)
        iris.parent = root
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10,
                                             radius=1.0,
                                             location=(sx * 0.105, 0.281, 1.823))
        pupil = bpy.context.active_object
        pupil.name = "%s_Pupil_%d" % (nama, sx)
        pupil.scale = (0.017, 0.010, 0.017)
        bpy.ops.object.transform_apply(location=False, rotation=False,
                                       scale=True)
        pupil.data.materials.append(m_hitam)
        _smooth(pupil)
        pupil.parent = root
        # telinga (tidak tertutup topi/rambut)
        bola("%s_Telinga_%d" % (nama, sx), (sx * 0.285, -0.01, 1.78),
             (0.030, 0.020, 0.050), m_kulit, root)
        # alis tipis di ATAS kacamata (jalur diukur dari permukaan
        # wajah — kepala di y=0, pakai mentah). v10b: r 0.010 -> 0.007
        # + lengkung sedikit lebih tinggi — v10a terbaca balok hitam
        # lurus yang berat di close-up.
        jalur_alis = [
            (sx * 0.05, 1.902), (sx * 0.11, 1.916), (sx * 0.17, 1.902),
        ]
        pusat_alis = _ukur_jalur(tree_kepala, jalur_alis, 0.002,
                                 z_shift=z_kepala)
        if pusat_alis is not None:
            _tabung_meruncing("%s_Alis_%d" % (nama, sx), pusat_alis,
                              0.007, m_alis, root, pipih_y=0.7)

    # ---- KACAMATA HITAM (lensa gelap MENUTUPI mata) ----
    # Lensa elipsoid gelap mengkilap: depan y 0.307 (mata paling depan
    # 0.291 — semua lapis mata di BALIK lensa), belakang y 0.259
    # tertanam di wajah. Jembatan + gagang ke telinga.
    # v10b: lensa DIKECILKAN (0.088/0.058 -> 0.080/0.050) — v10a dua
    # oval hitam raksasa mendominasi wajah di close-up.
    for sx in (-1, 1):
        bola("%s_KacamataLensa_%d" % (nama, sx), (sx * 0.105, 0.283, 1.825),
             (0.080, 0.024, 0.050), m_kacamata, root)
        kapsul("%s_KacamataGagang_%d" % (nama, sx),
               (sx * 0.19, 0.10, 1.825), 0.008, 0.30, m_hitam, root,
               arah=(0.0, -1.0, 0.0))
    kubus(nama + "_KacamataJembatan", (0, 0.278, 1.825),
          (0.06, 0.02, 0.018), m_hitam, root)

    # ---- Hidung dewasa (lathe, sumbu ke +Y, sedikit ke bawah) ----
    # v10b: DIKECILKAN (basis 0.035 -> 0.028, panjang 0.045 -> 0.040)
    # — v10a hidung terbaca BOLA BESAR di close-up + menumpuk kumis.
    # v10d: DIKECILKAN lagi + UJUNG DIPIPIHKAN (basis 0.028 -> 0.024,
    # panjang 0.040 -> 0.036, ujung 0.010 -> 0.008) — v10c hidung
    # masih agak bulat seperti bola kecil di close-up.
    PROFIL_HIDUNG = [
        (0.00, 0.024, 0.022, 0.0),
        (0.015, 0.022, 0.020, 0.0),
        (0.030, 0.017, 0.015, 0.0),
        (0.036, 0.008, 0.007, 0.0),
    ]
    hidung = lathe(nama + "_Hidung", PROFIL_HIDUNG, seg=24, bahan=m_kulit,
                   induk=root, subdiv_lv=1)
    hidung.location = (0, 0.265, 1.73)
    hidung.rotation_euler = (-1.72, 0, 0)

    # ---- KUMIS TIPIS (di atas bibir, mengikuti permukaan wajah) ----
    # v10b: DITIPISKAN (r 0.011 -> 0.007) + DIPENDEKKAN (x +-0.09 ->
    # +-0.07) + DITURUNKAN 0.004 — v10a terbaca PITA HITAM TEBAL yang
    # menumpuk hidung.
    # v10c: kumis JELAS KUMIS — v10b garis lurus tipis tepat di atas
    # senyum pink terbaca GARIS MULUT KEDUA. Kini: tengah NAIK
    # menempel di bawah hidung (z 1.696), ujung MENUNDUK (z 1.688,
    # bentuk kumis klasik — ujung turun, BUKAN senyum yang ujungnya
    # naik), LEBIH LEBAR dari mulut (x +-0.085 vs mulut +-0.075),
    # TEBAL di tengah (r 0.007 -> 0.0095 — _tabung_meruncing sudah
    # meruncing di ujung lewat sin(pi*t)^0.6). Jarak ke mulut
    # diperbesar (tengah 0.038 -> 0.046).
    jalur_kumis = [
        (-0.085, 1.688), (-0.042, 1.694), (0.0, 1.696),
        (0.042, 1.694), (0.085, 1.688),
    ]
    pusat_kumis = _ukur_jalur(tree_kepala, jalur_kumis, 0.002,
                              z_shift=z_kepala)
    mulut = None
    if pusat_kumis is not None:
        _tabung_meruncing(nama + "_Kumis", pusat_kumis, 0.0095,
                          m_kumis, root, pipih_y=0.6)

    # ---- Mulut: senyum NYENGIR (ujung naik jelas) ----
    # v10c: lengkung DIPERKUAT (ujung 1.668 -> 1.666, tengah 1.654 ->
    # 1.650) + DIGESER ke bawah 0.004 — supaya bentuknya jelas KURVA
    # senyum (ujung naik), berlawanan dengan kumis (ujung turun),
    # dan jarak kumis-mulut membesar.
    jalur_mulut = [
        (-0.075, 1.666), (-0.038, 1.652), (0.0, 1.650),
        (0.038, 1.652), (0.075, 1.666),
    ]
    pusat_mulut = _ukur_jalur(tree_kepala, jalur_mulut, 0.002,
                              z_shift=z_kepala)
    if pusat_mulut is not None:
        mulut = _tabung_meruncing(nama + "_Mulut", pusat_mulut, 0.010,
                                  m_bibir, root, pipih_y=0.6)

    # ---- Rambut pendek (massa, di bawah topi) ----
    # Massa menutupi atas/belakang kepala — wajah menonjol ke depan
    # dari massa; sisi massa mengintip di pelipis/belakang sebagai
    # rambut pendek di bawah topi.
    rambut = bola(nama + "_Rambut", (0, -0.05, 1.86),
                  (0.30, 0.285, 0.21), m_rambut, root)
    subdiv(rambut, 1)

    # ---- TOPI BIRU sopir (kubiah pipih + lidah tipis + kancing) ----
    # Kubiah: elipsoid pipih, ekuator z 1.96 — dahi + alis (z 1.91)
    # tetap terlihat di bawah tepi topi. v10b: kubiah DIPIPIHKAN
    # (rz 0.16 -> 0.13, z 1.98 -> 1.96) — v10a seperti mangkuk/helm
    # tinggi; lidah DIPERSEMPIT (rx 0.20 -> 0.16) + warna SAMA dengan
    # kubiah (dulu biru gelap — terbaca pita gelap melintang di tengah
    # topi, bukan lidah yang menjorok ke depan).
    # v10d: SELURUH TOPI jadi SATU GRUP (empty di pusat kubiah) yang
    # DIMIRINGKAN 0.12 rad mengelilingi sumbu Y (seperti topi miring
    # Tono) — v10c lidah masih terbaca PITA dari depan karena SIMETRIS
    # + sejajar dahi (satu-satunya cacat skala hero); kini lidah
    # DIAGONAL di tampak depan (ujung kiri/kanan beda tinggi ~0.03)
    # dan kancing bergeser ke satu sisi, jadi terbaca topi miring,
    # bukan pita kepala. Kubiah sedikit DIPERKECIL (0.315/0.305/0.13
    # -> 0.30/0.29/0.125) supaya lidah lebih menonjol dari siluet.
    # Lidah: menjorok LEBIH JAUH (ry 0.12 -> 0.14, ujung depan y 0.38
    # — melewati siluet kubiah) + DIPERSEMPIT (rx 0.15 -> 0.13) +
    # DINAIIKKAN sedikit (z 1.94 -> 1.97, supaya ujung yang melengkung
    # tidak menyentuh alis) + ujung MELENGKUNG ke bawah lebih kuat
    # (rotasi X -0.28 -> -0.40). Lokasi bagian topi RELATIF terhadap
    # grup (bola() membuat di koordinat dunia lalu parent — lokasi
    # yang diberikan diinterpretasi di ruang lokal induk).
    bpy.ops.object.empty_add(type="PLAIN_AXES", location=(0, -0.03, 1.96))
    topi_grup = bpy.context.active_object
    topi_grup.name = nama + "_TopiGrup"
    topi_grup.parent = root
    topi = bola(nama + "_Topi", (0, 0, 0),
                (0.30, 0.29, 0.125), m_biru, topi_grup)
    subdiv(topi, 1)
    # Lidah topi: elipsoid pipih, menonjol ke depan dari bawah kubiah
    # (relatif grup: pusat y 0.27 — dunia y 0.24; depan y 0.38).
    lidah = bola(nama + "_TopiLidah", (0, 0.27, 0.01),
                 (0.13, 0.14, 0.020), m_biru, topi_grup)
    lidah.rotation_euler = (-0.40, 0, 0)
    # Kancing atas topi
    bola(nama + "_TopiKancing", (0, 0, 0.12),
         (0.03, 0.03, 0.02), m_biru_gelap, topi_grup)
    topi_grup.rotation_euler = (0, 0.12, 0)

    parts = {"root": root, "kepala": kepala_obj, "mulut": mulut,
             "lengan_1": lengan_1, "lengan_-1": lengan_m1}
    return root, parts
