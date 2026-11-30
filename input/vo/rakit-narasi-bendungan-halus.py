#!/usr/bin/env python3
"""Rakit narasi Bendungan v2 HALUS (perintah Bos 30 Nov 18:54 WIB):
suara antar-baris tidak boleh terasa kepotong, tetap halus.

Penyebab v1: tiap baris dipotong sunyinya sampai habis lalu ditempel
dengan jeda SUNYI DIGITAL 0,3 dtk — ujung kalimat mati mendadak, awal
kalimat muncul tiba-tiba. v2: tiap baris diberi fade-out 120 ms di ujung
dan fade-in 120 ms di awal, jeda tetap 0,3 dtk tapi diisi backsound saat
preview dicampur (bukan sunyi mati). File suara dan timings TIDAK berubah,
hanya sambungannya yang dihaluskan.
Output: input/vo/narasi-halus.wav (VO saja, halus)
        output/preview-narasi-halus.mp3 (VO halus + backsound CC0)
"""
import json, os, subprocess

D = "/home/hatch/workspace/antigravity-projects/motion-grafis-3d/input/vo"
OUT = "/home/hatch/workspace/antigravity-projects/motion-grafis-3d/output"
BG = "/home/hatch/workspace/kerjaan/04-Konten-Video/wan22-hygiena/backsound-happy-whistling-ukulele.mp3"
GAP = 0.2   # jeda antar-baris dipendekkan 0,3 -> 0,2 dtk: lebih mengalir, total lebih dekat 60 dtk
TAIL = 0.8
FADE = 0.12
TARGET = -18.0

def duration(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "csv=p=0", path], capture_output=True, text=True)
    return float(r.stdout.strip())

with open(os.path.join(D, "narasi-timings.json")) as f:
    old = json.load(f)["lines"]
# Durasi diambil dari file trim YANG ADA SEKARANG (bukan timings lama —
# file trim ternyata di-generate ulang dan lebih panjang dari timings lama).
timings = []
for line in old:
    path = os.path.join(D, f"bendungan-gufron-{line['label']}-trim.wav")
    timings.append({**line, "duration": round(duration(path), 3)})

# --- 1. VO halus: fade in/out tiap baris, jeda 0,3 dtk ---
inputs, filt, parts = [], [], []
for i, line in enumerate(timings):
    path = os.path.join(D, f"bendungan-gufron-{line['label']}-trim.wav")
    d = line["duration"]
    g = line["gain_db"]
    inputs += ["-i", path]
    filt.append(
        f"[{i}:a]atrim=start=0,asetpts=PTS-STARTPTS,volume={g:.2f}dB,"
        f"afade=t=in:st=0:d={FADE},afade=t=out:st={d - FADE:.3f}:d={FADE},"
        f"aresample=44100[a{i}]"
    )
    parts.append(f"[a{i}]")
    if i < len(timings) - 1:
        filt.append(f"anullsrc=r=44100:cl=mono,atrim=0:{GAP:.2f},asetpts=PTS-STARTPTS[s{i}]")
        parts.append(f"[s{i}]")
filt.append(f"anullsrc=r=44100:cl=mono,atrim=0:{TAIL:.2f},asetpts=PTS-STARTPTS[tail]")
parts.append("[tail]")
filt.append("".join(parts) + f"concat=n={len(parts)}:v=0:a=1[aout]")
halus = os.path.join(D, "narasi-halus.wav")
subprocess.check_call(["ffmpeg", "-y", "-v", "error"] + inputs +
                      ["-filter_complex", ";".join(filt), "-map", "[aout]", "-ar", "44100", halus])
print("VO halus ->", halus)
# Timings baru sesuai file trim sekarang (untuk subtitle video final)
t = 0.0
new_timings = []
for line in timings:
    new_timings.append({"label": line["label"], "text": line["text"],
                        "start": round(t, 3), "end": round(t + line["duration"], 3),
                        "duration": line["duration"], "gain_db": line["gain_db"]})
    t += line["duration"] + GAP
with open(os.path.join(D, "narasi-halus-timings.json"), "w") as f:
    json.dump({"total": round(t - GAP + TAIL, 3), "gap": GAP,
               "lines": new_timings}, f, indent=2)
print("timings halus -> narasi-halus-timings.json, total", round(t - GAP + TAIL, 2), "dtk")

# --- 2. Preview: VO halus + backsound CC0 (jeda ikut terisi musik) ---
# Tanpa potong -t: total VO sekarang ~62 dtk, fade-out ikut durasi asli.
total = duration(halus)
cmd = ["ffmpeg", "-y", "-v", "error", "-i", halus, "-stream_loop", "-1", "-i", BG,
       "-filter_complex",
       f"[1:a]volume=0.16,afade=t=in:st=0:d=1,afade=t=out:st={total - 2:.2f}:d=2[bg];"
       "[0:a][bg]amix=inputs=2:duration=first:dropout_transition=0,"
       "loudnorm=I=-18:TP=-1.5:LRA=11[a]",
       "-map", "[a]", os.path.join(OUT, "preview-narasi-halus.mp3")]
subprocess.check_call(cmd)
print("Preview ->", os.path.join(OUT, "preview-narasi-halus.mp3"), "durasi", round(total, 2), "dtk")
