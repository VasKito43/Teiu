"""Foguete na base de lancamento (rev. 1, trilho a 85 graus): python3 cena6.py -- ver=1 vista=inteiro out=..."""
import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'foguete6.py')).read())
# ---------------------------------------------------------------- base de lancamento
def pr(s, d, y): p = B.P(EL, s, d); return (p[0] * mm, y * mm, p[1] * mm)
q = []   # perfil 40 x 40 canal 8 (um quarto e repete)
lado = [(20, 4.1), (15.5, 4.1), (15.5, 9), (11, 9), (7, 4.6), (7, -4.6), (11, -9), (15.5, -9), (15.5, -4.1), (20, -4.1), (20, -18.6), (18.6, -20)]
for k in range(4):
    c, s = round(math.cos(-math.pi / 2 * k)), round(math.sin(-math.pi / 2 * k)); q += [(x * c - y * s, x * s + y * c) for x, y in lado]
n = len(q); v = [pr(s_, 20 + x, y) for s_ in (0, B.L_RAIL) for x, y in q]
bisel(obj('trilho', v, [(k, (k + 1) % n, n + (k + 1) % n, n + k) for k in range(n)] + [tuple(range(n)), tuple(range(n, 2 * n))], M_AL), .0004, 1)
def tubo(p, q, l, m, cima=(0, 0, 1), l2=None):
    p, q = Vector(p) * mm, Vector(q) * mm; d = (q - p).normalized(); s = d.cross(Vector(cima)); s = s.normalized() if s.length > 1e-6 else Vector((0, 1, 0)); t = s.cross(d); h, h2 = l / 2 * mm, (l2 or l) / 2 * mm
    v = [e + s * a_ * h + t * b_ * h2 for e in (p, q) for a_, b_ in ((1, 1), (-1, 1), (-1, -1), (1, -1))]
    return bisel(obj('tubo', v, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (0, 1, 2, 3), (4, 5, 6, 7)], m), .0022 if l > 12 else .0006)
def cil(p, q, r, m, n=24):
    p, q = Vector(p) * mm, Vector(q) * mm; d = (q - p).normalized(); s = d.orthogonal().normalized(); t = d.cross(s); v = [e + (s * math.cos(2 * math.pi * k / n) + t * math.sin(2 * math.pi * k / n)) * r * mm for e in (p, q) for k in range(n)]
    return obj('cil', v, [(k, (k + 1) % n, n + (k + 1) % n, n + k) for k in range(n)] + [tuple(range(n)), tuple(range(n, 2 * n))], m, True, 40)
c45 = 1 / math.sqrt(2)
for sx in (1, -1):
    for sy in (1, -1):
        d = np.array([sx * c45, sy * c45]); tubo((*(d * B.R0), 60), (*(d * B.R1), 60), 40, M_CINZA)
        p = d * B.R_PE['P4']; cil((*p, 0), (*p, 104), 6, M_ACO); cil((*p, 0), (*p, 8), 11, M_ACO, 6); cil((*p, 80), (*p, 90), 11, M_ACO, 6); cil((*p, 30), (*p, 40), 11, M_ACO, 6)
        p = d * B.R_PE['P5']; cil((*p, -200), (*p, 96), 6.2, M_CINZA)
