#!/usr/bin/env python3
"""ASR word-match narasi Bendungan: transkripsi narasi.wav dengan faster-whisper
(model tiny, CPU), bandingkan kata-per-kata dengan naskah.
"""
import json, re, sys

NASKAH = [
    "Bayangin tembok 181 meter, nahan danau 660 kilometer.",
    "Satu retak saja, bisa sapu satu kota.",
    "Betul tidak?",
    "Kenapa bendungan ini tidak jebol?",
    "Pertama, dasarnya 115 meter, puncaknya cuma 40 meter.",
    "Makin ke bawah makin tebal, kayak segitiga.",
    "Air mendorong, berat betonnya sendiri yang nahan.",
    "Tapi banjir datang, 116 ribu meter kubik air per detik menghantam.",
    "Kalau ditahan semua, bendungan pasti pecah.",
    "Makanya ada pintu pelimpah, air dibuang ke kolam peredam.",
    "Airnya tidak dibuang sia-sia, dia jatuh 80 meter lewat pipa baja.",
    "Jatuhan itu memutar turbin Francis, 700 megawatt.",
    "32 turbin jalan bareng, total 22.500 megawatt.",
    "PLTA terbesar di dunia, dari air diam.",
    "Jadi bendungan tidak jebol bukan karena kuat saja.",
    "Tapi karena dia tahu kapan menahan, kapan membuang. Keprok atuh!",
]

def norm(s):
    s = s.lower()
    s = re.sub(r"[^\w\s.]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s

def main():
    from faster_whisper import WhisperModel
    path = sys.argv[1] if len(sys.argv) > 1 else "narasi.wav"
    print("model tiny loading ...", flush=True)
    model = WhisperModel("tiny", device="cpu", compute_type="int8")
    segments, info = model.transcribe(path, language="id", word_timestamps=True)
    words = []
    full = []
    for seg in segments:
        full.append(seg.text.strip())
        if seg.words:
            for w in seg.words:
                words.append((w.word.strip(), round(w.start, 2), round(w.end, 2)))
    print("BAHASA:", info.language, "durasi:", round(info.duration, 2))
    print("TRANSKRIP:", " ".join(full))
    print("JUMLAH KATA ASR:", len(words))
    ref = norm(" ".join(NASKAH)).split()
    hyp = [norm(w) for w, _, _ in words]
    print("JUMLAH KATA NASKAH:", len(ref))
    # word-match sederhana: kata naskah yang muncul di ASR (urutan)
    hit = 0
    j = 0
    for rw in ref:
        while j < len(hyp):
            if hyp[j] == rw:
                hit += 1
                j += 1
                break
            j += 1
        else:
            break
    print(f"KATA COCOK BERURUTAN: {hit}/{len(ref)}")
    # kata naskah yang tidak ditemukan sama sekali di ASR
    missing = [w for w in set(ref) if w not in hyp]
    print("KATA NASKAH TAK DITEMUKAN DI ASR:", sorted(missing))
    print("KATA ASR:", hyp)

if __name__ == "__main__":
    main()
