"""Folha 2: base em X (planta, chapa central, pe, mastro, junta do mastro)"""
import math
import base as B
from comum import *
c45 = 1 / math.sqrt(2)
def pe_planta(V, ang, z=3):
    a = math.radians(ang); u = (math.cos(a), math.sin(a)); n = (-u[1], u[0]); Q = lambda r, l: (r * u[0] + l * n[0], r * u[1] + l * n[1])
    V.poly([Q(B.R0, -20), Q(B.R1, -20), Q(B.R1, 20), Q(B.R0, 20)], fc=C_TB, lw=.45, z=z)
    for k, d in (('P1', 8.5), ('P2', 8.5), ('P3', 10.5), ('P4', 12.5), ('P5', 16)): furo(V, *Q(B.R_PE[k], 0), d, z=z + 5, cruz=False)
def folha2(pdf, png):
    S = folha('Base em X', 'Chapa central, pés, mastro e cantoneiras', 2, 'indicada')
    S.text(15, 287, 'BASE DE LANÇAMENTO DO TEIÚ - BASE EM X', 4.0, weight='bold', va='top')
    # planta
    V = View(S, 96, 192, .1); S.text(15, 276.5, 'BASE VISTA DE CIMA (1:10)', 2.6, weight='bold')
    for a in (45, 135, 225, 315): pe_planta(V, a)
    V.rect(-125, -125, 125, 125, fc=C_ACO, lw=.45, z=4, alpha=.85); V.rect(-20, -20, 20, 20, fc='white', lw=.6, z=9); V.rect(-18, -18, 18, 18, fc='#dfe7e2', lw=.3, z=9)
    for x, y in ((50, 0), (-50, 0), (0, 50), (0, -50)): V.rect(x - (15 if x else 30), y - (15 if y else 30), x + (15 if x else 30), y + (15 if y else 30), fc='#77808f', lw=.3, z=8)
    V.rect(B.DEF_X1, -200, B.DEF_X0, 200, fc=C_DEF, lw=.4, z=7, alpha=.55)
    S.arrow(V.X(-560), V.Y(0), V.X(-790), V.Y(0), both=False); S.text(V.X(-680), V.Y(25), 'jato', 2.1, ha='center'); S.text(V.X(-330), V.Y(-12), 'defletor', 2.1, ha='center', zorder=12)
    S.text(V.X(330), V.Y(-12), 'escoras deste lado', 2.1, ha='center')
    r = B.R_PE['P5'] * c45
    S.dim_h(V.X(-r), V.X(r), V.Y(-r), V.Y(-r), V.Y(-840), f'{2*r:.0f}'); S.dim_v(V.Y(-r), V.Y(r), V.X(r), V.X(r), V.X(840), f'{2*r:.0f}', left=False)
    S.balloon(V.X(520), V.Y(520), V.X(420), V.Y(700), 2); S.balloon(V.X(100), V.Y(-60), V.X(230), V.Y(-200), 7); S.balloon(V.X(B.R_PE['P4'] * c45), V.Y(-B.R_PE['P4'] * c45), V.X(520), V.Y(-770), 11); S.balloon(V.X(r), V.Y(r), V.X(600), V.Y(790), 10)
    S.balloon(V.X(50), V.Y(10), V.X(210), V.Y(170), 8)
    # chapa central 1:2
    V = View(S, 248, 209, .4); S.text(194, 276.5, 'ITEM 7: CHAPA CENTRAL (1:2,5), aço 6 mm', 2.6, weight='bold')
    V.rect(-125, -125, 125, 125, fc='#cfd5de', lw=.6, z=2)
    for a in (45, 135, 225, 315):
        for k in ('P1', 'P2'): furo(V, B.R_PE[k] * math.cos(math.radians(a)), B.R_PE[k] * math.sin(math.radians(a)), 8.5)
        q = math.radians(a); u = (math.cos(q), math.sin(q)); n = (-u[1], u[0])
        for l in (20, -20): V.line([30 * u[0] + l * n[0], 170 * u[0] + l * n[0]][:1] + [min(max(156 * u[0] + l * n[0], -125), 125)], [30 * u[1] + l * n[1]] + [min(max(156 * u[1] + l * n[1], -125), 125)], lw=.25, c='0.45', ls=HID)
    for x, y in ((50, 0), (-50, 0), (0, 50), (0, -50)): furo(V, x, y, 10.5)
    V.rect(-20, -20, 20, 20, fc='none', lw=.3, ls=HID, z=3); S.text(V.X(0), V.Y(0), 'mastro', 1.8, ha='center', va='center')
    p1, p2 = B.R_PE['P1'] * c45, B.R_PE['P2'] * c45
    S.dim_h(V.X(-p2), V.X(p2), V.Y(p2), V.Y(p2), V.Y(125) + 3.5, f_(2 * p2)); S.dim_h(V.X(-p1), V.X(p1), V.Y(-p1), V.Y(-p1), V.Y(-125) - 5.5, f_(2 * p1)); S.dim_h(V.X(-125), V.X(125), V.Y(-125), V.Y(-125), V.Y(-125) - 11.5, '250')
    S.dim_v(V.Y(-50), V.Y(50), V.X(0), V.X(0), V.X(-125) - 3.5, '100') if False else S.text(V.X(0), V.Y(-125) - 15.5, 'furos ø10,5 a 50 do centro; tracejado: pés, por baixo da chapa', 1.9, ha='center', va='top')
    S.leader(V.X(p2), V.Y(p2), V.X(125) + 5, V.Y(p2) + 6, '8 furos ø8,5\n(pés, M8)'); S.leader(V.X(50), V.Y(0), V.X(125) + 5, V.Y(0), '4 furos ø10,5\n(cantoneiras,\nM10)')
    # pe 1:5
    V = View(S, 20, 84, .2); S.text(15, 103, 'ITEM 2: PÉ (1:5), 4 peças, metalon 40 x 40 x 2', 2.6, weight='bold')
    V.rect(0, -20, B.L_PE, 20, fc=C_TB, lw=.5, z=2); S.center(V.X(-15), V.Y(0), V.X(B.L_PE + 15), V.Y(0))
    names = {'P1': ('ø8,5', 8.5), 'P2': ('ø8,5', 8.5), 'P3': ('ø10,5', 10.5), 'P4': ('ø12,5', 12.5), 'P5': ('ø16', 16)}
    us = {'P1': 'chapa', 'P2': 'chapa', 'P3': 'escora', 'P4': 'nivelador', 'P5': 'estaca'}
    for i, (k, r_) in enumerate(B.R_PE.items()):
        x = r_ - B.R0; furo(V, x, 0, names[k][1])
        yd = V.Y(-20) - 4 - 4.6 * i; S.dim_h(V.X(0), V.X(x), V.Y(-20) if i == 0 else None, V.Y(-20), yd, f_(x), h=2.0)
    S.line([V.X(0)] * 2, [V.Y(-20) - .8, V.Y(-20) - 29], lw=.25)
    S.dim_h(V.X(0), V.X(B.L_PE), None, V.Y(-20), V.Y(-20) - 27, f_(B.L_PE), h=2.0)
    for k, dx in (('P1', -3), ('P2', 6), ('P3', -8), ('P4', 0), ('P5', 9)): S.text(V.X(B.R_PE[k] - B.R0) + dx, V.Y(20) + 1.6 + (3.2 if k == 'P4' else 0), f'{names[k][0]} {us[k]}', 1.8, ha='center')
    S.text(20, 45, 'Todos os furos atravessam as duas paredes, na linha de centro.', 2.0)
    # mastro 1:5
    y1 = 30; V = View(S, 20, y1, .2); S.text(15, 36.5, 'ITEM 3: MASTRO (1:5), metalon 40 x 40 x 2', 2.6, weight='bold') if False else None
    ox = 238; V = View(S, ox, 106, .175); S.text(ox - 3, 118, 'ITEM 3: MASTRO (1:5,7), metalon 40 x 40 x 2', 2.6, weight='bold') if False else None
    S.text(236, 122, 'ITEM 3: MASTRO (1:6), metalon 40 x 40 x 2', 2.6, weight='bold')
    for j, (yc, tit, hs) in enumerate(((112, 'frente e trás (x)', ((20, 10.5), (B.DEF_Z0 + 15 - B.Z_CH, 8.5), (B.DEF_Z0 + 42 - B.Z_CH, 8.5))), (85, 'laterais (y)', ((35, 10.5), (B.Z_PIV - B.Z_CH, 12.5))))):
        V = View(S, 240, yc, 1 / 6); V.rect(0, -20, B.L_MASTRO, 20, fc=C_TB, lw=.5, z=2); S.center(V.X(-15), V.Y(0), V.X(B.L_MASTRO + 15), V.Y(0))
        for i, (x, d) in enumerate(hs):
            furo(V, x, 0, d); S.dim_h(V.X(0), V.X(x), None, V.Y(-20), V.Y(-20) - 3.6 - 4.4 * i, f_(x), h=2.0)
            S.text(V.X(x) + (0 if i != 1 or j else -4), V.Y(20) + 1.2, f'ø{f_(d)}', 1.8, ha='center')
        S.line([V.X(0)] * 2, [V.Y(-20) - .8, V.Y(-20) - 14.5], lw=.25); S.text(V.X(B.L_MASTRO) + 1.5, V.Y(0), tit.replace(' (', '\n('), 1.8, va='center')
        S.text(V.X(0) - 1.5, V.Y(0), 'base', 1.8, ha='right', va='center')
        if j: S.dim_h(V.X(0), V.X(B.L_MASTRO), None, V.Y(-20), V.Y(-20) - 12.8, f_(B.L_MASTRO), h=2.0)
    # junta do mastro 1:2
    V = View(S, 368, 222, .5, 0, B.Z_CH); S.text(332, 276.5, 'JUNTA DO MASTRO (1:2)', 2.6, weight='bold')
    z0 = B.Z_CH; V.rect(-72, z0 - 6, 72, z0, fc=C_ACO, lw=.5, z=3); V.rect(-20, z0, 20, z0 + 95, fc=C_TB, lw=.5, z=3); V.line([-18, -18], [z0, z0 + 95], lw=.25, ls=HID); V.line([18, 18], [z0, z0 + 95], lw=.25, ls=HID)
    for sg in (1, -1):
        V.poly([(sg * 20, z0), (sg * 70.8, z0), (sg * 70.8, z0 + 4.76), (sg * 24.76, z0 + 4.76), (sg * 24.76, z0 + 50.8), (sg * 20, z0 + 50.8)], fc='#77808f', lw=.45, z=5)
        parafuso(V, sg * 50, z0 + 4.76 + 2, z0 - 6 - 14, 10); V.rect(sg * 50 - 8.5, z0 - 17, sg * 50 + 8.5, z0 - 8, fc='#6b7482', lw=.3, z=9)
    parafuso(V, z0 + 20, -26.8, 40, 10, vert=False); V.rect(26.8, z0 + 11.5, 36, z0 + 28.5, fc='#6b7482', lw=.3, z=9)
    V.circle(0, z0 + 35, 8.5, fc='#6b7482', lw=.3, z=9)
    S.leader(V.X(33), V.Y(z0 + 20), V.X(26), V.Y(z0 + 66), 'M10 x 70\n(2, cruzados)'); S.leader(V.X(50), V.Y(z0 + 9), V.X(58), V.Y(z0 + 36), '4 x M10\nx 30'); S.leader(V.X(-24), V.Y(z0 + 45), V.X(-60), V.Y(z0 + 74), 'cantoneiras\nA e B', ha='center', va='bottom') if False else S.text(V.X(-66), V.Y(z0 + 62), 'cantoneiras\nA e B', 2.0)
    # cantoneiras
    S.text(332, 192, 'ITEM 8: CANTONEIRAS (1:2)', 2.6, weight='bold')
    for x0, nome, h, q in ((341, 'A (2 peças)', 20, 'faces x'), (383, 'B (2 peças)', 35, 'faces y')):
        V = View(S, x0, 146, .5); V.poly([(0, 0), (50.8, 0), (50.8, 4.76), (4.76, 4.76), (4.76, 50.8), (0, 50.8)], fc='#77808f', lw=.5, z=3)
        V.line([-4, 9], [h, h], lw=.3, c='0.2', ls=CL); V.line([30, 30], [-4, 9], lw=.3, c='0.2', ls=CL)
        S.dim_v(V.Y(0), V.Y(h), V.X(0), V.X(0), V.X(0) - 4, f'{h}', h=2.0); S.dim_h(V.X(0), V.X(30), V.Y(0), V.Y(0), V.Y(0) - 4.5, '30', h=2.0); S.text(V.X(14), V.Y(56), nome, 2.0, weight='bold'); S.text(V.X(14), V.Y(40), f'{q}\nlargura 60\n2 furos ø10,5\nno meio', 1.9, va='top', linespacing=1.3)
    notes(S, 236, 63, 'Montagem', ['Pés por baixo da chapa: 2 M8 x 60 em cada, com arruela dos dois lados.', 'Nivelador: M12 com a cabeça no chão, uma porca por baixo e outra por cima do pé.\nNivelar a chapa central e apertar; o pé fica a ~40 mm do chão.'], h=2.05, lh=3.7)
    S.save(pdf, png, dpi=150)
