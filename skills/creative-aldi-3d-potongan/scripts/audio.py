"""Suasana dan efek suara dari kode (bebas lisensi), atau berkas milik user, dicampur dengan narasi. Daftarnya di sfx.json."""
import subprocess, wave
import numpy as np
from common import *
from voice import cari_kata

SR = 48000
_n = [0]
def rnd(): _n[0] += 1; return np.random.default_rng(_n[0] * 7 + 3)
T = lambda d: np.arange(int(d * SR)) / SR
nrm = lambda x: x / (np.abs(x).max() + 1e-9)
def nz(d): return rnd().standard_normal(int(d * SR))


def bp(x, a, b):
    from scipy.signal import butter, sosfilt
    return sosfilt(butter(2, [a, min(b, 20000)], "band", fs=SR, output="sos"), x)


def env(x, a=.01, r=.05): q = np.arange(len(x)) / SR; L = len(x) / SR; return x * np.clip(q / a, 0, 1) * np.clip((L - q) / r, 0, 1)


# ---- efek sekali bunyi
def debuk(d=.28, nada=85, **k): t = T(d); return nrm(np.sin(2 * np.pi * (nada * t + (1 - np.exp(-t * 30)))) * np.exp(-t * 16) + .5 * bp(nz(d), 200, 1800) * np.exp(-t * 30))
def butir(d=1., jumlah=60, nada=600, **k):             # kerikil, tanah, pasir berjatuhan; nada tinggi = butiran kecil
    x = np.zeros(int(SR * d) + 2400); r = rnd(); t = T(.05)
    for _ in range(int(jumlah)): b = np.sin(2 * np.pi * nada * r.uniform(.5, 1.6) * t) * np.exp(-t * 80); i = r.integers(0, len(x) - len(b)); x[i:i + len(b)] += b * r.uniform(.3, 1)
    return nrm(x)
def gali(d=.6, nada=80, **k): y = np.zeros(int(d * SR) + 4800); a = debuk(nada=nada); y[:len(a)] += a; b = butir(.4, 30, 600) * .26; i = int(.08 * SR); b = b[:len(y) - i]; y[i:i + len(b)] += b; return nrm(y)
def pop(d=.13, nada=520, **k): t = T(d); return nrm(np.sin(2 * np.pi * np.cumsum(nada * (1 + 1.2 * t / d)) / SR) * np.exp(-t * 28) * np.minimum(1, t * 800))
def pop_naik(jumlah=8, jarak=.12, nada=600, **k):       # deretan pop, tiap benda muncul bergantian
    y = np.zeros(int((jumlah * jarak + .2) * SR))
    for i in range(int(jumlah)): x = pop(nada=nada + i * 45); a = int(i * jarak * SR); y[a:a + len(x)] += x
    return nrm(y)
def desir(d=.45, nada=1200, **k): t = T(d); return nrm(bp(nz(d), nada * .25, nada * 2.9)[:len(t)] * np.sin(np.pi * t / d) ** 2)
def lonceng(d=1.1, nada=1568, **k): t = T(d); return nrm(sum(np.sin(2 * np.pi * nada * h * t) * np.exp(-t * (3 + h * 2)) / h for h in (1, 2, 3)) * np.minimum(1, t * 500))
def berhasil(d=1.4, **k):                                # nada naik untuk "Selamat"
    y = np.zeros(int((d + .4) * SR))
    for i, f in enumerate((784, 988, 1175, 1568)): x = lonceng(d, f); a = int(i * .09 * SR); y[a:a + len(x)] += x
    return nrm(y)
def runtuh(d=1.5, **k): x = env(bp(nz(d), 30, 260), .06, d * .6); g = butir(d - .06, 110, 400)[:len(x)] * .6; x = nrm(x); x[:len(g)] += g; return nrm(x)
def petir(d=2.6, **k): return nrm(env(bp(nz(d), 30, 130), .15, d * .8))
def surut(d=1.3, nada=620, **k): t = T(d); return env(np.sin(2 * np.pi * np.cumsum(nada * (1 - .53 * t / d)) / SR), .05, .3)
def bip(jumlah=3, jarak=.45, nada=880, **k):
    y = np.zeros(int((jumlah * jarak + .1) * SR)); x = env(np.sign(np.sin(2 * np.pi * nada * T(.09))), .005, .02) * .4
    for i in range(int(jumlah)): a = int(i * jarak * SR); y[a:a + len(x)] += x
    return y
