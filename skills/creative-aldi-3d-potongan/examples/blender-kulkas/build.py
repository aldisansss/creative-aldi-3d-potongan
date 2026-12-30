# Contoh jalur Blender: adegan "Bikin kulkas" (EEVEE, Blender 5.x), 76 detik, 33 shot.
# Jalankan lewat: python "$SKILL/blender/blender.py" build <folder_proyek> build.py
import bpy, sys, os, math, random
from math import radians, sin, cos, pi
from mathutils import Vector, Euler

sys.path.insert(0, os.environ.get("POTONG_BLENDER_LIB", os.path.dirname(os.path.abspath(__file__))))
import importlib, lib
importlib.reload(lib)
from lib import *

argv = sys.argv[sys.argv.index("--") + 1:]
PROYEK, OUT = argv[0], argv[1]
muat_kata(os.path.join(PROYEK, "kata.json"))
import json
DUR = json.load(open(os.path.join(PROYEK, "proyek.json")))["durasi"]
NF = int(round(DUR * FPS))
random.seed(7)

# ------------------------------------------------------------ bersihkan
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o, do_unlink=True)
sc = bpy.context.scene
FONT = bpy.data.fonts.load(lib.FONT_TTF)

# ------------------------------------------------------------ bahan
M = dict(
    kayu=kayu(),
    kaki=kayu("kaki", (0.10, 0.05, 0.02), (0.25, 0.13, 0.06)),
    gabus=gabus(),
    es=bening("es", (0.88, 0.96, 1.0), 1.31, 0.06, 0.35, 22.0),
    air=bening("air", (0.82, 0.93, 1.0), 1.33, 0.02, 0.08, 9.0),
    kaca_hijau=bening("kaca_hijau", (0.25, 0.6, 0.3), 1.5, 0.04, 0.02),
    kaca_coklat=bening("kaca_coklat", (0.55, 0.28, 0.08), 1.5, 0.04, 0.02),
    kaca=bening("kaca", (0.95, 0.97, 1.0), 1.5, 0.02, 0.0),
    kaleng=logam_beku("kaleng", (0.75, 0.04, 0.03), 0.25, 0.6, 0.6),
    tutup_botol=principled("tutup_botol", (0.8, 0.7, 0.1), 0.35, 1.0),
    hitam=principled("hitam", (0.015, 0.015, 0.016), 0.32, 0.0, Coat_Weight=0.6, Coat_Roughness=0.1),
    karet=principled("karet", (0.03, 0.03, 0.035), 0.75),
    karet_abu=principled("karet_abu", (0.22, 0.23, 0.24), 0.7),
    putih=principled("putih", (0.86, 0.86, 0.85), 0.18, 0.0, Coat_Weight=1.0, Coat_Roughness=0.04),
    plastik=principled("plastik", (0.9, 0.9, 0.88), 0.35),
    plastik_abu=principled("plastik_abu", (0.35, 0.37, 0.4), 0.4),
    krom=principled("krom", (0.9, 0.9, 0.9), 0.08, 1.0),
    baja=baja(),
    merah=principled("merah", (0.8, 0.03, 0.02), 0.35),
    hijau=principled("hijau_cat", (0.05, 0.55, 0.15), 0.4),
    kuning=principled("kuning", (0.95, 0.7, 0.05), 0.4),
    ubin_dinding=ubin("ubin_dinding", (0.13, 0.19, 0.16), (0.11, 0.165, 0.14), (0.35, 0.35, 0.33), 1.0, 0.5, 0.25, 0.08, (3.33, 3.33, 3.33), (radians(90), 0, 0), 0.5),
    ubin_lantai=ubin("ubin_lantai", (0.42, 0.36, 0.30), (0.36, 0.31, 0.26), (0.18, 0.16, 0.14), 1.0, 1.0, 1.0, 0.2, (2.5, 2.5, 2.5), (0, 0, 0), 0.0),
    plester=plester(color=(0.26, 0.22, 0.185)),
    luar=langit_luar(),
    tanah_liat=principled("tanah_liat", (0.55, 0.25, 0.12), 0.7),
    daun=principled("daun", (0.06, 0.25, 0.05), 0.5, Subsurface_Weight=0.3),
    keramik=principled("keramik", (0.75, 0.68, 0.55), 0.3),
    lampu=emisi("lampu", (1.0, 0.82, 0.55), 12.0),
    dalam_kulkas=emisi("dalam_kulkas", (0.92, 0.96, 1.0), 6.0),
    buah_merah=principled("buah_merah", (0.6, 0.03, 0.03), 0.25, Coat_Weight=0.7),
    jeruk=principled("jeruk", (0.9, 0.38, 0.02), 0.45),
    telur=principled("telur", (0.85, 0.7, 0.55), 0.5),
    label_biru=principled("label_biru", (0.95, 0.95, 0.95), 0.4),
    teks_gelap=principled("teks_gelap", (0.02, 0.05, 0.15), 0.5),
)
M["tembaga_evap"] = logam_beku("tembaga_evap")
M["tembaga_hisap"] = logam_beku("tembaga_hisap")
M["tembaga_buang"] = logam_beku("tembaga_buang")
M["tembaga_cair"] = logam_beku("tembaga_cair")
M["kondensor"] = logam_beku("kondensor", (0.02, 0.02, 0.02), 0.4, 0.3, 0.3)
M["tabung"] = logam_beku("tabung_refri", (0.04, 0.22, 0.7), 0.35, 0.2, 0.7)
M["botol_hijau_beku"] = M["kaca_hijau"]

# ------------------------------------------------------------ ruangan
TB = 0.78  # tinggi permukaan meja
kotak("lantai", (7, 7, 0.02), (0, 0, -0.01), M["ubin_lantai"], 0)
# dinding belakang (berlubang jendela) : y 1.6..1.72
WX0, WX1, WZ0, WZ1 = -1.25, -0.35, 1.15, 2.15
def dinding(nama, x0, x1, z0, z1, mat, y0=1.6, t=0.12):
    return kotak(nama, (x1 - x0, t, z1 - z0), ((x0 + x1) / 2, y0 + t / 2, (z0 + z1) / 2), mat, 0)
dinding("dk_kiri", -2.6, WX0, 0, 2.9, M["plester"])
dinding("dk_kanan", WX1, 2.6, 0, 2.9, M["plester"])
dinding("dk_bawah", WX0, WX1, 0, WZ0, M["plester"])
dinding("dk_atas", WX0, WX1, WZ1, 2.9, M["plester"])
# ubin backsplash
for nm, x0, x1, z1 in (("ub1", -2.6, WX0, 1.35), ("ub2", WX1, 2.6, 1.35), ("ub3", WX0, WX1, WZ0)):
    dinding(nm, x0, x1, 0, z1, M["ubin_dinding"], 1.585, 0.016)
kotak("dinding_kiri", (0.12, 6, 2.9), (-2.6, -1.4, 1.45), M["plester"], 0)
kotak("dinding_kanan", (0.12, 6, 2.9), (2.6, -1.4, 1.45), M["plester"], 0)
kotak("plafon", (5.4, 6, 0.1), (0, -1.4, 2.95), M["plester"], 0)
# jendela
kotak("ambang", (WX1 - WX0 + 0.16, 0.26, 0.05), ((WX0 + WX1) / 2, 1.58, WZ0 - 0.02), M["kayu"], 0.006)
for nm, sz, lc in (("jk_l", (0.06, 0.1, WZ1 - WZ0), (WX0 + 0.03, 1.66, (WZ0 + WZ1) / 2)),
                   ("jk_r", (0.06, 0.1, WZ1 - WZ0), (WX1 - 0.03, 1.66, (WZ0 + WZ1) / 2)),
                   ("jk_t", (WX1 - WX0, 0.1, 0.06), ((WX0 + WX1) / 2, 1.66, WZ1 - 0.03)),
                   ("jk_m", (0.035, 0.06, WZ1 - WZ0), ((WX0 + WX1) / 2, 1.66, (WZ0 + WZ1) / 2)),
                   ("jk_h", (WX1 - WX0, 0.06, 0.035), ((WX0 + WX1) / 2, 1.66, (WZ0 + WZ1) / 2 + 0.1))):
    kotak(nm, sz, lc, M["putih"], 0.005)
luar = kotak("luar", (8, 0.05, 5), (-0.8, 4.5, 1.5), M["luar"], 0)
luar.visible_shadow = False
# pot tanaman di ambang
tabung("pot", 0.06, 0.09, (-1.05, 1.56, WZ0 + 0.05), M["tanah_liat"], r2=0.075)
for i in range(9):
    a = i / 9 * 2 * pi
    bola(f"daun{i}", 0.045, (-1.05 + 0.04 * cos(a), 1.56 + 0.03 * sin(a), WZ0 + 0.16 + 0.03 * sin(i)), M["daun"], 16, scale=(1, 1, 0.55))