def caixa(x0, x1, y0, y1, z0, z1, m): return tubo(((x0 + x1) / 2, (y0 + y1) / 2, z0), ((x0 + x1) / 2, (y0 + y1) / 2, z1), abs(x1 - x0), m, (0, 1, 0), abs(y1 - y0)) if False else bisel(obj('cx', [(x * mm, y * mm, z * mm) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)], [(0, 1, 3, 2), (4, 5, 7, 6), (0, 1, 5, 4), (2, 3, 7, 6), (0, 2, 6, 4), (1, 3, 7, 5)], m), .0015)
caixa(-125, 125, -125, 125, B.Z_PE_T, B.Z_CH, M_CINZA); caixa(-20, 20, -20, 20, B.Z_CH, B.Z_PIV + B.TOPO_MASTRO, M_CINZA)
for sy in (1, -1):      # orelhas da dobradica
    pts = [(B.S_PIV - 60, B.OR_D0), (B.S_PIV + 60, B.OR_D0), (B.S_PIV + 60, 0), (B.S_PIV + 25, B.OR_D1), (B.S_PIV - 25, B.OR_D1), (B.S_PIV - 60, 0)]
    v = [pr(s, d, sy * y) for y in (21.6, 27.6) for s, d in pts]; bisel(obj('orelha', v, [(k, (k + 1) % 6, 6 + (k + 1) % 6, 6 + k) for k in range(6)] + [tuple(range(6)), tuple(range(6, 12))], M_CINZA), .0008)
    for ds in (-35, 35): p, q_ = B.P(EL, B.S_PIV + ds, 20), None; cil((p[0], sy * 27.6, p[1]), (p[0], sy * 34, p[1]), 6.5, M_ACO, 6)
    cil((0, sy * 27.6, B.Z_PIV), (0, sy * 36, B.Z_PIV), 9, M_ACO, 6)
ga = B.garra(EL); v = [pr(s, d, y) for s in (ga - 40, ga + 40) for d in (0, -6) for y in (-60, 60)]
bisel(obj('garra', v, [(0, 1, 3, 2), (4, 5, 7, 6), (0, 1, 5, 4), (2, 3, 7, 6), (0, 2, 6, 4), (1, 3, 7, 5)], M_CINZA), .0008)
pa = B.P(EL, ga, B.D_ALTO)
for sy in (1, -1): tubo((pa[0], sy * 43, pa[1]), (B.XB, sy * (B.XB + 3), B.Z_BAIXO), 30, M_CINZA)
L2 = B.DEF_L / 2; dv = [(x * mm, y * mm, z * mm) for y in (-L2, L2) for x, z in ((B.DEF_X0, B.DEF_Z0 + 60), (B.DEF_X0, B.DEF_Z0), (B.DEF_X1, B.DEF_Z1), (B.DEF_X1, 0))]
dv[0] = (B.DEF_X0 * mm, -.03, dv[0][2]); dv[4] = (B.DEF_X0 * mm, .03, dv[4][2])
o = obj('defletor', dv, [(1, 2, 6, 5), (2, 3, 7, 6)], M_DEF); sd = o.modifiers.new('s', 'SOLIDIFY'); sd.thickness = .003; bisel(o, .0008)
caixa(B.DEF_X0 - 3, B.DEF_X0, -30, 30, B.DEF_Z0, B.DEF_Z0 + 60, M_DEF)

# ---------------------------------------------------------------- terreno: solo + capim
def ruido(x, y, f, s): return np.sin(x * f + s) * np.cos(y * f * 1.13 + 2 * s) + .5 * np.sin(x * f * 2.3 + y * f * 1.7 + s * 3)
G = 140; ex = np.sign(np.linspace(-1, 1, G)) * np.abs(np.linspace(-1, 1, G)) ** 3 * 400; X, Y = np.meshgrid(ex, ex); r = np.hypot(X, Y); Z = np.clip(r - 2, 0, 6) / 6 * .035 * ruido(X, Y, .9, 1) + np.clip(r - 60, 0, 400) * .004 * (1 + .5 * ruido(X, Y, .02, 2))
g = obj('solo', np.stack([X, Y, Z], -1).reshape(-1, 3), [(i * G + j, i * G + j + 1, (i + 1) * G + j + 1, (i + 1) * G + j) for i in range(G - 1) for j in range(G - 1)], None or bpy.data.materials.new('solo'), True, 180)
m = g.data.materials[0]; m.use_nodes = True; nd, lk = m.node_tree.nodes, m.node_tree.links; p = nd['Principled BSDF']; p.inputs['Roughness'].default_value = .95
geo = nd.new('ShaderNodeNewGeometry'); n1 = nd.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = 1.3; n1.inputs['Detail'].default_value = 8; cr = nd.new('ShaderNodeValToRGB')
cr.color_ramp.elements[0].position = .38; cr.color_ramp.elements[0].color = (.10, .052, .024, 1); cr.color_ramp.elements[1].position = .62; cr.color_ramp.elements[1].color = (.085, .10, .022, 1)
lk.new(geo.outputs['Position'], n1.inputs['Vector']); lk.new(n1.outputs['Fac'], cr.inputs[0]); lk.new(cr.outputs[0], p.inputs['Base Color'])
M_CAP = []
for i, c in enumerate(((.085, .16, .022), (.13, .19, .035), (.26, .23, .075))):
    m = mat(f'capim{i}', c, .55); m.node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value = 0; M_CAP.append(m)
