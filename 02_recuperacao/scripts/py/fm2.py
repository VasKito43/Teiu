"""Folha 2: trava da coifa rev. 4 no liberador (guia longa, disco de servo com 2 bielas, servo DS3235). Medidas e contas em trava.py.
Angulos a partir da aleta 1 (0 grau), sentido horario visto de tras. Estacoes x em mm da ponta da coifa."""
import math
import caminho
import teiu as T, parts as P, mola as M, trava as TV
from trava import EX, RG, RP, R_GUIA, R_DISCO, D_DISCO, E_DISCO, D_CUBO, GIRO, X_DISCO, E_BIELA, W_BIELA, CHANFRO, L_BIELA, A0, pos, pino_pts
from drawlib import Sheet, View, MAT, mpoly, notes
from fm1 import RODAPE, N_FOLHAS

XT, SV = TV.X_TRAVA, TV.SERVO
f_ = lambda v, d=1: f'{v:.{d}f}'.replace('.', ',')
CL = (0, (8, 2, 1.5, 2)); VERM = '#b00000'; GH = dict(fc='none', ec=VERM, ls=(0, (6, 1.5, 1, 1.5)))
PET, PETV = MAT['petg'], '#d7eaf9'; ACO = MAT['aco']; ALU = dict(fc='#e3e8ee', ec='#3a4a60'); BIE = dict(fc='#f2b84b', ec='#6b4300'); SERVO = '#5b5f66'

def polar(r, ang):
    """angulo da estrutura (horario visto de tras, 0 em cima) -> (X, Y) olhando de tras"""
    a = math.radians(ang)
    return r * math.sin(a), r * math.cos(a)

def anel_pts(r0, r1, n=180):
    c = [2 * math.pi * k / n for k in range(n + 1)]
    return [(r1 * math.cos(a), r1 * math.sin(a)) for a in c] + [(r0 * math.cos(a), r0 * math.sin(a)) for a in reversed(c)]

def biela(V, p, q, w=W_BIELA, **kw):
    a = math.atan2(q[1] - p[1], q[0] - p[0]); n = 16; r = w / 2
    pts = [(q[0] + r * math.cos(a - math.pi / 2 + math.pi * k / n), q[1] + r * math.sin(a - math.pi / 2 + math.pi * k / n)) for k in range(n + 1)]
    pts += [(p[0] + r * math.cos(a + math.pi / 2 + math.pi * k / n), p[1] + r * math.sin(a + math.pi / 2 + math.pi * k / n)) for k in range(n + 1)]
    V.poly(pts, **kw)

def bal(S, V, x, y, X, Y, n):
    x, y = V.X(x), V.Y(y)
    S.line([x, X], [y, Y], lw=0.35, zorder=12); S.circle(x, y, 0.5, fc='k', ec='white', lw=0.25, z=13)
    S.circle(X, Y, 2.6, fc='white', ec='k', lw=0.45, z=14); S.text(X, Y, str(n), 2.4, ha='center', va='center', zorder=15)

