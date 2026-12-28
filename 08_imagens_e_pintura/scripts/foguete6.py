"""Foguete Teiu (estrutura rev. 1.2) com uma das pinturas (ver=1..6, texturas de artes6.py na pasta atual).
Medidas em mm vindas de teiu.py e base.py; cena em metros."""
import bpy, bmesh, math, sys, numpy as np, os
from mathutils import Vector, Matrix
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(AQUI, '..', '..', '01_estrutura', 'scripts', 'py'), os.path.join(AQUI, '..', '..', '03_base_de_lancamento', 'scripts')]
import teiu as T, base as B
ARG = dict(a.split('=') for a in sys.argv[sys.argv.index('--') + 1:]) if '--' in sys.argv else {}
VISTA, ESC, AMOSTRAS, SAIDA = ARG.get('vista', 'inteiro'), float(ARG.get('esc', 1)), int(ARG.get('am', 96)), os.path.abspath(ARG.get('out', 'r.png'))
EL = 85.0; mm = 1e-3; rng = np.random.default_rng(3)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene

# ---------------------------------------------------------------- materiais
def mat(nome, cor, rug=.5, met=0., coat=0., bump=None, **k):
    m = bpy.data.materials.new(nome); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; p = n['Principled BSDF']
    p.inputs['Base Color'].default_value = (*cor, 1); p.inputs['Roughness'].default_value = rug; p.inputs['Metallic'].default_value = met
    p.inputs['Coat Weight'].default_value = coat; p.inputs['Coat Roughness'].default_value = .06
    if bump:
        tc = n.new('ShaderNodeTexCoord'); no = n.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = bump[0]; no.inputs['Detail'].default_value = 3
        b = n.new('ShaderNodeBump'); b.inputs['Strength'].default_value = bump[1]; b.inputs['Distance'].default_value = bump[2]
        l.new(tc.outputs['Object'], no.inputs['Vector']); l.new(no.outputs['Fac'], b.inputs['Height']); l.new(b.outputs['Normal'], p.inputs['Normal']); l.new(b.outputs['Normal'], p.inputs['Coat Normal'])
    return m
LARANJA = (0.92, 0.185, 0.003); PRETO = (0.010, 0.010, 0.011)
VER = ARG.get('ver', '1'); PASTA = os.getcwd() + os.sep; DEC = dict(img=f'{PASTA}tubo_{VER}.png', ST0=0.0, ST1=1178.0, ang=0.0); FW, FH = 112.0, 97.0
def pintura(nome, decal=False, cor=LARANJA, img=None):
    m = mat(nome, cor, .34, 0, 1.0, bump=(55, .06, .002)); n, l = m.node_tree.nodes, m.node_tree.links; p = n['Principled BSDF']
    if decal:
        uv = n.new('ShaderNodeUVMap'); uv.uv_map = 'decal'; im = n.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(img or DEC['img'])
        im.extension = 'REPEAT'; im.interpolation = 'Cubic'; mx = n.new('ShaderNodeMix'); mx.data_type = 'RGBA'
        mx.inputs['A'].default_value = (*LARANJA, 1); 
        l.new(uv.outputs[0], im.inputs[0]); l.new(im.outputs['Alpha'], mx.inputs['Factor']); l.new(im.outputs['Color'], mx.inputs['B']); l.new(mx.outputs['Result'], p.inputs['Base Color'])
    return m
M_LAR, M_DEC, M_PRE = pintura('laranja'), pintura('laranja_teiu', True), pintura('preto', False, PRETO)
M_ALE = pintura('aleta', True, img=f'{PASTA}aleta_{VER}.png'); M_FIL = M_LAR if VER == '2' else M_PRE
M_AL = mat('aluminio', (.72, .73, .74), .34, 1); M_ACO = mat('aco', (.45, .45, .46), .38, 1); M_ESCURO = mat('furo', (.01, .01, .01), .8)
M_CINZA = mat('metalon', (.17, .185, .20), .5, 0, .2); M_DEF = mat('defletor', (.38, .37, .36), .5, 1, bump=(9, .25, .004)); M_LATAO = mat('latao', (.75, .52, .2), .3, 1); M_GRAF = mat('grafite', (.03, .03, .032), .6)

def obj(nome, v, f, m, suave=False, ang=35, uv=None):
    me = bpy.data.meshes.new(nome); me.from_pydata([tuple(map(float, a)) for a in v], [], [list(map(int, a)) for a in f]); me.materials.append(m)
    if uv is not None:
        L = me.uv_layers.new(name='decal'); vi = np.empty(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', vi); L.data.foreach_set('uv', np.asarray(uv, np.float32)[vi].ravel())
    me.validate(); o = bpy.data.objects.new(nome, me); sc.collection.objects.link(o)
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    if suave: me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(ang))
    return o
def bisel(o, w, s=2): 
    b = o.modifiers.new('b', 'BEVEL'); b.width = w; b.segments = s; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(40); return o

