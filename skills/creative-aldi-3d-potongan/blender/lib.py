# Pembantu umum: waktu kata, objek, bahan prosedural, animasi.
import bpy, bmesh, json, math, random
from math import radians, sin, cos, pi
from mathutils import Vector

FPS = 30
import os as _os
FONT_TTF = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "assets", "fonts", "Poppins-Bold.ttf")
KATA = []


def muat_kata(path):
    global KATA
    KATA = json.load(open(path, encoding="utf-8"))["kata"]


def _bersih(s):
    return "".join(c for c in s.lower() if c.isalnum() or c == "-")


def W(prefix, ke=0, akhir=False):
    """Detik awal (atau akhir) kata ke-`ke` yang diawali `prefix`."""
    n = 0
    for k in KATA:
        if _bersih(k["t"]).startswith(prefix):
            if n == ke:
                return k["b"] if akhir else k["a"]
            n += 1
    raise KeyError(prefix)


def F(t):
    return int(round(t * FPS))


# ---------------------------------------------------------------- objek
def _link(ob, col=None):
    (col or bpy.context.scene.collection).objects.link(ob)
    return ob


def obj_from_bm(name, bm, mat=None, smooth=False, angle=35, col=None):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    if smooth:
        me.shade_smooth()
        try:
            me.set_sharp_from_angle(angle=radians(angle))
        except Exception:
            pass
    ob = bpy.data.objects.new(name, me)
    if mat:
        me.materials.append(mat)
    return _link(ob, col)


def bevel(ob, w=0.004, seg=3):
    m = ob.modifiers.new("bevel", "BEVEL")
    m.width = w
    m.segments = seg
    m.limit_method = "ANGLE"
    m.harden_normals = False
    ob.data.shade_smooth()
    try:
        ob.data.set_sharp_from_angle(angle=radians(30))
    except Exception:
        pass
    return ob


def kotak(name, size, loc, mat=None, bev=0.004, rot=(0, 0, 0), col=None):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts:
        v.co.x *= size[0]; v.co.y *= size[1]; v.co.z *= size[2]
    ob = obj_from_bm(name, bm, mat, col=col)
    ob.location = loc
    ob.rotation_euler = rot
    if bev:
        bevel(ob, bev)
    return ob


def tabung(name, r, h, loc, mat=None, seg=48, r2=None, rot=(0, 0, 0), bev=0.0, col=None, cap=True):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=cap, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=h)
    ob = obj_from_bm(name, bm, mat, smooth=True, angle=40, col=col)
    ob.location = loc
    ob.rotation_euler = rot
    if bev:
        bevel(ob, bev)
    return ob


def bola(name, r, loc, mat=None, seg=32, col=None, scale=(1, 1, 1)):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=r)
    ob = obj_from_bm(name, bm, mat, smooth=True, angle=180, col=col)
    ob.location = loc
    ob.scale = scale
    return ob


def pipa(name, pts, r, mat=None, res=6, col=None, tutup=True):
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions = "3D"
    cu.bevel_depth = r
    cu.bevel_resolution = res
    cu.use_fill_caps = tutup
    cu.bevel_factor_mapping_start = "SPLINE"
    cu.bevel_factor_mapping_end = "SPLINE"
    sp = cu.splines.new("POLY")
    sp.points.add(len(pts) - 1)
    for p, q in zip(sp.points, pts):
        p.co = (q[0], q[1], q[2], 1)
    ob = bpy.data.objects.new(name, cu)
    if mat:
        cu.materials.append(mat)
    return _link(ob, col)