def corte(S):
    s = 1.5; XL0, XL1 = 205, 322
    V = View(S, 18, 206, s, x0=XL0)
    S.text(15, 273.5, 'CORTE NO PLANO 0°-180° (1,5:1), TRAVADO', 2.7, weight='bold')
    S.set_clip((V.X(XL0), 145, V.X(XL1), 266))
    mpoly(V, P.tubo(T.X_TUBO_SUP, XL1 + 8), 'fibra', mirror=True, lw=0.35)
    for k in (1, -1): V.rect(XT - 2.1, k * T.R_INT, XT + 2.1, k * T.R_EXT, fc='white', ec='k', lw=0.2, z=3)
    TV.desenha_coifa_trava(V, lw=0.4, rebatidos=True, cabo=False)
    S.set_clip(None)
    V.line([XL0 - 1, XL1 + 2], [0, 0], lw=0.25, c='0.35', ls=CL, zorder=10)
    S.line([V.X(XL1)] * 2, [V.Y(-41), V.Y(41)], lw=0.3, c='0.5', ls=(0, (1, 1.5)))
    yb = V.Y(-T.R_EXT) - 6
    S.dim_h(V.X(T.X_BASE_CARGA), V.X(250), V.Y(-T.R_EXT), V.Y(-T.R_EXT), yb, '39', h=2.1)
    S.dim_h(V.X(250), V.X(XT), V.Y(-T.R_EXT), V.Y(-T.R_EXT), yb, '12', h=2.1)
    S.dim_h(V.X(XT), V.X(T.X_ESP_FIM), None, V.Y(-T.R_EXT), yb, '16', h=2.1)
    S.dim_h(V.X(T.X_ESP_FIM), V.X(T.X_BAIA_REC), None, V.Y(-T.D_ANT_COIFA / 2), yb, '12', h=2.1)
    S.text(15, yb - 6.5, f'x {T.X_BASE_CARGA:.0f} base da carga útil · {f_(TV.X_FUNDO)} fundo do servo · {TV.X_ORELHA:.0f} apoio das orelhas · 250 boca do tubo · {TV.X_TOPO:.0f} topo do servo · {XT:.0f} pinos · {X_DISCO:.0f} disco · 278 antepara', 1.95)
    yt = 268
    for x, y, X, n in ((213, 30, V.X(213), 1), (228, 4, V.X(228), 2), (263, 3.8, V.X(242), 3), (265, 14.0, V.X(271), 4), (XT, 30, V.X(XT), 5), (300, 38, V.X(305), 11)):
        bal(S, V, x, y, X, yt, n)
    for x, y, X, Y, n in ((266.8, -7.2, V.X(296), V.Y(-7), 6), (266.8, -20.6, V.X(296), V.Y(-24), 7), (249.2, -7.0, V.X(236), V.Y(-22), 8), (284, -24, V.X(296), V.Y(-32.5), 9), (270, 15.5, V.X(296), V.Y(7), 10)):
        bal(S, V, x, y, X, Y, n)
    S.line([V.X(258), V.X(246)], [V.Y(-26.5), V.Y(-28.5)], lw=0.3, zorder=12); S.circle(V.X(258), V.Y(-26.5), 0.45, fc='k', lw=0, z=12)
    S.text(V.X(246) - 0.8, V.Y(-28.5), 'guia longa', 2.1, ha='right', va='center', weight='bold', color=VERM, zorder=12)

