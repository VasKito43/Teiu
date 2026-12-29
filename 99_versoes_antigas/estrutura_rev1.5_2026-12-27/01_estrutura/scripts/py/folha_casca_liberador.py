"""Folha da coifa em 2 pecas (29/12/2026): casca que sai + liberador com a base da carga util.
Os cortes saem dos STL de coifa_impressa_3D (rodar antes coifa_casca3d.py e liberador3d.py).
uso: python3 folha_casca_liberador.py [saida.pdf] [previa.png] [pasta_dos_stl]   (matplotlib, trimesh, cadquery)"""
import sys, os, math, importlib.util
from pathlib import Path
sys.dont_write_bytecode = True
RAIZ = Path(os.environ.get('TEIU_RAIZ') or Path(__file__).resolve().parents[3])
import numpy as np, trimesh
import teiu as T, parts as P, mola as M
import liberador3d as LB, coifa_casca3d as CC
from drawlib import Sheet, View, MAT, notes
sp = importlib.util.spec_from_file_location('trava4', RAIZ / '02_recuperacao/scripts/py/folha_trava_rev4.py')
V4 = importlib.util.module_from_spec(sp); sp.loader.exec_module(V4)

CL = (0, (8, 2, 1.5, 2)); VERM = '#b00000'
CAS = dict(fc='#f8cf9a', ec='#8a4b08', hatch='////'); LIB = dict(fc='#a9d4f5', ec='#1f5f8b', hatch='----'); CAR = dict(fc='#dcd0f2', ec='#5a3a9a')
ACO = dict(fc='#7f8896', ec='#2a2f38'); COMP = MAT['comp']; SERVO = '#5b5f66'; X_BASE = LB.XF
f_ = lambda v, d=1: f'{v:.{d}f}'.replace('.', ',')

def secao(arq, tipo, ang=0.0):
    """lacos (x, r) do corte no plano que passa pelo eixo e pelo angulo ang"""
    m = trimesh.load(arq); m.apply_transform(trimesh.transformations.rotation_matrix(math.radians(ang), [0, 0, 1]))
    fx = (lambda z: 250 - z) if tipo == 'casca' else (lambda z: z + X_BASE)
    seg = trimesh.intersections.mesh_plane(m, [1, 0, 0], [0.0005, 0, 0]); viz = {}; cv = lambda p: (round(p[1], 3), round(p[2], 3))
    for a, b in seg:
        a, b = cv(a), cv(b)
        if a != b: viz.setdefault(a, set()).add(b); viz.setdefault(b, set()).add(a)
    lacos = []
    while viz:                                   # emenda os segmentos em lacos fechados
        p0 = p = next(iter(viz)); l = [p]
        while viz.get(p):
            q = viz[p].pop(); viz[q].discard(p)
            if not viz[p]: del viz[p]
            p = q; l.append(p)
            if p == p0: break
        viz = {k: v for k, v in viz.items() if v}
        if len(l) > 3: lacos.append([(fx(z), y) for y, z in l])
    return lacos

def pinta(V, lacos, est, dx=0.0, lw=0.4, z=3):
    for l in lacos: V.poly([(x + dx, y) for x, y in l], fc=est['fc'], ec=est['ec'], hatch=est['hatch'], lw=lw, z=z)

def bal(S, V, x, y, X, Y, n):
    x, y = V.X(x), V.Y(y)
    S.line([x, X], [y, Y], lw=0.35, zorder=12); S.circle(x, y, 0.5, fc='k', ec='white', lw=0.25, z=13)
    S.circle(X, Y, 2.6, fc='white', ec='k', lw=0.45, z=14); S.text(X, Y, str(n), 2.3, ha='center', va='center', zorder=15)

def trava(V, dx=0.0):
    xt = LB.XR + 10; R = lambda a, b, c, d, **k: V.rect(a + dx, b, c + dx, d, **k)
    R(xt - 38.5, -10, xt, 10, fc=SERVO, ec='#202226', lw=0.3, z=4); R(LB.XR, -9, LB.XR + 2.5, 9, fc='#7d828a', ec='#202226', lw=0.25, z=5)
    R(xt, -3, 259.5, 3, fc='#8b9098', ec='#202226', lw=0.2, z=4); R(259.5, -4.5, 261.5, 4.5, fc='#e3e8ee', ec='#3a4a60', lw=0.25, z=5); R(261.5, -10, 264, 10, fc='#e3e8ee', ec='#3a4a60', lw=0.3, z=5)
    for q in V4.pos(0):
        k = q['s']; V.poly([(x + dx, y) for x, y in V4.pino_pts(V4.RP, k)], fc=ACO['fc'], ec=ACO['ec'], lw=0.35, z=7)
        y1, y2 = q['t'][1], q['y']; R(264, min(y1, y2) - 2.3, 266, max(y1, y2) + 2.3, fc='#f2b84b', ec='#6b4300', lw=0.3, z=8)
        for y in (y1, y2): R(266, y - 1.9, 267.6, y + 1.9, fc='#444a54', ec='k', lw=0.15, z=9)
        R(257.2, y2 - 2, 260, y2 + 2, fc='#444a54', ec='k', lw=0.15, z=9)

