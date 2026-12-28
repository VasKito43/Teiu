"""Garra do trilho em 3D (cadquery). Eixos locais: X lateral, Y ao longo do trilho (para cima), Z para tras do trilho.
A face de tras do trilho e Z = 0. Todas as medidas vem de base.py (rev. 0)."""
import math, sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import base as B, cadquery as cq
V = cq.Vector
def direcao(el):
    """vetor unitario da escora direita (pino de cima -> pino de baixo) nos eixos locais"""
    a = math.radians(el); x, z = B.P(el, B.garra(el), B.D_ALTO); dx, dz = B.XB - x, B.Z_BAIXO - z
    v = V(B.XB - B.GA_FL, dx * math.cos(a) + dz * math.sin(a), dx * math.sin(a) - dz * math.cos(a)); return v / v.Length
def giro(el): v = direcao(el); return math.degrees(math.atan2(v.x, -v.y))
def trilho(y0, y1):
    b, w, a, f = B.BOCA / 2, 9.0, 20 - B.ABA, 20 - B.FUNDO
    q = [(b, 20), (b, a), (w, a), (w, f + 2), (w - 2, f), (-w + 2, f), (-w, f + 2), (-w, a), (-b, a), (-b, 20), (-20, 20)]
    pts = []
    for c, s in ((1, 0), (0, 1), (-1, 0), (0, -1)): pts += [(x * c - y * s, x * s + y * c) for x, y in q]
    # secao no plano XZ (Z = -20 no centro), extrudada em Y
    wp = cq.Workplane('XZ', origin=(0, y0, -20)).polyline(pts).close().circle(3.4).extrude(-(y1 - y0)); return wp
def chapa():
    c = cq.Workplane('XY').box(B.GA_L, B.GA_S, B.CH, centered=(True, True, False))
    c = c.faces('>Z').workplane().pushPoints([(0, B.GA_FS), (0, -B.GA_FS)]).hole(8.5)
    return c.faces('>Z').workplane().pushPoints([(B.GA_FL, 0), (-B.GA_FL, 0)]).hole(10.5)
def sextavado(d, L, af, k, rosca=True):
    """parafuso sextavado: base da cabeca em z = 0, corpo para -z"""
    return cq.Workplane('XY').polygon(6, af / math.cos(math.pi / 6)).extrude(k).union(cq.Workplane('XY').circle(d / 2).extrude(-L))
def arruela(d, D, e): return cq.Workplane('XY').circle(D / 2).circle(d / 2).extrude(e)
def porca(d, af, h, gola=0):
    p = cq.Workplane('XY').polygon(6, af / math.cos(math.pi / 6)).circle(d / 2).extrude(h)
    if gola: p = p.union(cq.Workplane('XY', origin=(0, 0, h)).circle(af / 2 * .92).circle(d / 2).extrude(gola))
    return p
def porca_t():
    """porca T do canal de tras: gola entra na boca, corpo atras das abas; topo da gola em z = -0,4"""
    return cq.Workplane('XY', origin=(0, 0, -3.8)).box(7.9, 22, 3.4, centered=(True, True, False)).union(cq.Workplane('XY', origin=(0, 0, -9.2)).box(15.2, 22, 5.3, centered=(True, True, False))).faces('>Z').workplane(origin=(0, 0, 0)).hole(6.8)
def cantoneira():
    """cantoneira C na posicao da garra: aba deitada em z = 0..4,76, furo de giro na origem, aba em pe em x = 23,24..28"""
    e = B.CANT_E; x1 = 28.0; c = cq.Workplane('XZ', origin=(0, 20, 0)).polyline([(x1, 0), (x1 - B.CANT, 0), (x1 - B.CANT, e), (x1 - e, e), (x1 - e, B.CANT), (x1, B.CANT)]).close().extrude(40)
    c = c.cut(cq.Workplane('XY').circle(5.25).extrude(e)); return c.cut(cq.Workplane('YZ', origin=(x1 - e - 1, 0, 0)).center(0, B.H_FURO_L).circle(4.25).extrude(e + 2))
X_ESC = 28.0 - B.CANT_E - B.TE / 2      # centro da escora em relacao ao furo de giro
def escora(L=190.0, v2=(0, -1, 0)):
    """trecho da escora com o pino na origem; eixo dos pinos em X; v2 = direcao no plano YZ"""
    t = cq.Workplane('XY').rect(B.TE, B.TE).rect(B.TE - 2 * B.TE_E, B.TE - 2 * B.TE_E).extrude(L + B.M_ESC).translate((0, 0, -B.M_ESC))
    t = t.cut(cq.Workplane('YZ', origin=(-40, 0, 0)).circle(4.25).extrude(80))
    ang = math.degrees(math.atan2(-v2[1], v2[2])); return t.rotate((0, 0, 0), (1, 0, 0), ang)
def borboleta():
    b = cq.Workplane('XY').circle(7).extrude(6.5)
    for s in (1, -1): b = b.union(cq.Workplane('XZ', origin=(0, 1.4, 0)).polyline([(s * 4, 1), (s * 8, 1.5), (s * 16, 9), (s * 15, 15), (s * 11, 15), (s * 5, 6.5)]).close().extrude(2.8))
    return b.cut(cq.Workplane('XY').circle(4).extrude(20))