def tabung_jalur(name, pts, r, mat=None, k=10, col=None):
    """Mesh tabung sepanjang polyline dengan UV: U = posisi sepanjang jalur (0..1)."""
    P = [Vector(p) for p in pts]
    S = [0.0]
    for i in range(1, len(P)):
        S.append(S[-1] + (P[i] - P[i - 1]).length)
    tot = S[-1] or 1
    bm = bmesh.new()
    uv = bm.loops.layers.uv.new("UVMap")
    rings = []
    t_prev = (P[1] - P[0]).normalized()
    n = t_prev.orthogonal().normalized()
    for i, p in enumerate(P):
        if i == 0:
            t = (P[1] - P[0]).normalized()
        elif i == len(P) - 1:
            t = (P[-1] - P[-2]).normalized()
        else:
            t = ((P[i + 1] - P[i]).normalized() + (P[i] - P[i - 1]).normalized()).normalized()
        n = (n - t * n.dot(t))
        if n.length < 1e-6:
            n = t.orthogonal()
        n.normalize()
        b = t.cross(n)
        rings.append([bm.verts.new(p + (n * cos(2 * pi * j / k) + b * sin(2 * pi * j / k)) * r) for j in range(k)])
    for i in range(len(P) - 1):
        for j in range(k):
            j2 = (j + 1) % k
            f = bm.faces.new((rings[i][j], rings[i + 1][j], rings[i + 1][j2], rings[i][j2]))
            for lp, (ii, jj) in zip(f.loops, ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))):
                lp[uv].uv = (S[ii] / tot, jj / k)
    return obj_from_bm(name, bm, mat, smooth=True, angle=180, col=col)


def panjang(pts):
    return sum((Vector(pts[i + 1]) - Vector(pts[i])).length for i in range(len(pts) - 1))


def bulat(pts, rad=0.02, n=6):
    """Haluskan sudut polyline dengan busur kecil."""
    if len(pts) < 3:
        return pts
    out = [Vector(pts[0])]
    for i in range(1, len(pts) - 1):
        a, b, c = Vector(pts[i - 1]), Vector(pts[i]), Vector(pts[i + 1])
        d1, d2 = (a - b), (c - b)
        r = min(rad, d1.length * .45, d2.length * .45)
        p1, p2 = b + d1.normalized() * r, b + d2.normalized() * r
        for k in range(n + 1):
            u = k / n
            q = (1 - u) ** 2 * p1 + 2 * (1 - u) * u * b + u ** 2 * p2
            out.append(q)
    out.append(Vector(pts[-1]))
    return [tuple(v) for v in out]


def teks(name, body, size, loc, mat, rot=(radians(90), 0, 0), extrude=0.0, font=None, align="CENTER", col=None):
    cu = bpy.data.curves.new(name, "FONT")
    cu.body = body
    cu.size = size
    cu.extrude = extrude
    cu.align_x = align
    cu.align_y = "CENTER"
    if font:
        cu.font = font
    ob = bpy.data.objects.new(name, cu)
    cu.materials.append(mat)
    ob.location = loc
    ob.rotation_euler = rot
    return _link(ob, col)


def empty(name, loc=(0, 0, 0)):
    e = bpy.data.objects.new(name, None)
    e.location = loc
    return _link(e)


# ---------------------------------------------------------------- animasi
def _pref(interp):
    bpy.context.preferences.edit.keyframe_new_interpolation_type = interp


def kf(idb, path, pts, idx=-1, interp="BEZIER"):
    """pts: [(detik, nilai)]. idb bisa objek, node socket, dll."""
    _pref(interp)
    for t, v in pts:
        if idx >= 0:
            getattr(idb, path)[idx] = v
        else:
            setattr(idb, path, v)
        idb.keyframe_insert(path, index=idx, frame=F(t))
    _pref("BEZIER")


def tampil(ob, rentang):
    """rentang: [(detik_muncul, detik_hilang)] ; di luar rentang tersembunyi."""
    obs = ob if isinstance(ob, (list, tuple)) else [ob]
    for o in obs:
        _pref("CONSTANT")
        o.hide_render = True; o.hide_viewport = True
        o.keyframe_insert("hide_render", frame=-300); o.keyframe_insert("hide_viewport", frame=-300)
        for a, b in rentang:
            o.hide_render = False; o.hide_viewport = False
            o.keyframe_insert("hide_render", frame=F(a)); o.keyframe_insert("hide_viewport", frame=F(a))
            o.hide_render = True; o.hide_viewport = True
            o.keyframe_insert("hide_render", frame=F(b)); o.keyframe_insert("hide_viewport", frame=F(b))
        _pref("BEZIER")


def anak(child, parent):
    bpy.context.view_layer.update()
    child.parent = parent
    child.matrix_parent_inverse = parent.matrix_world.inverted()


# ---------------------------------------------------------------- bahan
def _m(name):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    return m, nt, out