def vista(S):
    s = 1.8; V = View(S, 288, 203, s)
    S.text(212, 287, 'VISTA DE TRÁS, SEM A ANTEPARA (1,8:1)', 2.7, weight='bold', va='top')
    S.text(212, 282, 'tubo e guias cortados em x 262; travado em cor, destravado (35°) em traço vermelho', 2.0, va='top')
    fb = MAT['fibra']
    V.poly(anel_pts(T.R_INT, T.R_EXT), fc=fb['fc'], ec=fb['ec'], hatch=fb['hatch'], lw=0.4)
    V.poly(anel_pts(T.ESPIGA_ID / 2, T.ESPIGA_OD / 2), fc=PET['fc'], ec=PET['ec'], hatch=PET['hatch'], lw=0.4)
    for k in (1, -1):
        V.rect(-2.1, k * T.R_INT, 2.1, k * T.R_EXT, fc='white', ec='k', lw=0.2, z=3)
        V.rect(-5, k * R_GUIA, 5, k * (T.ESPIGA_ID / 2 + 0.3), fc=PET['fc'], ec=PET['ec'], hatch=PET['hatch'], lw=0.5, z=3)
        xr = math.sqrt((T.ESPIGA_ID / 2) ** 2 - 121)
        V.poly([(k * 21, -11), (k * xr, -11), (k * T.ESPIGA_ID / 2, 0), (k * xr, 11), (k * 21, 11)], fc=PETV, ec=PET['ec'], lw=0.35)
    V.rect(-SV['L_ORELHAS'] / 2, -9, SV['L_ORELHAS'] / 2, 9, fc='#7d828a', ec='k', lw=0.35, z=4)
    V.rect(-SV['L'] / 2, -SV['W'] / 2, SV['L'] / 2, SV['W'] / 2, fc=SERVO, ec='k', lw=0.4, z=4)
    for sx in (1, -1):
        for sy in (1, -1): V.circle(sx * 24.75, sy * 5, 1.3, fc='#c0c0c0', ec='k', lw=0.3, z=5)
    V.circle(EX, 0, D_DISCO / 2, fc=ALU['fc'], ec=ALU['ec'], lw=0.5, z=6)
    for a in range(0, 360, 90): V.circle(EX + 7 * math.cos(math.radians(a)), 7 * math.sin(math.radians(a)), 1.25, fc='white', ec='0.4', lw=0.25, z=6)
    V.circle(EX, 0, 2.8, fc='#9aa3b0', ec='k', lw=0.3, z=7)
    for q in pos(0):
        V.poly([(x - XT, y) for x, y in pino_pts(RP, q['s'])], fc=ACO['fc'], ec=ACO['ec'], lw=0.45, z=6)
        biela(V, q['t'], (0, q['y']), fc=BIE['fc'], ec=BIE['ec'], lw=0.5, z=8)
        for p in (q['t'], (0, q['y'])): V.circle(*p, 1.9, fc='#444a54', ec='k', lw=0.25, z=9); V.circle(*p, 0.6, fc='white', ec='none', lw=0, z=9)
        V.line([EX, q['t'][0]], [0, q['t'][1]], lw=0.25, c='0.2', ls=CL, zorder=9)
    for q in pos(GIRO):
        V.poly([(x - XT, y) for x, y in pino_pts(RP - q['rec'], q['s'])], lw=0.5, z=10, **GH)
        biela(V, q['t'], (0, q['y']), lw=0.5, z=10, **GH)
    arc = [(EX + 13 * math.cos(-math.radians(t)), 13 * math.sin(-math.radians(t))) for t in range(-17, 19)]
    S.line([V.X(p[0]) for p in arc], [V.Y(p[1]) for p in arc], lw=0.7, c=VERM, zorder=9)
    from matplotlib.patches import FancyArrowPatch
    S.ax.add_patch(FancyArrowPatch(V.P(*arc[-3]), V.P(*arc[-1]), arrowstyle='-|>,head_length=2.4,head_width=1.0', mutation_scale=1, color=VERM, lw=0.7, shrinkA=0, shrinkB=0, zorder=9))
    S.text(V.X(EX + 14.0), V.Y(-13.6), '35°', 2.5, color=VERM, weight='bold', zorder=10, va='center')
    V.line([-43, 43], [0, 0], lw=0.25, c='0.4', ls=CL, zorder=5); V.line([0, 0], [-42, 42], lw=0.25, c='0.4', ls=CL, zorder=5)
    for X, Y, t in ((0, 41.2, '0° (aleta 1)'), (42.4, 0, '90°'), (0, -41.2, '180°'), (-42.6, 0, '270°')):
        S.text(V.X(X), V.Y(Y), t, 2.1, ha='center', va='center', bbox=dict(fc='white', ec='none', pad=0.3), zorder=11)
    S.dim_h(V.X(0), V.X(EX), V.Y(-23.4), V.Y(-10.2), V.Y(-27.5), '10,2', h=2.0)
    for r, X, t in ((RG, -9.5, f_(RG)), (R_GUIA, -15.5, 'guia 24,0'), (RP, -24.5, f_(RP))):
        x = V.X(X); S.line([V.X(-5.2 if r > 22 else -2.6), x - 1.5], [V.Y(r)] * 2, lw=0.25, zorder=9); S.arrow(x, V.Y(0), x, V.Y(r))
        S.text(x - 0.8, V.Y(14.5 if r < 22 else 17.5 if r < 30 else 21.5), t, 2.0, ha='right', va='center', zorder=12, bbox=dict(fc='white', ec='none', pad=0.4))
    for x, y, X, Y, n in ((-17, -6, -27, -21, 2), (17, -4.5, 24.5, -20, 3), (3.2, 14.2, 13, 21, 4), (0.8, 30.5, 14, 29.5, 5), (-4, -29, -14, -29, 1), (24, -30.2, 33, -34, 11)):
        bal(S, V, x, y, V.X(X), V.Y(Y), n)