fontes = bpy.data.collections.new('fontes')
def tufo(i, nb, h):
    v, f = [], []
    for _ in range(nb):
        x, y = rng.normal(0, .028, 2); az = rng.uniform(0, 2 * math.pi); H = h * rng.uniform(.45, 1.15); inc = rng.uniform(.12, .75); w = rng.uniform(.0012, .0028); e = np.array([math.cos(az), math.sin(az)]); s = np.array([-e[1], e[0]]); k = len(v)
        for t in (0, .35, .7, 1):
            c = np.array([x, y]) + e * H * inc * t ** 1.8; z = H * (t - .28 * inc * t * t); ww = w * (1 - t ** 2 * .95); v += [(*(c - s * ww), z), (*(c + s * ww), z)]
        f += [(k + 2 * j, k + 2 * j + 1, k + 2 * j + 3, k + 2 * j + 2) for j in range(3)]
    return v, f
cam_xy = None
def espalha(i, N, r0, r1, h, esc0, esc1, m):
    v, f = tufo(i, 26, h); t = obj(f'tufo{i}', v, f, m)
    rr = np.sqrt(rng.uniform(r0 ** 2, r1 ** 2, N)); az = rng.uniform(0, 2 * math.pi, N); x, y = rr * np.cos(az), rr * np.sin(az)
    ok = np.hypot(x + .35, y) > .62 + .25 * rng.random(N); x, y = x[ok], y[ok]; 
    zz = np.clip(np.hypot(x, y) - 2, 0, 6) / 6 * .035 * ruido(x, y, .9, 1); e = rng.uniform(esc0, esc1, len(x)); ro = rng.uniform(0, 2 * math.pi, len(x)); V, F = [], []
    # triangulo minusculo por tufo; instancia por face com escala
    tri = np.array([[1, 0], [-.5, .866], [-.5, -.866]]) * .8774
    P = np.zeros((len(x) * 3, 3)); 
    for k in range(3): P[k::3, 0] = x + e * (tri[k, 0] * np.cos(ro) - tri[k, 1] * np.sin(ro)) ; P[k::3, 1] = y + e * (tri[k, 0] * np.sin(ro) + tri[k, 1] * np.cos(ro)); P[k::3, 2] = zz
    me = bpy.data.meshes.new('pts'); me.from_pydata(P.tolist(), [], np.arange(len(P)).reshape(-1, 3).tolist()); pt = bpy.data.objects.new('pts', me); sc.collection.objects.link(pt)
    t.parent = pt; pt.instance_type = 'FACES'; pt.use_instance_faces_scale = True; pt.instance_faces_scale = 1.0 ; pt.show_instancer_for_render = False
