"""Folha 1: conjunto (vista lateral, vista de frente, carregamento, lista de pecas, angulo x garra)"""
import math
import base as B
from comum import *

def rail_side(V, el, z=5):
    V.poly([B.P(el, s, d) for s, d in ((0, 0), (B.L_RAIL, 0), (B.L_RAIL, 40), (0, 40))], fc=C_AL, lw=0.5, z=z)
    V.line(*zip(B.P(el, 0, 20 + 4), B.P(el, B.L_RAIL, 20 + 4)), lw=0.2, zorder=z + 1); V.line(*zip(B.P(el, 0, 20 - 4), B.P(el, B.L_RAIL, 20 - 4)), lw=0.2, zorder=z + 1)
def emenda(V, el):
    if not B.EMENDA: return
    a, b = B.S_EM - B.EM_L / 2, B.S_EM + B.EM_L / 2; h = B.EM_H / 2
    V.poly([B.P(el, s, d) for s, d in ((a, 20 - h), (b, 20 - h), (b, 20 + h), (a, 20 + h))], fc=C_ACO, lw=.4, z=6.5); V.line(*zip(B.P(el, B.S_EM, 0), B.P(el, B.S_EM, 40)), lw=.6, zorder=7)
def orelha_pts(el):
    p = [(B.S_PIV - 60, B.OR_D0), (B.S_PIV + 60, B.OR_D0), (B.S_PIV + 60, 0), (B.S_PIV + 25, B.OR_D1), (B.S_PIV - 25, B.OR_D1), (B.S_PIV - 60, 0)]
    return [B.P(el, s, d) for s, d in p]
def foguete(V, el, z=7):
    up = [(x, ogiva(x)) for x in range(0, 251, 10)] + [(1128, 38.5), (1178, 30.5)]
    V.poly([B.fog(el, x, r) for x, r in up + [(x, -r) for x, r in reversed(up)]], fc='#f7f4ec', lw=0.4, z=z)
    k = math.cos(math.pi / 4); F = [(0, 0), (65.3, 90.07), (109.66, 93.86), (108.87, 0)]
    for sg in (1, -1):
        V.poly([B.fog(el, 1004.1 + a, sg * k * (38.5 + b)) for a, b in F], fc='#e9b59f', lw=0.35, z=z + .5 if sg > 0 else 4)
    for xb in (B.X_BF, B.X_BT):
        a, b = B.P(el, B.X_SAIDA - xb, 40), B.P(el, B.X_SAIDA - xb, 44); V.line([a[0], b[0]], [a[1], b[1]], lw=2.2, c='k', zorder=z + 2)
def pe_lateral(V, prof=560):
    c = 1 / math.sqrt(2)
    for sx in (1, -1):
        V.rect(*sorted((sx * (B.R0 + 0) * c, sx * B.R1 * c))[:1], B.Z_PE, sorted((sx * B.R0 * c, sx * B.R1 * c))[1], B.Z_PE_T, fc=C_TB, lw=0.4, z=3)
        x = sx * B.R_PE['P4'] * c; V.rect(x - 6, 0, x + 6, B.Z_PE_T + 22, fc=C_ACO, lw=0.25, z=4); V.rect(x - 11, 0, x + 11, 8, fc=C_ACO, lw=0.25, z=4)
        x = sx * B.R_PE['P5'] * c; V.rect(x - 6, -prof, x + 6, B.Z_PE_T + 8, fc='#444', lw=0.2, z=2.5)
