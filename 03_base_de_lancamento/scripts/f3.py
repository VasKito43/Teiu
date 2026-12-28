"""Folha 3: dobradica, garra, escoras, batente"""
import math
import base as B
from comum import *
def folha3(pdf, png):
    S = folha('Dobradiça, garra e escoras', 'Tudo que prende no trilho, sem furar o perfil', 3, 'indicada')
    S.text(15, 287, 'BASE DE LANÇAMENTO DO TEIÚ - DOBRADIÇA, GARRA E ESCORAS', 4.0, weight='bold', va='top')
    # ---- dobradica montada de lado 1:2, trilho a 85
    V = View(S, 60, 205, .5, 0, B.Z_PIV); S.text(15, 276.5, 'DOBRADIÇA MONTADA, DE LADO (1:2)', 2.6, weight='bold'); el = 85
    V.poly([B.P(el, s, d) for s, d in ((297, 0), (530, 0), (530, 40), (297, 40))], fc=C_AL, lw=.5, z=3)
    for d in (16, 24): V.line(*zip(B.P(el, 297, d), B.P(el, 530, d)), lw=.3, zorder=3.5)
    V.rect(-20, B.Z_PIV - 105, 20, B.Z_PIV + 25, fc=C_TB, lw=.5, z=3)
    pts = [(B.S_PIV - 60, B.OR_D0), (B.S_PIV + 60, B.OR_D0), (B.S_PIV + 60, 0), (B.S_PIV + 25, B.OR_D1), (B.S_PIV - 25, B.OR_D1), (B.S_PIV - 60, 0)]
    V.poly([B.P(el, s, d) for s, d in pts], fc=C_ACO, lw=.6, z=5, alpha=.82)
    for q in (-35, 35): V.circle(*B.P(el, B.S_PIV + q, 20), 7, fc='#6b7482', lw=.35, z=7)
    V.circle(0, B.Z_PIV, 10.5, fc='#6b7482', lw=.4, z=7); V.circle(0, B.Z_PIV, 6, fc=C_ACO, lw=.3, z=7.5)
    S.leader(V.X(0), V.Y(B.Z_PIV), 104, 214, 'M12 x 80, porca\nautotravante (gira)'); a = B.P(el, B.S_PIV + 35, 20); S.leader(V.X(a[0]), V.Y(a[1]), 28, 243, '4 x M8 x 16\n+ porca T', ha='right') if False else S.leader(V.X(a[0]), V.Y(a[1]), 92, 243, '2 x M8 x 16 + porca T\nde cada lado')
    a = B.P(el, B.S_PIV - 48, -8); S.leader(V.X(a[0]), V.Y(a[1]), 92, 178, 'item 5: orelha\n(2, uma de cada lado)'); S.leader(V.X(12), V.Y(B.Z_PIV - 100), 92, 160, 'item 3: mastro'); a = B.P(el, 520, 6); S.leader(V.X(a[0]), V.Y(a[1]), 92, 262, 'item 1: trilho')
    # ---- corte no pivo (de frente) 1:2
    V = View(S, 158, 205, .5, 0, 0); S.text(134, 276.5, 'DOBRADIÇA, DE TRÁS (1:2)', 2.6, weight='bold')
    V.rect(-20, -105, 20, 125, fc=C_AL, lw=.5, z=2); V.rect(-20, -105, 20, 25, fc=C_TB, lw=.5, z=3)
    for sg in (1, -1):
        V.rect(*sorted((sg * 21.6, sg * 27.6))[:1], -60, sorted((sg * 21.6, sg * 27.6))[1], 60, fc=C_ACO, lw=.5, z=4)
        for q in (-35, 35):
            V.rect(*sorted((sg * 20, sg * 21.6))[:1], q - 8, sorted((sg * 20, sg * 21.6))[1], q + 8, fc='#444', lw=.2, z=4); V.rect(*sorted((sg * 27.6, sg * 29.2))[:1], q - 8, sorted((sg * 27.6, sg * 29.2))[1], q + 8, fc='#444', lw=.2, z=4); V.rect(*sorted((sg * 29.2, sg * 34.6))[:1], q - 7, sorted((sg * 29.2, sg * 34.6))[1], q + 7, fc='#6b7482', lw=.3, z=5)
    V.rect(-30, -6, 40, 6, fc=C_ACO, lw=.3, z=6); V.rect(-37.8, -9.5, -30, 9.5, fc='#6b7482', lw=.3, z=6); V.rect(30, -9.5, 41, 9.5, fc='#6b7482', lw=.3, z=6.5)
    S.dim_h(V.X(-27.6), V.X(27.6), V.Y(60), V.Y(60), V.Y(60) + 5, '55,2', h=2.0); S.leader(V.X(20.8), V.Y(35), V.X(48), V.Y(48), 'arruela M8 (1,6)\nentre orelha\ne trilho'); S.text(V.X(0), V.Y(100), 'trilho', 1.9, ha='center', zorder=9); S.text(V.X(0), V.Y(-90), 'mastro', 1.9, ha='center', zorder=9)
    # ---- orelha 1:2 (s na vertical, d na horizontal: esquerda = lado do foguete)
    V = View(S, 252, 219, .5, -12.5, 0); S.text(218, 276.5, 'ITEM 5: ORELHA (1:2), 2 peças, aço 6 mm', 2.6, weight='bold')
    X = lambda d: -d
    V.poly([(X(35), -60), (X(35), 60), (X(0), 60), (X(-60), 25), (X(-60), -25), (X(0), -60)], fc='#cfd5de', lw=.6, z=2)
    furo(V, X(20), 35, 8.5); furo(V, X(20), -35, 8.5); furo(V, X(-35), 0, 12.5)
    S.dim_h(V.X(X(35)), V.X(X(20)), V.Y(60), V.Y(35), V.Y(60) + 4, '15', h=2.0); S.dim_h(V.X(X(20)), V.X(X(-35)), None, V.Y(0), V.Y(60) + 4, '55', h=2.0)
    S.dim_h(V.X(X(35)), V.X(X(0)), V.Y(-60), V.Y(-60), V.Y(-60) - 4.5, '35', h=2.0); S.dim_h(V.X(X(35)), V.X(X(-60)), None, V.Y(-25), V.Y(-60) - 9.5, '95', h=2.0)
    S.dim_v(V.Y(-35), V.Y(35), V.X(X(20)), V.X(X(20)), V.X(X(35)) - 4, '70', h=2.0); S.dim_v(V.Y(-60), V.Y(60), V.X(X(35)), V.X(X(35)), V.X(X(35)) - 10, '120', h=2.0); S.dim_v(V.Y(-25), V.Y(25), V.X(X(-60)), V.X(X(-60)), V.X(X(-60)) + 4, '50', h=2.0, left=False)
    S.leader(V.X(X(20)), V.Y(35), V.X(X(-30)), V.Y(50), '2 x ø8,5'); S.leader(V.X(X(-35)), V.Y(0), V.X(X(-72)), V.Y(-46), 'ø12,5')
    # ---- garra 1:2
    V = View(S, 357, 244, .5); S.text(318, 276.5, 'ITEM 6: GARRA (1:2), aço 6 mm', 2.6, weight='bold')
    V.rect(-60, -40, 60, 40, fc='#cfd5de', lw=.6, z=2)
    for y in (25, -25): furo(V, 0, y, 8.5)
    for x in (40, -40): furo(V, x, 0, 10.5)
    S.dim_h(V.X(-40), V.X(40), V.Y(0), V.Y(0), V.Y(-40) - 4.5, '80', h=2.0); S.dim_h(V.X(-60), V.X(60), V.Y(-40), V.Y(-40), V.Y(-40) - 9.5, '120', h=2.0)
    S.dim_v(V.Y(-25), V.Y(25), V.X(0), V.X(0), V.X(-60) - 3.5, '50', h=2.0); S.dim_v(V.Y(-40), V.Y(40), V.X(60), V.X(60), V.X(60) + 4, '80', h=2.0, left=False)
    S.text(V.X(6), V.Y(30), '2 x ø8,5 (trilho)', 1.8, va='bottom'); S.text(V.X(0), V.Y(-14), '2 x ø10,5 (cantoneiras C)', 1.8, ha='center') if False else S.text(V.X(33), V.Y(-13), '2 x ø10,5', 1.8, ha='center', va='top')
    # ---- cantoneira C 1:2
    V = View(S, 330, 167, .5); S.text(318, 200, 'ITEM 8: CANTONEIRA C (1:2), 4 peças', 2.6, weight='bold')
    V.poly([(0, 0), (50.8, 0), (50.8, 4.76), (4.76, 4.76), (4.76, 50.8), (0, 50.8)], fc='#77808f', lw=.5, z=3); V.line([-4, 9], [36, 36], lw=.3, ls=CL); V.line([28, 28], [-4, 9], lw=.3, ls=CL)
    S.dim_v(V.Y(0), V.Y(36), V.X(0), V.X(0), V.X(0) - 4, '36', h=2.0); S.dim_h(V.X(0), V.X(28), V.Y(0), V.Y(0), V.Y(0) - 4.5, '28', h=2.0)
    S.text(V.X(62), V.Y(48), 'largura 40, furos no meio\naba em pé: ø8,5 (escora)\naba deitada: ø10,5 (giro)', 1.95, va='top', linespacing=1.35)
    # ---- escora (interrompida) 1:2
    S.text(15, 146, 'ITEM 4: ESCORA (1:2, interrompida), 2 peças, metalon 30 x 30 x 1,5', 2.6, weight='bold'); V = View(S, 25, 128, .5)
    for x0, x1 in ((0, 110), (150, 260)): V.rect(x0, -15, x1, 15, fc=C_TB2, lw=.5, z=2)
    for x in (110, 150): S.line([V.X(x) + k for k in (0, 1, -1, 0)], [V.Y(-19), V.Y(-3), V.Y(3), V.Y(19)], lw=.5, zorder=5)
    furo(V, 15, 0, 8.5); furo(V, 245, 0, 8.5); S.center(V.X(-8), V.Y(0), V.X(268), V.Y(0))
    S.dim_h(V.X(0), V.X(15), V.Y(-15), V.Y(0), V.Y(-15) - 4, '15', h=2.0); S.dim_h(V.X(15), V.X(245), None, V.Y(0), V.Y(-15) - 4, f_(B.L_ESC), h=2.0); S.dim_h(V.X(0), V.X(260), V.Y(-15), V.Y(-15), V.Y(-15) - 9.5, f_(B.L_ESC_T), h=2.0)
    S.text(V.X(20), V.Y(15) + 1.5, 'ø8,5 nas duas paredes', 1.8)
    # ---- garra montada de lado 1:2 (trilho na vertical)
    V = View(S, 200, 116, .5); S.text(180, 149, f'GARRA MONTADA (1:2), em 3D na folha {F_GARRA}', 2.6, weight='bold')
    V.rect(-40, -62, 0, 55, fc=C_AL, lw=.5, z=2); V.line([-24, -24], [-62, 55], lw=.3); V.line([-16, -16], [-62, 55], lw=.3)
    V.rect(-10, -36, -4, -14, fc='#555', lw=.3, z=4); V.rect(-10, 14, -4, 36, fc='#555', lw=.3, z=4)
    V.rect(0, -40, 6, 40, fc=C_ACO, lw=.5, z=5)
    for y in (25, -25): V.rect(6, y - 8, 7.6, y + 8, fc='#444', lw=.2, z=6); V.rect(7.6, y - 7, 13, y + 7, fc='#6b7482', lw=.3, z=6); V.rect(-8, y - 4, 6, y + 4, fc=C_ACO, lw=.25, z=5.5)
    V.rect(6, -20, 10.76, 20, fc='#77808f', lw=.45, z=7); V.rect(10.76, -20, 56.8, 20, fc='#8a93a2', lw=.45, z=7)
    c, s_ = .364, .931   # inclinacao da escora em relacao a normal
    p = (42, 0); pt = lambda t, l: (p[0] + t * c - l * s_, p[1] - t * s_ - l * c)
    V.poly([pt(-15, -15), pt(55, -15), pt(55, 15), pt(-15, 15)], fc=C_TB2, lw=.5, z=8, alpha=.9); V.circle(*p, 7, fc='#6b7482', lw=.35, z=9)
    S.leader(V.X(42), V.Y(0), V.X(82), V.Y(24), 'M8 x 50 + borboleta\n(solta para baixar o trilho)'); S.leader(V.X(10), V.Y(25), V.X(82), V.Y(52), '2 x M8 x 16 + porca T\n(solta, corre e ajusta o ângulo)'); S.leader(V.X(8), V.Y(-17), V.X(82), V.Y(-10), 'cantoneira C gira num\nM10 x 30 preso na garra'); S.leader(*[V.X(pt(50, 0)[0]), V.Y(pt(50, 0)[1])], V.X(82), V.Y(-38), 'escora')
    # ---- batente 1:1 (corte longitudinal do canal da frente)
    V = View(S, 25, 62, 1.0); S.text(15, 98, 'BATENTE NO CANAL (1:1), corte ao longo do trilho; ponta de baixo à esquerda', 2.6, weight='bold')
    V.rect(0, -20, 95, 0, fc=C_AL, lw=.5, z=2); V.rect(0, 0, 95, 10, fc='white', lw=.4, z=2); V.line([0, 95], [10, 10], lw=.6); V.line([0, 95], [6.19, 6.19], lw=.25, ls=HID)
    s_bt = B.X_SAIDA - B.X_BT
    for x0 in (s_bt - 7 - 20, s_bt - 7 - 41): V.rect(x0, .3, x0 + 20, 6.0, fc='#6b7482', lw=.45, z=4); V.rect(x0 + 6, 6.0, x0 + 14, 9.4, fc='#6b7482', lw=.35, z=4); V.rect(x0 + 7, 0, x0 + 13, 9, fc='#3b4350', lw=.3, z=5)
    V.rect(s_bt - 7, .8, s_bt + 7, 5.5, fc='#e08a4f', lw=.5, z=4); V.rect(s_bt - 3.8, 5.5, s_bt + 3.8, 10.3, fc='#e08a4f', lw=.5, z=4); V.rect(s_bt - 8, 10.3, s_bt + 8, 14, fc='#e08a4f', lw=.5, z=4)
    V.rect(0, 14, 95, 15, fc='#f6e27a', lw=.4, z=3); V.line([0, 0], [10, 15], lw=.3, ls=HID)
    S.dim_h(V.X(0), V.X(s_bt), V.Y(-20), V.Y(0), V.Y(-20) - 5, f_(s_bt), h=2.0); S.leader(V.X(s_bt + 5), V.Y(12), V.X(74), V.Y(24), 'botão de trás do foguete'); S.leader(V.X(s_bt - 17), V.Y(7), V.X(28), V.Y(24), '2 porcas T com M8 x 12\nsem cabeça apertado no fundo', ha='center') if False else S.leader(V.X(s_bt - 41), V.Y(7), V.X(-4), V.Y(24), '2 porcas T, M8 x 12 sem\ncabeça, contra o fundo', ha='left')
    S.text(V.X(48), V.Y(-11), 'trilho', 1.9, ha='center')
    notes(S, 222, 81, 'Notas', ['O trilho não leva furo: tudo prende com porca T nos canais.', 'Usar porca T de encaixe pela ponta do canal: colocar as 8 antes de montar\n(4 nas laterais, 2 atrás, 2 na frente).' + (' As 8 da emenda: folha 5.' if B.EMENDA else ''),
          'Apertar M8 no alumínio com ~12 N.m; M10 no aço com ~30 N.m; o M12 da\ndobradiça só encosta, para girar.', 'Conferir depois de montar: nada passa da face da frente do trilho.', 'As aletas passam rente ao trilho. Não inverter as cantoneiras C nem deixar\nparafuso mais comprido que o da lista (folga calculada: ~10 mm).'], h=2.05, lh=3.7)
    S.save(pdf, png, dpi=150)