def pino(S):
    V = View(S, 391, 176, 3.0); r, L, c = 2.0, TV.PINO_L, CHANFRO; g = RG - (RP - L)
    S.text(370, 268, '5  PINO (3:1)', 2.6, weight='bold'); S.text(370, 264.3, 'aço prata ø4 h8, 2 peças', 2.0)
    V.poly([(-r, 0), (-r, L - c), (-r + c, L), (r - c, L), (r, L - c), (r, 0)], fc=ACO['fc'], ec='k', lw=0.45)
    V.circle(0, g, 1.05, fc='white', ec='k', lw=0.35, z=4); V.line([0, 0], [-1.5, L + 1.5], lw=0.25, c='0.35', ls=CL)
    S.dim_v(V.Y(0), V.Y(L), V.X(-r), V.X(-r), V.X(-r) - 5, '20', h=2.1)
    S.dim_v(V.Y(0), V.Y(g), V.X(r), V.X(1.05), V.X(r) + 4, f_(g), h=2.0, left=False)
    S.dim_h(V.X(-r), V.X(r), V.Y(L), V.Y(L), V.Y(L) + 4, 'ø4 h8', h=2.0)
    S.leader(V.X(0.7), V.Y(g + 0.7), V.X(r) + 2, V.Y(7), 'ø2,1', h=2.0)
    S.leader(V.X(r - 0.1), V.Y(L - 0.1), V.X(r) + 2, V.Y(L - 3), '0,2 x\n45°', h=2.0)
    S.text(V.X(0), V.Y(0) - 2.5, 'lado do servo; furo\nna direção do eixo\ndo foguete', 1.9, ha='center', va='top')

def disco(S):
    V = View(S, 53, 95, 2.4); S.text(15, 129.5, '3  DISCO, VISTO DE TRÁS (2,4:1)', 2.5, weight='bold')
    V.circle(0, 0, D_DISCO / 2, fc=ALU['fc'], ec=ALU['ec'], lw=0.5)
    V.circle(0, 0, 1.6, fc='white', ec='k', lw=0.35, z=4); V.circle(0, 0, D_CUBO / 2, fc='none', ec='0.3', lw=0.3, ls=(0, (2, 1)), z=4)
    for a in range(0, 360, 90): V.circle(7 * math.cos(math.radians(a)), 7 * math.sin(math.radians(a)), 1.25, fc='white', ec='0.4', lw=0.35, z=4)
    V.circle(0, 0, R_DISCO, fc='none', ec='0.4', lw=0.25, ls=CL, z=4)
    V.line([-12, 12], [0, 0], lw=0.25, c='0.35', ls=CL, zorder=4)
    b = math.pi - A0
    for k in (1, -1):
        p = (-R_DISCO * math.cos(b), k * R_DISCO * math.sin(b)); V.circle(*p, 1.0, fc=BIE['fc'], ec='k', lw=0.45, z=5)
        V.line([0, 1.72 * p[0]], [0, 1.72 * p[1]], lw=0.25, c='0.2', zorder=4.5)
    arc = [(-12.6 * math.cos(b * k / 30), 12.6 * math.sin(b * k / 30)) for k in range(-30, 31)]
    S.line([V.X(p[0]) for p in arc], [V.Y(p[1]) for p in arc], lw=0.35)
    S.text(V.X(-12.6) - 0.6, V.Y(0) + 1.0, f_(math.degrees(2 * b)) + '°', 2.2, ha='right', va='bottom')
    p = (-R_DISCO * math.cos(b), R_DISCO * math.sin(b))
    S.leader(V.X(p[0] + .5), V.Y(p[1] + .6), V.X(1.5), V.Y(11.6), '2 furos M2, r 8,0', h=2.1)
    S.leader(V.X(7), V.Y(0), V.X(11.5), V.Y(3.5), 'M3 de fábrica\n(4x, em ø14)', h=2.0)
    S.leader(V.X(D_DISCO / 2 * .8), V.Y(-D_DISCO / 2 * .6), V.X(11.5), V.Y(-7.5), 'ø20 x 2,5', h=2.1)
    S.text(15, 126, 'posição travada', 2.0)