def N(nt, kind, **inp):
    n = nt.nodes.new(kind)
    for k, v in inp.items():
        if k in n.inputs:
            n.inputs[k].default_value = v
        else:
            setattr(n, k, v)
    return n


def L(nt, a, b):
    nt.links.new(a, b)


def principled(name, color, rough=0.5, metal=0.0, **kw):
    m, nt, out = _m(name)
    p = N(nt, "ShaderNodeBsdfPrincipled")
    p.inputs["Base Color"].default_value = (*color, 1)
    p.inputs["Roughness"].default_value = rough
    p.inputs["Metallic"].default_value = metal
    for k, v in kw.items():
        p.inputs[k.replace("_", " ")].default_value = v
    L(nt, p.outputs[0], out.inputs[0])
    m.diffuse_color = (*color, 1)
    return m


def bsdf(m):
    return next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")


def _coord(nt, kind="Object", scale=(1, 1, 1), rot=(0, 0, 0)):
    tc = N(nt, "ShaderNodeTexCoord")
    mp = N(nt, "ShaderNodeMapping")
    mp.inputs["Scale"].default_value = scale
    mp.inputs["Rotation"].default_value = rot
    L(nt, tc.outputs[kind], mp.inputs["Vector"])
    return mp


def kayu(name="kayu", gelap=(0.16, 0.075, 0.03), terang=(0.45, 0.25, 0.11)):
    m, nt, out = _m(name)
    p = N(nt, "ShaderNodeBsdfPrincipled")
    mp = _coord(nt, scale=(1.0, 6.0, 6.0))
    nz = N(nt, "ShaderNodeTexNoise", Scale=3.0, Detail=6.0)
    L(nt, mp.outputs[0], nz.inputs["Vector"])
    wv = N(nt, "ShaderNodeTexWave", Scale=2.2, Distortion=9.0, Detail=4.0)
    wv.wave_type = "RINGS"
    L(nt, nz.outputs["Color"], wv.inputs["Vector"])
    cr = N(nt, "ShaderNodeValToRGB")
    cr.color_ramp.elements[0].color = (*gelap, 1)
    cr.color_ramp.elements[1].color = (*terang, 1)
    L(nt, wv.outputs["Fac"], cr.inputs[0])
    L(nt, cr.outputs[0], p.inputs["Base Color"])
    rr = N(nt, "ShaderNodeMapRange", **{"To Min": 0.32, "To Max": 0.55})
    L(nt, wv.outputs["Fac"], rr.inputs[0])
    L(nt, rr.outputs[0], p.inputs["Roughness"])
    bp = N(nt, "ShaderNodeBump", Strength=0.12, Distance=0.002)
    L(nt, wv.outputs["Fac"], bp.inputs["Height"])
    L(nt, bp.outputs[0], p.inputs["Normal"])
    p.inputs["Coat Weight"].default_value = 0.25
    p.inputs["Coat Roughness"].default_value = 0.15
    L(nt, p.outputs[0], out.inputs[0])
    return m


def gabus(name="gabus"):
    m, nt, out = _m(name)
    p = N(nt, "ShaderNodeBsdfPrincipled", Roughness=0.82)
    p.inputs["Base Color"].default_value = (0.92, 0.93, 0.92, 1)
    p.inputs["Subsurface Weight"].default_value = 0.25
    p.inputs["Subsurface Radius"].default_value = (0.02, 0.02, 0.02)
    p.inputs["Subsurface Scale"].default_value = 0.05
    mp = _coord(nt)
    vo = N(nt, "ShaderNodeTexVoronoi", Scale=260.0)
    vo.feature = "DISTANCE_TO_EDGE"
    L(nt, mp.outputs[0], vo.inputs["Vector"])
    nz = N(nt, "ShaderNodeTexNoise", Scale=40.0, Detail=3.0)
    L(nt, mp.outputs[0], nz.inputs["Vector"])
    mx = N(nt, "ShaderNodeMath", operation="MULTIPLY_ADD")
    L(nt, vo.outputs["Distance"], mx.inputs[0]); mx.inputs[1].default_value = 4.0
    L(nt, nz.outputs["Fac"], mx.inputs[2])
    bp = N(nt, "ShaderNodeBump", Strength=0.35, Distance=0.0015)
    L(nt, mx.outputs[0], bp.inputs["Height"])
    L(nt, bp.outputs[0], p.inputs["Normal"])
    cr = N(nt, "ShaderNodeValToRGB")
    cr.color_ramp.elements[0].color = (0.80, 0.81, 0.80, 1)
    cr.color_ramp.elements[1].color = (0.95, 0.95, 0.94, 1)
    L(nt, nz.outputs["Fac"], cr.inputs[0])
    L(nt, cr.outputs[0], p.inputs["Base Color"])
    L(nt, p.outputs[0], out.inputs[0])
    return m