# rak dinding dengan toples
kotak("rak", (0.9, 0.22, 0.03), (0.75, 1.48, 1.62), M["kayu"], 0.004)
for i, (x, h, r, m) in enumerate(((0.42, 0.18, 0.05, "kaca"), (0.56, 0.14, 0.045, "keramik"), (0.70, 0.22, 0.055, "kaca"), (0.86, 0.12, 0.05, "keramik"), (1.02, 0.16, 0.04, "kaca"))):
    tabung(f"toples{i}", r, h, (x, 1.48, 1.635 + h / 2), M[m])
    tabung(f"toples_tutup{i}", r * 1.02, 0.02, (x, 1.48, 1.635 + h + 0.01), M["kayu"])
# jam dinding
JAM = (0.62, 1.575, 2.08)
tabung("jam_bingkai", 0.16, 0.03, JAM, M["kayu"], rot=(radians(90), 0, 0))
tabung("jam_muka", 0.14, 0.032, (JAM[0], JAM[1] - 0.002, JAM[2]), M["plastik"], rot=(radians(90), 0, 0))
for i in range(12):
    a = i / 12 * 2 * pi
    kotak(f"jam_tik{i}", (0.008, 0.004, 0.025 if i % 3 == 0 else 0.014), (JAM[0] + 0.12 * sin(a), JAM[1] - 0.02, JAM[2] + 0.12 * cos(a)), M["hitam"], 0, rot=(0, a, 0))
jam_j = empty("jam_jarum_j", (JAM[0], JAM[1] - 0.022, JAM[2])); jam_m = empty("jam_jarum_m", (JAM[0], JAM[1] - 0.026, JAM[2]))
a1 = kotak("jarum_jam", (0.012, 0.004, 0.07), (JAM[0], JAM[1] - 0.022, JAM[2] + 0.03), M["hitam"], 0); anak(a1, jam_j)
a2 = kotak("jarum_menit", (0.008, 0.004, 0.105), (JAM[0], JAM[1] - 0.026, JAM[2] + 0.045), M["hitam"], 0); anak(a2, jam_m)
jam_j.rotation_euler = (0, radians(300), 0); jam_m.rotation_euler = (0, 0, 0)
# lampu gantung
tabung("kabel", 0.004, 0.7, (0.1, 0.55, 2.55), M["hitam"])
tabung("kap", 0.06, 0.16, (0.1, 0.55, 2.14), M["hitam"], r2=0.012)
bola("bohlam", 0.035, (0.1, 0.55, 2.07), M["lampu"], 24)

# ------------------------------------------------------------ meja
kotak("meja", (2.1, 0.95, 0.05), (0, 0.6, TB - 0.025), M["kayu"], 0.008)
for x in (-0.98, 0.98):
    for y in (0.18, 1.02):
        kotak(f"kaki{x}{y}", (0.06, 0.06, TB - 0.05), (x, y, (TB - 0.05) / 2), M["kaki"], 0.004)
kotak("palang", (1.9, 0.04, 0.08), (0, 1.0, TB - 0.1), M["kaki"], 0.004)

# ------------------------------------------------------------ kotak gabus
BX, BY = 0.0, 0.6
OW, OD, OH, T = 0.56, 0.40, 0.36, 0.035
kotak_akar = empty("kotak_akar", (BX, BY, TB))
gab = []
gab.append(kotak("gabus_alas", (OW, OD, T), (BX, BY, TB + T / 2), M["gabus"], 0.004))
gab.append(kotak("gabus_belakang", (OW, T, OH), (BX, BY + OD / 2 - T / 2, TB + OH / 2), M["gabus"], 0.004))
dinding_depan = kotak("gabus_depan", (OW, T, OH), (BX, BY - OD / 2 + T / 2, TB + OH / 2), M["gabus"], 0.004)
gab.append(dinding_depan)
gab.append(kotak("gabus_kiri", (T, OD - 2 * T, OH), (BX - OW / 2 + T / 2, BY, TB + OH / 2), M["gabus"], 0.004))
gab.append(kotak("gabus_kanan", (T, OD - 2 * T, OH), (BX + OW / 2 - T / 2, BY, TB + OH / 2), M["gabus"], 0.004))
for g in gab:
    anak(g, kotak_akar)
TOP = TB + OH  # 1.14
IX0, IX1, IY0, IY1, IZ0 = BX - OW / 2 + T, BX + OW / 2 - T, BY - OD / 2 + T, BY + OD / 2 - T, TB + T
# jatuh di detik 0
kf(kotak_akar, "location", [(0.0, TB + 0.30), (0.28, TB), (0.36, TB + 0.012), (0.44, TB)], 2)

# isi: botol & kaleng
def botol(nama, x, y, mat):
    o = tabung(nama, 0.032, 0.17, (x, y, IZ0 + 0.085), mat)
    tabung(nama + "_leher", 0.013, 0.06, (x, y, IZ0 + 0.20), mat, r2=0.011)
    bahu = tabung(nama + "_bahu", 0.032, 0.03, (x, y, IZ0 + 0.185), mat, r2=0.014)
    tutup = tabung(nama + "_tutup", 0.0135, 0.012, (x, y, IZ0 + 0.236), M["tutup_botol"])
    return [o, bpy.data.objects[nama + "_leher"], bahu, tutup]
isi = botol("botol1", -0.13, 0.52, M["kaca_hijau"]) + botol("botol2", -0.03, 0.51, M["kaca_coklat"])
kal = tabung("kaleng", 0.033, 0.12, (0.08, 0.52, IZ0 + 0.06), M["kaleng"], bev=0.002)
isi.append(kal)
isi_akar = empty("isi_akar", (0, 0, 0))
for o in isi:
    anak(o, isi_akar)
tampil(isi, [(W("terus") - 0.12, DUR + 1)])
kf(isi_akar, "location", [(W("terus") - 0.1, 0.45), (W("diisi") + 0.05, 0.0), (W("diisi") + 0.12, 0.008), (W("diisi") + 0.18, 0.0)], 2)

# es batu
es = []
t_es0, t_es1 = W("es") - 0.06, W("dan") + 0.15
for i in range(42):
    s = random.uniform(0.026, 0.036)
    tx, ty = random.uniform(IX0 + 0.03, IX1 - 0.03), random.uniform(IY0 + 0.03, IY1 - 0.03)
    tz = IZ0 + 0.02 + random.uniform(0, 0.12)
    c = kotak(f"es{i}", (s, s, s), (tx, ty, tz), M["es"], 0.007, rot=(random.uniform(0, 3), random.uniform(0, 3), random.uniform(0, 3)))
    t0 = t_es0 + (t_es1 - t_es0) * i / 42
    kf(c, "location", [(t0, tz + 0.55), (t0 + 0.28, tz), (t0 + 0.34, tz + 0.01), (t0 + 0.40, tz)], 2)
    r0 = c.rotation_euler.copy()
    kf(c, "rotation_euler", [(t0, r0.x - 2.0), (t0 + 0.3, r0.x)], 0)
    # mencair
    m0, m1 = 6.4, 9.7
    kf(c, "scale", [(m0 + random.uniform(0, 0.5), 1.0), (m1, random.uniform(0.15, 0.3))], 0)
    kf(c, "scale", [(m0 + random.uniform(0, 0.5), 1.0), (m1, random.uniform(0.15, 0.3))], 1)
    kf(c, "scale", [(m0 + random.uniform(0, 0.5), 1.0), (m1, random.uniform(0.1, 0.25))], 2)
    kf(c, "location", [(m0 + 0.6, tz), (m1, IZ0 + 0.01 + (tz - IZ0) * 0.3)], 2)
    tampil(c, [(t0 - 0.01, W("jadi") - 0.1)])
    es.append(c)

# air di dalam kotak
air_kotak = kotak("air_kotak", (IX1 - IX0 - 0.002, IY1 - IY0 - 0.002, 0.01), (BX, BY, IZ0 + 0.005), M["air"], 0)
air_kotak.scale = (1, 1, 0.01)
tinggi_air = OH - T - 0.002
kf(air_kotak, "scale", [(6.6, 0.05), (9.7, 3.0)], 2)
kf(air_kotak, "location", [(6.6, IZ0 + 0.0003), (9.7, IZ0 + 0.015)], 2)
tampil(air_kotak, [(6.6, W("jadi") - 0.1)])
# tumpahan
lembar = kotak("air_lembar", (0.30, 0.008, 1.0), (0.02, IY0 - T - 0.004, TOP), M["air"], 0.003)
t_b = W("banjir")
kf(lembar, "scale", [(W("airnya") + 0.2, 0.001), (W("airnya") + 0.8, OH)], 2)
kf(lembar, "location", [(W("airnya") + 0.2, TOP), (W("airnya") + 0.8, TB + OH / 2)], 2)
kf(lembar, "scale", [(W("airnya") + 0.2, 0.3), (t_b + 0.4, 1.4)], 0)
genang = tabung("genangan", 1.0, 0.004, (BX, BY, TB + 0.002), M["air"], seg=64)
kf(genang, "scale", [(W("airnya") - 0.3, 0.27), (t_b + 1.0, 0.62)], 0)
kf(genang, "scale", [(W("airnya") - 0.3, 0.19), (t_b + 1.0, 0.43)], 1)
kf(genang, "location", [(W("airnya") - 0.3, BY), (t_b + 1.0, BY - 0.04)], 1)
tampil(genang, [(W("airnya") - 0.3, W("jadi") - 0.1)])
tampil(lembar, [(DUR + 5, DUR + 6)])
for i in range(7):
    d = bola(f"tetes{i}", 0.008, (random.uniform(-0.2, 0.25), 0.13, TB), M["air"], 16, scale=(1, 1, 1.5))
    t0 = t_b + 0.9 + i * 0.12
    kf(d, "location", [(t0, TB - 0.01), (t0 + 0.32, TB - 0.5)], 2, "LINEAR")
    tampil(d, [(t0, t0 + 0.32)])

