import json, re, sys
K = json.load(open(sys.argv[1], encoding="utf-8"))["kata"]
P = json.load(open(sys.argv[2], encoding="utf-8")).get("subtitle", {})
mk, mh, pos, uk = P.get("kata", 3), P.get("huruf", 19), P.get("posisi", .656), P.get("ukuran", 82)
G, c = [], []
for w in K:
    n = sum(len(q["t"]) + 1 for q in c)
    if c and (len(c) >= mk or n + len(w["t"]) > mh): G.append(c); c = []
    c.append(w)
    if re.search(r'[.,?!:;…]["”]?$', w["t"]): G.append(c); c = []
if c: G.append(c)
def ts(t):
    t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"
bersih = lambda s: re.sub(r'[.,:;!…"“”]', '', s).lower()
out = [f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: S,Poppins,{uk},&H00FFFFFF,&H00FFFFFF,&H66000000,&H80000000,-1,0,0,0,100,100,0,0,1,0,4,5,20,20,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"""]
for i, g in enumerate(G):
    a = g[0]["a"] - .04; b = min(g[-1]["b"] + .45, G[i + 1][0]["a"] - .04 if i + 1 < len(G) else 1e9)
    full = " ".join(bersih(w["t"]) for w in g)
    fs = uk if len(full) <= 19 else int(uk * 19 / len(full))
    for k, w in enumerate(g):
        s = max(a, w["a"] - .04); e = g[k + 1]["a"] - .04 if k + 1 < len(g) else b
        if e <= s: continue
        H, S0 = r"{\alpha&HFF&}", r"{\alpha&H00&}"
        txt = " ".join(bersih(q["t"]) if j <= k else H + bersih(q["t"]) + S0 for j, q in enumerate(g))
        tag = r"{\pos(540,%d)\blur0.6\fs%d}" % (int(pos * 1920), fs)
        out.append(f"Dialogue: 0,{ts(s)},{ts(e)},S,,0,0,0,,{tag}{txt}")
open(sys.argv[3], "w", encoding="utf-8").write("\n".join(out) + "\n")
print(len(G), "kelompok")
