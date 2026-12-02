# Generator tekstur blush Bowo v10 (r13, r14: lebih jenuh) — TEKSTUR CAT, bukan decal mesh.
# Output: work/blush_bowo_v10.png (1024x1024 RGBA, transparan di luar
# pipi). Dipakai sebagai Image Texture di material kulit kepala lewat
# UV layer "BlushUV" (silinder, pusat muka u=0.5, v=(z+0.4)/0.8).
# Pusat pipi (dari posisi decal r12): u=0.399/0.601, v=0.369.
# Bentuk: sapuan kuas diagonal tidak beraturan (ujung luar lebih
# tinggi, seperti blush referensi Pixar) — BUKAN oval. Dibuat dari
# puluhan elips lembut yang tumpang tindih + GaussianBlur, jadi
# tepinya melebur ke kulit tanpa batas tegas.
# Jalankan: ~/workspace/aset-3d/venv/bin/python work/buat-blush-tekstur.py
import math
import random
from PIL import Image, ImageDraw, ImageFilter

W = H = 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "blush_bowo_v10.png")  # LAPTOP: file di folder yang sama

random.seed(13)  # deterministik — hasil sama setiap kali dijalankan

# u,v -> piksel (x = u*W, y = (1-v)*H karena baris 0 gambar = atas)
def px(u, v):
    return (u * W, (1.0 - v) * H)


def sapuan(draw_img, cx, cy, panjang, lebar, sudut_deg, warna, alpha,
           n=34, blur=16):
    """Satu sapuan kuas diagonal: elips-elips lembut sepanjang garis
    miring (ujung luar naik), ukuran + alpha acak supaya tidak beraturan."""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    a = math.radians(sudut_deg)
    dx, dy = math.cos(a), math.sin(a)
    # tegak lurus garis sapuan (untuk lebar)
    px_, py_ = -dy, dx
    for i in range(n):
        t = (i / max(1, n - 1)) * 2.0 - 1.0  # -1 .. 1 sepanjang sapuan
        # profil: lebih tebal di tengah, menipis di ujung
        tebal = (1.0 - 0.55 * abs(t) ** 1.5)
        # jitter acak supaya tidak simetris
        jx = random.uniform(-9, 9)
        jy = random.uniform(-9, 9)
        ex = cx + dx * t * panjang * 0.5 + jx
        ey = cy + dy * t * panjang * 0.5 + jy
        rx = lebar * 0.5 * tebal * random.uniform(0.75, 1.15)
        ry = lebar * 0.42 * tebal * random.uniform(0.7, 1.1)
        # elips diputar mengikuti sudut sapuan
        d.ellipse([ex - rx, ey - ry, ex + rx, ey + ry],
                  fill=warna + (max(6, int(alpha * random.uniform(0.6, 1.0))),))
    layer = layer.filter(ImageFilter.GaussianBlur(blur))
    draw_img.alpha_composite(layer)


img = Image.new("RGBA", (W, H), (0, 0, 0, 0))

# 1) Wash lebar + sangat lembut di bawah inti (warna antara kulit-pink,
#    alpha rendah) — alas gradasi supaya tidak ada tepi.
for sx in (-1, 1):
    cx, cy = px(0.5 + sx * 0.110, 0.375)
    # sudut: pipi kiri miring ke kiri-atas, pipi kanan ke kanan-atas
    sudut = -28 if sx < 0 else -152  # arah sapuan naik ke luar
    sapuan(img, cx, cy, panjang=160, lebar=115, sudut_deg=sudut,
           warna=(215, 140, 105), alpha=26, n=26, blur=24)

# 2) Inti pink hangat (WARNA10 pipi: 1.0, 0.58, 0.52) — sapuan utama,
#    lebih kecil + lebih jenuh dari wash, ujung luar naik.
for sx in (-1, 1):
    cx, cy = px(0.5 + sx * 0.110, 0.369)
    sudut = -28 if sx < 0 else -152
    sapuan(img, cx, cy, panjang=140, lebar=85, sudut_deg=sudut,
           warna=(255, 132, 116), alpha=100, n=34, blur=13)  # r14: inti lebih jenuh

# 3) Inti paling jenuh di tengah sapuan (pusat merona, seperti referensi
#    yang paling pink di tengah pipi) — kecil, alpha sedang.
for sx in (-1, 1):
    cx, cy = px(0.5 + sx * 0.110, 0.372)
    sudut = -28 if sx < 0 else -152
    sapuan(img, cx, cy, panjang=90, lebar=50, sudut_deg=sudut,
           warna=(255, 104, 92), alpha=88, n=18, blur=10)  # r14: pusat lebih jenuh

img.save(OUT)
print("BLUSH SELESAI:", OUT, img.size, img.mode)
# cek cepat: alpha maksimum + bounding box area tak-transparan
alpha = img.split()[3]
print("alpha max:", max(alpha.getdata()))
bbox = alpha.getbbox()
print("bbox:", bbox)