def bening(name, color=(0.9, 0.97, 1.0), ior=1.31, rough=0.05, bump=0.25, bscale=25.0):
    m, nt, out = _m(name)
    p = N(nt, "ShaderNodeBsdfPrincipled", Roughness=rough, IOR=ior)
    p.inputs["Base Color"].default_value = (*color, 1)
    p.inputs["Transmission Weight"].default_value = 1.0
    mp = _coord(nt)
    nz = N(nt, "ShaderNodeTexNoise", Scale=bscale, Detail=4.0)
    L(nt, mp.outputs[0], nz.inputs["Vector"])
    bp = N(nt, "ShaderNodeBump", Strength=bump, Distance=0.002)
    L(nt, nz.outputs["Fac"], bp.inputs["Height"])
    L(nt, bp.outputs[0], p.inputs["Normal"])
    L(nt, p.outputs[0], out.inputs[0])
    m.diffuse_color = (*color, 0.3)
    for a in ("use_raytrace_refraction",):
        try: setattr(m, a, True)
        except Exception: pass
    return m


def logam_beku(name, color=(0.95, 0.56, 0.40), rough=0.22, metal=1.0, coat=0.0):
    """Logam/cat dengan dua nilai animasi: Frost (0..1) dan Heat (0..1)."""
    m, nt, out = _m(name)
    p = N(nt, "ShaderNodeBsdfPrincipled", Roughness=rough, Metallic=metal)
    p.inputs["Base Color"].default_value = (*color, 1)
    p.inputs["Coat Weight"].default_value = coat
    mp = _coord(nt, scale=(1, 1, 1))
    sc = N(nt, "ShaderNodeTexNoise", Scale=90.0, Detail=2.0)
    L(nt, mp.outputs[0], sc.inputs["Vector"])
    rr = N(nt, "ShaderNodeMapRange", **{"To Min": rough * 0.7, "To Max": rough * 1.6})
    L(nt, sc.outputs["Fac"], rr.inputs[0]); L(nt, rr.outputs[0], p.inputs["Roughness"])
    # panas
    heat = N(nt, "ShaderNodeValue", label="Heat", name="Heat"); heat.outputs[0].default_value = 0
    hm = N(nt, "ShaderNodeMath", operation="MULTIPLY"); L(nt, heat.outputs[0], hm.inputs[0]); hm.inputs[1].default_value = 9.0
    p.inputs["Emission Color"].default_value = (1.0, 0.28, 0.05, 1)
    L(nt, hm.outputs[0], p.inputs["Emission Strength"])
    # bunga es
    f = N(nt, "ShaderNodeBsdfPrincipled", Roughness=0.55)
    f.inputs["Base Color"].default_value = (0.86, 0.93, 1.0, 1)
    f.inputs["Subsurface Weight"].default_value = 0.3
    f.inputs["Subsurface Radius"].default_value = (0.01, 0.01, 0.015)
    f.inputs["Subsurface Scale"].default_value = 0.02
    f.inputs["Specular IOR Level"].default_value = 0.8
    vo = N(nt, "ShaderNodeTexVoronoi", Scale=420.0)
    L(nt, mp.outputs[0], vo.inputs["Vector"])
    fb = N(nt, "ShaderNodeBump", Strength=0.6, Distance=0.002)
    L(nt, vo.outputs["Distance"], fb.inputs["Height"]); L(nt, fb.outputs[0], f.inputs["Normal"])
    frost = N(nt, "ShaderNodeValue", label="Frost", name="Frost"); frost.outputs[0].default_value = 0
    nz = N(nt, "ShaderNodeTexNoise", Scale=28.0, Detail=6.0, Roughness=0.65)
    L(nt, mp.outputs[0], nz.inputs["Vector"])
    a = N(nt, "ShaderNodeMath", operation="MULTIPLY_ADD"); L(nt, frost.outputs[0], a.inputs[0]); a.inputs[1].default_value = -1.25; a.inputs[2].default_value = 1.02
    b = N(nt, "ShaderNodeMath", operation="ADD"); L(nt, a.outputs[0], b.inputs[0]); b.inputs[1].default_value = 0.12
    mr = N(nt, "ShaderNodeMapRange"); L(nt, nz.outputs["Fac"], mr.inputs[0]); L(nt, a.outputs[0], mr.inputs["From Min"]); L(nt, b.outputs[0], mr.inputs["From Max"])
    mix = N(nt, "ShaderNodeMixShader"); L(nt, mr.outputs[0], mix.inputs[0]); L(nt, p.outputs[0], mix.inputs[1]); L(nt, f.outputs[0], mix.inputs[2])
    L(nt, mix.outputs[0], out.inputs[0])
    m.diffuse_color = (*color, 1)
    return m


