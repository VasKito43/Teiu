"""Garra em 3D: montada, explodida, medidas e pecas"""
import math
import base as B
from comum import *
from garra3d import montagem, giro, direcao, escora
from rend import render
def garra(pdf, png):
    S = folha('Garra em 3D', 'Peça que prende as escoras no trilho e dá o ângulo', F_GARRA, 'indicada')
    S.text(15, 287, 'BASE DE LANÇAMENTO DO TEIÚ - GARRA', 4.0, weight='bold', va='top')
    # ---------- montada
    S.text(15, 276.5, 'MONTADA, VISTA DE TRÁS DO TRILHO', 2.6, weight='bold')
    W, H, x0, y0, L = 1700, 1700, 22, 124, 148; a, pr = render(montagem(85, 0, -115, 110, 150), (.62, .55, 1), (0, -22, 20), 312, W, H, lw=2.2); k = imagem(S, a, x0, y0, L)
    Q = lambda p: (x0 + pr(p)[0] * k, y0 + (H - pr(p)[1]) * k)
    v = direcao(85)
    LT = lambda c, z, sg=1: (sg * (40 + c * math.cos(math.radians(giro(85)))), c * math.sin(math.radians(giro(85))), z)
    for p, to, t, ha in (((0, 90, 0), (132, 268), 'trilho 40 x 40', 'left'), ((52, 38, 6), (150, 226), 'chapa da garra\n(item 6)', 'left'), ((0, B.GA_FS, 13), (62, 250), '2 x M8 x 16 + porca T\nprendem a garra no trilho', 'right'), (LT(28, 26), (152, 208), 'cantoneira C\n(item 8)', 'left'),
                         (LT(35, 42), (152, 191), 'M8 x 50, da escora', 'left'), (LT(-14, 42, -1), (66, 176), 'borboleta', 'left'), ((40 + 25 + v.x * 90, -90 * .9 - 8, 62), (152, 160), 'escora\n(item 4)', 'left')):
        q = Q(p); S.leader(q[0], q[1], to[0], to[1], t, h=2.1, ha=ha)
    # ---------- explodida
    S.text(184, 276.5, 'EXPLODIDA (lado direito; o esquerdo é espelhado)', 2.6, weight='bold')
    W, H, x0, y0, L = 2200, 1420, 190, 134, 212; a, pr2 = render(montagem(85, 1, -80, 80, 105, (1,)), (1.0, .62, .62), (32, -8, 150), 292, W, H, lw=2.2); k2 = imagem(S, a, x0, y0, L)
    Q = lambda p: (x0 + pr2(p)[0] * k2, y0 + (H - pr2(p)[1]) * k2); G = math.radians(giro(85)); lat = lambda c, z, dy=0: (40 + c * math.cos(G) + dy * math.sin(-G), c * math.sin(G) + dy * math.cos(G), z); zp = B.CH + B.H_FURO_L
    for p, to, n in (((14, 60, -20), (383, 262), 1), ((3, 25, 31), (343, 262), 2), ((48, -34, 72), (356, 178), 3), ((0, 25, 100), (298, 258), 4), ((0, 25, 128), (282, 246), 5), ((40, 4, 12), (398, 214), 6), ((40, 9, 40), (366, 246), 7), (lat(27, zp + 128 + 6, 17), (292, 224), 8), ((40, 0, 200), (258, 226), 9), (lat(75, zp + 128), (322, 168), 10), ((40 + 8 + v.x * 70, v.y * 70, zp + 262 + v.z * 70), (250, 160), 11), (lat(-60, zp + 262), (208, 222), 12)):
        q = Q(p); S.balloon(q[0], q[1], to[0], to[1], n)
    # ---------- chapa 1:1,5
    s = 1 / 1.5; V = View(S, 74, 78, s); S.text(15, 115, 'ITEM 6: CHAPA DA GARRA (1:1,5), aço 6 mm', 2.6, weight='bold')
    V.rect(-60, -40, 60, 40, fc='#b9cbe2', lw=.6, z=2); V.rect(-20, -47, 20, 47, fc='none', ec='0.45', lw=.3, ls=HID, z=2.5)
    for y in (25, -25): furo(V, 0, y, 8.5)
    for x in (40, -40): furo(V, x, 0, 10.5)
    S.dim_h(V.X(-40), V.X(40), V.Y(0), V.Y(0), V.Y(-40) - 7, '80', h=2.0); S.dim_h(V.X(-60), V.X(60), V.Y(-40), V.Y(-40), V.Y(-40) - 12, '120', h=2.0); S.dim_h(V.X(-60), V.X(0), None, None, V.Y(-40) - 17, '60', h=2.0) if False else None
    S.dim_v(V.Y(-25), V.Y(25), V.X(0), V.X(0), V.X(-60) - 4, '50', h=2.0); S.dim_v(V.Y(-40), V.Y(40), V.X(-60), V.X(-60), V.X(-60) - 10, '80', h=2.0)
    S.text(V.X(7), V.Y(28), '2 x ø8,5', 1.9); S.text(V.X(40), V.Y(-13), '2 x ø10,5', 1.9, ha='center'); S.text(V.X(22), V.Y(43), 'trilho por baixo', 1.8, color='0.35')
    # ---------- cantoneira C 1:1,5
    S.text(126, 115, 'ITEM 8: CANTONEIRA C (1:1,5), 4 peças', 2.6, weight='bold'); V = View(S, 138, 70, s)
    V.poly([(0, 0), (50.8, 0), (50.8, 4.76), (4.76, 4.76), (4.76, 50.8), (0, 50.8)], fc='#ecc07a', lw=.5, z=3); V.line([-4, 9], [36, 36], lw=.3, ls=CL, zorder=5); V.line([28, 28], [-4, 9], lw=.3, ls=CL, zorder=5)
    S.dim_v(V.Y(0), V.Y(36), V.X(0), V.X(0), V.X(0) - 4, '36', h=2.0); S.dim_h(V.X(0), V.X(28), V.Y(0), V.Y(0), V.Y(0) - 5, '28', h=2.0)
    V = View(S, 194, 70, s); V.rect(-20, 0, 20, 50.8, fc='#ecc07a', lw=.5, z=3); V.line([-20, 20], [4.76, 4.76], lw=.3, zorder=4); furo(V, 0, 36, 8.5); S.dim_h(V.X(-20), V.X(20), V.Y(0), V.Y(0), V.Y(0) - 5, '40', h=2.0); S.text(V.X(6), V.Y(43.5), 'ø8,5', 1.9)
    S.text(130, 56, 'aba deitada: ø10,5 a 28 da quina, no meio dos 40', 1.95)
    # ---------- pecas
    rows = [(1, 'Trilho 40 x 40, canal 8', '1'), (2, 'Porca T M8, no canal de trás', '2'), (3, 'Chapa da garra (item 6)', '1'), (4, 'Arruela M8', '2'), (5, 'Parafuso M8 x 16', '2'), (6, 'Porca M10 autotravante', '2'), (7, 'Arruela M10', '4'), (8, 'Cantoneira C (item 8)', '2'), (9, 'Parafuso M10 x 30, eixo do giro', '2'), (10, 'Parafuso M8 x 50 e arruela', '2'), (11, 'Escora (item 4)', '2'), (12, 'Borboleta M8 e arruela', '2')]
    S.table(222, 122, [('Nº', 8), ('Peça', 56), ('Qtd.', 10)], rows, h=1.95, row_h=4.5)
    notes(S, 304, 119, 'Cores e montagem', ['Vermelho: ajusta o ângulo. Aperto de 12 N.m.', 'Roxo: solta a escora para deitar o trilho,\nsem mexer no ângulo.', 'Aba em pé da cantoneira C sempre para FORA.\nPara dentro, sobram 14 mm entre elas e a chave\ndos M8 não entra.', 'M10: apertar até tirar a folga; a cantoneira\nainda tem que girar com a mão.',
          'Chave soquete 13 mm no M8: a passagem\nentre as cantoneiras é de 23 mm.', 'Folga até as aletas: 9,6 mm no ponto mais\napertado, de 70° a 90°.'], h=2.0, lh=3.55)
    S.save(pdf, png, dpi=150)
folha6 = garra