# kipas di dinding kanan
kipas = empty("kipas_akar", (BX + OW / 2 + 0.02, 0.55, 1.0))
fk = [kotak("kipas_rangka", (0.03, 0.15, 0.15), (BX + OW / 2 + 0.02, 0.55, 1.0), M["plastik_abu"], 0.01)]
fk.append(tabung("kipas_hub", 0.022, 0.02, (BX + OW / 2 + 0.042, 0.55, 1.0), M["hitam"], rot=(0, radians(90), 0)))
rotor = empty("kipas_rotor", (BX + OW / 2 + 0.04, 0.55, 1.0))
for i in range(5):
    a = i / 5 * 2 * pi
    bl = kotak(f"bilah{i}", (0.004, 0.028, 0.058), (BX + OW / 2 + 0.04, 0.55 + 0.034 * sin(a), 1.0 + 0.034 * cos(a)), M["plastik"], 0.002, rot=(-a, radians(20), 0))
    anak(bl, rotor)
anak(rotor, kipas)
for g in fk:
    anak(g, kipas)
# jeruji
for i in range(-3, 4):
    g = kotak(f"jeruji{i}", (0.003, 0.003, 0.13), (BX + OW / 2 + 0.058, 0.55 + i * 0.018, 1.0), M["krom"], 0)
    anak(g, kipas)
kf(kipas, "location", [(W("dipasang") + 0.0, BX + OW / 2 + 0.30), (W("dipasang") + 0.35, BX + OW / 2 + 0.02)], 0)
kf(rotor, "rotation_euler", [(W("kipas") - 0.05, 0.0), (W("kipas") + 0.6, -6.0)], 0, "BEZIER")
kf(rotor, "rotation_euler", [(W("kipas") + 0.6, -6.0), (DUR, -6.0 - 22.0 * (DUR - W("kipas") - 0.6))], 0, "LINEAR")
tampil(kipas.children_recursive + [kipas], [(W("dipasang") - 0.2, DUR + 1)])

# kabut dingin di atas kotak
kb_kotak = kotak("kabut_kotak", (OW - 0.08, OD - 0.08, 0.22), (BX, BY, TOP - 0.02), kabut("kabut_kotak", skala=9.0), 0)
mk = kb_kotak.data.materials[0]
mapk = mk.node_tree.nodes["Map"].inputs["Location"]
kf(mapk, "default_value", [(0, (0, 0, 0)), (DUR, (0.4, 0.2, -6.0))], interp="LINEAR")
dk = nilai(mk, "Dens")
kf(dk, "default_value", [(W("kipas"), 0.0), (W("kulkas") - 0.3, 7.0), (6.3, 7.0), (6.6, 0.0),
                          (W("gas") - 0.1, 0.0), (W("gas") + 0.5, 6.0), (W("berhenti"), 6.0), (W("berhenti") + 0.5, 0.0),
                          (W("gas", 3) - 0.2, 0.0), (W("gas", 3) + 0.3, 0.0), (W("dingin", 7) + 0.4, 8.0), (58.7, 8.0), (58.8, 0.0)])

# termometer
termo = [tabung("termo_kaca", 0.0075, 0.26, (0.19, 0.47, IZ0 + 0.13), M["kaca"]),
         bola("termo_bola", 0.011, (0.19, 0.47, IZ0 + 0.012), M["merah"], 24)]
kolom = tabung("termo_kolom", 0.0035, 0.24, (0.19, 0.47, IZ0 + 0.012), M["merah"])
kolom.data.transform(__import__("mathutils").Matrix.Translation((0, 0, 0.12)))
termo.append(kolom)
for i in range(9):
    termo.append(kotak(f"termo_skala{i}", (0.008, 0.002, 0.0015), (0.181, 0.4635, IZ0 + 0.04 + i * 0.025), M["hitam"], 0))
kf(kolom, "scale", [(0, 0.25), (W("lama-lama"), 0.25), (W("anget") + 0.2, 0.55), (W("lagi", 0) + 0.2, 0.92)], 2)
tampil(termo, [(W("pasang") - 0.4, W("jadi", 1) - 0.12)])

# ------------------------------------------------------------ jalur pipa
def serpentin(x0, x1, zs, y):
    p = []
    for i, z in enumerate(zs):
        a, b = (x0, x1) if i % 2 == 0 else (x1, x0)
        p += [(a, y, z), (b, y, z)]
    return p
EV = bulat([(-0.20, 0.75, 1.17), (-0.20, 0.75, 1.10)] + serpentin(-0.20, 0.18, [1.10, 1.05, 1.00, 0.95, 0.90], 0.75)[1:] + [(0.225, 0.75, 0.90), (0.225, 0.75, 1.17), (0.33, 0.75, 1.17)], 0.024, 8)
HISAP = bulat([(0.33, 0.75, 1.17), (0.34, 0.75, 1.17), (0.34, 0.75, 0.88), (0.37, 0.84, 0.85), (0.44, 0.92, 0.85)], 0.04, 8)
BUANG_LANGSUNG = bulat([(0.52, 0.92, 1.03), (0.52, 0.92, 1.12), (0.40, 0.92, 1.22), (-0.10, 0.90, 1.24), (-0.20, 0.84, 1.22), (-0.20, 0.79, 1.19), (-0.20, 0.75, 1.17)], 0.05, 8)
BUANG = bulat([(0.52, 0.92, 1.03), (0.52, 0.92, 1.12), (0.36, 0.88, 1.16), (0.27, 0.835, 1.13), (0.22, 0.835, 1.10)], 0.04, 8)
KOND = bulat(serpentin(0.22, -0.22, [1.10, 1.04, 0.98, 0.92, 0.86], 0.835), 0.026, 8)
heliks = []
for i in range(121):
    u = i / 120
    a = u * 2 * pi * 6
    heliks.append((-0.40 + 0.022 * cos(a), 0.905 + 0.022 * sin(a), 0.90 + 0.16 * u))
CAIR = bulat([(-0.22, 0.835, 0.86), (-0.30, 0.85, 0.86), (-0.378, 0.905, 0.88)], 0.03, 6) + heliks
KAPILER_KE_EVAP = bulat([heliks[-1], (-0.40, 0.88, 1.12), (-0.30, 0.84, 1.20), (-0.20, 0.80, 1.19), (-0.20, 0.75, 1.17)], 0.04, 8)
CAIR_PENUH = CAIR + KAPILER_KE_EVAP[1:]

R = 0.0075
p_evap = pipa("pipa_evap", EV, R, M["tembaga_evap"])
p_hisap = pipa("pipa_hisap", HISAP, R, M["tembaga_hisap"])
p_buang_l = pipa("pipa_buang_langsung", BUANG_LANGSUNG, R, M["tembaga_buang"])
p_buang = pipa("pipa_buang", BUANG, R, M["tembaga_buang"])
p_kond = pipa("pipa_kondensor", KOND, 0.0065, M["kondensor"])
p_cair = pipa("pipa_cair", bulat([(-0.22, 0.835, 0.86), (-0.30, 0.85, 0.86), (-0.378, 0.905, 0.88)], 0.03, 6), R, M["tembaga_cair"])
p_kap = pipa("pipa_kapiler", heliks + KAPILER_KE_EVAP[1:], 0.0028, M["tembaga_cair"])

# tumbuh
def tumbuh(cu_ob, a, b):
    kf(cu_ob.data, "bevel_factor_end", [(a, 0.0), (b, 1.0)], interp="LINEAR")
tumbuh(p_evap, W("pasang") + 0.1, W("dialiri") - 0.05)
tampil(p_evap, [(W("pasang") + 0.08, DUR + 1)])
t_komp = W("kompresor")
tumbuh(p_hisap, t_komp + 0.45, t_komp + 0.95)
tumbuh(p_buang_l, t_komp + 0.6, W("nyedot") + 0.2)
tampil(p_hisap, [(t_komp + 0.4, DUR + 1)])
tampil(p_buang_l, [(t_komp + 0.55, W("alirin") - 0.35)])
tumbuh(p_buang, W("alirin") - 0.2, W("alirin") + 0.25)
tumbuh(p_kond, W("pipa", 3) - 0.1, W("kotaknya", 1) + 0.35)
tampil([p_buang, p_kond], [(W("alirin") - 0.35, DUR + 1)])
tumbuh(p_cair, W("alirin") - 0.3, W("alirin") - 0.25)
tampil(p_cair, [(W("alirin") - 0.35, DUR + 1)])
t_kap = W("lewatin")
tumbuh(p_kap, t_kap + 0.45, W("banget", 1) + 0.05)
tampil(p_kap, [(t_kap + 0.4, DUR + 1)])
# sirip kondensor
sirip = []
for i in range(16):
    x = -0.225 + i * 0.03
    s = kotak(f"sirip{i}", (0.0025, 0.0025, 0.28), (x, 0.846, 0.835), M["baja"], 0)
    s.data.transform(__import__("mathutils").Matrix.Translation((0, 0, 0.14)))
    t0 = W("belakang") + i * 0.05
    kf(s, "scale", [(t0, 0.0), (t0 + 0.25, 1.0)], 2)
    tampil(s, [(t0 - 0.01, DUR + 1)])
    sirip.append(s)