def nilai(m, nama):
    return m.node_tree.nodes[nama].outputs[0]


def aliran(name, color, n_garis, kuat=6.0):
    """Garis cahaya yang berjalan di sepanjang pipa (Generated X = sepanjang kurva)."""
    m, nt, out = _m(name)
    m.surface_render_method = "BLENDED"
    try:
        m.use_transparency_overlap = False
    except Exception:
        pass
    tc = N(nt, "ShaderNodeTexCoord")
    sep = N(nt, "ShaderNodeSeparateXYZ"); L(nt, tc.outputs["UV"], sep.inputs[0])
    ph = N(nt, "ShaderNodeValue", name="Phase", label="Phase"); ph.outputs[0].default_value = 0
    ad = N(nt, "ShaderNodeMath", operation="MULTIPLY_ADD"); L(nt, sep.outputs[0], ad.inputs[0]); ad.inputs[1].default_value = float(n_garis); L(nt, ph.outputs[0], ad.inputs[2])
    fr = N(nt, "ShaderNodeMath", operation="FRACT"); L(nt, ad.outputs[0], fr.inputs[0])
    # bentuk garis: naik tajam, ekor memudar
    mr = N(nt, "ShaderNodeMapRange", **{"From Min": 0.7, "From Max": 1.0}); L(nt, fr.outputs[0], mr.inputs[0])
    pw = N(nt, "ShaderNodeMath", operation="POWER"); L(nt, mr.outputs[0], pw.inputs[0]); pw.inputs[1].default_value = 2.0
    st = N(nt, "ShaderNodeValue", name="Strength", label="Strength"); st.outputs[0].default_value = 0.0
    mm = N(nt, "ShaderNodeMath", operation="MULTIPLY"); L(nt, pw.outputs[0], mm.inputs[0]); L(nt, st.outputs[0], mm.inputs[1])
    cl = N(nt, "ShaderNodeClamp"); L(nt, mm.outputs[0], cl.inputs[0])
    col = N(nt, "ShaderNodeRGB", name="Warna", label="Warna"); col.outputs[0].default_value = (*color, 1)
    em = N(nt, "ShaderNodeEmission"); L(nt, col.outputs[0], em.inputs[0]); em.inputs[1].default_value = kuat
    tr = N(nt, "ShaderNodeBsdfTransparent")
    mx = N(nt, "ShaderNodeMixShader"); L(nt, cl.outputs[0], mx.inputs[0]); L(nt, tr.outputs[0], mx.inputs[1]); L(nt, em.outputs[0], mx.inputs[2])
    L(nt, mx.outputs[0], out.inputs[0])
    return m