for i in range(6): espalha(i, 9000, .5, 9, .11, .6, 1.25, M_CAP[i % 3])
for i in range(6, 9): espalha(i, 14000, 9, 45, .2, 1.2, 2.6, M_CAP[i % 3])
# mata ao longe: copas feitas de muitos blocos pequenos, com cor puxada para o ceu (nevoa)
M_ARV = mat('mata', (.075, .115, .075), 1.0); M_ARV2 = mat('mata2', (.16, .225, .25), 1.0)
def mata(dist, alt, dens, m, tam):
    ico = bmesh.new(); bmesh.ops.create_icosphere(ico, subdivisions=1, radius=1); iv = np.array([p.co[:] for p in ico.verts]); jf = np.array([[p.index for p in q.verts] for q in ico.faces]); ico.free(); V, F = [], []; k = 0
    for az in np.arange(math.radians(150), math.radians(230), dens):
        A = az + math.pi; H = alt * (.62 + .22 * math.sin(A * 31) + .16 * math.sin(A * 83 + 1) + .1 * math.sin(A * 190)); d = dist * (1 + .04 * math.sin(A * 17))
        for _ in range(34):
            z = H * rng.uniform(.0, 1) ** .7; rr = tam * rng.uniform(.5, 1.25) * (1.15 - .5 * z / max(H, .1)); c = np.array([d * math.cos(A) + rng.uniform(-3, 3), d * math.sin(A) + rng.normal(0, tam), z])
            V.append(iv * rr * rng.uniform(.55, 1.4, (len(iv), 1)) * (1, 1, .8) + c); F.append(jf + k); k += len(iv)
    obj('mata', np.concatenate(V), np.concatenate(F), m, True, 180)
mata(230, 9.5, .0032, M_ARV, .62); mata(900, 46, .0036, M_ARV2, 2.8)

# ---------------------------------------------------------------- ceu e sol
SOL_AZ, SOL_EL = math.radians(float(ARG.get('saz', 128))), math.radians(float(ARG.get('sel', 38)))    # azimute medido de +x para +y
w = bpy.data.worlds.new('ceu'); sc.world = w; w.use_nodes = True; nd, lk = w.node_tree.nodes, w.node_tree.links; bg = nd['Background']
tc = nd.new('ShaderNodeTexCoord'); sep = nd.new('ShaderNodeSeparateXYZ'); lk.new(tc.outputs['Generated'], sep.inputs[0])
grad = nd.new('ShaderNodeValToRGB'); e = grad.color_ramp.elements; e[0].position = 0; e[0].color = (.50, .66, .80, 1); e[1].position = .85; e[1].color = (.035, .125, .36, 1); x = grad.color_ramp.elements.new(.12); x.color = (.33, .54, .76, 1); x = grad.color_ramp.elements.new(.4); x.color = (.10, .27, .56, 1)
lk.new(sep.outputs['Z'], grad.inputs[0])
# nuvens: ruido projetado num plano alto
dv_ = nd.new('ShaderNodeVectorMath'); dv_.operation = 'DIVIDE'; mxz = nd.new('ShaderNodeMath'); mxz.operation = 'ADD'; mxz.inputs[1].default_value = .16; lk.new(sep.outputs['Z'], mxz.inputs[0]); cb = nd.new('ShaderNodeCombineXYZ'); [lk.new(mxz.outputs[0], cb.inputs[k]) for k in range(3)]
lk.new(tc.outputs['Generated'], dv_.inputs[0]); lk.new(cb.outputs[0], dv_.inputs[1]); mp = nd.new('ShaderNodeMapping'); mp.inputs['Location'].default_value = (float(ARG.get('nx', 3.1)), float(ARG.get('ny', .4)), 0); mp.inputs['Scale'].default_value = (1, 1, 0); lk.new(dv_.outputs[0], mp.inputs['Vector'])
nz = nd.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.15; nz.inputs['Detail'].default_value = 9; nz.inputs['Roughness'].default_value = .56; nz.inputs['Distortion'].default_value = .25; lk.new(mp.outputs[0], nz.inputs['Vector'])
cr = nd.new('ShaderNodeValToRGB'); cr.color_ramp.interpolation = 'EASE'; cr.color_ramp.elements[0].position = .53; cr.color_ramp.elements[0].color = (0, 0, 0, 1); cr.color_ramp.elements[1].position = .74; cr.color_ramp.elements[1].color = (.92, .92, .92, 1); lk.new(nz.outputs['Fac'], cr.inputs[0])
mx = nd.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs['B'].default_value = (.93, .94, .96, 1); lk.new(cr.outputs[0], mx.inputs['Factor']); lk.new(grad.outputs[0], mx.inputs['A']); lk.new(mx.outputs['Result'], bg.inputs['Color']); bg.inputs['Strength'].default_value = 1.0
s = bpy.data.lights.new('sol', 'SUN'); s.energy = 4.2; s.color = (1, .94, .85); s.angle = math.radians(.6); so = bpy.data.objects.new('sol', s); sc.collection.objects.link(so)
ds = Vector((math.cos(SOL_AZ) * math.cos(SOL_EL), math.sin(SOL_AZ) * math.cos(SOL_EL), math.sin(SOL_EL))); so.rotation_euler = ds.to_track_quat('Z', 'Y').to_euler()

