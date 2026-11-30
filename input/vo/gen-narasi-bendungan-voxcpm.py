#!/usr/bin/env python3
"""Generate narasi Bendungan + PLTA "Kenapa Tidak Jebol?" (16 baris, 120 kata)
via VoxCPM2 Space openbmb/VoxCPM-Demo, suara AI gaya Gufron (parodi).
Pola dari gen-narasi-koin-v2.py (terbukti jalan 29 Nov 2026).
Perkiraan durasi = kata / 2,1 (tempo Gufron terukur).
Jalankan: env -u no_proxy -u NO_PROXY NO_PROXY=localhost,127.0.0.1 no_proxy=localhost,127.0.0.1 ~/workspace/tools/venv-tts/bin/python gen-narasi-bendungan-voxcpm.py
Output: bendungan-gufron-L01..L16-raw.wav di folder ini (input/vo/).
"""
import os, shutil, subprocess, time, traceback

REF = "/home/hatch/workspace/kerjaan/04-Konten-Video/ustadz-sarkas/gufron-ref-45s.wav"
OUTDIR = "/home/hatch/workspace/antigravity-projects/motion-grafis-3d/input/vo"
# (label, teks persis naskah, perkiraan durasi detik = kata/2.1)
LINES = [
    ("L01", "Bayangin tembok 181 meter, nahan danau 660 kilometer.", 3.8),
    ("L02", "Satu retak saja, bisa sapu satu kota.", 3.3),
    ("L03", "Betul tidak?", 1.0),
    ("L04", "Kenapa bendungan ini tidak jebol?", 2.4),
    ("L05", "Pertama, dasarnya 115 meter, puncaknya cuma 40 meter.", 3.8),
    ("L06", "Makin ke bawah makin tebal, kayak segitiga.", 3.3),
    ("L07", "Air mendorong, berat betonnya sendiri yang nahan.", 3.3),
    ("L08", "Tapi banjir datang, 116 ribu meter kubik air per detik menghantam.", 5.2),
    ("L09", "Kalau ditahan semua, bendungan pasti pecah.", 2.9),
    ("L10", "Makanya ada pintu pelimpah, air dibuang ke kolam peredam.", 4.3),
    ("L11", "Airnya tidak dibuang sia-sia, dia jatuh 80 meter lewat pipa baja.", 5.2),
    ("L12", "Jatuhan itu memutar turbin Francis, 700 megawatt.", 3.3),
    ("L13", "32 turbin jalan bareng, total 22.500 megawatt.", 3.3),
    ("L14", "PLTA terbesar di dunia, dari air diam.", 3.3),
    ("L15", "Jadi bendungan tidak jebol bukan karena kuat saja.", 3.8),
    ("L16", "Tapi karena dia tahu kapan menahan, kapan membuang. Keprok atuh!", 4.8),
]
CFGS = [(2.0, False), (3.0, False), (1.5, True)]

def log(msg):
    print(f"[{time.strftime('%H:%M:%S')}] {msg}", flush=True)

def duration(path):
    try:
        r = subprocess.run(["ffprobe", "-v", "quiet", "-show_entries", "format=duration",
                            "-of", "csv=p=0", path], capture_output=True, text=True, timeout=30)
        return float(r.stdout.strip())
    except Exception:
        return -1

def save_result(result, dest):
    p = result[0] if isinstance(result, (list, tuple)) else result
    if isinstance(p, dict):
        p = p.get("path") or p.get("url")
    if not p or not os.path.exists(p):
        raise RuntimeError(f"no audio file in result: {result!r}")
    shutil.copy(p, dest)
    return dest

def sane(d, exp):
    return max(0.8, exp * 0.5) <= d <= exp + 4.0

def main():
    from gradio_client import Client, handle_file
    log("connecting direct to https://openbmb-voxcpm-demo.hf.space ...")
    client = Client("https://openbmb-voxcpm-demo.hf.space")
    log("connected (show_prompt=False, prompt_text='')")

    for label, text, exp in LINES:
        dest = os.path.join(OUTDIR, f"bendungan-gufron-{label}-raw.wav")
        cur = duration(dest)
        if cur > 0 and sane(cur, exp):
            log(f"{label}: already exists ({cur:.2f}s), skip")
            continue
        ok = False
        for ai, (cfg, norm) in enumerate(CFGS, 1):
            tmp = os.path.join(OUTDIR, f"bendungan-gufron-{label}-try{ai}.wav")
            try:
                log(f"{label} attempt {ai} (cfg={cfg}, norm={norm}): {text[:50]!r}")
                res = client.predict(text, "", handle_file(REF), False, "", cfg, norm, False,
                                     api_name="/generate")
                save_result(res, tmp)
                d = duration(tmp)
                log(f"{label} attempt {ai} -> {d:.2f}s")
                if sane(d, exp):
                    shutil.copy(tmp, dest)
                    log(f"{label} ACCEPTED attempt {ai} ({d:.2f}s)")
                    ok = True
                    break
                else:
                    log(f"{label} attempt {ai} REJECTED (durasi tidak wajar, perkiraan ~{exp}s)")
            except Exception:
                log(f"{label} attempt {ai} FAILED:")
                traceback.print_exc()
                time.sleep(10)
        if not ok:
            log(f"{label} FAILED after {len(CFGS)} attempts")
    log("DONE")
    total = 0.0
    for label, _, _ in LINES:
        d = duration(os.path.join(OUTDIR, f"bendungan-gufron-{label}-raw.wav"))
        log(f"{label}: {d:.2f}s")
        total += max(d, 0)
    log(f"TOTAL narration (raw, tanpa jeda): {total:.2f}s")

if __name__ == "__main__":
    main()
