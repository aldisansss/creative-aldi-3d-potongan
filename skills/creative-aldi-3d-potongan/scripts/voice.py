"""Waktu per kata dari suara.

Dua jalan masuk, satu keluaran (kata.json: {"durasi", "sumber", "kata":[{"t","a","b"}]}):
  * transkrip JSON yang sudah punya waktu per kata (ElevenLabs, Whisper, atau daftar kata biasa)
  * tanpa transkrip: naskah dicocokkan ke audio. Naskah disintesis kasar, lalu bunyinya disejajarkan (DTW).
"""
import ctypes, re, subprocess
import numpy as np
from common import *

SR, HOP = 16000, 160


def durasi(f):
    return float(subprocess.run([ff("ffprobe"), "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True, check=True).stdout.strip())


def muat(f, sr=SR):
    return np.frombuffer(subprocess.run([ff(), "-v", "error", "-i", str(f), "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype(np.float32)


def dari_json(d):
    """Baca berbagai bentuk transkrip menjadi [{t,a,b}]."""
    if isinstance(d, dict) and "characters" in (d.get("alignment") or d):
        d = d.get("alignment") or d; W, c = [], None
        for ch, a, b in zip(d["characters"], d["character_start_times_seconds"], d["character_end_times_seconds"]):
            if ch.isspace(): c = None
            elif c is None: c = dict(t=ch, a=a, b=b); W.append(c)
            else: c["t"] += ch; c["b"] = b
        return W
    def cari(o):
        if isinstance(o, list) and o and isinstance(o[0], dict) and any(k in o[0] for k in ("start", "a", "start_time", "startTime")) and any(k in o[0] for k in ("word", "text", "t", "punctuated_word")) and not isinstance(o[0].get("words"), list): return [o]
        r = []
        for v in (o.values() if isinstance(o, dict) else o if isinstance(o, list) else []): r += cari(v)
        return r
    L = cari(d)
    if not L: die("bentuk transkrip tidak dikenali: butuh daftar kata dengan waktu mulai dan selesai")
    pick = lambda w, *k: next((w[q] for q in k if q in w and w[q] is not None), None); W = []
    # pilih daftar terpanjang; bila transkrip dipecah per segmen, gabungkan semuanya
    big = max(L, key=len); src = [w for l in L for w in l] if sum(map(len, L)) > len(big) * 1.5 and len(L) > 2 else big
    for w in src:
        if w.get("type", "word") not in ("word", None): continue
        t = str(pick(w, "punctuated_word", "text", "word", "t")).strip(); a, b = pick(w, "start", "a", "start_time", "startTime"), pick(w, "end", "b", "end_time", "endTime")
        if t and a is not None: W.append(dict(t=t, a=float(a), b=float(b if b is not None else a + .2)))
    k = 1000 if W and W[-1]["b"] > 2000 else 1
    for w in W: w["a"] /= k; w["b"] /= k
    if W and np.mean([len(w["t"].split()) for w in W]) > 1.6: die("transkrip ini waktunya per kalimat, bukan per kata. Pakai --naskah saja supaya dicocokkan otomatis.")
    return W


def tanpa_tanda(s):
    """Buang tanda ekspresi seperti [berbisik] dari naskah."""
    return re.sub(r"\[[^\]]*\]", " ", s)


def _bersih(s): return re.sub(r"\W", "", s.lower())


def tulis_ulang(W, naskah):
    """Pakai ejaan naskah bila kata-katanya cocok; laporkan bagian yang berbeda."""
    import difflib
    N = naskah.split(); a, b = [_bersih(w["t"]) for w in W], [_bersih(w) for w in N]; beda = []
    for op, i0, i1, j0, j1 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == "equal" or (op == "replace" and i1 - i0 == j1 - j0 and all(difflib.SequenceMatcher(None, x, y).ratio() > .45 for x, y in zip(a[i0:i1], b[j0:j1]))):
            for i, j in zip(range(i0, i1), range(j0, j1)): W[i]["t"] = N[j]
        else: beda.append((round(W[min(i0, len(W) - 1)]["a"], 1), " ".join(w["t"] for w in W[i0:i1]), " ".join(N[j0:j1])))
    return beda


# ---------------------------------------------------------------- penyejajaran lokal
_esp = None
def _bicara(kata, bahasa):
    global _esp
    if _esp is None:
        import espeakng_loader as E
        l = ctypes.CDLL(E.get_library_path()); sr = l.espeak_Initialize(2, 500, E.get_data_path().encode(), 0); buf = []
        @ctypes.CFUNCTYPE(ctypes.c_int, ctypes.POINTER(ctypes.c_short), ctypes.c_int, ctypes.c_void_p)
        def cb(w, n, e):
            if w and n > 0: buf.append(np.ctypeslib.as_array(w, shape=(n,)).copy())
            return 0
        l.espeak_SetSynthCallback(cb)
        if l.espeak_SetVoiceByName(bahasa.encode()) != 0: die(f"bahasa '{bahasa}' tidak dikenal")
        l.espeak_SetParameter(1, 165, 0); _esp = (l, sr, buf, cb)
    from scipy.signal import resample_poly
    l, sr, buf, _ = _esp; buf.clear(); t = kata.encode(); l.espeak_Synth(t, len(t) + 1, 0, 1, 0, 1, None, None); l.espeak_Synchronize()
    if not buf: return np.zeros(int(.12 * SR), np.float32)
    y = resample_poly(np.concatenate(buf) / 32768, SR, sr).astype(np.float32); e = np.abs(y) > np.abs(y).max() * .02; i = np.nonzero(e)[0]; return y[i[0]:i[-1] + 1]


def _fitur(y):
    from scipy.fft import dct
    n = 512; y = np.pad(y, n // 2, mode="reflect"); f = np.lib.stride_tricks.sliding_window_view(y, n)[::HOP]; P = np.abs(np.fft.rfft(f * np.hanning(n), axis=1)) ** 2
    mel = lambda q: 2595 * np.log10(1 + q / 700); pts = 700 * (10 ** (np.linspace(mel(40), mel(7600), 42) / 2595) - 1); fr = np.fft.rfftfreq(n, 1 / SR)
    F = np.stack([np.clip(np.minimum((fr - a) / (b - a), (c - fr) / (c - b)), 0, None) for a, b, c in zip(pts, pts[1:], pts[2:])]); M = np.log(P @ F.T + 1e-6); m = dct(M, norm="ortho", axis=1)[:, 1:14]
    d = np.gradient(m, axis=0); z = lambda q: (q - q.mean(0)) / (q.std(0) + 1e-6); e = np.log(np.sqrt((f ** 2).mean(1)) + 3e-3)[:, None]; return np.hstack([z(m), z(d) * .6, z(e) * 2.5]).astype(np.float32)


def _dtw(A, B):
    """A: acuan, B: suara asli. Langkah (1,1)(1,2)(2,1)(1,3)(3,1); tiap baris dihitung sekaligus supaya cepat."""
    A = A / (np.linalg.norm(A, axis=1, keepdims=True) + 1e-9); B = B / (np.linalg.norm(B, axis=1, keepdims=True) + 1e-9); n, m = len(A), len(B); ST = [(1, 1, 1.), (1, 2, 1.4), (2, 1, 1.4), (1, 3, 2.), (3, 1, 2.)]
    D = np.full((n, m), np.inf, np.float32); K = np.zeros((n, m), np.uint8); D[0, 0] = 0
    for i in range(1, n):
        c = 1 - B @ A[i]; best = np.full(m, np.inf, np.float32); arg = np.zeros(m, np.uint8)
        for k, (di, dj, w) in enumerate(ST):
            if i - di < 0: continue
            v = np.full(m, np.inf, np.float32); v[dj:] = D[i - di, :m - dj] + w * c[dj:]; q = v < best; best[q] = v[q]; arg[q] = k
        D[i] = best; K[i] = arg
    e = int(np.argmin(D[n - 1, int(m * .6):]) + int(m * .6)) if not np.isfinite(D[n - 1, m - 1]) else m - 1
    i, j = n - 1, e; P = [(i, j)]
    while i > 0 and j > 0:
        di, dj, _ = ST[K[i, j]]; i, j = i - di, j - dj; P.append((max(i, 0), max(j, 0)))
    return np.array(P[::-1])


def jeda(y):
    f = np.lib.stride_tricks.sliding_window_view(np.pad(y, 200), 400)[::HOP]; e = np.sqrt((f ** 2).mean(1)); v = 20 * np.log10(e / e.max() + 1e-6) > -36; o, s = [], None
    for i, q in enumerate(v):
        if not q and s is None: s = i
        if q and s is not None:
            if (i - s) * .01 >= .12: o.append((s * .01, i * .01))
            s = None
    return o


def sejajarkan(audio, naskah, bahasa="id"):
    y = muat(audio); W = naskah.split(); seg = [np.zeros(int(.02 * SR), np.float32)]; pos = []; n = len(seg[0])
    for w in W:
        s = _bicara(re.sub(r'["“”]', "", w), bahasa); s = s / (np.abs(s).max() + 1e-6) * .3; pos.append((n, n + len(s))); seg.append(s); n += len(s)
        g = np.zeros(int((.32 if re.search(r'[.?!]["”]?$', w) else .16 if w.endswith((",", ":", ";")) else .015) * SR), np.float32); seg.append(g); n += len(g)
    p = _dtw(_fitur(np.concatenate(seg)), _fitur(y)); f = lambda s: float(np.interp(s / HOP, p[:, 0], p[:, 1]) * HOP / SR); o = [dict(t=w, a=f(a), b=f(b)) for w, (a, b) in zip(W, pos)]; J = jeda(y)
    for a, b in J:                                       # tempelkan tepi kata ke jeda nyata di sebelahnya
        if len(o) < 2: break
        c = (a + b) / 2; k = min(range(len(o) - 1), key=lambda i: abs((o[i]["b"] + o[i + 1]["a"]) / 2 - c) - (.12 if re.search(r"[.,?!]$", o[i]["t"]) else 0))
        if abs((o[k]["b"] + o[k + 1]["a"]) / 2 - c) < .35: o[k]["b"] = a; o[k + 1]["a"] = b
    for i in range(len(o) - 1): o[i]["b"] = min(o[i]["b"], o[i + 1]["a"])
    for w in o: w["a"] = round(w["a"], 3); w["b"] = round(max(w["b"], w["a"] + .05), 3)
    return o, J


def kalimat(W):
    r, c = [], []
    for w in W:
        c.append(w)
        if re.search(r'[.?!]["”]?$', w["t"]): r.append(c); c = []
    return r + ([c] if c else [])


def periksa(W, J):
    """Kalimat yang temponya janggal biasanya berarti suara dan naskah tidak sama."""
    K = kalimat(W); v = np.array([(k[-1]["b"] - k[0]["a"]) / sum(len(w["t"]) for w in k) for k in K]); md = np.median(v); P = [0] + [b for _, b in J]; bad = []
    for k, q in zip(K, v):
        if sum(len(w["t"]) for w in k) < 16 or len(K) < 4: continue     # kalimat sangat pendek temponya memang beragam
        jauh = min(abs(k[0]["a"] - p) for p in P)
        if q > md * 1.45 or q < md * .6 or (jauh > .30 and k is not K[0]): bad.append((round(k[0]["a"], 1), round(k[-1]["b"], 1), " ".join(w["t"] for w in k)))
    return bad


def cari_kata(W, frasa, ke=0):
    P, B = [_bersih(x) for x in frasa.split()], [_bersih(w["t"]) for w in W]
    for i in range(len(B) - len(P) + 1):
        if B[i:i + len(P)] == P:
            if ke == 0: return i, i + len(P) - 1
            ke -= 1
    die(f'"{frasa}" tidak ada di suara')


def rakit(proj):
    """Dari suara asli + daftar jeda di proyek.json: suara.wav, kata.json, volume.json, durasi."""
    import wave
    P = rjson(proj / "proyek.json"); K = rjson(proj / "kata_asli.json"); W = K["kata"]; R = 48000; y = muat(proj / P["audio_asli"], R) if P.get("audio_asli") else np.zeros(int(K["durasi"] * R), np.float32); titik = []
    for j in P.get("jeda", []):
        _, i = cari_kata(W, j["setelah"], j.get("ke", 0)); a = W[i]["b"]; b = W[i + 1]["a"] if i + 1 < len(W) else a + .3; titik.append(((a + b) / 2 if b - a > .04 else a, float(j["d"])))
    titik.sort(); buka = float(P.get("awal", 0)); o, akhir, geser = [np.zeros(int(buka * R), np.float32)], 0, []
    for t, d in titik + [(len(y) / R, float(P.get("ekor", 1.6)))]:
        s = y[int(akhir * R):int(t * R)].copy(); f = min(240, len(s) // 2)
        if f: s[:f] *= np.linspace(0, 1, f); s[-f:] *= np.linspace(1, 0, f)
        o += [s, np.zeros(int(d * R), np.float32)]; geser.append((t, d)); akhir = t
    y = np.concatenate(o); g = lambda t: round(t + buka + sum(d for q, d in geser[:-1] if q <= t + 1e-6), 3)
    wjson(proj / "kata.json", dict(kata=[dict(t=w["t"], a=g(w["a"]), b=g(w["b"])) for w in W]), 1); D = round(round(len(y) / R * 30) / 30, 4)
    with wave.open(str(proj / "suara.wav"), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((np.clip(y, -1, 1) * 32767).astype("<i2").tobytes())
    if P.get("audio_asli"):                                          # volume per 1/30 detik untuk gerak mulut
        h = R // 60; e = np.array([np.sqrt((y[max(0, i - h):i + h] ** 2).mean() + 1e-12) for i in range(0, len(y), R // 30)]); e = np.convolve(e, [.25, .5, .25], "same"); q = e[e > .01]; e = np.clip(e / (np.percentile(q, 88) if len(q) else 1), 0, 1.1)
    else:                                                            # tanpa suara (contoh): gerak mulut perkiraan
        t = np.arange(0, len(y) / R, 1 / 30); e = np.zeros(len(t))
        for w in W: a, b = g(w["a"]), g(w["b"]); s = (t >= a) & (t < b); e[s] = .35 + .6 * np.abs(np.sin((t[s] - a) * 13))
    wjson(proj / "volume.json", [round(float(q), 3) for q in e]); P.update(durasi=D, audio="suara.wav" if P.get("audio_asli") else None); wjson(proj / "proyek.json", P, 1); return D


def tampil(proj):
    for k in kalimat(rjson(proj / "kata.json")["kata"]): print(f"  {k[0]['a']:6.2f}-{k[-1]['b']:6.2f}  {' '.join(w['t'] for w in k)}")


def proses(proj, audio, naskah=None, transkrip=None, bahasa="id"):
    import shutil
    audio = Path(audio); d = durasi(audio); dst = proj / ("asli" + audio.suffix.lower())
    if audio.resolve() != dst.resolve(): shutil.copyfile(audio, dst)
    teks = tanpa_tanda(Path(naskah).read_text(encoding="utf-8-sig")) if naskah else None; J = jeda(muat(audio)); beda = []
    if transkrip:
        W = dari_json(rjson(transkrip)); src = "transkrip"
        if teks: beda = tulis_ulang(W, teks)
        if W[-1]["b"] > d + 1: die(f"transkrip berakhir di {W[-1]['b']:.1f} dtk, audionya cuma {d:.1f} dtk: file-nya bukan pasangan")
    elif teks: W, J = sejajarkan(audio, teks, bahasa); src = "dicocokkan dari naskah"
    else: die("butuh --naskah naskah.txt atau --transkrip file.json")
    wjson(proj / "kata_asli.json", dict(durasi=round(d, 3), sumber=src, kata=W), 1); P = rjson(proj / "proyek.json"); P["audio_asli"] = dst.name; wjson(proj / "proyek.json", P, 1); D = rakit(proj)
    print(f"  suara {d:.2f} dtk, {len(W)} kata ({src}); video {D:.2f} dtk"); tampil(proj)
    for t, a, b in beda: print(f"  ! detik {t}: suara bilang \"{a}\", naskah \"{b}\"  (suara yang diikuti)")
    if src != "transkrip":
        b = periksa(W, J)
        for a, c, k in b: print(f"  ! detik {a}-{c} temponya janggal, mungkin suara beda dari naskah: {k}")
        if b: print("  -> Tanyakan ke user apa yang diucapkan di bagian itu, perbaiki naskah.txt, lalu ulangi.")