# ---------------------------------------------------------------- foguete: eixo local X = para longe do trilho, Z = para a ponta
FOG = bpy.data.objects.new('foguete', None); sc.collection.objects.link(FOG)
a = math.radians(EL); u = Vector((math.cos(a), 0, math.sin(a))); nn = Vector((-math.sin(a), 0, math.cos(a))); yy = u.cross(nn)
o0 = B.fog(EL, B.X_SAIDA, 0); R = Matrix((nn, yy, u)).transposed().to_4x4(); R.translation = Vector((o0[0] * mm, 0, o0[1] * mm)); FOG.matrix_world = R
def local(x, r, th): return ((r * math.cos(th)) * mm, (r * math.sin(th)) * mm, (B.X_SAIDA - x) * mm)
def solta(o): o.parent = FOG; return o
Y_TEIU, E_TEIU = 283.0, 0.92      # origem do desenho (focinho) na estacao x e escala do desenho
def torno(nome, perfil, m, n=192, decal=False, fecha=True, ang=35):
    v, f, uv = [], [], []
    for i, (x, r) in enumerate(perfil):
        for k in range(n + 1):
            th = -math.pi + 2 * math.pi * k / n; v.append(local(x, r, th))
            uv.append(((th - DEC['ang']) / (2 * math.pi) + .5, 1 - (x - DEC['ST0']) / (DEC['ST1'] - DEC['ST0'])))
    for i in range(len(perfil) - 1):
        for k in range(n): q = i * (n + 1) + k; f.append((q, q + 1, q + n + 2, q + n + 1))
    return solta(obj(nome, v, f, m, True, ang, uv if decal else None))
RT = T.D_EXT / 2; ch = .35
xs = [250 * (1 - math.cos(t)) for t in np.linspace(0, math.pi / 2, 70)]
ogv = [(x, max(T.r_ogiva(x), 0)) for x in xs if x < 249.5]
ogv = [(max(x, .0) + (1.2 if i == 0 else 0), r) for i, (x, r) in enumerate(ogv)]; ogv = [(1.0, 0.0), (1.15, .8), (1.7, 1.45)] + [(x, r) for x, r in ogv if x > 7]
torno('coifa', ogv + [(249.55, RT), (249.85, RT - ch), (249.85, RT - 2)], M_DEC, decal=True)
torno('tubo_sup', [(250.15, RT - 2), (250.15, RT - ch), (250.45, RT)] + [(x, RT) for x in np.linspace(252, 688, 60)] + [(689.55, RT), (689.85, RT - ch), (689.85, RT - 2)], M_DEC, decal=True)
torno('anel_chaves', [(690.15, RT - 2), (690.15, RT - ch), (690.45, RT), (709.55, RT), (709.85, RT - ch), (709.85, RT - 2)], M_DEC, decal=True)
torno('tubo_inf', [(710.15, RT - 2), (710.15, RT - ch), (710.45, RT), (900, RT), (1127.55, RT), (1127.85, RT - ch), (1127.85, RT - 2)], M_DEC, decal=True)
torno('cauda', [(1128.15, RT - 2), (1128.15, RT - ch), (1128.45, RT - .02)] + [(x, T.r_cauda(x)) for x in np.linspace(1130, 1178, 30)] + [(1178, T.R_CAUDA_FIM - .7), (1150, T.r_cauda(1150) - .7)], M_DEC, decal=True)
torno('juntas', [(248, RT - 1.6), (1130, RT - 1.6)], M_ESCURO)
torno('tubeira', [(1141, 20.8), (1150, 19.6), (1178.0, 16.9), (1178.6, 16.4), (1178.6, 15.5), (1176, 15.3)], M_AL); torno('boca', [(1176, 15.3), (1175.9, 0)], M_GRAF)      # so o lado de fora: o projeto do motor nao esta no pacote
torno('fundo_cauda', [(1143, 36), (1144, 36), (1144, 20.5)], M_AL)
# aletas a 45 graus do plano do trilho, com bordas arredondadas e filete
def aleta(th):
    P = T.FIN_PTS; N = 10; t = T.T_ALETA / 2; v, f = [], []
    pts = [(T.X_ALETA + x, RT - 1.2 + (y if y == 0 else y + 1.2)) for x, y in P]; c = np.mean(pts, 0)
    rings = [(-t, 1.1), (-t * .75, .45), (-t * .35, .1), (0, 0), (t * .35, .1), (t * .75, .45), (t, 1.1)]
    def recuo(d):
        out = []
        for i in range(4):
            p0, p1, p2 = np.array(pts[i - 1]), np.array(pts[i]), np.array(pts[(i + 1) % 4]); e1, e2 = (p1 - p0) / np.linalg.norm(p1 - p0), (p2 - p1) / np.linalg.norm(p2 - p1)
            n1, n2 = np.array([-e1[1], e1[0]]), np.array([-e2[1], e2[0]]); s = np.sign(np.dot(c - p1, n1)); n1, n2 = n1 * s, n2 * s
            out.append(p1 + (n1 + n2) * d / (1 + np.dot(n1, n2)))
        return out
    er, et = np.array([math.cos(th), math.sin(th)]), np.array([-math.sin(th), math.cos(th)]); xr = []
    for off, d in rings:
        for x, r in recuo(d): xr.append((x - T.X_ALETA, r - RT)); p = er * r + et * off; v.append((p[0] * mm, p[1] * mm, (B.X_SAIDA - x) * mm))
    for i in range(len(rings) - 1):
        for k in range(4): f.append((4 * i + k, 4 * i + (k + 1) % 4, 4 * i + 4 + (k + 1) % 4, 4 * i + 4 + k))
    f += [(0, 1, 2, 3), tuple(4 * (len(rings) - 1) + k for k in range(4))]; o = solta(obj('aleta', v, f, M_ALE, True, 30)); me = o.data; Lu = me.uv_layers.new(name='decal')
    for p in me.polygons:                                   # face A (normal para +et) usa a metade esquerda da textura, face B a direita
        lado = 0 if sum(p.vertices) / len(p.vertices) > (len(v) - 1) / 2 else 1
        for li in p.loop_indices: x_, y_ = xr[me.loops[li].vertex_index]; Lu.data[li].uv = ((min(max(x_ / FW, .003), .997) + lado) / 2, 1 - min(max(y_ / FH, .003), .997))
    # filete r 6
    for sg in (1, -1):
        rf = T.R_FILETE; v, f = [], []; xa, xb = T.X_ALETA - .5, T.X_ALETA + T.FIN_CR + 1
        cy = sg * (t + rf); cx = math.sqrt((RT + rf) ** 2 - cy ** 2); a0 = math.atan2(-cy, -cx); a1 = math.pi / 2 * (1 - sg) + math.pi / 2 * 0; 
        ini = np.array([cx, sg * t]); fim = np.array([cx, cy]) * RT / (RT + rf)
        A0 = math.atan2(ini[1] - cy, 0); A1 = math.atan2(fim[1] - cy, fim[0] - cx); dA = (A1 - A0 + math.pi) % (2 * math.pi) - math.pi
        prof = [np.array([cx + rf * math.cos(A0 + dA * q), cy + rf * math.sin(A0 + dA * q)]) for q in np.linspace(0, 1, N)]
        for j, x in enumerate((xa, xa + 7, xb - 6, xb)):
            k_ = (.02, 1, 1, .3)[j]
            for p in prof:
                base_ = np.array([math.sqrt(RT ** 2 - min(abs(p[1]), RT) ** 2) - .15, p[1]]); q = base_ + (p - base_) * k_; w = er * q[0] + et * q[1]; v.append((w[0] * mm, w[1] * mm, (B.X_SAIDA - x) * mm))
        for j in range(3):
            for k in range(N - 1): f.append((j * N + k, j * N + k + 1, (j + 1) * N + k + 1, (j + 1) * N + k))
        solta(obj('filete', v, f, M_FIL, True, 60))