def antepara(V, dx=0.0):
    r = T.D_ANT_COIFA / 2
    for k in range(2): V.rect(278 + 6 * k + dx, -r, 284 + 6 * k + dx, r, fc=COMP['fc'], ec=COMP['ec'], hatch=COMP['hatch'], lw=0.3, z=3)
    for pg in P.grampo_u(290, +1): V.poly([(x + dx, y) for x, y in pg], fc=ACO['fc'], ec=ACO['ec'], lw=0.2, z=4)
    for k in (1, -1):
        V.rect(272 + dx, k * 15.5 - 4.5, 278 + dx, k * 15.5 + 4.5, fc=ACO['fc'], ec=ACO['ec'], lw=0.2, z=4); V.rect(269 + dx, k * 15.5 - 2.5, 272 + dx, k * 15.5 + 2.5, fc=ACO['fc'], ec=ACO['ec'], lw=0.2, z=4)

def carga(V, dx=0.0):
    V.rect(X_BASE - 3 + dx, -28, X_BASE + dx, 28, fc=CAR['fc'], ec=CAR['ec'], lw=0.35, z=4); V.rect(X_BASE - 70 + dx, -20.5, X_BASE - 3 + dx, 20.5, fc=CAR['fc'], ec=CAR['ec'], lw=0.35, z=4)