COR = dict(eixo=(.25, .27, .30), ajuste=(.86, .27, .20), solta=(.52, .36, .74), trilho=(.80, .83, .87), chapa=(.36, .55, .78), cant=(.93, .62, .25), escora=(.62, .76, .66), paraf=(.42, .45, .50), mola=(.8, .8, .8))
def escala():
    """marcas da regua (angulo, s da borda de cima da garra)"""
    return [(k / 2, B.garra(k / 2) + B.GA_S / 2) for k in range(140, 181)]
def montagem(el=85, exp=0.0, y0=-150, y1=150, Lesc=190, lados=(1, -1)):
    """lista de (nome, solido, cor). exp = 0 montada, 1 explodida. As aletas passam rente: aba em pe da cantoneira C sempre para fora."""
    P = []; add = lambda n, s, c, d=(0, 0, 0): P.append((n, s.translate(tuple(exp * k for k in d)), COR[c]))
    v = direcao(el); g = giro(el); vv = (0, -math.hypot(v.x, v.y), v.z); zp = B.CH + B.H_FURO_L; x_o, x_i = 28.0, X_ESC - B.TE / 2
    add('trilho', trilho(y0, y1), 'trilho')
    for i, y in enumerate((B.GA_FS, -B.GA_FS)):
        add(f'porcaT{i}', porca_t().translate((0, y, 0)), 'ajuste', (0, 0, 34))
        add(f'arrM8{i}', arruela(8.4, 16, 1.6).translate((0, y, B.CH)), 'paraf', (0, 0, 92)); add(f'M8x16{i}', sextavado(8, 16, 13, 5.3).translate((0, y, B.CH + 1.6)), 'ajuste', (0, 0, 118))
    add('chapa', chapa(), 'chapa', (0, 0, 66))
    for sg in lados:
        T = lambda s: (s if sg > 0 else s.mirror('YZ')).rotate((0, 0, 0), (0, 0, 1), sg * g).translate((sg * B.GA_FL, 0, 0))
        lat = lambda k, z: (sg * k * math.cos(math.radians(g)), k * math.sin(math.radians(g)), z)
        par = lambda s, x: T(s.rotate((0, 0, 0), (0, 1, 0), 90).translate((x, 0, zp)))
        add(f'cant{sg}', T(cantoneira().translate((0, 0, B.CH))), 'cant', (0, 0, 128))
        add(f'arrM10a{sg}', arruela(10.5, 20, 2).translate((sg * B.GA_FL, 0, B.CH + B.CANT_E)), 'paraf', (0, 0, 156)); add(f'M10x30{sg}', sextavado(10, 30, 16, 6.4).translate((sg * B.GA_FL, 0, B.CH + B.CANT_E + 2)), 'paraf', (0, 0, 188))
        add(f'arrM10b{sg}', arruela(10.5, 20, 2).translate((sg * B.GA_FL, 0, -2)), 'paraf', (0, 0, 40)); add(f'porcaM10{sg}', porca(10, 16, 7, 3).rotate((0, 0, 0), (1, 0, 0), 180).translate((sg * B.GA_FL, 0, -2)), 'paraf', (0, 0, 18))
        add(f'escora{sg}', T(escora(Lesc, vv).translate((X_ESC, 0, zp))), 'escora', lat(0, 262))
        add(f'arrM8o{sg}', par(arruela(8.4, 16, 1.6), x_o), 'paraf', lat(26, 128)); add(f'M8x50{sg}', par(sextavado(8, 50, 13, 5.3), x_o + 1.6), 'solta', lat(74, 128))
        add(f'arrM8i{sg}', par(arruela(8.4, 16, 1.6), x_i - 1.6), 'paraf', lat(-22, 262)); add(f'borb{sg}', T(borboleta().rotate((0, 0, 0), (0, 0, 1), 90).rotate((0, 0, 0), (0, 1, 0), -90).translate((x_i - 1.6, 0, zp))), 'solta', lat(-44, 262))
    if exp:       # eixos finos ligando as pecas da vista explodida
        def eixo(a, b): a, b = V(*a), V(*b); d = b - a; P.append(('eixo', cq.Workplane(cq.Plane(tuple(a.toTuple()), normal=tuple(d.toTuple()))).circle(.45).extrude(d.Length), COR['eixo']))
        for y in (B.GA_FS, -B.GA_FS): eixo((0, y, -4), (0, y, 122))
        for sg in lados:
            q = lambda c, z: (sg * (B.GA_FL + c * math.cos(math.radians(g))), c * math.sin(math.radians(g)), z)
            eixo((sg * B.GA_FL, 0, 14), (sg * B.GA_FL, 0, 196)); eixo(q(100, zp + 128), q(x_o - 8, zp + 128)); eixo(q(x_o - 8, zp + 128), q(x_o + 8, zp + 262)); eixo(q(x_o + 8, zp + 262), q(-60, zp + 262))
    return P