def letup(d=.25, **k): return nrm(bp(nz(d), 600, 8000) * np.exp(-T(d) * 22))
def benturan(d=.6, nada=60, **k): return nrm(debuk(d, nada) + bp(nz(d), 90, 700) * np.exp(-T(d) * 12) * 1.4)
def ketuk(jumlah=2, jarak=.2, nada=160, **k):
    y = np.zeros(int((jumlah * jarak + .3) * SR))
    for i in range(int(jumlah)): t = T(.18); x = np.sin(2 * np.pi * nada * t) * np.exp(-t * 34) + bp(nz(.18), 400, 2600) * np.exp(-t * 80) * .5; a = int(i * jarak * SR); y[a:a + len(x)] += x
    return nrm(y)

# ---- alas panjang (t sampai `sampai`)
def hujan(d=8., **k): return nrm(np.stack([bp(nz(d), 900, 9000) for _ in (0, 1)], 1))
def air(d=2., nada=900, **k):                            # nada rendah = air dalam/mendidih, tinggi = mengucur
    x = bp(nz(d), nada * .4, nada * 6) * .5; r = rnd()
    for _ in range(int(d * 26)): f = nada * r.uniform(.45, 1.7); l = r.uniform(.03, .08); t = T(l); b = np.sin(2 * np.pi * np.cumsum(f * (1 + t / l * .7)) / SR) * np.sin(np.pi * t / l); i = r.integers(0, max(1, len(x) - len(b))); b = b[:len(x) - i]; x[i:i + len(b)] += b * r.uniform(.4, 1.6)
    return nrm(x)
def mesin(d=3., nada=62, kasar=.5, **k): t = T(d); p = 2 * np.pi * np.cumsum(nada * (1 + .02 * np.sin(2 * np.pi * 3.1 * t))) / SR; x = sum(np.sin(h * p) / h for h in range(1, 9)); return nrm(bp(x + kasar * bp(nz(d), 300, 2500) * (1 + .6 * np.sin(p / 2)), 50, 3200))
def siang(d=8., **k):                                    # angin pelan dan burung sesekali
    y = bp(nz(d), 150, 600); y = nrm(y) * .25; r = rnd(); a = .6
    while a < d - .5:
        for j in range(r.integers(2, 5)): t = T(.09); f = r.uniform(2600, 3600); b = np.sin(2 * np.pi * (f * t + 5200 * t ** 2 * r.choice([-1, 1]))) * np.sin(np.pi * t / .09); i = int((a + j * .13) * SR); b = b[:max(0, len(y) - i)]; y[i:i + len(b)] += b * .5
        a += r.uniform(1.6, 3.4)
    return nrm(y)
def ombak(d=4., nada=1., **k):                           # gemuruh ombak besar atau arus banjir; nada > 1 lebih berdesis, < 1 lebih dalam
    L = []
    for _ in (0, 1):
        a = bp(nz(d), 32, 210 * nada); b = bp(nz(d), 300 * nada, 2600 * nada); g = np.interp(np.arange(len(a)) / SR, np.arange(0, d + .7, .35), rnd().uniform(.45, 1, len(np.arange(0, d + .7, .35)))); L.append(nrm(a) * .75 + nrm(b[:len(a)]) * .5 * g)
    return nrm(np.stack(L, 1))
def seret(d=1.5, nada=500, **k): t = T(d); return nrm(bp(nz(d), nada * .3, nada * 2) * (1 + .5 * np.sin(2 * np.pi * 7 * t)))

ALAS = {f.__name__: f for f in (hujan, air, mesin, siang, ombak, seret)}
BUNYI = {f.__name__: f for f in (debuk, butir, gali, pop, pop_naik, desir, lonceng, berhasil, runtuh, petir, surut, bip, letup, benturan, ketuk)}


def titik(v, K):
    """Waktu: angka, 'kata', atau {"kata":..,"ke":..,"akhir":true,"geser":..}."""
    if isinstance(v, (int, float)): return float(v)
    if isinstance(v, str): v = {"kata": v}
    i, j = cari_kata(K, v["kata"], v.get("ke", 0)); return (K[j]["b"] if v.get("akhir") else K[i]["a"]) + v.get("geser", 0)


