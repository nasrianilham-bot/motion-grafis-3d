# Bu Ratna v10 — PAHAT dari nol (Bos 3 Des 2026 17:25 WIB: "Setuju
# Pak Dedi v10d, lanjut Bu Ratna" — Bu Ratna KARAKTER TERAKHIR).
# Desain DIKUNCI (CHARACTER-SHEET.md): ~50 th, kepala sekolah; rambut
# abu-abu disanggul; kacamata KOTAK; kebaya batik UNGU + kain batik +
# sepatu hitam; ekspresi khas: bibir mengerucut (manyun), mata
# menyipit memeriksa, tangan memegang pulpen.
# LARANGAN KUNCI: JANGAN pernah senyum lebar — ekspresi tegas/
# memeriksa (senyum tipis sinis maksimal).
#
# KEPUTUSAN AWAL: proyek episode 2 TIDAK punya Bu Ratna (tidak ada
# buat-bu-ratna.py / bu-ratna.blend di antigravity-projects/ceo-mbg-ep02/
# — dicek lewat find, kosong) — jadi BANGUN DARI NOL gaya v10 (file
# baru, fungsi make_bu_ratna_v10, pose "netral"/"tegas").
# Teknik: lathe (rok/kebaya/hidung), kepala bola dideformasi (wajah
# WANITA TUA — rahang meruncing 0.16, pipi sedang 0.06, dahi maju,
# jembatan hidung 0.04, dagu 0.03), rambut abu-abu (massa + sanggul
# bulat di belakang), kacamata KOTAK (bingkai persegi dari 4 kotak
# tipis per lensa — BUKAN torus bulat seperti Bowo/Bu Sari),
# bibir mengerucut = torus "o" kecil (pelajaran pose "cemberut" Budi),
# mata menyipit (sklera pipih vertikal + alis miring ke dalam),
# pulpen di tangan kanan (dipegang di antara jari, bukan ditempel di
# telapak), jari _jari_mulus Bowo r19/r20 (C1-kontinu; urutan dari
# sisi jempol; tangan WANITA DEWASA — sedikit lebih ramping dari Dedi).
# Kepala di y=0 (seperti Bowo/Budi/Pak Dedi) — helper _ukur_jalur
# berasumsi objek kepala di y=0, jadi titik alis/mulut bisa dipakai
# mentah (pelajaran bug Bu Sari v10b: kepala di y=0.14 -> mulut/alis
# terkubur 0.14). Mata dibuat lengkap (sklera/iris/pupil) — kacamata
# hanya bingkai, bukan lensa gelap seperti Pak Dedi.
# File BARU — JANGAN timpa ceombg_model.py (v8.2) / ceombg_model_v10.py
# (Bowo) / ceombg_model_tono_v10.py (Tono) / ceombg_model_bu_sari_v10.py
# / ceombg_model_budi_v10.py (Budi) / ceombg_model_pak_dedi_v10.py.
# v10a dibangun 3 Des 2026 ~17:35 WIB — putaran pertama.
# v10b (3 Des 2026 ~17:45 WIB — putaran perbaikan 2/2, TERAKHIR):
# v10a dinilai sendiri (~78-82%): Bu Ratna TERBACA (kebaya ungu,
# kacamata kotak, bibir mengerucut, tangan kiri di pinggang, warna
# jernih), TAPI: (1) kepala terbaca BOTAK dari depan — massa rambut
# abu-abu di belakang permukaan wajah, hampir tidak kelihatan;
# (2) mata TIDAK MUAT di bingkai kotak — sklera meluber ke luar
# bingkai, iris terlalu besar terbaca gumpalan cokelat; (3) alis
# tipis abu-abu terang melayang tinggi, hampir tidak kelihatan;
# (4) hidung bola besar pucat di close-up; (5) pulpen tersembunyi
# di antara jari (hanya garis biru tipis); (6) motif batik terbaca
# pil emas mengambang; (7) mulut "o" sedikit besar. Perbaiki: massa
# rambut diperbesar + dimajukan + diturunkan + jambul pelipis;
# mata dikecilkan (sklera 0.036x0.028, iris 0.020, pupil 0.011);
# alis ditebalkan + digelapkan + diturunkan + sudut mengerut
# diperkuat; hidung dikecilkan; pulpen dipindah ke depan jari +
# ditebalkan + dipanjangkan; motif dikecilkan + ditenggelamkan;
# mulut "o" sedikit dikecilkan.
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

WARNA_RATNA = {
    "kulit": (0.76, 0.50, 0.32, 1.0),   # kulit wanita tua hangat,
    # sedikit lebih pucat dari Bu Sari (0.78/0.51/0.31).
    "rambut": (0.55, 0.55, 0.56, 1.0),  # rambut abu-abu (uban)
    "ungu": (0.20, 0.03, 0.38, 1.0),    # kebaya batik ungu (linear)
    "ungu_gelap": (0.13, 0.02, 0.27, 1.0),  # kain batik + belahan kebaya
    "emas": (0.85, 0.60, 0.20, 1.0),    # trim emas + bros + motif batik
    "hitam": (0.02, 0.02, 0.02, 1.0),   # sepatu + bingkai kacamata
    "kaca": (0.05, 0.05, 0.05, 1.0),    # bingkai kacamata kotak
    "bibir": (0.42, 0.15, 0.12, 1.0),   # bibir mengerucut
    "iris": (0.12, 0.08, 0.04, 1.0),    # iris cokelat gelap
    "alis": (0.10, 0.09, 0.09, 1.0),    # alis abu-abu GELAP (v10b:
    # v10a 0.20 terlalu terang — alis hampir tidak kelihatan di hero).
    "putih": (1.0, 1.0, 1.0, 1.0),      # sklera
    "pena": (0.05, 0.05, 0.25, 1.0),    # pulpen biru gelap
}