# panas / beku pada bahan
kf(nilai(M["tembaga_evap"], "Frost"), "default_value", [(0, 0), (W("berubah") + 0.5, 0), (W("banget") + 0.3, 1.0), (W("habis") + 0.6, 1.0), (W("berhenti") + 0.5, 0.0),
                                                     (W("muter") - 0.9, 0.0), (W("terus-menerus") + 0.6, 0.75), (W("alirin") - 0.4, 0.75), (W("alirin") - 0.35, 0.0),
                                                     (W("jadi", 8) - 0.3, 0.0), (W("dingin", 7) + 0.6, 1.0), (DUR, 1.0)])
kf(nilai(M["tembaga_buang"], "Heat"), "default_value", [(0, 0), (W("ditekan") + 0.2, 0.0), (W("panas") + 0.3, 1.0), (W("alirin"), 1.0), (W("kebuang") + 0.6, 0.25), (DUR, 0.25)])
kf(nilai(M["kondensor"], "Heat"), "default_value", [(0, 0), (W("panasnya") - 0.1, 0.0), (W("panasnya") + 0.3, 0.35), (W("cair", 2) + 0.2, 0.05), (DUR, 0.05)])

# garis aliran (selubung bercahaya di atas pipa)
BIRU, ES_BIRU, MERAH, JINGGA = (0.15, 0.55, 1.0), (0.4, 0.85, 1.0), (1.0, 0.12, 0.03), (1.0, 0.45, 0.05)
def selubung(nama, pts, r, warna, n_per_m=9.0, laju=0.22):
    m = aliran("aliran_" + nama, warna, max(2, int(panjang(pts) * n_per_m)))
    o = tabung_jalur("aliran_" + nama, pts, r, m)
    o.visible_shadow = False
    n = max(2, int(panjang(pts) * n_per_m))
    kf(nilai(m, "Phase"), "default_value", [(0, 0.0), (DUR, -laju * n / panjang(pts) * DUR)], interp="LINEAR")
    return o, m
a_evap, m_evap = selubung("evap", EV, R * 1.3, BIRU)
a_hisap, m_hisap = selubung("hisap", HISAP, R * 1.3, ES_BIRU)
a_buang_l, m_buang_l = selubung("buang_l", BUANG_LANGSUNG, R * 1.3, ES_BIRU)
a_buang, m_buang = selubung("buang", BUANG, R * 1.3, MERAH)
a_kond, m_kond = selubung("kond", KOND, 0.0065 * 1.7, MERAH)
a_cair, m_cair = selubung("cair", CAIR_PENUH, 0.0035 * 1.9, JINGGA, 14.0)
a_selang = None

def kuat(m, pts):
    kf(nilai(m, "Strength"), "default_value", pts)
def warna(m, pts):
    kf(m.node_tree.nodes["Warna"].outputs[0], "default_value", [(t, (*c, 1)) for t, c in pts])

kuat(m_evap, [(0, 0), (W("dialiri") - 0.05, 0), (W("dialiri") + 0.3, 1.0), (W("berhenti") - 0.1, 1.0), (W("berhenti") + 0.4, 0.0),
              (W("nyedot") - 0.1, 0.0), (W("nyedot") + 0.3, 1.0), (DUR, 1.0)])
warna(m_evap, [(0, BIRU), (W("ikut") - 0.1, BIRU), (W("anget") + 0.3, JINGGA), (W("jadi", 1), JINGGA), (W("jadi", 1) + 0.05, ES_BIRU), (DUR, ES_BIRU)])
kuat(m_hisap, [(0, 0), (W("nyedot") - 0.1, 0), (W("nyedot") + 0.3, 1.0), (DUR, 1.0)])
kuat(m_buang_l, [(0, 0), (W("nyedot") + 0.1, 0), (W("nekan") + 0.3, 1.0), (DUR, 1.0)])
warna(m_buang_l, [(0, ES_BIRU), (W("ditekan") - 0.1, ES_BIRU), (W("panas") + 0.2, MERAH), (DUR, MERAH)])
kuat(m_buang, [(0, 0), (W("panasnya") - 0.2, 0), (W("panasnya") + 0.2, 1.0), (DUR, 1.0)])
kuat(m_kond, [(0, 0), (W("panasnya") - 0.2, 0), (W("panasnya") + 0.2, 1.0), (DUR, 1.0)])
warna(m_kond, [(0, MERAH), (W("gasnya", 1) - 0.1, MERAH), (W("cair", 2) + 0.1, JINGGA), (DUR, JINGGA)])
kuat(m_cair, [(0, 0), (W("banget", 1) - 0.3, 0), (W("banget", 1) + 0.2, 1.0), (DUR, 1.0)])
# semua aliran berhenti saat termostat mematikan kompresor
T_MATI = W("mati") + 0.15
for m in (m_evap, m_hisap, m_buang, m_kond, m_cair):
    kuat(m, [(T_MATI, 1.0), (T_MATI + 0.5, 0.0)])
tampil(a_evap, [(W("dialiri") - 0.1, W("berhenti") + 0.5), (W("nyedot") - 0.2, W("selamat") - 0.1)])
tampil(a_hisap, [(W("nyedot") - 0.2, W("selamat") - 0.1)])
tampil(a_buang_l, [(W("nyedot"), W("alirin") - 0.35)])
tampil([a_buang, a_kond], [(W("panasnya") - 0.25, W("selamat") - 0.1)])
tampil(a_cair, [(W("banget", 1) - 0.35, W("selamat") - 0.1)])

# kompresor
komp = empty("komp_akar", (0.52, 0.92, TB))
kp = [tabung("komp_badan", 0.085, 0.14, (0.52, 0.92, TB + 0.03 + 0.07), M["hitam"]),
      bola("komp_kubah", 0.085, (0.52, 0.92, TB + 0.17), M["hitam"], 48, scale=(1, 1, 0.55)),
      kotak("komp_dudukan", (0.22, 0.16, 0.012), (0.52, 0.92, TB + 0.006), M["baja"], 0.003)]
for dx, dy in ((-0.08, -0.06), (0.08, -0.06), (-0.08, 0.06), (0.08, 0.06)):
    kp.append(tabung(f"komp_kaki{dx}{dy}", 0.014, 0.02, (0.52 + dx, 0.92 + dy, TB + 0.022), M["karet"]))
kp.append(kotak("komp_kotak_listrik", (0.05, 0.03, 0.06), (0.60, 0.86, TB + 0.10), M["hitam"], 0.004))
kp.append(teks("komp_label", "220V", 0.016, (0.52, 0.833, TB + 0.10), M["kuning"], font=FONT))
kp.append(tabung("komp_stub", 0.009, 0.05, (0.52, 0.92, TB + 0.235), M["tembaga_buang"]))
for o in kp:
    anak(o, komp)
kf(komp, "location", [(t_komp - 0.15, TB + 0.35), (t_komp + 0.12, TB), (t_komp + 0.2, TB + 0.012), (t_komp + 0.28, TB)], 2)
tampil(komp.children_recursive, [(t_komp - 0.2, DUR + 1)])

# tabung refrigerant
TBG = (-0.62, 0.45)
tbg = empty("tabung_akar", (*TBG, TB))
tb_o = [tabung("tabung_badan", 0.07, 0.20, (*TBG, TB + 0.12), M["tabung"]),
        bola("tabung_kubah", 0.07, (*TBG, TB + 0.22), M["tabung"], 48, scale=(1, 1, 0.45)),
        bola("tabung_dasar", 0.07, (*TBG, TB + 0.02), M["tabung"], 48, scale=(1, 1, 0.3)),
        tabung("tabung_cincin", 0.072, 0.03, (*TBG, TB + 0.015), M["tabung"]),
        tabung("tabung_katup", 0.013, 0.05, (*TBG, TB + 0.27), M["krom"]),
        tabung("tabung_roda", 0.03, 0.012, (*TBG, TB + 0.295), M["merah"])]