def kabut(name, color=(0.85, 0.93, 1.0), emisi=(0.4, 0.7, 1.0), skala=6.0, arah="Z"):
    """Volume kabut: Dens (0..), mapping Location dianimasikan untuk gerak."""
    m, nt, out = _m(name)
    tc = N(nt, "ShaderNodeTexCoord")
    mp = N(nt, "ShaderNodeMapping", name="Map")
    L(nt, tc.outputs["Object"], mp.inputs["Vector"])
    nz = N(nt, "ShaderNodeTexNoise", Scale=skala, Detail=5.0, Roughness=0.6, Distortion=0.6)
    L(nt, mp.outputs[0], nz.inputs["Vector"])
    cr = N(nt, "ShaderNodeMapRange", **{"From Min": 0.45, "From Max": 0.8})
    L(nt, nz.outputs["Fac"], cr.inputs[0])
    # memudar ke tepi bounding (Generated 0..1)
    gs = N(nt, "ShaderNodeSeparateXYZ"); L(nt, tc.outputs["Generated"], gs.inputs[0])
    tep = None
    for ax in (0, 1, 2):
        a = N(nt, "ShaderNodeMath", operation="SUBTRACT"); a.inputs[0].default_value = 0.5; L(nt, gs.outputs[ax], a.inputs[1])
        b = N(nt, "ShaderNodeMath", operation="ABSOLUTE"); L(nt, a.outputs[0], b.inputs[0])
        c = N(nt, "ShaderNodeMapRange", **{"From Min": 0.5, "From Max": 0.3}); L(nt, b.outputs[0], c.inputs[0])
        if tep is None:
            tep = c
        else:
            d = N(nt, "ShaderNodeMath", operation="MULTIPLY"); L(nt, tep.outputs[0], d.inputs[0]); L(nt, c.outputs[0], d.inputs[1]); tep = d
    dn = N(nt, "ShaderNodeValue", name="Dens", label="Dens"); dn.outputs[0].default_value = 0
    m1 = N(nt, "ShaderNodeMath", operation="MULTIPLY"); L(nt, cr.outputs[0], m1.inputs[0]); L(nt, tep.outputs[0], m1.inputs[1])
    m2 = N(nt, "ShaderNodeMath", operation="MULTIPLY"); L(nt, m1.outputs[0], m2.inputs[0]); L(nt, dn.outputs[0], m2.inputs[1])
    pv = N(nt, "ShaderNodeVolumePrincipled")
    pv.inputs["Color"].default_value = (*color, 1)
    pv.inputs["Emission Color"].default_value = (*emisi, 1)
    pv.inputs["Anisotropy"].default_value = 0.3
    L(nt, m2.outputs[0], pv.inputs["Density"])
    me = N(nt, "ShaderNodeMath", operation="MULTIPLY"); L(nt, m2.outputs[0], me.inputs[0]); me.inputs[1].default_value = 0.15
    L(nt, me.outputs[0], pv.inputs["Emission Strength"])
    L(nt, pv.outputs[0], out.inputs["Volume"])
    return m


def ubin(name, c1, c2, mortar, skala=1.0, brick_w=0.5, row_h=0.25, rough=0.12, coord_scale=(1, 1, 1), rot=(0, 0, 0), offset=0.5):
    m, nt, out = _m(name)
    p = N(nt, "ShaderNodeBsdfPrincipled")
    mp = _coord(nt, "Object", coord_scale, rot)
    br = N(nt, "ShaderNodeTexBrick", Scale=skala, **{"Mortar Size": 0.012, "Mortar Smooth": 0.3, "Brick Width": brick_w, "Row Height": row_h})
    br.inputs["Color1"].default_value = (*c1, 1); br.inputs["Color2"].default_value = (*c2, 1); br.inputs["Mortar"].default_value = (*mortar, 1)
    br.offset = offset
    L(nt, mp.outputs[0], br.inputs["Vector"])
    L(nt, br.outputs["Color"], p.inputs["Base Color"])
    rr = N(nt, "ShaderNodeMapRange", **{"To Min": rough, "To Max": 0.85}); L(nt, br.outputs["Fac"], rr.inputs[0]); L(nt, rr.outputs[0], p.inputs["Roughness"])
    bp = N(nt, "ShaderNodeBump", Strength=0.4, Distance=0.003, invert=True); L(nt, br.outputs["Fac"], bp.inputs["Height"]); L(nt, bp.outputs[0], p.inputs["Normal"])
    L(nt, p.outputs[0], out.inputs[0])
    return m


