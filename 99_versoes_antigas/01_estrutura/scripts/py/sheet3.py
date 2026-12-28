"""Folha 3 (rev. 1.3): coifa inteira impressa (casca + espiga numa peca so, sem fibra) com a trava de servo, antepara, degrau e perfil."""
import os
import math
import teiu as T, parts as P, mola as M, pecas_mola as PM, massas as MS
from drawlib import Sheet, View, MAT, mpoly, legend, notes
from sheet2 import baloes
RO_ = T.ESPIGA_OD / 2; RI_ = T.ESPIGA_ID / 2; RA_ = T.D_ANT_COIFA / 2
RHO_OG = (T.R_EXT ** 2 + T.L_COIFA ** 2) / (2 * T.R_EXT)
f_ = lambda v, d=1: f'{v:.{d}f}'.replace('.', ',')
CL = (0, (8, 2, 1.5, 2))


def polar(r, ang):
    a = math.radians(ang)
    return r * math.sin(a), r * math.cos(a)


def anel_pts(r0, r1, n=180):
    o = [(r1 * math.cos(2 * math.pi * k / n), r1 * math.sin(2 * math.pi * k / n)) for k in range(n + 1)]
    i = [(r0 * math.cos(2 * math.pi * k / n), r0 * math.sin(2 * math.pi * k / n)) for k in range(n, -1, -1)]
    return o + i


def letra(S, V, x, y, L, X, Y):
    S.line([V.X(x), V.X(X)], [V.Y(y), V.Y(Y)], lw=0.3)
    S.rect(V.X(X) - 2.1, V.Y(Y) - 2.1, V.X(X) + 2.1, V.Y(Y) + 2.1, fc='white', ec='k', lw=0.4, z=7)
    S.text(V.X(X), V.Y(Y), L, 2.0, ha='center', va='center', weight='bold', zorder=8)