lbl = tabung("tabung_label", 0.0705, 0.11, (*TBG, TB + 0.12), M["label_biru"], seg=48, cap=False)
tb_o.append(lbl)
txt = teks("tabung_teks", "REFRIGERANT", 0.016, (TBG[0], TBG[1] - 0.0712, TB + 0.13), M["teks_gelap"], font=FONT)
txt2 = teks("tabung_teks2", "R-600a", 0.03, (TBG[0], TBG[1] - 0.0712, TB + 0.095), M["teks_gelap"], font=FONT)
for t_ in (txt, txt2):
    try:
        sd = t_.modifiers.new("lengkung", "SIMPLE_DEFORM"); sd.deform_method = "BEND"; sd.deform_axis = "Y"
        t_.data.size = t_.data.size * 0.85
        bpy.context.view_layer.update()
        w_ = t_.dimensions.x
        sd.angle = -w_ / 0.0712
    except Exception as e:
        print("lengkung", e)
tb_o += [txt, txt2]
for o in tb_o:
    anak(o, tbg)
t_cair = W("cairan")
kf(tbg, "location", [(t_cair - 0.3, TB + 0.45), (t_cair, TB), (t_cair + 0.08, TB + 0.015), (t_cair + 0.16, TB)], 2)
kf(nilai(M["tabung"], "Frost"), "default_value", [(0, 0), (t_cair + 0.3, 0.0), (W("sendiri") + 0.4, 0.55), (W("habis"), 0.55), (W("berhenti") + 0.3, 0.1), (DUR, 0.1)])
T_KOMP_GANTI = t_komp - 0.3
tampil(tbg.children_recursive, [(t_cair - 0.35, T_KOMP_GANTI)])
# kabut di sekitar tabung
kb_tbg = tabung("kabut_tabung", 0.13, 0.32, (*TBG, TB + 0.14), kabut("kabut_tabung", skala=12.0), seg=24)
kf(kb_tbg.data.materials[0].node_tree.nodes["Map"].inputs["Location"], "default_value", [(0, (0, 0, 0)), (DUR, (0, 0, -9))], interp="LINEAR")
kf(nilai(kb_tbg.data.materials[0], "Dens"), "default_value", [(t_cair, 0), (W("sendiri"), 5.0), (W("habis"), 5.0), (W("berhenti"), 0.0)])
tampil(kb_tbg, [(t_cair, W("berhenti") + 0.1)])
# selang dari tabung ke pipa
SELANG = bulat([(TBG[0] + 0.012, TBG[1], TB + 0.285), (TBG[0] + 0.05, TBG[1], TB + 0.30), (-0.48, 0.55, 1.20), (-0.36, 0.66, 1.26), (-0.22, 0.74, 1.22), (-0.20, 0.75, 1.17)], 0.05, 8)
selang = pipa("selang", SELANG, 0.0055, M["karet"])
t_sm = W("disemprotin")
tumbuh(selang, t_sm - 0.2, t_sm + 0.6)
tampil(selang, [(t_sm - 0.25, T_KOMP_GANTI)])

# meteran (gauge)
def meteran(nama, pos, cincin_warna):
    root = empty(nama, pos)
    o = [tabung(nama + "_badan", 0.046, 0.025, pos, M[cincin_warna], rot=(radians(90), 0, 0), bev=0.003),
         tabung(nama + "_muka", 0.039, 0.026, (pos[0], pos[1] - 0.0012, pos[2]), M["plastik"], rot=(radians(90), 0, 0))]
    for i in range(11):
        a = radians(-135 + 27 * i)
        mat = M["hijau"] if i < 6 else (M["kuning"] if i < 8 else M["merah"])
        o.append(kotak(f"{nama}_tik{i}", (0.0025, 0.001, 0.008), (pos[0] + 0.031 * sin(a), pos[1] - 0.0145, pos[2] + 0.031 * cos(a)), mat, 0, rot=(0, a, 0)))
    o.append(teks(nama + "_tulisan", "PSI", 0.008, (pos[0], pos[1] - 0.0142, pos[2] - 0.015), M["hitam"], font=FONT))
    piv = empty(nama + "_poros", (pos[0], pos[1] - 0.016, pos[2]))
    j = kotak(nama + "_jarum", (0.0022, 0.0012, 0.032), (pos[0], pos[1] - 0.016, pos[2] + 0.013), M["merah"], 0)
    anak(j, piv)
    o.append(tabung(nama + "_pusat", 0.004, 0.004, (pos[0], pos[1] - 0.017, pos[2]), M["hitam"], rot=(radians(90), 0, 0)))
    for x in o + [piv]:
        anak(x, root)
    return root, piv, o + [j]
def jarum(piv, pts):
    kf(piv, "rotation_euler", [(t, radians(-135 + 270 * v)) for t, v in pts], 1)
gA, pA, oA = meteran("meteranA", (TBG[0], TBG[1] - 0.06, TB + 0.33), "label_biru")
anak(gA, tbg)
tbg_pipa = tabung("meteranA_tangkai", 0.006, 0.05, (TBG[0], TBG[1] - 0.03, TB + 0.30), M["krom"], rot=(radians(60), 0, 0))
anak(tbg_pipa, tbg)
jarum(pA, [(0, 0.72), (W("habis") - 0.15, 0.70), (W("habis") + 0.35, 0.02), (W("habis") + 0.42, 0.05), (W("habis") + 0.5, 0.0)])
tampil(oA + [tbg_pipa], [(t_cair - 0.35, T_KOMP_GANTI)])
GB = (-0.34, 0.86, 1.25)
gB, pB, oB = meteran("meteranB", GB, "merah")
tB = tabung("meteranB_tangkai", 0.005, 1.25 - 0.85, (-0.34, 0.875, 0.85 + 0.2), M["tembaga_cair"])
t_tk = W("tekanannya")
jarum(pB, [(0, 0.3), (t_tk - 0.2, 0.35), (W("tinggi") + 0.1, 0.92)] + [(W("tinggi") + 0.15 + k * 0.08, 0.92 + (0.03 if k % 2 else -0.02)) for k in range(18)] +
      [(W("lewatin") + 1.2, 0.92), (W("situ") + 0.3, 0.55), (DUR, 0.55)])
kf(gB, "scale", [(t_tk - 0.35, (0, 0, 0)), (t_tk - 0.1, (1.1, 1.1, 1.1)), (t_tk, (1, 1, 1))], interp="BEZIER")
tampil(oB + [tB], [(t_tk - 0.36, DUR + 1)])

# ------------------------------------------------------------ tutup gabus lalu pintu
tutup = kotak("tutup_gabus", (OW + 0.02, OD + 0.02, 0.04), (BX, BY, TOP + 0.02 + 0.006), M["gabus"], 0.004)
tutup.rotation_euler = (radians(0.8), radians(-0.6), 0)
t_bc = W("bocor")
t_gt = W("ganti")
kf(tutup, "location", [(t_gt - 0.6, (BX, BY, TOP + 0.026)), (t_gt - 0.1, (BX - 0.15, BY - 0.05, TOP + 0.35)), (t_gt + 0.25, (BX - 0.8, BY - 0.3, TOP + 0.6))], interp="BEZIER")
tampil(tutup, [(W("tapi", 5) - 0.12, t_gt + 0.3)])
# kabut bocor di celah tutup
kb_bocor = kotak("kabut_bocor", (OW + 0.12, OD + 0.12, 0.24), (BX, BY, TOP - 0.06), kabut("kabut_bocor", skala=14.0), 0)
mb = kb_bocor.data.materials[0]
kf(mb.node_tree.nodes["Map"].inputs["Location"], "default_value", [(0, (0, 0, 0)), (DUR, (0, 0, 22))], interp="LINEAR")
kf(nilai(mb, "Dens"), "default_value", [(W("tapi", 5), 0.0), (t_bc, 12.0), (W("tutupnya", 1), 13.0), (W("magnetnya"), 5.0), (W("rapat") + 0.1, 0.0)])
tampil(kb_bocor, [(W("tapi", 5) - 0.12, W("rapat") + 0.2)])
# pintu putih berkaret magnet, engsel di tepi belakang atas
engsel = empty("pintu_engsel", (BX, BY + OD / 2, TOP))
pintu = [kotak("pintu", (OW + 0.02, OD + 0.02, 0.045), (BX, BY, TOP + 0.022 + 0.008), M["putih"], 0.008),
         kotak("pintu_pegangan", (0.22, 0.025, 0.02), (BX, BY - OD / 2 - 0.005, TOP + 0.035), M["krom"], 0.006)]
k = 0.014
for nm, sz, lc in (("karet_d", (OW - 0.01, k, 0.008), (BX, BY - OD / 2 + k / 2 + 0.003, TOP + 0.004)),
                   ("karet_b", (OW - 0.01, k, 0.008), (BX, BY + OD / 2 - k / 2 - 0.003, TOP + 0.004)),
                   ("karet_l", (k, OD - 0.01, 0.008), (BX - OW / 2 + k / 2 + 0.003, BY, TOP + 0.004)),
                   ("karet_r", (k, OD - 0.01, 0.008), (BX + OW / 2 - k / 2 - 0.003, BY, TOP + 0.004))):
    pintu.append(kotak("pintu_" + nm, sz, lc, M["karet_abu"], 0.003))
for o in pintu:
    anak(o, engsel)