# Tinggi total ~2.05 (dengan sanggul) — wanita dewasa (Bu Sari 2.02,
# Bowo 2.25, Tono 2.32, Budi 1.66). Kepala pusat z 1.72, r 0.29:
# diameter kepala 0.58, badan (0..1.55) 1.55 -> rasio ~1:2.7 (dewasa).
KEPALA_Z = 1.72
KEPALA_R = 0.29


def kepala_ratna(nama, lokasi, radius, bahan, induk=None):
    """Kepala Bu Ratna: bola yang dideformasi — wajah WANITA TUA
    (rahang meruncing 0.16, pipi sedang 0.06, dahi maju, jembatan
    hidung 0.04, dagu 0.03). Salinan lokal pola kepala_dedi (angka
    disesuaikan wanita tua — rahang lebih lembut dari pria, pipi
    tidak penuh seperti anak). Pelajaran bug r11 Bowo: mesh bola ada
    di koordinat LOKAL — normalisasi dari koordinat lokal, JANGAN
    kurangi cz. Kepala di y=0 (lokasi (0,0,KEPALA_Z)) supaya
    _ukur_jalur bisa dipakai mentah (pelajaran bug Bu Sari v10b)."""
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
        # rahang WANITA TUA meruncing (0.16 — Dedi 0.20 tegas pria,
        # Bu Sari 0.18, Budi 0.12 anak): wajah tegas tapi tidak keras.
        t = max(0.0, min(1.0, (-nz - 0.15) / 0.85))
        s = 1.0 - 0.16 * (t * t)
        nx *= s
        ny *= (1.0 - 0.06 * t)
        # pipi SEDANG (0.06 — wanita 50 th, tidak penuh seperti anak,
        # tidak cekung seperti Tono): pipi menonjol di sisi depan bawah.
        pipi = math.exp(-(((abs(nx) - 0.55) ** 2) / 0.08 +
                          ((nz + 0.18) ** 2) / 0.12)) if ny > 0 else 0.0
        nx *= (1.0 + 0.06 * pipi)
        ny += 0.05 * pipi
        # dahi lebar + maju sedikit
        t2 = max(0.0, min(1.0, (nz - 0.35) / 0.65))
        ny += 0.05 * t2 * t2 * (1.0 if ny > 0 else 0.0)
        if ny > 0:
            # tulang alis (0.04 — lebih halus dari pria)
            alis = math.exp(-(((abs(nx) - 0.28) ** 2) / 0.30 +
                              ((nz - 0.58) ** 2) / 0.025))
            ny += 0.04 * alis
            # jembatan hidung (0.04)
            jembatan = math.exp(-((nx ** 2) / 0.02 +
                                  ((nz - 0.30) ** 2) / 0.10))
            ny += 0.04 * jembatan
            # dagu maju sedikit
            dagu = math.exp(-((nx ** 2) / 0.06 +
                              ((nz + 0.78) ** 2) / 0.04))
            ny += 0.03 * dagu
        # pelipis sedikit masuk
        pelipis = math.exp(-(((abs(nx) - 0.82) ** 2) / 0.02 +
                             ((nz - 0.30) ** 2) / 0.10))
        nx *= (1.0 - 0.02 * pelipis)
        # belakang kepala diratakan (tertutup rambut + sanggul)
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