# ---------------------------------------------------------------- camera
cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); sc.collection.objects.link(co); sc.camera = co; cam.sensor_fit = 'VERTICAL'; cam.sensor_height = 36
def fog_w(x): p = B.fog(EL, x, 0); return Vector((p[0] * mm, 0, p[1] * mm))
if VISTA in ('inteiro', 'lado'):   # caz: angulo da camera em volta do foguete
    W_, H_ = 1800, 2700; az = math.radians(180 + float(ARG.get('caz', 13))); D = 2.55; alvo = fog_w(610) + Vector((0, 0, float(ARG.get('dz', -.055)))); pos = Vector((alvo.x + D * math.cos(az), D * math.sin(az), .42)); cam.lens = float(ARG.get('f', 65)); fstop = 3.2
else:
    W_, H_ = 1800, 2250; az = math.radians(180 + float(ARG.get('caz', 13))); D = .95; alvo = fog_w(float(ARG.get('alvo', 440))); pos = alvo + Vector((D * math.cos(az), D * math.sin(az), -.20)); cam.lens = float(ARG.get('f', 62)); fstop = 8
co.location = pos; co.rotation_euler = (alvo - pos).to_track_quat('-Z', 'Y').to_euler(); cam.dof.use_dof = True; cam.dof.focus_distance = (alvo - pos).length - .035; cam.dof.aperture_fstop = fstop; cam.clip_end = 2000

r = sc.render; r.engine = 'CYCLES'; c = sc.cycles; c.device = 'CPU'; c.samples = AMOSTRAS; c.use_adaptive_sampling = True; c.adaptive_threshold = .02; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = 6; c.diffuse_bounces = 3; c.glossy_bounces = 4; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 6
r.resolution_x, r.resolution_y = int(W_ * ESC), int(H_ * ESC); r.resolution_percentage = 100; r.filepath = SAIDA; r.image_settings.file_format = 'PNG'; r.threads_mode = 'FIXED'; r.threads = int(ARG.get('th', 4))
sc.view_settings.view_transform = ARG.get('vt', 'Khronos PBR Neutral'); sc.view_settings.look = ARG.get('look', 'AgX - Medium High Contrast') if ARG.get('vt') == 'AgX' else 'None'; sc.view_settings.exposure = float(ARG.get('ev', .15))
if ARG.get('rec'):
    r.use_border = r.use_crop_to_border = True; r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = map(float, ARG['rec'].split(','))
if ARG.get('salva'): bpy.ops.wm.save_as_mainfile(filepath=ARG['salva'])
bpy.ops.render.render(write_still=True)
# conferencia das medidas da malha (mm, no eixo do foguete)
if ARG.get('mede'):
    inv = FOG.matrix_world.inverted(); 
    for n_ in ('coifa', 'tubo_sup', 'anel_chaves', 'tubo_inf', 'cauda', 'tubeira', 'aleta'):
        P = np.array([v.co[:] for v in bpy.data.objects[n_].data.vertices]) * 1000; x_ = B.X_SAIDA - P[:, 2]; r_ = np.hypot(P[:, 0], P[:, 1]); print(f'MEDIDA {n_}: x {x_.min():.1f} a {x_.max():.1f}, r max {r_.max():.2f}, r no fim {r_[np.argmax(x_)]:.2f}')