def bielas(S):
    V = View(S, 107, 108, 2.4); S.text(99, 129.5, '4  BIELA (2,4:1)', 2.5, weight='bold'); S.text(99, 126, 'alumínio 2 mm, 2 peças', 2.0)
    L = L_BIELA; biela(V, (0, 0), (L, 0), fc=BIE['fc'], ec=BIE['ec'], lw=0.5)
    for x in (0, L): V.circle(x, 0, 1.05, fc='white', ec='k', lw=0.4, z=4)
    V.line([-3.6, L + 3.6], [0, 0], lw=0.25, c='0.35', ls=CL)
    S.dim_h(V.X(0), V.X(L), V.Y(-1.2), V.Y(-1.2), V.Y(-5.2), f'{f_(L)} ±0,1', h=2.2)
    S.dim_v(V.Y(-2.5), V.Y(2.5), V.X(L), V.X(L), V.X(L + 4.2), '5', h=2.1, left=False)
    S.leader(V.X(0.3), V.Y(0.9), V.X(3), V.Y(4.6), '2 furos ø2,1', h=2.0)
    V2 = View(S, 107, 84, 2.4)
    V2.rect(-2.5, 0, L + 2.5, 2, fc=BIE['fc'], ec=BIE['ec'], lw=0.5)
    S.dim_v(V2.Y(0), V2.Y(2), V2.X(L + 2.5), V2.X(L + 2.5), V2.X(L + 4.2), '2', h=2.1, left=False)
    S.text(99, 78.5, 'Usar a chapa dos discos\ntraseiros. Furar as duas\njuntas, para saírem iguais.', 1.9, va='top', linespacing=1.25)

def detalhe_guia(S):
    s = 1.45; V = View(S, 165, 88, s, x0=238, y0=22)
    S.text(159, 129.5, '1  GUIA DO PINO NO LIBERADOR (1,45:1)', 2.5, weight='bold'); S.text(159, 126, 'impressa na mesma peça, 10 mm de largura', 2.0)
    S.set_clip((V.X(238), V.Y(20), V.X(278.2), V.Y(41)))
    mpoly(V, TV.perfil_liberador(), 'petg', lw=0.4); S.set_clip(None)
    mpoly(V, TV.perfil_guia(), 'petg', lw=0.5)
    V.rect(XT - 2.05, R_GUIA, XT + 2.05, T.ESPIGA_OD / 2, fc='white', ec='k', lw=0.35, z=4)
    V.line([XT, XT], [R_GUIA - 2, 39], lw=0.25, c='0.35', ls=CL, zorder=5)
    S.dim_h(V.X(256), V.X(268), V.Y(R_GUIA), V.Y(R_GUIA), V.Y(20.0), '12', h=2.0)
    S.dim_h(V.X(XT - 2.05), V.X(XT + 2.05), V.Y(37.4), V.Y(37.4), V.Y(39.8), 'ø4,1', h=2.0)
    S.dim_v(V.Y(R_GUIA), V.Y(T.ESPIGA_OD / 2), V.X(268), V.X(278), V.X(278) + 3.5, '13,4', h=2.0, left=False)
    S.leader(V.X(251), V.Y(28.9), V.X(246), V.Y(25.0), 'rampa 45°', h=2.0, ha='right')
    S.text(159, 78.5, 'Face de dentro da guia em r 24,0.\nA rampa fica para a frente, para\nimprimir sem suporte.', 1.9, va='top', linespacing=1.25)