def _tangan_ratna(nama, pusat, m_kulit, induk, arah=1, arah_z=1):
    """Tangan Bu Ratna — SALINAN LOKAL pola _tangan_dedi, tapi WANITA
    DEWASA: telapak SEDIKIT LEBIH RAMPING (rx maks 0.046, panjang
    0.15), jari SEDIKIT LEBIH PENDEK (tengah total 0.138, kelingking
    0.108). Urutan jari dari SISI JEMPOL (pelajaran r20 Bowo). File
    Tono/Bu Sari/Budi/Pak Dedi TIDAK diubah."""
    cx, cy, cz = pusat
    az = arah_z
    # Telapak lathe: PENDEK + BULAT (pelajaran Budi v10d / Pak Dedi
    # v10c — telapak panjang terbaca telur; ujung atas DIPERLEBAR
    # supaya blend pergelangan tidak menonjol seperti gulungan).
    profil_telapak = sorted([
        (cz - 0.060 * az, 0.026, 0.022, cy),
        (cz - 0.040 * az, 0.038, 0.032, cy),
        (cz - 0.015 * az, 0.045, 0.038, cy),
        (cz + 0.010 * az, 0.046, 0.039, cy),
        (cz + 0.035 * az, 0.044, 0.037, cy),
        (cz + 0.058 * az, 0.040, 0.034, cy),
        (cz + 0.075 * az, 0.034, 0.029, cy),
    ])
    telapak = lathe(nama + "_Telapak", profil_telapak, seg=40,
                    bahan=m_kulit, induk=induk)
    telapak.location.x = cx
    # Blend pergelangan BULAT (pelajaran Budi v10d — cakram pipih
    # terbaca alur cincin; pelajaran Pak Dedi v10c — blend harus
    # sedikit LEBIH KECIL dari ujung atas telapak supaya tidak jadi
    # gulungan: ujung atas telapak 0.034, blend 0.040, kapsul
    # pergelangan 0.038 — transisi mulus).
    bola(nama + "_PergelanganBlend", (cx, cy, cz + 0.058 * az),
         (0.040, 0.040, 0.034), m_kulit, induk)
    bola(nama + "_Thenar", (cx + arah * 0.048, cy + 0.006, cz - 0.006 * az),
         (0.011, 0.022, 0.036), m_kulit, induk)
    # (dx0, kipas, dz, panjang, jari_r, samping) — urutan dari sisi
    # jempol: telunjuk, tengah (TERPANJANG), manis, kelingking.
    # Pangkal di zona lebar telapak (dx +-0.032, dz -0.014..-0.024)
    # supaya jari tertanam, tidak ada celah di pangkal (pelajaran
    # Pak Dedi v10c). Kipas lateral sedang — jari melengkung lembut,
    # ujung merenggang (pelajaran Pak Dedi v10d: kipas ujung terlalu
    # kuat = ujung bertemu di satu titik).
    jari = [
        (0.032, 0.16, -0.018, [0.048, 0.043, 0.037],
         [0.018, 0.016, 0.011], [14.0, 18.0, 7.0]),
        (0.015, 0.05, -0.014, [0.052, 0.046, 0.040],
         [0.019, 0.017, 0.012], [5.0, 7.0, 3.0]),
        (-0.015, -0.05, -0.020, [0.048, 0.043, 0.037],
         [0.018, 0.016, 0.011], [10.0, 14.0, 5.0]),
        (-0.032, -0.16, -0.024, [0.040, 0.035, 0.030],
         [0.015, 0.013, 0.009], [20.0, 22.0, 9.0]),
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
    # Jempol: total 0.150 — terbaca jari, bukan tab (pelajaran Bowo
    # r20 / Pak Dedi v10c-v10d).
    _jari_mulus(nama + "_Jempol", (cx + arah * 0.048, cy + 0.008, cz + 0.02 * az),
                (arah * 0.40, 0.05, -0.94 * az), [4.0 * az, 6.0 * az, 0.0],
                [0.066, 0.055, 0.042], [0.020, 0.018, 0.014],
                m_kulit, induk,
                sudut_samping=[-12.0 * arah * az, 18.0 * arah * az,
                               10.0 * arah * az])


def _kacamata_kotak(nama, induk, m_kaca, m_hitam):
    """Kacamata KOTAK Bu Ratna — BUKAN torus bulat (Bowo/Bu Sari) dan
    BUKAN lensa gelap (Pak Dedi). Tiap lensa = bingkai PERSEGI dari
    4 kotak tipis (atas/bawah/kiri/kanan) dengan sudut tegas, +
    jembatan + gagang ke telinga. Bingkai saja (tanpa kaca) seperti
    Bu Sari — mata tetap terlihat di baliknya.
    Posisi: mata di (±0.10, ~0.26, 1.79); bingkai di y 0.305 (di depan
    permukaan wajah ~0.29), lensa 0.078 lebar x 0.064 tinggi."""
    for sx in (-1, 1):
        cx = sx * 0.10
        cz = 1.79
        cy = 0.305
        # bingkai atas + bawah (horizontal)
        kubus("%s_BingkaiAtas_%d" % (nama, sx), (cx, cy, cz + 0.032),
              (0.086, 0.012, 0.008), m_kaca, induk)
        kubus("%s_BingkaiBawah_%d" % (nama, sx), (cx, cy, cz - 0.032),
              (0.086, 0.012, 0.008), m_kaca, induk)
        # bingkai kiri + kanan (vertikal)
        kubus("%s_BingkaiKiri_%d" % (nama, sx), (cx - 0.039, cy, cz),
              (0.008, 0.012, 0.056), m_kaca, induk)
        kubus("%s_BingkaiKanan_%d" % (nama, sx), (cx + 0.039, cy, cz),
              (0.008, 0.012, 0.056), m_kaca, induk)
        # gagang ke telinga (kapsul ke belakang)
        kapsul("%s_Gagang_%d" % (nama, sx),
               (sx * 0.19, 0.16, 1.79), 0.007, 0.28, m_hitam, induk,
               arah=(0.0, -1.0, 0.0))
    # jembatan di antara lensa
    kubus(nama + "_Jembatan", (0, 0.303, 1.79),
          (0.045, 0.012, 0.008), m_kaca, induk)


def _mat_rambut_kurva_v10f(nama):
    """Satu material rambut kurva — variasi terang/gelap PER-HELAI
    lewat node Hair Info > Random (Eevee). Per-helai material tidak
    ada di API Curves 4.0.2; cara ini yang dipakai (tes tampil)."""
    m = bpy.data.materials.new(nama)
    m.use_nodes = True
    nt = m.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    bsdf.inputs["Roughness"].default_value = 0.6
    hi = nt.nodes.new("ShaderNodeHairInfo")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.0
    # v10f putaran 2: rentang warna DIPERSEMPIT + DIGELAPKAN
    # (0.35-0.60 -> 0.30-0.52) — helai v10f putaran 1 masih terbaca
    # seperti garis pucat terang di atas massa dasar 0.42; warna
    # helai yang lebih dekat ke massa = kontras lebih rendah =
    # terbaca tekstur rambut, bukan kawat.
    ramp.color_ramp.elements[0].color = (0.30, 0.30, 0.32, 1.0)
    ramp.color_ramp.elements[1].position = 1.0
    ramp.color_ramp.elements[1].color = (0.52, 0.52, 0.54, 1.0)
    nt.links.new(hi.outputs["Random"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])
    return m


def _rambut_kurva_v10f(nama, induk):
    """Rambut beneran Bu Ratna v10f — hair curves (ratusan helai).
    v10f vs v10e (Bos 3 Des 18:59 WIB: "Perbaiki lagi Bu Ratna" —
    helai v10e terbaca KAWAT tipis: lurus penggaris, seragam,
    paralel sempurna, menggantung seperti tirai di depan dahi;
    ujung menonjol di tepi atas siluet; massa dasar datar di
    belakang helai):
    (a) helai LEBIH TEBAL + bervariasi ketebalannya (radius akar
    per helai 0.005-0.009, bukan seragam 0.006);
    (b) GELOMBANG HALUS di sepanjang helai (offset sinusoidal
    kecil tegak lurus arah helai — lateral + radial);
    (c) arah helai bervariasi (sweep total per helai 40-54 derajat,
    bukan 47 tetap — jangan paralel sempurna);
    (d) ujung DILEMBUTKAN — meruncing ke 0.0012 + melengkung KE
    DALAM (k ujung 0.995 + phi -3 derajat) supaya tidak menonjol
    keluar siluet;
    (e) garis rambut depan DIMUNDURKAN (hairline tengah 19 -> 27
    derajat) supaya akar tidak menggantung seperti tirai di dahi.
    JANGAN kembali ke tabung/lock mesh — sistem hair curves
    DIPERTAHANKAN. k maks tetap ~1.02 (pelajaran v10e: k 1.06
    bikin helai melayang). Elipsoid rambut C=(0,-0.05,1.84),
    R=(0.315,0.29,0.25); phi = sudut meridian dari depan (0) -
    atas (90) - belakang (180). Akar tersebar di kulit kepala
    (seed 42 — hasil REPRODUCIBLE), helai menyapu ke belakang
    dari belahan tengah (tanpa akar |x|<0.02 di depan), ujung
    masuk ke sanggul/tengkuk. Sanggul = 3 cincin gulungan + helai
    lilitan. API Blender 4.0.2: bpy.data.hair_curves.new +
    add_curves([sizes]) + points[i].position/.radius."""
    import random
    rng = random.Random(42)
    C = (0.0, -0.05, 1.84)
    R = (0.315, 0.29, 0.25)

    def titik(x, phi_deg, k):
        s = math.sqrt(max(0.0, 1.0 - (x / R[0]) ** 2))
        ph = math.radians(phi_deg)
        return (x, C[1] + k * R[1] * s * math.cos(ph),
                C[2] + k * R[2] * s * math.sin(ph))

    def hairline(x):
        # v10f: garis rambut depan DIMUNDURKAN (tengah 19 -> 27) —
        # akar helai depan tidak lagi menggantung seperti tirai di
        # depan dahi; dahi ditutup massa dasar yang halus.
        return min(76.0, 27.0 + 50.0 * (abs(x) / 0.30) ** 1.5)

    helai = []  # (titik-titik, radius-radius)
    # --- helai kulit kepala ---
    x = -0.28
    while x <= 0.281:
        phi = hairline(x)
        while phi <= 145.0:
            if not (abs(x) < 0.02 and phi < 55.0):  # belahan tengah
                # v10f: sweep + gelombang + ketebalan BERVARIASI
                # per helai (bukan seragam 47 derajat / r 0.006).
                sweep = rng.uniform(40.0, 54.0)
                fase = rng.uniform(0.0, 2.0 * math.pi)
                # v10f putaran 2: gelombang DIPERKUAT (0.003-0.007
                # -> 0.005-0.010) + akar SEDIKIT LEBIH TEBAL
                # (0.005-0.009 -> 0.006-0.010) — gelombang putaran 1
                # terlalu halus, helai masih terbaca agak lurus.
                amp = rng.uniform(0.005, 0.010)
                r0 = rng.uniform(0.006, 0.010)
                dphis = (0.0, sweep * 0.24, sweep * 0.48,
                         sweep * 0.74, sweep)
                pts = []
                for j, dphi in enumerate(dphis):
                    # gelombang radial kecil (helai tidak lurus
                    # penggaris) — k maks tetap ~1.02 (jangan
                    # sampai 1.06: helai melayang, pelajaran v10e).
                    # Ujung (j=4): k 0.995 = ditarik KE DALAM massa
                    # supaya ujung tidak menonjol dari siluet.
                    kk = (1.00, 1.015, 1.02, 1.015, 0.995)[j] \
                        + 0.004 * math.sin(j * 1.3 + fase)
                    # ujung melengkung ke dalam (phi -3 derajat)
                    ph = phi + dphi - (3.0 if j == 4 else 0.0)
                    xx = x
                    if phi < 100.0 and ph > 100.0:
                        t = min(1.0, (ph - 100.0) / 47.0)
                        xx = x + (0.26 - x) * 0.5 * t * t
                    # gelombang lateral sinusoidal tegak lurus arah
                    # helai (jangan paralel sempurna)
                    xx += amp * math.sin(j * 1.1 + fase)
                    pts.append(titik(xx + rng.uniform(-0.002, 0.002),
                                     min(ph, 160.0), kk))
                # meruncing: akar tebal bervariasi -> ujung 0.0012
                helai.append((pts, [r0, r0 * 0.88, r0 * 0.72,
                                    r0 * 0.50, 0.0012]))
            phi += 13.0 + rng.uniform(-3.0, 3.0)
        x += 0.012
    # --- sanggul: 3 cincin gulungan (titik terakhir = titik awal) ---
    B = (0.26, -0.18, 1.90)
    for xa, rr_y, rr_z in ((-0.04, 0.115, 0.13), (0.0, 0.125, 0.14),
                           (0.04, 0.115, 0.13)):
        pts = []
        for i in range(25):
            a = 2.0 * math.pi * i / 24.0
            pts.append((B[0] + xa, B[1] + rr_y * math.sin(a),
                        B[2] + rr_z * math.cos(a)))
        helai.append((pts, [0.005] * 25))
    # --- helai lilitan sanggul (membungkus bola sanggul) ---
    for xa in (-0.05, -0.02, 0.01, 0.04):
        a0 = rng.uniform(0.0, 360.0)
        pts = []
        for j in range(5):
            a = math.radians(a0 + j * 14.0)
            pts.append((B[0] + xa, B[1] + 0.12 * math.sin(a),
                        B[2] + 0.135 * math.cos(a)))
        sc = rng.uniform(0.85, 1.15)
        helai.append((pts, [rr * sc for rr in
                            (0.005, 0.0045, 0.004, 0.0035, 0.0025)]))
    # --- bangun objek Curves (API Blender 4.0.2) ---
    data = bpy.data.hair_curves.new(nama + "_RambutKurva")
    obj = bpy.data.objects.new(nama + "_RambutKurva", data)
    bpy.context.scene.collection.objects.link(obj)
    data.materials.append(_mat_rambut_kurva_v10f(nama + "_RambutKurvaMat"))
    data.add_curves([len(p) for p, _r in helai])
    for si, (pts, rad) in enumerate(helai):
        base = data.curves[si].first_point_index
        for j, co in enumerate(pts):
            pt = data.points[base + j]
            pt.position = Vector(co)
            pt.radius = rad[j]
    obj.parent = induk
    print("RAMBUT KURVA v10f: %d helai, %d titik" %
          (len(helai), len(data.points)))
    return obj

def make_bu_ratna_v10(nama, lokasi, skala=1.0, pose="netral"):
    """Bu Ratna v10 (pahat dari nol): kepala sekolah ~50 th, rambut
    abu-abu disanggul, kacamata KOTAK, kebaya batik UNGU + kain batik,
    bibir mengerucut, mata menyipit memeriksa, pulpen di tangan kanan.
    pose: 'netral' (tangan kiri di pinggang, tangan kanan menggantung
    memegang pulpen) atau 'tegas' (tangan kanan terangkat ke depan
    dada memegang pulpen + kepala sedikit menunduk memeriksa;
    telapak tetap menghadap bawah — putar telapak butuh orientasi
    grup tangan, belum diimplementasikan)."""
    bpy.ops.object.empty_add(type="PLAIN_AXES", location=lokasi)
    root = bpy.context.active_object
    root.name = nama
    root.scale = (skala, skala, skala)

    m_kulit = mat_sss("RatnaV10_Kulit", WARNA_RATNA["kulit"], 0.30, 0.30)
    m_rambut = mat("RatnaV10_Rambut", WARNA_RATNA["rambut"], 0.6)
    # v10e (rambut beneran): massa dasar GELAP (0.42) di bawah helai
    # kurva — celah antar-helai terbaca bayang, bukan kulit.
    m_rambut_dasar = mat("RatnaV10_RambutDasar", (0.42, 0.42, 0.44, 1.0),
                         0.65)
    m_ungu = mat("RatnaV10_Ungu", WARNA_RATNA["ungu"], 0.5)
    m_ungu_gelap = mat("RatnaV10_UnguGelap", WARNA_RATNA["ungu_gelap"], 0.55)
    m_emas = mat_gloss("RatnaV10_Emas", WARNA_RATNA["emas"], 0.4)
    m_hitam = mat_gloss("RatnaV10_Hitam", WARNA_RATNA["hitam"], 0.25)
    m_kaca = mat_gloss("RatnaV10_Kacamata", WARNA_RATNA["kaca"], 0.3)
    m_bibir = mat("RatnaV10_Bibir", WARNA_RATNA["bibir"], 0.4)
    m_iris = mat("RatnaV10_Iris", WARNA_RATNA["iris"], 0.3)
    m_alis = mat("RatnaV10_Alis", WARNA_RATNA["alis"], 0.5)
    m_putih = mat("RatnaV10_Putih", WARNA_RATNA["putih"], 0.35)
    m_pena = mat_gloss("RatnaV10_Pena", WARNA_RATNA["pena"], 0.25)

    tegas = (pose == "tegas")

    # ---- Sepatu hitam datar (mengintip dari bawah kain) ----
    for sx in (-1, 1):
        bola("%s_Sepatu_%d" % (nama, sx), (sx * 0.13, 0.06, 0.05),
             (0.11, 0.16, 0.06), m_hitam, root)

    # ---- Kain batik panjang (lathe mengembang, ungu gelap) ----
    PROFIL_ROK = [
        (0.08, 0.22, 0.185, 0.0),
        (0.20, 0.23, 0.19, 0.0),
        (0.35, 0.25, 0.205, 0.0),
        (0.50, 0.255, 0.21, 0.0),
        (0.62, 0.24, 0.20, 0.0),
    ]
    lathe(nama + "_KainBatik", PROFIL_ROK, seg=40, bahan=m_ungu_gelap,
          induk=root, subdiv_lv=2)
    # kelim emas di ujung bawah kain
    _pita_garis(nama + "_KainKelim", 0.16, 0.225, 0.19, 0.0,
                m_emas, root)

    # ---- Badan: kebaya batik ungu (lathe pinggul-pinggang-dada-bahu) ----
    PROFIL_TORSO = [
        (0.58, 0.235, 0.20, 0.00),   # bawah kebaya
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
    lathe(nama + "_Torso", PROFIL_TORSO, seg=40, bahan=m_ungu,
          induk=root, subdiv_lv=2)
    # trim emas di ujung bawah kebaya + kerah
    _pita_garis(nama + "_KebayaTrimBawah", 0.62, 0.24, 0.205, 0.0,
                m_emas, root)
    _pita_garis(nama + "_KebayaKerah", 1.54, 0.115, 0.095, 0.0,
                m_emas, root)
    # belahan depan kebaya (garis vertikal ungu gelap di tengah dada)
    kapsul(nama + "_KebayaBelahan", (0, 0.212, 1.25), 0.006, 0.40,
           m_ungu_gelap, root, arah=(0.0, 0.0, 1.0))
    # bros emas di dada (penanda kebaya)
    bola(nama + "_Bros", (0, 0.218, 1.32),
         (0.020, 0.008, 0.020), m_emas, root)
    # motif batik emas di sisi kebaya (kelihatan di kiri-kanan badan)
    # v10b: DIKECILKAN (0.012/0.025 -> 0.008/0.018) + DITENGGELAMKAN
    # (my 0.078/0.064 -> 0.070/0.058) — v10a motif terbaca PIL EMAS
    # mengambang di atas kain ungu, bukan pola batik.
    # v10f: motif batik DITAMBAH 2 pasang lagi (z 0.98 + 1.08,
    # posisi dihitung dari elips torso supaya menempel di kain)
    # — kebaya v10e terbaca gaun satu warna; kini kolom motif
    # diagonal di tiap sisi (4 -> 8 titik emas).
    for (mx, my, mz) in [(-0.21, 0.070, 0.78), (0.21, 0.070, 0.78),
                         (-0.215, 0.058, 0.88), (0.215, 0.058, 0.88),
                         (-0.20, 0.088, 0.98), (0.20, 0.088, 0.98),
                         (-0.20, 0.106, 1.08), (0.20, 0.106, 1.08)]:
        bola("%s_Motif_%d_%d" % (nama, int(mx * 100), int(mz * 100)),
             (mx, my, mz), (0.008, 0.018, 0.018), m_emas, root)

    # ---- Lengan KIRI (-X): tangan di pinggang (pose tegas) ----
    # Pola Bu Sari v10d (tangan di pinggang): lengan atas MENYUDUT
    # KE LUAR (siku keluar ke samping), lengan bawah kembali masuk
    # ke pinggang, telapak bertumpu di sisi pinggang. Lengan kebaya
    # PANJANG — lengan bawah ungu sampai pergelangan (bukan kulit
    # seperti Bu Sari yang blusnya 3/4).
    bola(nama + "_Bahu_-1", (-0.235, 0.02, 1.44),
         (0.066, 0.058, 0.055), m_ungu, root)
    kapsul(nama + "_LenganAtas_-1", (-0.29, 0.03, 1.33), 0.062, 0.16,
           m_ungu, root, arah=(-0.55, 0.03, -0.83))
    bola(nama + "_Siku_-1", (-0.34, 0.04, 1.22),
         (0.050, 0.050, 0.050), m_ungu, root)
    kapsul(nama + "_LenganBawah_-1", (-0.305, 0.055, 1.12), 0.048, 0.22,
           m_ungu, root, arah=(0.33, 0.14, -0.93))
    kapsul(nama + "_Pergelangan_-1", (-0.27, 0.07, 1.00), 0.038, 0.08,
           m_kulit, root, arah=(0.33, 0.14, -0.93))
    _tangan_ratna(nama + "_Tangan_-1", (-0.26, 0.08, 0.96), m_kulit, root,
                  arah=1, arah_z=1)

    # ---- Lengan KANAN (+X): menggantung, memegang pulpen ----
    # Netral: lengan menggantung di sisi badan (pola Pak Dedi netral).
    # Tegas: lengan bawah maju ke depan dada, pulpen terangkat.
    if tegas:
        bola(nama + "_Bahu_1", (0.235, 0.02, 1.44),
             (0.066, 0.058, 0.055), m_ungu, root)
        kapsul(nama + "_LenganAtas_1", (0.245, 0.02, 1.36), 0.062, 0.14,
               m_ungu, root, arah=(0.15, 0.05, -1.0))
        bola(nama + "_Siku_1", (0.26, 0.03, 1.28),
             (0.050, 0.050, 0.050), m_ungu, root)
        kapsul(nama + "_LenganBawah_1", (0.26, 0.18, 1.22), 0.048, 0.18,
               m_ungu, root, arah=(0.05, 0.85, -0.45))
        kapsul(nama + "_Pergelangan_1", (0.26, 0.30, 1.17), 0.038, 0.07,
               m_kulit, root, arah=(0.05, 0.85, -0.45))
        tangan_kanan_pusat = (0.26, 0.34, 1.13)
    else:
        bola(nama + "_Bahu_1", (0.205, 0.0, 1.47),
             (0.066, 0.058, 0.055), m_ungu, root)
        kapsul(nama + "_LenganAtas_1", (0.225, 0.0, 1.38), 0.062, 0.14,
               m_ungu, root, arah=(0.15, 0.0, -1.0))
        bola(nama + "_Siku_1", (0.24, 0.0, 1.30),
             (0.050, 0.050, 0.050), m_ungu, root)
        kapsul(nama + "_LenganBawah_1", (0.245, 0.01, 1.20), 0.048, 0.16,
               m_ungu, root, arah=(0.05, 0.05, -1.0))
        kapsul(nama + "_Pergelangan_1", (0.25, 0.015, 1.10), 0.038, 0.06,
               m_kulit, root, arah=(0.05, 0.05, -1.0))
        tangan_kanan_pusat = (0.25, 0.02, 1.02)
    _tangan_ratna(nama + "_Tangan_1", tangan_kanan_pusat, m_kulit, root,
                  arah=-1, arah_z=1)

    # ---- PULPEN di tangan kanan (dipegang di antara jari) ----
    # v10b: DIPINDAH KE DEPAN jari (y +0.015 -> +0.030) + ke sisi
    # jempol (x + arah*0.015) + DITEBALKAN (r 0.008 -> 0.009) +
    # DIPANJANGKAN (0.14 -> 0.18) — v10a pulpen tersembunyi DI
    # ANTARA jari (hanya garis biru tipis kelihatan di close-up:
    # jari r ~0.018 lebih tebal dari pulpen, pulpen di belakang
    # tabung jari). Kini pulpen di depan jari, sejajar jari,
    # menunjuk ke bawah, ujung emas di bawah ujung jari.
    _hx, _hy, _hz = tangan_kanan_pusat
    _arah_pena = (0.05, 0.12, -0.99)
    _n = math.sqrt(sum(c * c for c in _arah_pena))
    _arah_pena = tuple(c / _n for c in _arah_pena)
    _pusat_pena = (_hx - 0.015, _hy + 0.030, _hz - 0.060)
    kapsul(nama + "_Pulpen", _pusat_pena, 0.009, 0.18, m_pena, root,
           arah=_arah_pena)
    _ujung = tuple(_pusat_pena[i] + _arah_pena[i] * 0.095
                   for i in range(3))
    bola(nama + "_PulpenUjung", _ujung, (0.010, 0.010, 0.010),
         m_emas, root)
    # klip pulpen (kotak kecil di sisi atas pulpen)
    _klip = tuple(_pusat_pena[i] - _arah_pena[i] * 0.06
                  for i in range(3))
    kubus(nama + "_PulpenKlip", (_klip[0] + 0.008, _klip[1] + 0.004,
                                 _klip[2]),
          (0.006, 0.012, 0.05), m_emas, root)

    # ---- Leher + kepala ----
    silinder(nama + "_Leher", (0, 0, 1.58), 0.065, 0.12, m_kulit, root)
    kepala_obj = kepala_ratna(nama + "_Kepala", (0, 0, KEPALA_Z),
                              KEPALA_R, m_kulit, root)
    me_kepala = kepala_obj.data
    tree_kepala = BVHTree.FromPolygons(
        [v.co.copy() for v in me_kepala.vertices],
        [tuple(p.vertices) for p in me_kepala.polygons])
    z_kepala = kepala_obj.location.z

    # ---- Wajah: mata MENYIPIT (sklera pipih vertikal) ----
    # Sklera lebih pipih (rz 0.028) — mata menyipit memeriksa.
    # v10b: mata DIKECILKAN supaya MUAT DI DALAM bingkai kotak
    # (v10a: sklera 0.058x0.038 LEBIH BESAR dari bingkai dalam
    # 0.070x0.048 — putih mata meluber ke luar bingkai; iris 0.032
    # terlalu besar, terbaca gumpalan cokelat seperti kentang).
    # Kini sklera 0.036x0.028 (0.072x0.056 — tepi sedikit terselip
    # di balik bingkai, seperti kacamata sungguhan), iris 0.020
    # (55% lebar sklera), pupil 0.011. Iris/pupil mengikuti pola
    # Dedi (iris +0.013, pupil +0.019 dari pusat sklera).
    for sx in (-1, 1):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=16,
                                             radius=1.0,
                                             location=(sx * 0.10, 0.258, 1.79))
        mata = bpy.context.active_object
        mata.name = "%s_Mata_%d" % (nama, sx)
        mata.scale = (0.036, 0.026, 0.028)
        bpy.ops.object.transform_apply(location=False, rotation=False,
                                       scale=True)
        mata.data.materials.append(m_putih)
        _smooth(mata)
        mata.parent = root
        bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12,
                                             radius=1.0,
                                             location=(sx * 0.10, 0.276, 1.788))
        iris = bpy.context.active_object
        iris.name = "%s_Iris_%d" % (nama, sx)
        iris.scale = (0.020, 0.012, 0.018)
        bpy.ops.object.transform_apply(location=False, rotation=False,
                                       scale=True)
        iris.data.materials.append(m_iris)
        _smooth(iris)
        iris.parent = root
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10,
                                             radius=1.0,
                                             location=(sx * 0.10, 0.282, 1.788))
        pupil = bpy.context.active_object
        pupil.name = "%s_Pupil_%d" % (nama, sx)
        pupil.scale = (0.011, 0.008, 0.011)
        bpy.ops.object.transform_apply(location=False, rotation=False,
                                       scale=True)
        pupil.data.materials.append(m_hitam)
        _smooth(pupil)
        pupil.parent = root
        # telinga (mengintip di bawah rambut abu-abu)
        bola("%s_Telinga_%d" % (nama, sx), (sx * 0.285, -0.01, 1.72),
             (0.028, 0.018, 0.045), m_kulit, root)
        # ALIS MIRING KE DALAM (ujung dalam LEBIH RENDAH — mengerut
        # memeriksa; KEBALIKAN Bu Sari yang ujung dalamnya terangkat).
        # v10b: DITEBALKAN (r 0.007 -> 0.010) + DIGELAPKAN (0.20 ->
        # 0.10) + DITURUNKAN mendekati kacamata (z 1.858-1.878 ->
        # 1.848-1.868) + sudut mengerut DIPERKUAT — v10a alis tipis
        # abu-abu melayang tinggi di atas kacamata, hampir tidak
        # kelihatan di hero, terbaca seperti coretan.
        jalur_alis = [
            (sx * 0.05, 1.848), (sx * 0.11, 1.858), (sx * 0.17, 1.868),
        ]
        pusat_alis = _ukur_jalur(tree_kepala, jalur_alis, 0.002,
                                 z_shift=z_kepala)
        if pusat_alis is not None:
            _tabung_meruncing("%s_Alis_%d" % (nama, sx), pusat_alis,
                              0.010, m_alis, root, pipih_y=0.7)

    # ---- KACAMATA KOTAK (bingkai persegi, bukan torus bulat) ----
    _kacamata_kotak(nama + "_Kacamata", root, m_kaca, m_hitam)

    # ---- Hidung wanita tua (lathe, sumbu ke +Y, sedikit ke bawah) ----
    # v10b: DIKECILKAN lagi (basis 0.036 -> 0.030, panjang 0.055 ->
    # 0.048) + ujung lebih pipih — v10a hidung terbaca BOLA BESAR
    # pucat di close-up (profil lathe terlalu menggembung di ujung).
    # v10f: ujung hidung DIKECILKAN sedikit lagi (0.042: 0.011/0.010
    # -> 0.010/0.009; 0.048: 0.006 -> 0.005, panjang 0.048 -> 0.046)
    # — hidung masih agak bola di close-up v10e.
    PROFIL_HIDUNG = [
        (0.00, 0.030, 0.027, 0.0),
        (0.015, 0.027, 0.024, 0.0),
        (0.030, 0.020, 0.018, 0.0),
        (0.042, 0.010, 0.009, 0.0),
        (0.046, 0.005, 0.005, 0.0),
    ]
    hidung = lathe(nama + "_Hidung", PROFIL_HIDUNG, seg=24, bahan=m_kulit,
                   induk=root, subdiv_lv=1)
    hidung.location = (0, 0.26, 1.67)
    hidung.rotation_euler = (-1.72, 0, 0)

    # ---- Mulut: BIBIR MENGERUCUT (torus "o" kecil) ----
    # LARANGAN: jangan senyum lebar. Bibir manyun = "o" kecil
    # (pelajaran pose "cemberut" Budi: mulut mengerucut torus "o").
    # Torus menghadap +Y (rotasi X 90 derajat), warna bibir (bukan
    # gelap — supaya terbaca bibir, bukan lubang). Pusat diukur dari
    # permukaan wajah lewat _ukur_jalur (3 titik di sekitar tengah
    # mulut, ambil titik tengahnya).
    pusat_mulut = _ukur_jalur(tree_kepala,
                              [(-0.02, 1.60), (0.0, 1.60), (0.02, 1.60)],
                              0.002, z_shift=z_kepala)
    mulut = None
    if pusat_mulut is not None:
        _pm = pusat_mulut[1]
        # v10f: mulut dimajukan 0.002 lagi (+0.004 -> +0.006) —
        # busur atas cincin "o" sempat tenggelam di permukaan
        # wajah (terbaca takik kecil di atas mulut).
        mulut = torus(nama + "_Mulut", (_pm.x, _pm.y + 0.006, _pm.z),
                      0.018, 0.006, m_bibir, root)
        mulut.rotation_euler = (1.5708, 0, 0)
        mulut.scale = (1.0, 1.15, 1.0)

    # ---- Rambut BENERAN v10f (Bos 3 Des 18:59 WIB: "Perbaiki lagi
    # Bu Ratna" — helai v10e terbaca kawat tipis) — hair curves ASLI
    # Blender (bpy.data.hair_curves), BUKAN tabung/lock mesh (v10d:
    # ujung lock runcing seperti gigi; massa besar menelan alis).
    # v10f: helai LEBIH TEBAL + bervariasi (r akar 0.005-0.009) +
    # gelombang halus + sweep bervariasi 40-54 derajat + ujung
    # meruncing ke dalam + garis rambut depan dimundurkan (27
    # derajat). Pelajaran API 4.0.2: bpy.data.curves = kurva LAMA
    # (CURVE/SURFACE/FONT); hair curves baru =
    # bpy.data.hair_curves.new + add_curves([sizes]) +
    # points[i].position/.radius; per-helai material TIDAK ADA di
    # 4.0.2 — variasi warna lewat node Hair Info > Random dalam SATU
    # material. Tes /tmp/tes-rambut-kurva.py: 280 helai TAMPIL di Eevee
    # headless (render 6 dtk).
    # (1) Massa dasar TIPIS + DIGESER KE BELAKANG vs v10d (pusat
    # (0,-0.05,1.84), R (0.315,0.29,0.25) — depan massa di z alis
    # ~0.22, DI BELAKANG alis ~0.26: alis TIDAK tertelan lagi) +
    # warna lebih gelap (0.42) supaya celah antar-helai terbaca
    # bayang, bukan kulit. (2) ~400 helai kurva menyapu ke belakang
    # dari belahan tengah (akar di permukaan elipsoid rambut, ujung
    # masuk ke sanggul/tengkuk). (3) Sanggul = bola inti + 3 cincin
    # gulungan + helai lilitan.
    rambut_dasar = bola(nama + "_RambutDasar", (0, -0.05, 1.84),
                       (0.315, 0.29, 0.25), m_rambut_dasar, root)
    subdiv(rambut_dasar, 1)
    for sx in (-1, 1):
        bola("%s_RambutPelipis_%d" % (nama, sx), (sx * 0.27, 0.06, 1.80),
             (0.045, 0.06, 0.09), m_rambut, root)
    _rambut_kurva_v10f(nama, root)
    # SANGGUL v10f: bola inti (sama seperti v10d) + klip — cincin
    # gulungan + helai lilitan dibuat di dalam _rambut_kurva_v10f.
    sanggul = bola(nama + "_Sanggul", (0.26, -0.18, 1.90),
                   (0.13, 0.11, 0.13), m_rambut, root)
    subdiv(sanggul, 1)
    # klip sanggul (pipih ungu gelap di tepi depan-atas sanggul)
    bola(nama + "_SanggulKlip", (0.20, -0.105, 1.97),
         (0.04, 0.025, 0.015), m_ungu_gelap, root)
    parts = {"root": root, "kepala": kepala_obj, "mulut": mulut}
    return root, parts