for k in range(4): aleta(math.radians(45 + 90 * k))
# parafusos, chaves, tomadas, pinos, botoes de trilho (angulo do projeto g -> 225 - g no eixo local, 0 = lado oposto ao trilho)
def disco(x, g, r, h, m, seg=32, r2=None, base_=0.0):
    th = math.radians(225 - g); er, et = Vector((math.cos(th), math.sin(th), 0)), Vector((-math.sin(th), math.cos(th), 0)); c = Vector((0, 0, (B.X_SAIDA - x) * mm)); v, f = [], []
    niv = [(RT - 1 + base_, r), (RT + base_ + h * .55, r), (RT + base_ + h, r2 if r2 is not None else r * .72)]
    for R_, rr in niv:
        for k in range(seg): q = 2 * math.pi * k / seg; v.append(c + er * R_ * mm + (et * math.cos(q) + Vector((0, 0, 1)) * math.sin(q)) * rr * mm)
    for i in range(2):
        for k in range(seg): f.append((i * seg + k, i * seg + (k + 1) % seg, (i + 1) * seg + (k + 1) % seg, (i + 1) * seg + k))
    f.append(tuple(range(2 * seg, 3 * seg))); return solta(obj('fix', v, f, m, True, 40))
for x in (665, 1122):
    for g in (135, 225, 315): disco(x, g, 3.8, 2.1, M_ACO); disco(x, g, 1.25, 2.16, M_ESCURO, 6, 1.25)
for g in (0, 180): disco(700, g, 2.5, .04, M_ESCURO, r2=2.5); disco(262, g, 2.0, .15, M_ACO)
for g in (90, 210, 330): disco(700, g, 1.15, .04, M_ESCURO, r2=1.15)
for x in (665, 1122): disco(x, 45, 7.9 / 2, 9.0, M_LATAO, r2=7.9 / 2); disco(x, 45, 7.0, 4.0, M_LATAO, r2=6.8, base_=8.6)