def folha2(pdf, png):
    S = Sheet('Trava da coifa', 'Liberador, disco com 2 bielas, servo DS3235', 2, N_FOLHAS, 'como indicado', footer=RODAPE)
    S.text(15, 287, 'FOGUETE TEIÚ - TRAVA DA COIFA (REV. 4)', 4.0, weight='bold', va='top')
    S.text(15, 280.6, 'Os números nos balões são os da lista de peças desta folha. A coifa inteira está na folha 3 da estrutura.', 2.1, va='top')
    corte(S); vista(S); pino(S); disco(S); bielas(S); detalhe_guia(S)
    S.text(15, 63, 'PEÇAS', 2.6, weight='bold')
    S.table(15, 61, [('nº', 7), ('peça', 68), ('qtd', 9), ('material e observação', 126)], [
        ('1', 'Liberador da coifa (provisório)', '1', 'PETG-CF; medir servo, tubo e casca antes de imprimir a peça definitiva'),
        ('2', 'Servo DS3235, 180°', '1', '29 kg·cm a 5 V (há versão de 23); caixa 40 x 20 x 38,5; medir orelhas e furação'),
        ('3', 'Disco de servo 25T, ø20', '1', 'alumínio, comprado; abrir 2 furos M2 (broca ø1,6)'),
        ('4', 'Biela', '2', 'alumínio 2 mm'),
        ('5', 'Pino de trava ø4 x 20', '2', 'aço prata; lubrificar com PTFE seco'),
        ('6', 'Parafuso M2 x 5 (biela no disco)', '2', 'aço 12.9, com trava-rosca; deixar 0,1 a 0,2 mm de folga para a biela girar'),
        ('7', 'Parafuso M2 x 10 + porca autotravante (pino)', '2', 'aço 12.9; porca do lado da ponta da coifa'),
        ('8', 'Parafuso M2,5 x 10 (orelhas do servo)', '4', 'furo ø2,2 no liberador; sem calço'),
        ('9', 'Antepara de compensado 2 x 6', '1', 'folha 8 da estrutura; entra por último; conector do servo colado atrás, junto do furo ø8'),
        ('10', 'Grampo U M5', '1', 'cortar a rosca a no máximo 3 mm da porca (passa a 1,4 mm da peça 7)'),
        ('11', 'Tubo superior', '1', '2 furos ø4,2 em x 262, a 0° e 180°'),
    ], h=1.9, row_h=3.75)
    F1, F2 = M.F_ARMADA + 10, 195.0 + 10
    (t1, _), (t2, _) = TV.torque(F1, .3), TV.torque(F2, .3); rec = [q['rec'] for q in pos(GIRO)]
    S.text(238, 120, 'CURSO DOS PINOS', 2.6, weight='bold')
    S.table(238, 118, [('giro do disco', 27), ('pino de 0° recua', 32), ('pino de 180° recua', 35), ('situação', 74)], [
        ('0°', '0', '0', 'travado: bielas alinhadas com o eixo do servo'),
        (f'{TV.giro_saida(0):.0f}° e {TV.giro_saida(1):.0f}°', '0,75 mm', '0,75 mm', 'cada pino acaba de sair do tubo'),
        ('35°', f_(rec[0]) + ' mm', f_(rec[1]) + ' mm', 'destravado: parar aqui'),
    ], h=2.0, row_h=4.1)
    notes(S, 238, 94, 'Notas', [
        f'Destravar é girar 35° no sentido horário, olhando de trás. Não passe disso: com atrito 0,3,\no pino de 0° emperra a partir de {TV.giro_emperra(.3):.0f}°.',
        f"Torque para soltar, com atrito 0,3 e carga de {F1:.0f} a {F2:.0f} N: {f_(t1)} a {f_(t2)} kg·cm. Folga de {f_(SV['torque_kgcm'] / t2)} vezes no servo de 23 kg·cm.",
        'Travado, a força dos pinos passa pelo eixo e não gira o servo. Um erro de 5° recua o pino só 0,05 mm.',
        'Montar: pinos nas guias, por dentro; bielas no disco e disco no servo; servo por trás, orelhas em x 248;\nparafusos M2 x 10 nos pinos; conferir o giro à mão; antepara.',
        'O atrito é suposto. Ensaiar 20 ciclos com a mola armada antes de voar. Conta em Calculo_forca_do_pino_rev4.',
    ], h=2.0, lh=3.7)
    S.save(pdf, png)
