#!/usr/bin/env python3
"""Rakit narasi Bendungan + PLTA: ratakan tiap baris ke -18 dB mean
(pola rakit-narasi-koin-v2.py) lalu gabung dengan jeda 0,3 dtk antar-baris.
Output: input/vo/narasi.wav (PCM 44,1 kHz mono)
        input/vo/narasi-timings.json (start/end tiap baris — untuk subtitle
        dan cek teks layar ikut jendela ucapan)
"""
import json, os, re, subprocess

D = "/home/hatch/workspace/antigravity-projects/motion-grafis-3d/input/vo"
GAP = 0.3
END_TAIL = 1.0
TARGET = -18.0

ORDER = [
    ("L01", "Bayangin tembok 181 meter, nahan danau 660 kilometer."),
    ("L02", "Satu retak saja, bisa sapu satu kota."),
    ("L03", "Betul tidak?"),
    ("L04", "Kenapa bendungan ini tidak jebol?"),
    ("L05", "Pertama, dasarnya 115 meter, puncaknya cuma 40 meter."),
    ("L06", "Makin ke bawah makin tebal, kayak segitiga."),
    ("L07", "Air mendorong, berat betonnya sendiri yang nahan."),
    ("L08", "Tapi banjir datang, 116 ribu meter kubik air per detik menghantam."),
    ("L09", "Kalau ditahan semua, bendungan pasti pecah."),
    ("L10", "Makanya ada pintu pelimpah, air dibuang ke kolam peredam."),
    ("L11", "Airnya tidak dibuang sia-sia, dia jatuh 80 meter lewat pipa baja."),
    ("L12", "Jatuhan itu memutar turbin Francis, 700 megawatt."),
    ("L13", "32 turbin jalan bareng, total 22.500 megawatt."),
    ("L14", "PLTA terbesar di dunia, dari air diam."),
    ("L15", "Jadi bendungan tidak jebol bukan karena kuat saja."),
    ("L16", "Tapi karena dia tahu kapan menahan, kapan membuang. Keprok atuh!"),
]

def duration(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "csv=p=0", path], capture_output=True, text=True)
    return float(r.stdout.strip())

def measure(path):
    out = subprocess.run(["ffmpeg", "-i", path, "-af", "volumedetect", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    m = re.search(r"mean_volume: (-?[\d.]+) dB", out)
    p = re.search(r"max_volume: (-?[\d.]+) dB", out)
    return float(m.group(1)), float(p.group(1))

def trim_silence(src, dst):
    """Potong sunyi awal/akhir (VoxCPM2 sering menambahkan ekor sunyi)."""
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", src, "-af",
           "silenceremove=start_periods=1:start_threshold=-40dB:start_silence=0.1,"
           "areverse,silenceremove=start_periods=1:start_threshold=-40dB:start_silence=0.1,areverse",
           dst]
    subprocess.check_call(cmd)
    return duration(dst)

def main():
    inputs, filt, timings = [], [], []
    t = 0.0
    for i, (label, text) in enumerate(ORDER):
        path = os.path.join(D, f"bendungan-gufron-{label}-raw.wav")
        if not os.path.exists(path):
            raise SystemExit(f"HILANG: {path} — generate dulu")
        raw_d = duration(path)
        trimmed = os.path.join(D, f"bendungan-gufron-{label}-trim.wav")
        d = trim_silence(path, trimmed)
        mean, peak = measure(trimmed)
        g = TARGET - mean
        g = max(-6.0, min(10.0, g))
        g = min(g, -1.0 - peak)
        print(f"{label}: raw {raw_d:.2f}s -> trim {d:.2f}s mean {mean:.1f} peak {peak:.1f} -> gain {g:+.2f} dB | {text[:40]}")
        inputs += ["-i", trimmed]
        filt.append(f"[{i}:a]atrim=start=0,asetpts=PTS-STARTPTS,volume={g:.2f}dB,aresample=44100[a{i}]")
        timings.append({"label": label, "text": text, "start": round(t, 3),
                        "end": round(t + d, 3), "duration": round(d, 3), "gain_db": round(g, 2)})
        t += d
        if i < len(ORDER) - 1:
            t += GAP
    parts = []
    for i, (label, _) in enumerate(ORDER):
        parts.append(f"[a{i}]")
        if i < len(ORDER) - 1:
            filt.append(f"anullsrc=r=44100:cl=mono,atrim=0:{GAP:.2f},asetpts=PTS-STARTPTS[s{i}]")
            parts.append(f"[s{i}]")
    filt.append("anullsrc=r=44100:cl=mono,atrim=0:1.0,asetpts=PTS-STARTPTS[tail]")
    parts.append("[tail]")
    filt.append("".join(parts) + f"concat=n={len(parts)}:v=0:a=1[aout]")
    out = os.path.join(D, "narasi.wav")
    cmd = ["ffmpeg", "-y", "-v", "error"] + inputs + [
        "-filter_complex", ";".join(filt), "-map", "[aout]", "-ar", "44100", out]
    subprocess.check_call(cmd)
    total = duration(out)
    print(f"SELESAI: {out} durasi {total:.2f} dtk (bicara {sum(x['duration'] for x in timings):.2f} dtk)")
    with open(os.path.join(D, "narasi-timings.json"), "w") as f:
        json.dump({"total": round(total, 3), "gap": GAP, "lines": timings}, f, indent=2)
    print("timings -> narasi-timings.json")

if __name__ == "__main__":
    main()