t_pt = W("pintu")
kf(engsel, "rotation_euler", [(0, radians(-105)), (t_pt - 0.1, radians(-105)), (t_pt + 0.55, radians(-2.5)), (W("magnetnya") + 0.05, radians(-2.0)), (W("magnetnya") + 0.2, 0.0)], 0)
tampil(pintu, [(t_gt - 0.4, DUR + 1)])

# termostat di dinding depan
TS = (0.12, BY - OD / 2 - 0.004, 0.99)
ts_root = empty("termostat", TS)
t_o = [kotak("ts_pelat", (0.11, 0.008, 0.075), TS, M["plastik_abu"], 0.004)]
knob_piv = empty("ts_poros", (TS[0] - 0.02, TS[1] - 0.006, TS[2]))
kn = tabung("ts_knob", 0.022, 0.016, (TS[0] - 0.02, TS[1] - 0.012, TS[2]), M["hitam"], rot=(radians(90), 0, 0), bev=0.002)
kr = kotak("ts_tanda", (0.003, 0.004, 0.016), (TS[0] - 0.02, TS[1] - 0.021, TS[2] + 0.01), M["putih"], 0)
anak(kn, knob_piv); anak(kr, knob_piv)
for i in range(7):
    a = radians(-120 + 40 * i)
    t_o.append(kotak(f"ts_tik{i}", (0.002, 0.002, 0.006), (TS[0] - 0.02 + 0.03 * sin(a), TS[1] - 0.006, TS[2] + 0.03 * cos(a)), M["putih"], 0, rot=(0, a, 0)))
led_m = emisi("led", (1.0, 0.05, 0.02), 25.0)
led = bola("ts_led", 0.0045, (TS[0] + 0.032, TS[1] - 0.006, TS[2] + 0.012), led_m, 16)
t_o.append(teks("ts_teks", "TEMP", 0.009, (TS[0] + 0.032, TS[1] - 0.0045, TS[2] - 0.012), M["putih"], font=FONT))
t_o += [kn, kr, led, knob_piv]
for o in t_o:
    anak(o, ts_root)
t_th = W("thermostat")
kf(ts_root, "scale", [(t_th - 0.15, (0, 0, 0)), (t_th + 0.1, (1.15, 1.15, 1.15)), (t_th + 0.2, (1, 1, 1))], interp="BEZIER")
kf(knob_piv, "rotation_euler", [(t_th + 0.3, radians(-90)), (W("biar", 2) + 0.2, radians(60))], 1)
kf(led_m.node_tree.nodes["Emission"].inputs[0], "default_value", [(T_MATI - 0.05, (1.0, 0.05, 0.02, 1)), (T_MATI + 0.05, (0.05, 1.0, 0.15, 1))], interp="CONSTANT")
tampil(t_o, [(t_th - 0.2, DUR + 1)])

# lampu biru di dalam kotak (untuk shot potongan)
ld = bpy.data.lights.new("lampu_dalam", "POINT"); ld.energy = 6.0; ld.color = (0.6, 0.8, 1.0); ld.shadow_soft_size = 0.05
lo = bpy.data.objects.new("lampu_dalam", ld); lo.location = (0.0, 0.52, 1.10); sc.collection.objects.link(lo)
T_BEKU0, T_BEKU1 = W("tapi", 6) - 0.1, W("jadi", 10) - 0.1
tampil([lo], [(T_BEKU0, T_BEKU1)])
tampil(dinding_depan, [(-5, T_BEKU0), (T_BEKU1, DUR + 1)])
# botol membeku
for mname in ("kaca_hijau", "kaca_coklat"):
    pass
kf(nilai(M["kaleng"], "Frost"), "default_value", [(0, 0), (W("nyala") , 0.0), (W("beku") + 0.3, 1.0), (DUR, 1.0)])
kristal = []
for i in range(60):
    x, y = random.uniform(IX0 + 0.01, IX1 - 0.01), random.uniform(IY0 + 0.02, IY1 - 0.01)
    z = IZ0 + random.uniform(0.0, 0.04)
    c = tabung(f"kristal{i}", 0.006, 0.04, (x, y, z), M["es"], seg=6, r2=0.0)
    c.rotation_euler = (random.uniform(-0.7, 0.7), random.uniform(-0.7, 0.7), 0)
    t0 = W("isinya") + random.uniform(0, 0.8)
    kf(c, "scale", [(t0, (0.1, 0.1, 0.0)), (t0 + 0.5, (1, 1, random.uniform(0.6, 1.6)))], interp="BEZIER")
    tampil(c, [(t0 - 0.01, DUR + 1)])
    kristal.append(c)
# lapisan es pada botol: kulit tipis yang tumbuh, bening di luar bercak es
def lapisan_es(nama):
    m, nt, out = lib._m(nama)
    m.surface_render_method = "DITHERED"
    f = N(nt, "ShaderNodeBsdfPrincipled", Roughness=0.6)
    f.inputs["Base Color"].default_value = (0.88, 0.94, 1.0, 1)
    f.inputs["Subsurface Weight"].default_value = 0.3
    tc = N(nt, "ShaderNodeTexCoord")
    vo = N(nt, "ShaderNodeTexVoronoi", Scale=400.0); L(nt, tc.outputs["Object"], vo.inputs["Vector"])
    fb = N(nt, "ShaderNodeBump", Strength=0.6, Distance=0.002); L(nt, vo.outputs["Distance"], fb.inputs["Height"]); L(nt, fb.outputs[0], f.inputs["Normal"])
    fr = N(nt, "ShaderNodeValue", name="Frost", label="Frost"); fr.outputs[0].default_value = 0
    nz = N(nt, "ShaderNodeTexNoise", Scale=30.0, Detail=6.0); L(nt, tc.outputs["Object"], nz.inputs["Vector"])
    a = N(nt, "ShaderNodeMath", operation="MULTIPLY_ADD"); L(nt, fr.outputs[0], a.inputs[0]); a.inputs[1].default_value = -1.25; a.inputs[2].default_value = 1.02
    b = N(nt, "ShaderNodeMath", operation="ADD"); L(nt, a.outputs[0], b.inputs[0]); b.inputs[1].default_value = 0.12
    mr = N(nt, "ShaderNodeMapRange"); L(nt, nz.outputs["Fac"], mr.inputs[0]); L(nt, a.outputs[0], mr.inputs["From Min"]); L(nt, b.outputs[0], mr.inputs["From Max"])
    tr = N(nt, "ShaderNodeBsdfTransparent")
    mx = N(nt, "ShaderNodeMixShader"); L(nt, mr.outputs[0], mx.inputs[0]); L(nt, tr.outputs[0], mx.inputs[1]); L(nt, f.outputs[0], mx.inputs[2])
    L(nt, mx.outputs[0], out.inputs[0])
    return m
for nm, (x, y) in (("botol1", (-0.13, 0.52)), ("botol2", (-0.03, 0.51)), ("kaleng", (0.08, 0.52))):
    mm = lapisan_es(nm + "_esbahan")
    h = 0.125 if nm == "kaleng" else 0.18
    kulit = tabung(nm + "_es", 0.036, h, (x, y, IZ0 + h / 2), mm, seg=32)
    kf(nilai(mm, "Frost"), "default_value", [(0, 0), (W("nyala"), 0.0), (W("beku") + 0.3, 1.0), (DUR, 1.0)])
    tampil(kulit, [(W("nyala") - 0.2, DUR + 1)])

t_sl = W("selamat")

# waktu dua shot penyemprotan refrigerant (dulu shot makro di dalam pipa; diganti tampilan dalam kotak)
t_mk_a, t_mk_c = W("pipa", 1) - 0.06, W("keluar") - 0.1

# ------------------------------------------------------------ uap panas kondensor
kb_panas = kotak("uap_panas", (0.55, 0.14, 0.5), (0, 0.9, 1.15), kabut("uap_panas", color=(1.0, 0.75, 0.5), emisi=(1.0, 0.35, 0.08), skala=7.0), 0)
mp_ = kb_panas.data.materials[0]
kf(mp_.node_tree.nodes["Map"].inputs["Location"], "default_value", [(0, (0, 0, 0)), (DUR, (0, 0, -30))], interp="LINEAR")
kf(nilai(mp_, "Dens"), "default_value", [(W("panasnya") - 0.1, 0.0), (W("kebuang") + 0.2, 2.5), (W("cair", 2) + 0.3, 1.0), (W("tapi", 4), 0.0)])
tampil(kb_panas, [(W("panasnya") - 0.15, W("tapi", 4) + 0.1)])
kb_buang = kotak("uap_buang", (0.18, 0.12, 0.22), (0.47, 0.91, 1.25), kabut("uap_buang", color=(1.0, 0.7, 0.5), emisi=(1.0, 0.3, 0.05), skala=9.0), 0)
mpb = kb_buang.data.materials[0]
kf(mpb.node_tree.nodes["Map"].inputs["Location"], "default_value", [(0, (0, 0, 0)), (DUR, (0, 0, -30))], interp="LINEAR")
kf(nilai(mpb, "Dens"), "default_value", [(W("panas") - 0.2, 0.0), (W("panas") + 0.4, 2.5), (W("alirin") - 0.35, 2.5), (W("alirin") - 0.3, 0.0)])
tampil(kb_buang, [(W("panas") - 0.25, W("alirin") - 0.3)])