def folha3(pdf, png):
    S = Sheet('Coifa', 'Coifa inteira impressa, trava de servo e antepara', 3, 8, '1:1 (degrau 5:1)')
    S.text(15, 287, 'FOGUETE TEIÚ - COIFA INTEIRA IMPRESSA EM 3D', 4.0, weight='bold', va='top')
    # ---------------- corte montado 1:1 ----------------
    yc = 230
    V = View(S, 20, yc, 1.0)
    S.text(15, 278, 'CORTE DA COIFA MONTADA NO PLANO 0°-180° (1:1), TRAVADA', 2.6, weight='bold')
    PM.desenha_coifa_trava(V, lw=0.35, carga=True, rebatidos=True, cabo=True)
    for s in (1, -1):
        V.rect(T.X_TUBO_SUP, s * T.R_INT, T.X_TUBO_SUP + 75, s * T.R_EXT, fc='none', ec='0.5', lw=0.25, ls=(0, (4, 2)), z=1)
    V.line([-6, 335], [0, 0], lw=0.25, c='0.35', ls=CL)
    baloes(S, V, [
        ((120, T.r_ogiva(120) - 0.9), (110, 42.5), 'coifa em peça única, PETG-CF, parede 2,0 mm'),
        ((165, T.r_ogiva(165) - 0.1), (160, 42.5), 'acabamento: epóxi, primer e tinta (0,15)'),
        ((8, 0.8), (14, 14), 'ponta maciça (20 mm)'),
        ((M.X_CARGA + 20, -10), (150, -45), f'carga útil 0,5 kg (modelo), x {M.X_CARGA:.0f}-{M.X_CARGA + M.L_CARGA:.0f}, até ø{T.D_CARGA_MAX:.0f}'),
        ((236, -5), (205, -42.5), 'servo MG996R (comprado), entra por trás'),
        ((M.X_ORELHA - 5, -11), (225, -45), f'nervuras do servo x {M.X_ORELHA - M.L_NERVURA:.0f}-{M.X_ORELHA:.0f} (atrás do plano)'),
        ((M.X_TRAVA - 0.5, 8), (246, 18), 'chifre duplo + varetas ø1,5 (corda de piano)'),
        ((M.X_TRAVA, 36.0), (258, 45), f'pino de trava ø4 aço (0° e 180°), x {M.X_TRAVA:.0f}'),
        ((M.X_TRAVA + 4, 33.0), (268, 42.5), 'bossa do pino 12 x 10 x 3 (furo ø4,1)'),
        ((226, 35.3), (236, 45), f'reforço: a parede engrossa de x {T.X_REFORCO:.0f} a {T.X_ESPIGA:.0f}'),
        ((254.5, 36.0), (249, 45), f'espiga ø{f_(T.ESPIGA_OD)} / ø{f_(T.ESPIGA_ID)}, 28 no tubo (mesma peça)'),
        ((273, 26.5), (282, 42.5), 'bossa ø10 + inserto M4x6 (4x, r 29, rebatida)'),
        ((289.5, -29), (290, -42.5), 'M4x20 ISO 7380 (4x)'),
        ((284, -12), (300, -20), 'antepara: 2 discos de compensado naval 6 mm'),
        ((272, -15.5), (276, -42.5), 'porca autotravante M5 + arruela (grampo U)'),
        ((312, 2), (327, 25), 'grampo U M5 inox (rosca ≥ 20 mm)'),
        ((305, 26), (300, 42.5), 'conector do servo (separa com a coifa)'),
        ((317, -T.R_EXT + 0.4), (318, -42.5), 'tubo superior (fantasma)'),
    ], 352, 272, 1, 70, 3.2, rb=1.8, h=1.5)
    # cotas
    y1, y2, y3 = yc - 47, yc - 51.5, yc - 56
    S.dim_h(V.X(0), V.X(250), V.Y(0), None, y2, f'250 (ogiva tangente ø{T.D_EXT:.0f}, R ogiva {f_(RHO_OG)})', h=1.9)
    S.dim_h(V.X(0), V.X(T.X_BAIA_REC), None, None, y3, f'{T.X_BAIA_REC:.0f} (coifa {T.X_ESP_FIM:.0f} + antepara {T.T_ANT_COIFA:.0f})', h=1.9)
    S.line([V.X(0), V.X(0)], [yc, y3 - 1.5], lw=0.25)
    S.line([V.X(250), V.X(250)], [V.Y(-T.R_EXT), y2 - 1.5], lw=0.25)
    S.line([V.X(T.X_BAIA_REC), V.X(T.X_BAIA_REC)], [V.Y(-RA_), y3 - 1.5], lw=0.25)
    for xa, xb, t in ((T.X_REFORCO, 250, '28'), (250, M.X_TRAVA, f'{M.X_TRAVA - 250:.0f}'), (M.X_TRAVA, T.X_ESP_FIM, f'{T.X_ESP_FIM - M.X_TRAVA:.0f}'),
                      (T.X_ESP_FIM, T.X_BAIA_REC, f'{T.T_ANT_COIFA:.0f}')):
        S.dim_h(V.X(xa), V.X(xb), None, None, y1, t, h=1.6)
    for xx in (T.X_REFORCO, M.X_TRAVA, T.X_ESP_FIM):
        S.line([V.X(xx), V.X(xx)], [V.Y(-RO_), y1 - 1.5], lw=0.2, c='0.3')
    # ---------------- base da coifa: corte 1:1 ----------------
    yE = 122
    x0b = 214.0
    VE = View(S, 22, yE, 1.0, x0=x0b)
    S.text(15, 167, 'BASE DA COIFA: CORTE 1:1', 2.4, weight='bold')
    S.set_clip((22, yE - 45, 22 + 70, yE + 45))
    mpoly(VE, P.coifa_petg(), 'petg', mirror=True)
    S.set_clip(None)
    for s in (1, -1):
        VE.line([x0b, x0b], [s * 33.2, s * 39.2], lw=0.35, ls=(0, (2, 1)), c='k', zorder=5)
    mpoly(VE, PM.bossa_pino(), 'petg', mirror=True)
    for s in (1, -1):
        VE.rect(M.X_TRAVA - 2.05, s * (RI_ - 3.0), M.X_TRAVA + 2.05, s * RO_, fc='white', ec='k', lw=0.25, z=4)
        mpoly(VE, [(x, s * y) for x, y in PM.bossa_m4()], 'petg', lw=0.3, ls=(0, (2, 1)))
        VE.rect(T.X_ESP_FIM - 8, s * M.R_PARAF_ANTEPARA - T.FURO_INSERTO_M4 / 2, T.X_ESP_FIM, s * M.R_PARAF_ANTEPARA + T.FURO_INSERTO_M4 / 2, fc='white', ec='k', lw=0.25, z=4)
    VE.rect(M.X_ORELHA - M.L_NERVURA, -11, M.X_ORELHA, 11, fc='none', ec='0.25', lw=0.3, ls=(0, (2.5, 1.5)), z=3)
    VE.line([x0b - 2, 282], [0, 0], lw=0.25, c='0.35', ls=CL)
    yb1, yb2 = yE - 42.0, yE - 46.5
    for xa, xb, t in ((T.X_REFORCO, T.X_ESPIGA, '8'), (T.X_ESPIGA, 250, '20'), (250, T.X_ESP_FIM, '28 (entra no tubo)')):
        S.dim_h(VE.X(xa), VE.X(xb), None, None, yb1, t, h=1.5)
    for xx, r in ((T.X_REFORCO, 37.8), (T.X_ESPIGA, 38.2), (250, 38.35), (T.X_ESP_FIM, RO_)):
        S.line([VE.X(xx), VE.X(xx)], [VE.Y(-r - 0.6), yb1 - 1.0], lw=0.2, c='0.3')
    S.dim_h(VE.X(T.X_ESP_FIM - 8), VE.X(T.X_ESP_FIM), VE.Y(24), VE.Y(24), yE + 21, '8', h=1.5)
    S.dim_v(VE.Y(-RO_), VE.Y(RO_), VE.X(T.X_ESP_FIM), VE.X(T.X_ESP_FIM), VE.X(T.X_ESP_FIM) + 5, f'ø{f_(T.ESPIGA_OD)}', h=1.7, left=False)
    S.line([VE.X(248), VE.X(251)], [VE.Y(38.35), yE + 41.5], lw=0.25); S.circle(VE.X(248), VE.Y(38.35), 0.35, fc='k', lw=0, z=11)
    S.text(VE.X(251.5), yE + 41.5, 'ø76,7 impresso; ø77 pronto', 1.5, va='center')
    S.text(VE.X(262), yE + 4, f'ø{f_(T.ESPIGA_ID)}\ninterno', 1.6, ha='center', va='center')
    S.text(VE.X(M.X_ORELHA - 5), yE - 14, 'nervuras\n(fora do plano)', 1.4, ha='center', va='top', color='0.3')
    # ---------------- espiga: vista de tras 1:1 ----------------
    V2 = View(S, 138, yE, 1.0)
    S.text(100, 167, 'BASE VISTA DE TRÁS (1:1)', 2.4, weight='bold')
    V2.poly(anel_pts(RI_, RO_), fc=MAT['petg']['fc'], ec=MAT['petg']['ec'], hatch=MAT['petg']['hatch'], lw=0.4, z=2)
    for ang in M.ANG_PARAF_ANTEPARA:
        X, Y = polar(M.R_PARAF_ANTEPARA, ang)
        V2.circle(X, Y, 5.0, fc=MAT['petg']['fc'], ec=MAT['petg']['ec'], lw=0.4, z=3)
        u = (X / M.R_PARAF_ANTEPARA, Y / M.R_PARAF_ANTEPARA); w = (-u[1], u[0]); re_ = 34.2
        V2.poly([(X + 5 * w[0], Y + 5 * w[1]), (re_ * u[0] + 5 * w[0], re_ * u[1] + 5 * w[1]), (re_ * u[0] - 5 * w[0], re_ * u[1] - 5 * w[1]), (X - 5 * w[0], Y - 5 * w[1])], fc=MAT['petg']['fc'], ec=MAT['petg']['ec'], lw=0.35, z=2.9)
        V2.circle(X, Y, 2.5, fc=MAT['latao']['fc'], ec='k', lw=0.3, z=4)
        V2.circle(X, Y, 1.8, fc='white', ec='k', lw=0.3, z=5)
    for sgn in (1, -1):
        a, t, h = M.BOSSA_PINO
        V2.rect(-t / 2, sgn * (RI_ - h), t / 2, sgn * (RI_ + 0.2), fc='#d7eaf9', ec=MAT['petg']['ec'], lw=0.35, z=3)
        V2.rect(-2.05, sgn * (RI_ - h), 2.05, sgn * RO_, fc='none', ec='k', lw=0.3, ls=(0, (2, 1)), z=4)
        xa = sgn * 21.0
        xr = math.sqrt(RI_ ** 2 - 11 ** 2)
        V2.poly([(xa, -11), (sgn * xr, -11), (sgn * RI_, 0), (sgn * xr, 11), (xa, 11)], fc='#d7eaf9', ec=MAT['petg']['ec'], lw=0.35, z=3)
        for sy in (1, -1):
            V2.circle(sgn * M.SERVO['FURO_ORELHA'][0] / 2, sy * M.SERVO['FURO_ORELHA'][1] / 2, 1.0, fc='white', ec='k', lw=0.3, z=4)
    V2.line([-44, 44], [0, 0], lw=0.25, c='0.4', ls=CL); V2.line([0, 0], [-42, 42], lw=0.25, c='0.4', ls=CL)
    for (x, y, L, X, Y) in ((27, 6, 'A', 41, 30), (0, 33, 'B', 12, 41), (*polar(29, 330), 'C', -36, 32), (24.75, -5, 'D', 41, -30)):
        letra(S, V2, x, y, L, X, Y)
    S.text(V2.X(0), V2.Y(39.5), '0°', 1.8, ha='center')
    S.dim_h(V2.X(21), V2.X(-21), V2.Y(-11), V2.Y(-11), V2.Y(-41), '42 entre nervuras', h=1.8)
    # ---------------- antepara 1:1 ----------------
    V1 = View(S, 226, yE, 1.0)
    S.text(188, 167, 'ANTEPARA (2 DISCOS DE COMPENSADO 6 mm, 1:1)', 2.4, weight='bold')
    mc = MAT['comp']
    V1.circle(0, 0, RA_, fc=mc['fc'], ec=mc['ec'], hatch=mc['hatch'], lw=0.4, z=2)
    for ang in M.ANG_PARAF_ANTEPARA:
        X, Y = polar(M.R_PARAF_ANTEPARA, ang); V1.circle(X, Y, 2.25, fc='white', ec='k', lw=0.35, z=4)
    for sy in (1, -1):
        V1.circle(0, sy * 15.5, 2.65, fc='white', ec='k', lw=0.35, z=4)
    X, Y = polar(M.R_FURO_CABO_ANT, M.ANG_FURO_CABO_ANT); V1.circle(X, Y, 4.0, fc='white', ec='k', lw=0.35, z=4)
    V1.rect(X - 12, Y - 1.5, X - 2, Y + 5.5, fc='none', ec='0.2', lw=0.35, ls=(0, (2, 1)), z=4)
    V1.line([-44, 44], [0, 0], lw=0.25, c='0.4', ls=CL); V1.line([0, 0], [-42, 42], lw=0.25, c='0.4', ls=CL)
    V1.circle(0, 0, M.R_PARAF_ANTEPARA, fc='none', ec='0.4', lw=0.25, ls=(0, (6, 1.5, 1, 1.5)))
    for (x, y, L, X, Y) in ((*polar(M.R_PARAF_ANTEPARA, 30), 'E', 30, 34), (0, 15.5, 'F', -22, 37), (*polar(M.R_FURO_CABO_ANT, 300), 'G', -38, 30), (-24, 15, 'H', -40, 8)):
        letra(S, V1, x, y, L, X, Y)
    S.dim_h(V1.X(-RA_), V1.X(RA_), V1.Y(0), V1.Y(0), V1.Y(-41), f'ø{f_(T.D_ANT_COIFA)}', h=1.9)
    S.text(V1.X(0), V1.Y(39.5), '0°', 1.8, ha='center')
    S.text(V1.X(39.5), V1.Y(-1), '90°', 1.8)
    # vista lateral (2 discos)
    xs0 = 270
    for k in range(2):
        S.rect(xs0 + 6 * k, yE - RA_, xs0 + 6 * (k + 1), yE + RA_, fc=mc['fc'], ec=mc['ec'], hatch=mc['hatch'], lw=0.4)
    for sy in (1, -1):
        S.rect(xs0 - 0.2, yE + sy * M.R_PARAF_ANTEPARA - 2.25, xs0 + 12.2, yE + sy * M.R_PARAF_ANTEPARA + 2.25, fc='white', ec='k', lw=0.25, ls=(0, (2, 1)), z=4)
        S.rect(xs0 - 0.2, yE + sy * 15.5 - 2.65, xs0 + 12.2, yE + sy * 15.5 + 2.65, fc='white', ec='k', lw=0.25, ls=(0, (2, 1)), z=4)
    S.dim_h(xs0, xs0 + 12, yE + RA_, yE + RA_, yE + RA_ + 3.5, '6 + 6', h=1.6)
    S.text(xs0 + 6, yE - RA_ - 2, 'frente | trás', 1.5, ha='center', va='top')
    S.text(xs0 + 15, yE + 20, 'colados com\nepóxi; borda\ne furos selados', 1.5, va='center')
    # ---------------- degrau 5:1 ----------------
    S.text(320, 167, 'DEGRAU COIFA / TUBO (5:1)', 2.2, weight='bold')
    e = 5.0
    VD = View(S, 322, 141 - 36 * e, e, x0=244.0)
    S.set_clip((322, 141 - 8, 322 + 12 * e, 141 + 4 * e))
    mpoly(VD, P.coifa_petg(), 'petg', lw=0.35)
    mpoly(VD, P.coifa_fibra(), 'epoxi', lw=0.2, z=3)
    mpoly(VD, P.tubo(T.X_TUBO_SUP + 0.05, T.X_BANDA), 'fibra', lw=0.35)
    S.set_clip(None)
    S.rect(322, 133, 382, 161, fc='none', ec='k', lw=0.35, z=9)
    for (x, r, ty, txt) in ((246.0, 38.40, 158, 'acabamento 0,15'), (253.5, 38.0, 151.5, 'tubo de fibra'), (254.5, 37.47, 145, 'folga 0,15 por lado'), (253.0, 36.0, 138.5, 'coifa impressa')):
        X, Y = VD.P(x, r)
        S.line([X, 384], [Y, ty], lw=0.25, zorder=10); S.circle(X, Y, 0.35, fc='k', lw=0, z=11); S.text(384.6, ty, txt, 1.5, va='center')
    # ---------------- vista 3D em corte ----------------
    import matplotlib.image as mpimg
    im = mpimg.imread(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'coifa3d.png'))
    S.text(300, 128.5, 'VISTA EM CORTE', 2.2, weight='bold')
    S.ax.imshow(im, extent=(306, 306 + 92, 95.5, 95.5 + 92 * im.shape[0] / im.shape[1]), zorder=0.5, aspect='auto', interpolation='lanczos')
    S.ax.set_xlim(0, S.W); S.ax.set_ylim(0, S.H); S.ax.set_aspect('equal')
    # ---------------- letras ----------------
    notes(S, 15, 73, 'Detalhes (letras)', [
        f'A nervuras do servo (x {M.X_ORELHA - M.L_NERVURA:.0f}-{M.X_ORELHA:.0f}); D 4 furos ø2,2 para M2,5x10 nas orelhas (49,5 x 10; medir o servo).',
        f'B bossas dos pinos 12 x 10 x 3 em x {M.X_TRAVA:.0f}, furo radial ø4,1 (0° e 180°).   C 4 bossas ø10 x 8, furo ø{f_(T.FURO_INSERTO_M4)} para inserto M4x6 (ø5), r 29.',
        'E 4 furos ø4,5 (M4) a 30°, 150°, 210°, 330°, r 29.   F 2 furos ø5,3 do grampo U (plano 0°-180°, 31 entre centros).',
        'G furo ø8 a 300°, r 22, com passa-fio de borracha (cabo do servo).   H suporte impresso do conector, colado na face de trás.',
        'E, F e G saem cortados nos 2 discos (DXF, folha 8); a borda ø74,0 é lixada depois da colagem.',
    ], h=1.65, lh=2.75)
    # ---------------- tabela do perfil ----------------
    rows = []
    for x in range(0, 251, 50):
        r = T.r_ogiva(x)
        rows.append((f'{x}', f'{2 * r:.2f}'.replace('.', ','), f'{2 * max(r - T.T_ACAB_COIFA, 0):.2f}'.replace('.', ','),
                     'maciço' if x <= 20 else f'{2 * (r - T.T_ACAB_COIFA - T.T_COIFA_PETG):.2f}'.replace('.', ',') if x < T.X_REFORCO else f_(T.ESPIGA_ID, 2)))
    S.text(15, 46, 'PERFIL DA OGIVA (ø em x)', 2.2, weight='bold')
    S.table(15, 44, [('x', 10), ('ø pronto', 17), ('ø impresso', 18), ('ø interno', 17)], rows, h=1.5, row_h=2.75)
    S.text(15, 23.0, f'ogiva tangente: R = {f_(RHO_OG)};\nr(x) = √(R² - (250 - x)²) + {f_(T.R_EXT)} - R', 1.45, va='top')
    notes(S, 84, 47.5, 'Impressão (K1 Max, PETG-CF)', [
        'Peça única, base na mesa, ponta para cima (276 mm).\nParede 2,0: 5 perímetros de 0,4, 100%, camada 0,2, com aba.',
        'Suporte só no degrau (x 250) e debaixo das 2 nervuras.',
        'Imprimir antes a prova (base, 46 mm) e testar no tubo pronto\ncom servo, pinos e antepara. Só depois a coifa toda.',
        'Espiga = ID medido do tubo - 0,3. Se o ID não for 75,1,\ncorrigir o modelo antes de imprimir.',
    ], h=1.55, lh=2.65)
    notes(S, 164, 47.5, 'Acabamento', [
        'Proteger com fita a espiga, o degrau e os furos.',
        'Lixar 120 (máscara PFF2: pó com carbono).',
        '1 demão fina de epóxi por fora e 1 por dentro.',
        'Epóxi + microesfera nos sulcos; lixar 220.',
        'Primer; lixa d\'água 400; tinta clara (no sol, a escura\nchega perto dos ~70 °C em que o PETG-CF amolece).',
    ], h=1.55, lh=2.65)
    A = {n: g for _, n, g, _, _ in MS.itens}
    g1 = lambda p: sum(v for k, v in A.items() if k.startswith(p))
    notes(S, 300, 91, 'Montagem e notas', [
        'Carga útil entra por trás, antes do servo; passa até ø41 entre\nas nervuras. Prender bem (suporte a definir).',
        'Antepara: colar os 2 discos (epóxi selando + epóxi com sílica),\nalinhados por 2 M4 nos furos E; 24 h; lixar a borda até ø74,0;\nselar borda e furos com epóxi.',
        '4 M4x20 ISO 7380 nos insertos; grampo U M5 com arruelas e\nporcas autotravantes: ele amarra a coifa ao cordão.',
        'Servo, varetas e pinos: desenho da recuperação.',
        f'Furar o tubo ø4,2 em x {M.X_TRAVA:.0f} ({M.X_TRAVA - 250:.0f} da boca) com a coifa montada\nna marca de 0°.',
        'Antes do voo: puxar a coifa com 30 kg pelo grampo U. Levar\numa reserva (pode rachar no pouso em chão duro).',
        f"Massas: coifa {g1('Coifa inteira'):.0f} g; acabamento {g1('Acabamento da coifa'):.0f} g; antepara {g1('Antepara'):.0f} g; servo e\ntrava {g1('Servo') + g1('Chifre') + g1('2 pinos'):.0f} g; fixadores {g1('4 parafusos M4x20') + g1('Grampo U M5 inox + 2 porcas autotravantes + arruelas (coifa)'):.0f} g.",
    ], h=1.5, lh=2.6)
    S.save(pdf, png)


if __name__ == '__main__':
    from matplotlib.backends.backend_pdf import PdfPages
    with PdfPages('saida/f3.pdf') as pdf:
        folha3(pdf, 'saida/f3.png')
    print('ok')