def plester(name="plester", color=(0.78, 0.72, 0.63)):
    m, nt, out = _m(name)
    p = N(nt, "ShaderNodeBsdfPrincipled", Roughness=0.9)
    p.inputs["Base Color"].default_value = (*color, 1)
    mp = _coord(nt)
    nz = N(nt, "ShaderNodeTexNoise", Scale=35.0, Detail=8.0)
    L(nt, mp.outputs[0], nz.inputs["Vector"])
    bp = N(nt, "ShaderNodeBump", Strength=0.25, Distance=0.004); L(nt, nz.outputs["Fac"], bp.inputs["Height"]); L(nt, bp.outputs[0], p.inputs["Normal"])
    n2 = N(nt, "ShaderNodeTexNoise", Scale=2.0, Detail=3.0); L(nt, mp.outputs[0], n2.inputs["Vector"])
    cr = N(nt, "ShaderNodeValToRGB"); cr.color_ramp.elements[0].color = (*(c * 0.85 for c in color), 1); cr.color_ramp.elements[1].color = (*color, 1)
    L(nt, n2.outputs["Fac"], cr.inputs[0]); L(nt, cr.outputs[0], p.inputs["Base Color"])
    L(nt, p.outputs[0], out.inputs[0])
    return m


def baja(name="baja"):
    m, nt, out = _m(name)
    p = N(nt, "ShaderNodeBsdfPrincipled", Metallic=1.0, Roughness=0.3)
    p.inputs["Base Color"].default_value = (0.78, 0.78, 0.78, 1)
    p.inputs["Anisotropic"].default_value = 0.7
    mp = _coord(nt, scale=(1.0, 1.0, 120.0))
    nz = N(nt, "ShaderNodeTexNoise", Scale=60.0, Detail=4.0); L(nt, mp.outputs[0], nz.inputs["Vector"])
    rr = N(nt, "ShaderNodeMapRange", **{"To Min": 0.18, "To Max": 0.4}); L(nt, nz.outputs["Fac"], rr.inputs[0]); L(nt, rr.outputs[0], p.inputs["Roughness"])
    L(nt, p.outputs[0], out.inputs[0])
    return m


def emisi(name, color, kuat=5.0):
    m, nt, out = _m(name)
    e = N(nt, "ShaderNodeEmission"); e.inputs[0].default_value = (*color, 1); e.inputs[1].default_value = kuat
    L(nt, e.outputs[0], out.inputs[0])
    return m


def langit_luar(name="luar"):
    """Pemandangan di luar jendela: langit + rimbun hijau buram."""
    m, nt, out = _m(name)
    tc = N(nt, "ShaderNodeTexCoord")
    sep = N(nt, "ShaderNodeSeparateXYZ"); L(nt, tc.outputs["Generated"], sep.inputs[0])
    sky = N(nt, "ShaderNodeValToRGB")
    sky.color_ramp.elements[0].color = (0.95, 0.85, 0.65, 1); sky.color_ramp.elements[1].color = (0.35, 0.6, 1.0, 1)
    L(nt, sep.outputs[2], sky.inputs[0])
    nz = N(nt, "ShaderNodeTexNoise", Scale=5.0, Detail=6.0); L(nt, tc.outputs["Generated"], nz.inputs["Vector"])
    hm = N(nt, "ShaderNodeMath", operation="MULTIPLY_ADD"); L(nt, nz.outputs["Fac"], hm.inputs[0]); hm.inputs[1].default_value = 0.5; L(nt, sep.outputs[2], hm.inputs[2])
    tr = N(nt, "ShaderNodeMath", operation="LESS_THAN"); L(nt, hm.outputs[0], tr.inputs[0]); tr.inputs[1].default_value = 0.78
    g = N(nt, "ShaderNodeValToRGB"); g.color_ramp.elements[0].color = (0.05, 0.15, 0.03, 1); g.color_ramp.elements[1].color = (0.35, 0.55, 0.15, 1)
    L(nt, nz.outputs["Fac"], g.inputs[0])
    mx = N(nt, "ShaderNodeMix", data_type="RGBA"); L(nt, tr.outputs[0], mx.inputs["Factor"]); L(nt, sky.outputs[0], mx.inputs[6]); L(nt, g.outputs[0], mx.inputs[7])
    em = N(nt, "ShaderNodeEmission"); L(nt, mx.outputs[2], em.inputs[0]); em.inputs[1].default_value = 3.0
    L(nt, em.outputs[0], out.inputs[0])
    return m


def jitter_seed(s):
    random.seed(s)