# ------------------------------------------------------------ cahaya
sun = bpy.data.lights.new("matahari", "SUN"); sun.energy = 9.0; sun.angle = radians(0.8); sun.color = (1.0, 0.8, 0.55)
so_ = bpy.data.objects.new("matahari", sun); sc.collection.objects.link(so_)
def arah_sun(az, el):
    d = Vector((sin(radians(az)) * cos(radians(el)), -cos(radians(az)) * cos(radians(el)), -sin(radians(el))))
    return d.to_track_quat("-Z", "Y").to_euler()
so_.rotation_euler = arah_sun(38, 27)
_pref = lib._pref
t_jam0, t_jam1 = W("tapi") - 0.1, W("esnya") - 0.15
for t, az, el, en, col in ((t_jam0, 38, 27, 7.0, (1.0, 0.8, 0.55)), (t_jam1, 20, 16, 6.0, (1.0, 0.55, 0.25))):
    so_.rotation_euler = arah_sun(az, el); sun.energy = en; sun.color = col
    so_.keyframe_insert("rotation_euler", frame=F(t)); sun.keyframe_insert("energy", frame=F(t)); sun.keyframe_insert("color", frame=F(t))
kf(jam_m, "rotation_euler", [(t_jam0, 0.0), (t_jam1, radians(360 * 3))], 1)
kf(jam_j, "rotation_euler", [(t_jam0, radians(300)), (t_jam1, radians(300 + 90))], 1)

def area(nama, loc, target, energi, ukuran, warna, spread=180):
    l = bpy.data.lights.new(nama, "AREA"); l.energy = energi; l.size = ukuran; l.color = warna; l.shape = "DISK"; l.spread = radians(spread)
    o = bpy.data.objects.new(nama, l); o.location = loc; sc.collection.objects.link(o)
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    return o
area("kunci", (-0.9, -0.7, 2.0), (0, 0.6, 1.0), 26, 0.6, (1.0, 0.8, 0.58), 24)
area("isi", (1.4, -1.0, 1.4), (0.2, 0.6, 1.0), 2.5, 1.6, (0.5, 0.65, 1.0))
area("tepi", (0.35, 1.38, 1.22), (0, 0.6, 1.0), 70, 0.3, (0.7, 0.85, 1.0), 40)
_tp = bpy.data.lights["tepi"]
kf(_tp, "energy", [(W("jadi", 5) - 0.15, 70.0), (W("jadi", 5) - 0.1, 12.0), (t_mk_c - 0.05, 12.0), (t_mk_c, 70.0)], interp="CONSTANT")
for _n, _v in (("tepi", 0.0), ("kunci", 0.25), ("isi", 0.0)):
    bpy.data.lights[_n].volume_factor = _v
bl = bpy.data.lights.new("bohlam", "POINT"); bl.energy = 14; bl.color = (1.0, 0.65, 0.35); bl.shadow_soft_size = 0.03
blo = bpy.data.objects.new("bohlam_l", bl); blo.location = (0.1, 0.55, 2.05); sc.collection.objects.link(blo)
# dunia
wd = bpy.data.worlds.new("dunia"); sc.world = wd; wd.use_nodes = True
wn = wd.node_tree; bg = wn.nodes["Background"]; bg.inputs[0].default_value = (0.006, 0.007, 0.01, 1); bg.inputs[1].default_value = 1.0
# kabut ruangan tipis untuk berkas cahaya jendela
ruang = kotak("kabut_ruang", (4.6, 3.8, 2.8), (-0.3, -0.2, 1.4), None, 0)
mr_, nt_, out_ = lib._m("kabut_ruang")
pv = nt_.nodes.new("ShaderNodeVolumeScatter"); pv.inputs["Density"].default_value = 0.014; pv.inputs["Anisotropy"].default_value = 0.55
nt_.links.new(pv.outputs[0], out_.inputs["Volume"])
ruang.data.materials.append(mr_)
ruang.visible_shadow = False

# ------------------------------------------------------------ kamera
cam_d = bpy.data.cameras.new("kamera"); cam = bpy.data.objects.new("kamera", cam_d); sc.collection.objects.link(cam); sc.camera = cam
cam_d.sensor_fit = "VERTICAL"; cam_d.sensor_height = 24.0
cam_d.clip_start = 0.01; cam_d.clip_end = 60
tgt = empty("kamera_target")
c = cam.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
cam_d.dof.use_dof = True; cam_d.dof.focus_object = tgt; cam_d.dof.aperture_blades = 7

SH = []
def shot(t, p0, p1, q0, q1, lens=30, fs=4.0, lurus=False):
    SH.append((t, Vector(p0), Vector(p1), Vector(q0), Vector(q1), lens * 0.73, fs, lurus))
B = (BX, BY, 0.96)
shot(0.0, (-0.62, -0.42, 1.06), (-0.46, -0.20, 1.02), (0, 0.6, 0.98), (0, 0.6, 0.97), 30, 8)
shot(W("terus") - 0.15, (0.06, 0.20, 1.78), (0.0, 0.32, 1.66), (0, 0.62, 0.92), (0, 0.62, 0.92), 28, 8)
shot(W("dipasang") - 0.12, (1.05, 0.00, 1.25), (0.95, 0.06, 1.22), (0.20, 0.58, 1.0), (0.22, 0.58, 1.0), 30, 8)
shot(W("kamu", 1) - 0.12, (-0.75, -0.62, 1.30), (-0.32, -0.80, 1.24), (0, 0.6, 1.02), (0.05, 0.6, 1.0), 30, 8)
shot(W("tapi") - 0.1, (0.30, -1.05, 0.98), (0.24, -0.95, 1.02), (0.25, 0.9, 1.42), (0.22, 0.9, 1.44), 24, 8)
shot(W("esnya") - 0.12, (0.0, 0.40, 1.66), (0.0, 0.44, 1.54), (0, 0.62, 0.9), (0, 0.62, 0.9), 30, 8)
shot(W("airnya") - 0.1, (0.50, -0.22, 1.32), (0.42, -0.16, 1.28), (0.0, 0.40, 0.79), (0.0, 0.38, 0.79), 28, 8)
shot(W("jadi") - 0.1, (0.0, -0.10, 1.58), (0.08, 0.02, 1.46), (0, 0.72, 0.98), (0, 0.72, 0.98), 28, 8)
shot(W("tapi", 1) - 0.1, (0.35, 0.25, 1.50), (0.30, 0.30, 1.46), (0, 0.68, 0.98), (0, 0.68, 0.98), 30, 8)
shot(W("kotaknya") - 0.1, (0.40, 0.15, 1.40), (0.36, 0.20, 1.36), (0.15, 0.50, 1.0), (0.15, 0.50, 1.01), 34, 8)
shot(W("jadi", 1) - 0.1, (-1.00, 0.02, 0.92), (-0.86, 0.10, 0.98), (-0.62, 0.45, 0.98), (-0.62, 0.45, 0.98), 30, 8)
shot(W("namanya") - 0.1, (-0.75, 0.00, 0.98), (-0.70, 0.05, 0.97), (-0.62, 0.45, 0.95), (-0.62, 0.45, 0.95), 34, 8)
shot(t_sm - 0.26, (-0.85, -0.35, 1.45), (-0.75, -0.30, 1.42), (-0.40, 0.55, 1.05), (-0.38, 0.56, 1.05), 28, 8)
shot(t_mk_a, (0.05, 0.25, 1.55), (0.0, 0.30, 1.50), (0, 0.72, 1.0), (0, 0.72, 1.0), 30, 8)
shot(W("gas") + 0.24, (-0.10, 0.28, 1.42), (-0.06, 0.32, 1.39), (0, 0.75, 1.0), (0.02, 0.75, 1.0), 24, 8)
shot(W("tapi", 2) - 0.14, (-0.78, 0.05, 1.18), (-0.74, 0.08, 1.16), (-0.62, 0.42, 1.05), (-0.62, 0.42, 1.05), 30, 8)
shot(W("dinginnya", 1) - 0.1, (-0.30, 0.20, 1.55), (-0.25, 0.25, 1.50), (0, 0.70, 1.0), (0, 0.70, 1.0), 28, 8)
shot(W("jadi", 4) - 0.1, (0.98, 0.25, 1.02), (0.86, 0.32, 1.02), (0.5, 0.9, 0.93), (0.5, 0.9, 0.93), 30, 8)
shot(W("refrigerannya", 1) - 0.25, (-0.55, -0.12, 1.50), (0.25, -0.30, 1.52), (0.08, 0.74, 1.0), (0.14, 0.74, 1.0), 26, 8)
shot(W("tapi", 3) - 0.1, (1.05, 0.40, 1.30), (0.98, 0.45, 1.28), (0.35, 0.88, 1.05), (0.35, 0.88, 1.05), 30, 8)
shot(W("jadi", 5) - 0.1, (0.75, 1.40, 1.45), (0.65, 1.42, 1.40), (0.05, 0.84, 0.98), (0.05, 0.84, 0.98), 28, 8)
shot(W("panasnya") - 0.1, (0.40, 1.42, 1.04), (0.28, 1.44, 1.10), (0, 0.84, 1.0), (0, 0.84, 1.02), 30, 8)
shot(W("tapi", 4) - 0.1, (-0.65, 0.35, 1.40), (-0.62, 0.38, 1.38), (-0.30, 0.84, 1.18), (-0.30, 0.84, 1.18), 30, 8)
shot(W("jadi", 7) - 0.1, (-0.70, 1.25, 1.10), (-0.66, 1.26, 1.08), (-0.40, 0.905, 0.98), (-0.40, 0.905, 0.99), 34, 8)
shot(t_mk_c, (-0.45, 0.30, 1.55), (-0.38, 0.33, 1.52), (-0.05, 0.72, 1.0), (-0.05, 0.72, 1.0), 28, 8)
shot(W("gas", 3) + 0.5, (-0.24, 0.02, 1.48), (-0.10, 0.0, 1.42), (0, 0.72, 0.98), (0, 0.72, 0.98), 30, 8)
shot(W("tapi", 5) - 0.1, (0.70, -0.10, 1.22), (0.62, -0.04, 1.20), (0.05, 0.50, 1.10), (0.04, 0.50, 1.10), 30, 8)
shot(W("jadi", 9) - 0.1, (-0.78, -0.48, 1.44), (-0.62, -0.54, 1.38), (0, 0.6, 1.10), (0, 0.6, 1.10), 30, 8)
shot(W("karet") - 0.12 - 0.3, (-0.55, -0.05, 1.22), (-0.50, 0.0, 1.20), (-0.05, 0.45, 1.15), (-0.05, 0.45, 1.15), 30, 8)
shot(T_BEKU0, (0.0, -0.28, 0.99), (0.05, -0.17, 0.98), (0, 0.6, 0.92), (0, 0.6, 0.92), 34, 8)
shot(T_BEKU1, (0.40, -0.25, 1.12), (0.36, -0.20, 1.10), (0.10, 0.40, 1.0), (0.10, 0.40, 1.0), 34, 8)
shot(W("mati") - 0.1, (0.95, -0.25, 1.32), (0.82, -0.32, 1.30), (0.3, 0.75, 1.0), (0.3, 0.75, 1.0), 28, 8)
shot(t_sl - 0.12, (0.95, -0.70, 1.35), (0.55, -0.85, 1.30), (0.15, 0.65, 1.0), (0.12, 0.65, 1.0), 28, 8)
SH.sort(key=lambda s: s[0])