def folha1(pdf, png):
    S = folha('Conjunto da base', 'Trilho ' + ('de 2 + 2 m com emenda' if B.EMENDA else 'inteiro de 4 m') + ', base em X, dobradiça, escoras', 1, '1:20')
    S.text(15, 287, 'BASE DE LANÇAMENTO DO TEIÚ - CONJUNTO', 4.0, weight='bold', va='top')
    el = 85; s = 1 / 20
    # ---------- lateral
    V = View(S, 66, 46, s); S.text(15, 276.5, 'VISTA LATERAL (1:20), trilho a 85°', 2.6, weight='bold')
    V.line([-900, 1000], [0, 0], lw=0.8, c='#6d7a4c'); pe_lateral(V)
    V.rect(-125, B.Z_PE_T, 125, B.Z_CH, fc=C_ACO, lw=0.4, z=4); V.rect(-20, B.Z_CH, 20, B.Z_PIV + 25, fc=C_TB, lw=0.5, z=4)
    V.poly(perfil_defletor(), fc=C_DEF, lw=0.4, z=4.5)
    rail_side(V, el); emenda(V, el); V.poly(orelha_pts(el), fc=C_ACO, lw=0.4, z=6); V.circle(0, B.Z_PIV, 7, fc='white', lw=0.4, z=8)
    ga = B.garra(el); V.poly([B.P(el, ga + a, b) for a, b in ((-40, 0), (40, 0), (40, -6), (-40, -6))], fc=C_ACO, lw=0.4, z=6)
    p = B.P(el, ga, B.D_ALTO); q = (B.XB, B.Z_BAIXO); ux, uz = q[0] - p[0], q[1] - p[1]; L = math.hypot(ux, uz); ux, uz = ux / L, uz / L
    V.poly([(p[0] - 15 * ux - 15 * uz, p[1] - 15 * uz + 15 * ux), (q[0] + 15 * ux - 15 * uz, q[1] + 15 * uz + 15 * ux), (q[0] + 15 * ux + 15 * uz, q[1] + 15 * uz - 15 * ux), (p[0] - 15 * ux + 15 * uz, p[1] - 15 * uz - 15 * ux)], fc=C_TB2, lw=0.4, z=4.2)
    foguete(V, el)
    t, jx, jz = B.jato(el); n = B.fog(el, B.X_SAIDA, 0)
    V.poly([(n[0] - 14, n[1]), (n[0] + 14, n[1]), (jx + 45, jz + 26), (jx - 45, jz - 26)], fc='#f3b45c', ec='none', alpha=.6, z=3.6)
    top = B.P(el, 4000, 40)[1]
    S.dim_v(V.Y(0), V.Y(top), V.X(300), V.X(250), 109, f'{top/1000:.2f} m'.replace('.', ','), left=False)
    S.dim_v(V.Y(0), V.Y(B.Z_PIV), V.X(-750), V.X(-30), 23, '950')
    S.dim_h(V.X(-B.R_PE['P5'] * .7071), V.X(B.R_PE['P5'] * .7071), V.Y(-560), V.Y(-560), 15.5, '1436 (entre estacas)', h=2.1) if False else None
    def bal(pt, to, n): S.balloon(V.X(pt[0]), V.Y(pt[1]), to[0], to[1], n)
    bal(B.P(el, 3300, 20), (92, 215), 1); bal((0, 520), (84, 72), 3); bal((-650, 60), (20, 60), 2) if False else bal((-600, 60), (24, 57), 2)
    bal(B.P(el, B.S_PIV + 40, 2), (84, 98), 5); bal(B.P(el, ga, -4), (92, 133), 6); bal((p[0] + (q[0] - p[0]) * .3, p[1] + (q[1] - p[1]) * .3), (98, 116), 4)
    bal((-330, 135), (24, 66), 9); bal((B.R_PE['P5'] * .7071, -300), (110, 36), 10); bal((B.R_PE['P4'] * .7071, 40), (110, 52), 11); bal((100, B.Z_PE_T + 3), (84, 58), 7)
    bal(B.P(el, 40, 34), (42, 84), 13)
    if B.EMENDA: bal(B.P(el, B.S_EM + 60, 10), (92, 160), 15)
    S.text(V.X(-430), V.Y(1250), 'Teiú', 2.4, ha='right'); S.line([V.X(-425), V.X(B.fog(el, 420, 20)[0])], [V.Y(1262), V.Y(B.fog(el, 420, 20)[1])], lw=.3)
    # ---------- frente (visto do lado do jato), trilho projetado
    V = View(S, 163, 46, s); S.text(122, 276.5, 'VISTA DE FRENTE (1:20)', 2.6, weight='bold')
    V.line([-880, 880], [0, 0], lw=0.8, c='#6d7a4c'); pe_lateral(V)
    V.rect(-125, B.Z_PE_T, 125, B.Z_CH, fc=C_ACO, lw=0.4, z=4); V.rect(-20, B.Z_CH, 20, B.Z_PIV + 25, fc=C_TB, lw=0.5, z=4)
    zb = B.P(el, ga, B.D_ALTO)[1]
    for sy in (1, -1):
        a = (sy * 43, zb); b = (sy * (B.XB + 3), B.Z_BAIXO); ux, uz = b[0] - a[0], b[1] - a[1]; L = math.hypot(ux, uz); ux, uz = ux / L, uz / L
        V.poly([(a[0] - 15 * uz, a[1] + 15 * ux), (b[0] - 15 * uz, b[1] + 15 * ux), (b[0] + 15 * uz, b[1] - 15 * ux), (a[0] + 15 * uz, a[1] - 15 * ux)], fc=C_TB2, lw=0.4, z=4.2)
    z0, z1 = B.P(el, 0, 40)[1], B.P(el, 4000, 40)[1]
    V.rect(-60, zb - 40, 60, zb + 40, fc=C_ACO, lw=0.4, z=5); V.rect(-20, z0, 20, z1, fc=C_AL, lw=0.5, z=6); V.rect(-4, z0, 4, z1, fc='#6f7d8c', lw=0.2, z=6.1)
    if B.EMENDA:
        za, zb2 = B.P(el, B.S_EM - 150, 40)[1], B.P(el, B.S_EM + 150, 40)[1]; V.line([-20, 20], [(za + zb2) / 2] * 2, lw=.6, zorder=8)
        for sy in (1, -1): V.rect(min(sy * 20, sy * 26.35), za, max(sy * 20, sy * 26.35), zb2, fc=C_ACO, lw=.3, z=6)
    for sy in (1, -1): V.rect(*sorted((sy * 21.6, sy * 27.6))[:1], B.Z_PIV - 60, sorted((sy * 21.6, sy * 27.6))[1], B.Z_PIV + 60, fc=C_ACO, lw=.3, z=6)
    zf = lambda x: B.fog(el, x, 0)[1]
    up = [(x, ogiva(x)) for x in range(0, 251, 10)] + [(1128, 38.5), (1178, 30.5)]
    V.poly([(r, zf(x)) for x, r in up] + [(-r, zf(x)) for x, r in reversed(up)], fc='#f7f4ec', lw=0.4, z=7)
    k = .7071; F = [(0, 0), (65.3, 90.07), (109.66, 93.86), (108.87, 0)]
    for sg in (1, -1): V.poly([(sg * k * (38.5 + b), zf(1004.1 + a)) for a, b in F], fc='#e9b59f', lw=.35, z=7.2)
    V.rect(-200, B.DEF_Z1, 200, B.DEF_Z0, fc=C_DEF, lw=0.4, z=4.5); V.rect(-200, 0, 200, B.DEF_Z1, fc=C_DEF, lw=0.4, z=4.5); V.rect(-30, B.DEF_Z0, 30, B.DEF_Z0 + 60, fc=C_DEF, lw=.4, z=4.6)
    S.dim_h(V.X(-B.R_PE['P5'] * .7071), V.X(B.R_PE['P5'] * .7071), V.Y(-560), V.Y(-560), 15.5, f"{2*B.R_PE['P5']*.7071:.0f} entre estacas", h=2.1)
    # ---------- lista
    x0 = 214
    M = B.massas()
    rows = [(1, 'Trilho', 'perfil de alumínio 40 x 40, canal 8, ' + ('2000 mm' if B.EMENDA else '4000 mm'), 2 if B.EMENDA else 1, '5' if B.EMENDA else '-'), (2, 'Pé', 'metalon 40 x 40 x 2, 1015 mm', 4, '2'), (3, 'Mastro', 'metalon 40 x 40 x 2, 889 mm', 1, '2'),
            (4, 'Escora', 'metalon 30 x 30 x 1,5, ' + f'{B.L_ESC_T:.0f}' + ' mm', 2, '3'), (5, 'Orelha da dobradiça', 'chapa de aço 6 mm, 120 x 95', 2, '3'), (6, 'Garra', 'chapa de aço 6 mm, 120 x 80', 1, '3'),
            (7, 'Chapa central', 'chapa de aço 6 mm, 250 x 250', 1, '2'), (8, 'Cantoneiras A, B e C', 'cantoneira 2" x 3/16", 400 mm no total', 8, '2 e 3'), (9, 'Defletor', 'chapa de aço 3 mm, 400 x 650, dobrada', 1, '4'),
            (10, 'Estaca', 'vergalhão 12,5 mm (1/2"), 780 mm, com gancho', 4, '4'), (11, 'Nivelador', 'parafuso M12 x 120 rosca total + 2 porcas', 4, '2'), (12, 'Porca T', 'M8, para perfil 40 canal 8', B.N_PT, '3 e 5' if B.EMENDA else '3'), (13, 'Batente', '2 porcas T (item 12) + M8 x 12 sem cabeça', 1, '3'), (14, 'Botão (no foguete)', 'PETG-CF impresso + M4 x 20 cabeça chata', 2, '4')]
    if B.EMENDA: rows.append((15, 'Chapa da emenda', 'barra chata 1.1/4" x 1/4", 300 mm', 2, '5'))
    S.text(x0, 280, 'LISTA DE PEÇAS', 2.8, weight='bold')
    y = S.table(x0, 277.5, [('Nº', 8), ('Peça', 40), ('Material e medida', 92), ('Qtd.', 11), ('Folha', 14)], rows, h=2.05, row_h=4.6)
    S.text(x0, y - 4, f"Massa total: {f_(sum(M.values()))} kg. Peça mais comprida: {'2 m' if B.EMENDA else 'o trilho, 4 m'}. Parafusos de cada junta: folhas 2 a {5 if B.EMENDA else 4}.", 2.05)
    # ---------- carregamento
    yb = 141; V = View(S, x0 + 24, yb, 1 / 25); S.text(x0, yb + 52, 'POSIÇÃO DE CARREGAMENTO (1:25), escoras soltas da garra', 2.6, weight='bold')
    V.line([-800, 3800], [0, 0], lw=0.8, c='#6d7a4c'); pe_lateral(V, 120); V.rect(-125, B.Z_PE_T, 125, B.Z_CH, fc=C_ACO, lw=0.4, z=4); V.rect(-20, B.Z_CH, 20, B.Z_PIV + 25, fc=C_TB, lw=0.5, z=4)
    V.poly(perfil_defletor(), fc=C_DEF, lw=0.4, z=4.5)
    rail_side(V, 0); emenda(V, 0); V.poly(orelha_pts(0), fc=C_ACO, lw=0.4, z=6); V.circle(0, B.Z_PIV, 7, fc='white', lw=0.4, z=8); foguete(V, 0)
    for a, b in ((2700, 2520), (2700, 2880)): V.line([a, b], [985, 0], lw=1.2, c='#8a6a30')
    S.dim_v(V.Y(0), V.Y(985), V.X(1900), V.X(1900), V.X(1800), '985'); S.text(V.X(2900), V.Y(450), 'cavalete\n(altura 985)', 2.1, va='center')
    S.arrow(V.X(3500), V.Y(1080), V.X(3380), V.Y(1430), both=False); S.text(V.X(3340), V.Y(1360), 'levantar: ~7 kgf', 2.1, ha='right', va='center')
    # ---------- angulo
    S.text(x0, 116, 'ÂNGULO E POSIÇÃO DA GARRA', 2.8, weight='bold')
    rows = [(f'{e}°', f'{B.garra(e):.0f}', {70: 'limite da LASC', 75: 'faixa normal da LASC', 80: 'nominal da LASC', 85: 'voo de teste (LASC e AEB)', 90: 'vertical'}[e]) for e in (70, 75, 80, 85, 90)]
    S.table(x0, 113.5, [('Trilho', 14), ('Garra a (mm)', 24), ('Uso', 47)], rows, h=2.05, row_h=4.6)
    S.text(x0, 82.5, 'Garra: centro da chapa, medido da ponta de baixo do trilho.\nValor de partida; o ângulo final é o do nível digital. Como ajustar: folha ' + f'{F_ANG}.', 2.0, va='top', linespacing=1.35)
    notes(S, x0 + 92, 116, 'Notas', ['Tudo parafusado, sem solda. Porcas autotravantes,\nmenos nos niveladores e na garra (borboleta).', 'Furar os tubos aos pares, com gabarito, e tirar rebarba.',
          'Tratar com zarcão e tinta; o defletor fica sem tinta.', 'Estacas obrigatórias: cada uma deve segurar 30 kgf\n(testar com balança de mão).', 'Vento máximo para lançar: 30 km/h (AEB).', 'O canal da frente do trilho fica livre de ponta a ponta;\nsó o batente entra nele.'], h=2.05, lh=3.7)
    S.save(pdf, png, dpi=150)