def folha(pdf, png, pasta):
    a1, a2 = Path(pasta) / 'coifa_casca_externa_PETG-CF.stl', Path(pasta) / 'liberador_PROVISORIO_PETG-CF.stl'
    c0, l0, c45, l45 = secao(a1, 'casca'), secao(a2, 'lib'), secao(a1, 'casca', 45), secao(a2, 'lib', 45)
    S = Sheet('Coifa em 2 peças', 'Casca que sai e liberador com a base da carga útil', 1, 1, 'como indicado', footer='Foguete Teiú - estrutura - coifa em 2 peças (proposta) - 29/12/2026')
    S.text(15, 287, 'FOGUETE TEIÚ - COIFA EM 2 PEÇAS: CASCA + LIBERADOR', 4.0, weight='bold', va='top')
    S.text(15, 280.8, 'A casca sai com 4 parafusos, por fora, com o servo e os pinos montados. A carga útil fica presa no liberador.', 2.2, va='top')
    # ---- corte montado 1:1 ----
    V = View(S, 14, 224, 1.0); S.text(15, 273, 'MONTADA, CORTE NO PLANO 0°-180° (1:1)', 2.6, weight='bold')
    S.set_clip((V.X(-5), 180, V.X(316), 266)); pinta(V, c0, CAS); pinta(V, l0, LIB); carga(V); trava(V); antepara(V); S.set_clip(None)
    S.line([V.X(316)] * 2, [V.Y(-40), V.Y(40)], lw=0.3, c='0.5', ls=(0, (1, 1.5)))
    fb = MAT['fibra']
    for k in (1, -1): V.rect(250, k * T.R_INT, 316, k * T.R_EXT, fc=fb['fc'], ec=fb['ec'], hatch=fb['hatch'], lw=0.3, z=2)
    V.line([-3, 318], [0, 0], lw=0.25, c='0.35', ls=CL, zorder=10)
    for x, y, X, Y, n in ((120, 27.2, 112, 265, 1), (232, 34.6, 226, 268, 2), (170, 12, 160, 268, 3), (228, 5, 206, 268, 4), (265, 14, 270, 270, 5), (281, 28, 296, 268, 9), (312, 9, 306, 252, 10), (300, 38, 316, 268, 11)):
        bal(S, V, x, y, V.X(X), Y, n)
    yb = 178
    for xa, xb, t in ((0, X_BASE, '211'), (X_BASE, 250, '39'), (250, 262, '12'), (262, 278, '16'), (278, 290, '12')): S.dim_h(V.X(xa), V.X(xb), None, None, yb, t, h=2.0)
    for x, r in ((0, 0), (X_BASE, 28), (250, 38.5), (262, 38.5), (278, 38.5), (290, 37)): S.line([V.X(x)] * 2, [V.Y(-r - 0.8), yb - 1.5], lw=0.2, c='0.3', zorder=1)
    # ---- vista da frente do liberador ----
    W = View(S, 371, 224, 0.9); S.text(337, 273, 'FRENTE DO LIBERADOR (0,9:1)', 2.6, weight='bold')
    W.circle(0, 0, T.ESPIGA_OD / 2, fc='#d7eaf9', ec=LIB['ec'], lw=0.4); W.circle(0, 0, 35.65, fc=LIB['fc'], ec=LIB['ec'], lw=0.4); W.circle(0, 0, 34.6, fc='#c3e1f8', ec=LIB['ec'], lw=0.3)
    W.circle(0, 0, 5, fc='white', ec='k', lw=0.35, z=5); W.circle(0, 0, LB.PCD_CARGA / 2, fc='none', ec='0.3', lw=0.25, ls=CL, z=5)
    for a in (45, 135, 225, 315):
        u = (math.sin(math.radians(a)), math.cos(math.radians(a))); W.circle(25 * u[0], 25 * u[1], 2.0, fc='#d4b44a', ec='k', lw=0.35, z=6); W.circle(25 * u[0], 25 * u[1], 1.25, fc='white', ec='k', lw=0.25, z=7)
        W.line([31 * u[0], 41.5 * u[0]], [31 * u[1], 41.5 * u[1]], lw=0.9, c=VERM, zorder=8)
    W.line([-41, 41], [0, 0], lw=0.25, c='0.4', ls=CL, zorder=5); W.line([0, 0], [-41, 41], lw=0.25, c='0.4', ls=CL, zorder=5)
    S.text(W.X(0), W.Y(41.5), '0°', 2.0, ha='center'); S.leader(W.X(3), W.Y(-3), W.X(10), W.Y(-10), 'ø10, fio', h=1.9)
    S.text(337, 181.5, 'amarelo: 4 insertos M3 da carga útil, em ø50', 1.9, va='top')
    S.text(337, 178.2, 'vermelho: 4 parafusos da casca, a 45°', 1.9, va='top')
    # ---- explodida ----
    e = 0.55; E = View(S, 16, 137, e); S.text(15, 168, 'COMO ABRE (0,55:1)', 2.6, weight='bold')
    d1, d2 = 122, 122
    pinta(E, c0, CAS, lw=0.3); carga(E, d1); pinta(E, l0, LIB, d2 + 36, lw=0.3); trava(E, d2 + 36); antepara(E, d2 + 36)
    E.line([-4, 484], [0, 0], lw=0.25, c='0.35', ls=CL, zorder=1)
    for x, t, c in ((118, '1. casca', CAS['ec']), (298, '2. carga útil', CAR['ec']), (412, '3. liberador (fica no foguete)', LIB['ec'])): S.text(E.X(x), 113.0, t, 2.3, ha='center', weight='bold', color=c)
    # ---- detalhe da junta ----
    s = 3.0; D = View(S, 300, 122, s, x0=226, y0=28); S.text(299, 168, 'JUNTA DA CASCA, CORTE A 45° (3:1)', 2.6, weight='bold')
    S.set_clip((D.X(226), D.Y(28), D.X(262), D.Y(40.5)))
    pinta(D, [l for l in c45 if max(p[1] for p in l) > 10], CAS); pinta(D, [l for l in l45 if max(p[1] for p in l) > 10], LIB)
    D.rect(250.05, T.R_INT, 270, T.R_EXT, fc=fb['fc'], ec=fb['ec'], hatch=fb['hatch'], lw=0.3, z=2)
    xm, rs = CC.X_M3, float(CC.re_(CC.X_M3))
    D.rect(xm - 2.3, 31.65, xm + 2.3, 35.65, fc='#d4b44a', ec='#6b5a12', lw=0.35, z=5)
    top = rs - 0.35
    D.poly([(xm - 1.5, top - 8), (xm + 1.5, top - 8), (xm + 1.5, top - 1.5), (xm + 2.9, top - 0.1), (xm + 2.9, top), (xm - 2.9, top), (xm - 2.9, top - 0.1), (xm - 1.5, top - 1.5)], fc=ACO['fc'], ec=ACO['ec'], lw=0.4, z=6)
    S.set_clip(None); S.rect(D.X(226), D.Y(28), D.X(262), D.Y(40.5), fc='none', ec='k', lw=0.35, z=9)
    for x, r, t, c in ((230.4, 37.0, 'casca', CAS['ec']), (246.5, 34.65, 'liberador', LIB['ec']), (256, 38.02, 'tubo', '#7a6a10')): S.text(D.X(x), D.Y(r), t, 2.1, ha='center', va='center', color=c, weight='bold', zorder=12, bbox=dict(fc='white', ec='none', pad=0.5))
    S.text(299, 118.5, 'M3 x 8 escareado, cabeça abaixo da superfície, em inserto de latão M3 x 4.', 1.8, va='top')
    S.text(299, 115.3, 'Encaixe: casca ø71,6, liberador ø71,3. Parafusos em x 240, a 10 mm do tubo.', 1.8, va='top')
    # ---- pecas ----
    S.text(15, 105.5, 'PEÇAS', 2.6, weight='bold')
    S.table(15, 103.5, [('nº', 7), ('peça', 62), ('qtd', 9), ('observação', 132)], [
        ('1', 'Casca da coifa', '1', 'PETG-CF, 102 g; imprimir com a boca na mesa, sem suporte'),
        ('2', 'Liberador (provisório)', '1', 'PETG-CF, 81 g; imprimir com a base na mesa, suporte só no degrau de x 250'),
        ('3', 'Carga útil', '1', 'base com 4 furos ø3,4 em círculo de ø50; cabe até ø56 x 70 mm, ou ø41 x 115 mm'),
        ('4', 'Servo DS3235', '1', 'entra por trás, antes da antepara; orelhas na face x 248'),
        ('5', 'Disco, 2 bielas e 2 pinos', '1', 'iguais ao desenho da trava rev. 4'),
        ('6', 'Parafuso M3 x 8 escareado (ISO 10642)', '4', 'casca no liberador; aparece no detalhe da junta'),
        ('7', 'Parafuso M3 x 8', '4', 'carga útil na base, pela frente'),
        ('8', 'Inserto de latão M3 x 4, ø4,6', '8', '4 na lateral e 4 na base; furo impresso ø4,0 (testar numa sobra)'),
        ('9', 'Antepara 2 x 6 e 4 M4 x 20', '1', 'não muda'),
        ('10', 'Grampo U M5', '1', 'não muda; segura o cordão no liberador'),
        ('11', 'Tubo superior', '1', 'não muda'),
    ], h=1.9, row_h=3.9)
    notes(S, 15, 49.5, 'Montar o liberador (uma vez)', [
        'Insertos M3 e M4. Pinos nas guias, por dentro.',
        'Disco com as bielas no servo; servo por trás; bielas nos pinos.',
        'Conferir o giro de 35° à mão. Antepara e grampo U por último.',
        'Puxar 30 kgf pelo grampo U, com a base presa, antes de voar.',
    ], h=2.0, lh=3.7)
    notes(S, 122, 49.5, 'Pôr ou tirar a carga útil', [
        'Eletrônica desligada e os 2 pinos de armar no lugar.\nNinguém na frente do foguete.',
        'Tirar os 4 M3 da casca e puxar a casca para a frente.',
        'Soltar ou prender a carga na base, com 4 M3.',
        'Casca de volta, com os 4 M3. O servo não se mexe.',
        'Os pinos de armar só saem no fim do roteiro de lançamento.',
    ], h=2.0, lh=3.7)
    notes(S, 238, 105.5, 'Notas', [
        'A base recebe a força da carga útil. Os 4 M3 da casca só seguram\na própria casca, uns 5 kgf no pior caso.',
        'No pior caso de abertura (1,5 kN no foguete de 3,1 kg), uma carga de 0,5 kg puxa a\nbase com uns 25 kgf; uma de 0,8 kg, com uns 40 kgf. Ensaiar com esse peso.',
        'As duas peças pesam 183 g. A coifa de peça única pesava 146 g.',
        'As guias têm a mesma medida da trava rev. 4 (r 24,0 a 37,4). A rampa passou para a\nfrente, para imprimir sem suporte, e o servo encosta sem calço.',
        'Se a casca já saiu sem os 4 furos, ela serve: furar com o liberador de gabarito.',
        'A peça 2 é provisória: medir servo, tubo e casca prontos antes de imprimir a definitiva.',
    ], h=2.0, lh=3.7)
    S.save(pdf, png)

if __name__ == '__main__':
    pdf = sys.argv[1] if len(sys.argv) > 1 else str(RAIZ / '01_estrutura/Desenho_coifa_casca_liberador.pdf')
    png = sys.argv[2] if len(sys.argv) > 2 else str(RAIZ / '01_estrutura/previas_png/coifa_casca_liberador.png')
    from matplotlib.backends.backend_pdf import PdfPages
    with PdfPages(pdf) as d: folha(d, png, sys.argv[3] if len(sys.argv) > 3 else str(RAIZ / '01_estrutura/coifa_impressa_3D'))
    print('ok', pdf)