def ease(u):
    s = u * u * (3 - 2 * u)
    return u * 0.3 + s * 0.7
def ease_out(u):
    return 1 - (1 - u) ** 2.2
GUNCANG = [(0.30, 0.006), (t_komp + 0.13, 0.005), (t_cair + 0.02, 0.003), (t_pt + 0.55, 0.004), (W("magnetnya") + 0.2, 0.002)]
def sampel(t):
    i = max(k for k in range(len(SH)) if SH[k][0] <= t + 1e-6)
    s = SH[i]; t1 = SH[i + 1][0] if i + 1 < len(SH) else DUR
    u = min(1, max(0, (t - s[0]) / max(0.01, t1 - s[0])))
    e = ease_out(u) if s[7] else ease(u)
    p = s[1].lerp(s[2], e); q = s[3].lerp(s[4], e)
    d = (q - p).length
    # gerak tangan halus
    h = Vector((sin(t * 1.3) * 0.6 + sin(t * 2.9) * 0.3, sin(t * 1.7 + 1) * 0.5, sin(t * 2.1 + 2) * 0.4)) * 0.0022 * d
    g = 0
    for tg, a in GUNCANG:
        if 0 <= t - tg < 0.5:
            g += a * math.exp(-(t - tg) * 9)
    sh = Vector((sin(t * 71), sin(t * 83 + 1), sin(t * 67 + 2))) * g
    return p + h + sh, q + h * 0.5 + sh, s[5], s[6], i

def tulis_kurva(idb, path, idx, frames, values, constant_frames):
    idb.keyframe_insert(path, index=idx, frame=0)
    ad = idb.animation_data
    act = ad.action
    try:
        fcs = act.fcurves
    except AttributeError:
        from bpy_extras import anim_utils
        fcs = anim_utils.action_get_channelbag_for_slot(act, ad.action_slot).fcurves
    fc = fcs.find(path, index=max(idx, 0))
    fc.keyframe_points.clear()
    fc.keyframe_points.add(len(frames))
    for kp, f, v in zip(fc.keyframe_points, frames, values):
        kp.co = (f, v); kp.interpolation = "CONSTANT" if f in constant_frames else "LINEAR"
    fc.update()

frames, P, Q, LN, FS = [], [], [], [], []
cut_frames = set()
prev_i = None
for f in range(NF + 1):
    t = f / FPS
    p, q, ln, fs, i = sampel(t)
    if prev_i is not None and i != prev_i:
        # kunci tambahan setengah frame sebelum potongan, supaya motion blur tidak menyeret potongan
        frames.append(f - 0.45); P.append(p); Q.append(q); LN.append(ln); FS.append(fs)
        cut_frames.add(f - 1)
    frames.append(float(f)); P.append(p); Q.append(q); LN.append(ln); FS.append(fs)
    prev_i = i
order = sorted(range(len(frames)), key=lambda k: frames[k])
frames = [frames[k] for k in order]; P = [P[k] for k in order]; Q = [Q[k] for k in order]; LN = [LN[k] for k in order]; FS = [FS[k] for k in order]
cf = set(float(x) for x in cut_frames)
for a in range(3):
    tulis_kurva(cam, "location", a, frames, [p[a] for p in P], cf)
    tulis_kurva(tgt, "location", a, frames, [q[a] for q in Q], cf)
tulis_kurva(cam_d, "lens", -1, frames, LN, cf)
tulis_kurva(cam_d, "dof.aperture_fstop", -1, frames, FS, cf)
json.dump([[s[0]] for s in SH], open(os.path.join(os.path.dirname(OUT), "shots.json"), "w"))

# ------------------------------------------------------------ render
r = sc.render
r.engine = "BLENDER_EEVEE"
r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, 100
r.fps = FPS
sc.frame_start, sc.frame_end = 0, NF - 1
ee = sc.eevee
ee.taa_render_samples = 64
ee.use_raytracing = True
try:
    ee.ray_tracing_method = "SCREEN"
    ee.ray_tracing_options.resolution_scale = "2"
    ee.ray_tracing_options.use_denoise = True
except Exception as e:
    print("rt opt", e)
ee.use_shadows = True
ee.shadow_ray_count = 2
ee.shadow_step_count = 8
ee.use_fast_gi = True
ee.fast_gi_method = "GLOBAL_ILLUMINATION"
ee.use_volumetric_shadows = True
ee.volumetric_tile_size = "4"
ee.volumetric_samples = 64
ee.volumetric_end = 8.0
ee.volumetric_start = 0.02
r.use_motion_blur = True
r.motion_blur_shutter = 0.45
ee.motion_blur_steps = 1
for vt in ("AgX",):
    try:
        sc.view_settings.view_transform = vt
    except Exception as e:
        print("view", e)
for lk in ("AgX - Punchy", "Punchy", "AgX - Medium High Contrast"):
    try:
        sc.view_settings.look = lk; break
    except Exception:
        pass
sc.view_settings.exposure = -0.45
print("VIEW", sc.view_settings.view_transform, sc.view_settings.look)
r.image_settings.file_format = "JPEG"
r.image_settings.quality = 94
r.use_overwrite = False
r.use_placeholder = True
r.filepath = os.path.join(os.path.dirname(OUT), "frames", "#####")

# kompositor: bloom + sedikit dispersi lensa
try:
    tree = bpy.data.node_groups.new("komposit", "CompositorNodeTree")
    tree.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")
    rl = tree.nodes.new("CompositorNodeRLayers")
    gl = tree.nodes.new("CompositorNodeGlare")
    try:
        gl.inputs["Type"].default_value = "Bloom"
    except Exception:
        gl.glare_type = "BLOOM"
    for k, v in (("Threshold", 1.2), ("Strength", 0.35), ("Size", 0.6), ("Quality", "High")):
        try:
            gl.inputs[k].default_value = v
        except Exception as e:
            print("glare", k, e)
    ld_ = tree.nodes.new("CompositorNodeLensdist")
    try:
        ld_.inputs["Dispersion"].default_value = 0.012
    except Exception as e:
        print("lens", e)
    go = tree.nodes.new("NodeGroupOutput")
    tree.links.new(rl.outputs["Image"], gl.inputs["Image"])
    tree.links.new(gl.outputs[0], ld_.inputs["Image"])
    tree.links.new(ld_.outputs[0], go.inputs[0])
    sc.compositing_node_group = tree
    r.use_compositing = True
except Exception as e:
    print("KOMPOSITOR GAGAL", e)

bpy.ops.wm.save_as_mainfile(filepath=OUT)
print("TERSIMPAN", OUT, "frame", NF, "shot", len(SH))