def berkas(proj, c):
    f = proj / c["berkas"]
    if not f.is_file(): die(f"sfx.json: berkas {c['berkas']} tidak ada di folder proyek")
    x = np.frombuffer(subprocess.run([ff(), "-v", "error", "-i", str(f), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype(float); i = np.nonzero(np.abs(x) > np.abs(x).max() * .04)[0]
    return nrm(x[i[0]:i[-1] + 1]) if len(i) else x


def campur(proj, out):
    from scipy.signal import fftconvolve
    P = rjson(proj / "proyek.json"); K = rjson(proj / "kata.json")["kata"] if (proj / "kata.json").exists() else []; n = round(P["durasi"] * SR); kering, basah = np.zeros((n, 2)), np.zeros((n, 2)); hening = np.ones(n); _n[0] = 0
    for c in (rjson(proj / "sfx.json") if (proj / "sfx.json").exists() else []):
        t = max(titik(c.get("t", 0), K), 0); s = titik(c["sampai"], K) if "sampai" in c else None; b = c.get("bunyi")
        if b == "hening":                                # semua efek dan alas mati total di rentang ini
            a, z, f = int(t * SR), int((s or P["durasi"]) * SR), int(.12 * SR); q = np.ones(n); q[a:z] = 0; q[max(a - f, 0):a] = np.linspace(1, 0, f)[-(a - max(a - f, 0)):] if a else q[:0]; e = min(z + f, n); q[z:e] = np.linspace(0, 1, f)[:e - z]; hening *= q; continue
        d = c.get("d") or (s - t if s else None)
        if "berkas" in c: x = berkas(proj, c)
        elif b in ALAS: x = ALAS[b](d=d or P["durasi"] - t, **{k: v for k, v in c.items() if k in ("nada", "kasar")})
        elif b in BUNYI: x = BUNYI[b](**({"d": d} if d else {}), **{k: v for k, v in c.items() if k in ("nada", "jumlah", "jarak")})
        else: die(f"bunyi '{b}' tidak ada. Sekali: {', '.join(BUNYI)}. Alas: {', '.join(ALAS)}. Atau pakai \"berkas\".")
        if "berkas" in c and d: x = x[:int(d * SR)]
        if "rendah" in c or "tinggi" in c: x = np.stack([bp(q, c.get("rendah", 40), c.get("tinggi", 18000)) for q in x.T], 1) if x.ndim == 2 else bp(x, c.get("rendah", 40), c.get("tinggi", 18000))
        p = c.get("pan", 0); x = x if x.ndim == 2 else np.stack([x * (1 - p * .5), x * (1 + p * .5)], 1); L = len(x) / SR; q = np.arange(len(x)) / SR; masuk, keluar = c.get("masuk", .15 if b in ALAS else .01), c.get("keluar", .3 if b in ALAS else min(.25, L / 4)); x = x * (np.minimum(1, q / max(masuk, 1e-3)) * np.minimum(1, (L - q) / max(keluar, 1e-3)))[:, None]
        i = int(t * SR); x = x[:max(n - i, 0)] * c.get("keras", .3 if b not in ALAS else .1); g = c.get("gema", 0 if b in ALAS else .06); kering[i:i + len(x)] += x * (1 - g * .5); basah[i:i + len(x)] += x * g
    r = np.random.default_rng(12); ir = r.standard_normal((int(1.5 * SR), 2)) * np.exp(-np.arange(int(1.5 * SR)) / SR * 3.8)[:, None]; ir /= np.sqrt((ir ** 2).sum(0)); w = np.stack([fftconvolve(basah[:, c], ir[:, c])[:n] for c in (0, 1)], 1); o = (kering + w * .9) * hening[:, None] * float(P.get("volume_sfx", 1)); m = o
    if P.get("audio"):
        v = np.frombuffer(subprocess.run([ff(), "-v", "error", "-i", str(proj / P["audio"]), "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype(float)[:n]; v = np.pad(v, (0, n - len(v))); e = np.sqrt(np.convolve(v ** 2, np.ones(4800) / 4800, "same") + 1e-9); v = v * np.clip((.13 / np.maximum(e, .03)) ** .35, .6, 1.5); ak = e > .02
        if ak.any(): v *= .15 / np.sqrt((v[ak] ** 2).mean())
        s = o * (1 - .45 * np.clip(np.convolve(ak.astype(float), np.ones(9600) / 9600, "same"), 0, 1))[:, None]; g = fftconvolve(v, ir[:SR // 2, 0] * np.linspace(1, 0, SR // 2))[:n]; m = s + v[:, None] + g[:, None] * .02
        if ak.any() and np.abs(s[ak]).max() > 0: q = 20 * np.log10(np.sqrt((v[ak] ** 2).mean()) / (np.sqrt((s[ak] ** 2).mean()) + 1e-9)); print(f"  narasi {q:.0f} dB di atas efek" + ("  ! efek terlalu keras, turunkan volume_sfx di proyek.json" if q < 7 else ""))
    f = int(.03 * SR); m[:f] *= np.linspace(0, 1, f)[:, None]; m[-f:] *= np.linspace(1, 0, f)[:, None]; m = np.tanh(m * 1.1) / 1.1; m = m / max(np.abs(m).max(), 1e-6) * .9; tmp = Path(out).with_suffix(".tmp.wav")
    with wave.open(str(tmp), "wb") as h: h.setnchannels(2); h.setsampwidth(2); h.setframerate(SR); h.writeframes((m * 32767).astype("<i2").tobytes())
    run([ff(), "-y", "-v", "error", "-i", tmp, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", SR, out]); tmp.unlink()
