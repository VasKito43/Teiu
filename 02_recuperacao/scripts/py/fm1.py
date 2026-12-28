"""Folha 1: arranjo geral da recuperacao com mola (visao geral 1:5 + corte 1:1 em duas linhas + lista de pecas)."""
import math
import teiu as T, parts as P, mola as M, pecas_mola as PM
from drawlib import Sheet, View, MAT, mpoly, legend, notes
from secao import corte

RODAPE = 'Foguete Teiú - recuperação com mola - rev. 3 - 20/12/2026'
N_FOLHAS = 5

ITENS = [  # n, texto da legenda
    (1, 'Coifa: casca PETG-CF 1,2 + 1 camada de fibra (folha 3 da estrutura)'),
    (2, 'Carga útil 0,5 kg (modelo; tracejada)'),
    (3, f'Espiga PETG-CF ø74,8/ø68,8 × {T.L_ESPIGA:.0f} ({T.X_ESP_FIM - 250:.0f} no tubo), nervuras, bossas'),
    (4, 'Servo MG996R (≥ 9 kg·cm), eixo para trás, na base da coifa'),
    (5, 'Chifre duplo + 2 varetas de aço ø1,5 (corda de piano)'),
    (6, f'Pino de trava aço ø4 h8 × 20 (2x, 0° e 180°, x {M.X_TRAVA:.0f})'),
    (7, f'Antepara da coifa: 2 discos de compensado naval 6 mm, x {T.X_ANT_COIFA:.0f}-{T.X_BAIA_REC:.0f}'),
    (8, 'M4x20 ISO 7380 + inserto M4 de latão (4x, rebatidos)'),
    (9, 'Grampo U M5 inox da coifa: amarra a coifa no cordão'),
    (10, 'Conector de separação do servo (3 vias, sem trava)'),
    (11, f'Tubo superior de fibra ø77/ø75,1 (furos ø4,2 em x {M.X_TRAVA:.0f} e x {M.X_PINO_ARMAR:.0f})'),
    (12, 'Cordão trecho A + elo 1 (5 mm) preso no 9: a coifa não se solta'),
    (13, 'Drogue cruciforme 0,48 m (só na config. B)'),
    (14, 'Paraquedas principal 2,10 m dobrado (sem manta Nomex)'),
    (15, 'Cordão de choque 4,0 m, fita tubular 16 mm, em Z'),
    (16, 'Laçada C + elo 3 (5 mm), atravessa o furo ø24 do 17'),
    (17, 'Pistão PETG-CF ø74,5 com saia de 30 mm (folha 3)'),
    (18, f'Mola comprada ø{M.D_EXT_MOLA:.0f} × {M.L_LIVRE:.0f}, arame 3,5, 65Mn, {M.N_TOTAL:.0f} espiras; armada 40 mm, {M.F_ARMADA:.0f} N'),
    (19, 'Assento da mola PETG-CF ø74,5/ø56 × 4 + 3 parafusos 3,5 × 10'),
    (20, 'Grampo U M5 da tampa (ancoragem do cordão)'),
    (21, 'Porca borboleta + contraporca M5 (2x, 90°/270°, tracejadas)'),
    (22, 'Tampa da baia: 2 discos de compensado naval 6 mm (ø74,8 / ø70,6)'),
    (23, f'Luva da baia de eletrônica PETG-CF, {T.X_LUVA:.0f}-{T.X_LUVA_FIM:.0f} (estrutura rev. 1)'),
    (24, 'Cabo do servo, 3 vias, junto da parede a 315° (rebatido)'),
    (25, f'Pino de armar ø4 (2x, 0°/180°, x {M.X_PINO_ARMAR:.0f}): sai antes do voo'),
    (26, f'Furo de ventilação ø2,5 em x {M.X_FURO_VENT:.0f} (90°, fora do plano)'),
]


def pacote(V, lw=0.3):
    c = PM.COR
    d = M.DX
    V.rect(334 + d, -26, 345 + d, 26, fc=c['cord']['fc'], ec=c['cord']['ec'], lw=lw * 0.6, hatch='oo', z=1)       # trecho A + elo, em volta do grampo
    V.rect(361 + d, -33, 375 + d, 33, fc=c['drogue']['fc'], ec=c['drogue']['ec'], lw=lw * 0.6, z=2)
    V.rect(375 + d, -35.5, 510 + d, 35.5, fc=c['main']['fc'], ec=c['main']['ec'], lw=lw * 0.6, z=2)
    V.rect(510 + d, -34, 570 + d, 34, fc=c['cord']['fc'], ec=c['cord']['ec'], lw=lw * 0.6, hatch='oo', z=2)
    # destorcedor + elo
    V.rect(570 + d, -6, 586 + d, 6, fc=c['cord']['fc'], ec=c['cord']['ec'], lw=lw * 0.6, hatch='oo', z=3)
    V.rect(586 + d, -4, 605 + d, 4, fc='none', ec=MAT['aco']['ec'], lw=lw * 1.2, z=6)


def corte_mola(V, lw=0.3, detalhe=True):
    """corte longitudinal da frente (coifa ate a baia de eletronica) na versao com mola"""
    PM.desenha_coifa_trava(V, lw=lw, rebatidos=detalhe, cabo=detalhe)
    PM.desenha_tubo(V, T.X_TUBO_SUP, T.X_BANDA, lw=lw)
    PM.desenha_tubo(V, T.X_TUBO_INF, T.X_TUBO_INF_FIM, lw=lw)
    mpoly(V, P.banda(), 'petg', mirror=True, lw=lw)
    mpoly(V, P.luva(), 'petg', mirror=True, lw=lw)
    PM.desenha_baia(V, armado=True, lw=lw, rebatidos=detalhe)
    pacote(V, lw)
    if detalhe:
        # furos dos pinos de armar (x 600) com os pinos
        for s in (1, -1):
            V.rect(M.X_PINO_ARMAR - 2, s * (M.PISTAO_OD / 2 - M.T_SAIA - 0.8), M.X_PINO_ARMAR + 2, s * (T.R_EXT + 2.5), fc=MAT['nailon']['fc'], ec=MAT['nailon']['ec'], lw=lw * 0.6, z=7)
            V.rect(M.X_PINO_ARMAR - 4, s * (T.R_EXT + 2.5), M.X_PINO_ARMAR + 4, s * (T.R_EXT + 4.0), fc=MAT['nailon']['fc'], ec=MAT['nailon']['ec'], lw=lw * 0.6, z=7)
        # cabo do servo ao longo da parede (315 graus, rebatido em cima) ate a passagem da tampa
        V.line([PM.X_ANT + 24, 356 + M.DX, 356 + M.DX, T.X_TAMPA + 12], [26.5, 26.5, 36.6, 36.6], lw=0.9, c=PM.COR['cabo']['ec'], zorder=6)
        V.line([T.X_TAMPA - 1, T.X_TAMPA + 12], [33, 33], lw=0.9, c=PM.COR['cabo']['ec'], zorder=6)
        V.line([T.X_TAMPA - 1, T.X_TAMPA - 1], [33, 36.6], lw=0.9, c=PM.COR['cabo']['ec'], zorder=6)


def folha1(pdf, png):
    S = Sheet('Arranjo da recuperação com mola', 'Corte 1:1 em duas linhas (mola armada), visão geral e peças', 1, N_FOLHAS, '1:1 (visão geral 1:5)', footer=RODAPE)
    S.text(15, 287, 'FOGUETE TEIÚ - RECUPERAÇÃO COM MOLA - ARRANJO GERAL', 4.0, weight='bold', va='top')
    S.text(15, 281.5, 'Mola armada empurra pistão, pacote e coifa; 2 pinos recolhidos por um servo soltam a coifa, que segue amarrada no cordão.', 2.4, va='top')
    # ---------- visao geral 1:5 ----------
    s = 0.2
    V0 = View(S, 30, 264.5, s)
    corte(V0, rec=False, elet=True, lw=0.25, aletas=False)
    V0.rect(T.X_ESPIGA - 2, -37.5, T.X_BAIA_REC + 1, 37.5, fc='white', ec='none', z=3)
    V0.rect(T.X_ESPIGA, -45, T.X_BAIA_REC, -37.4, fc='white', ec='none', z=3)
    corte_mola(V0, lw=0.2, detalhe=False)
    S.text(15, 274.8, 'VISÃO GERAL (1:5, sem aletas)', 2.4, weight='bold')
    # cotas das baias na visao geral (em cima)
    yv = V0.Y(T.R_EXT) + 2.2
    S.dim_h(V0.X(T.X_BAIA_REC), V0.X(T.X_TAMPA), V0.Y(T.R_EXT), V0.Y(T.R_EXT), yv, f'baia de recuperação {T.X_TAMPA - T.X_BAIA_REC:.0f}', h=1.9)
    S.dim_h(V0.X(T.X_ELET_INI), V0.X(T.X_ELET_FIM), V0.Y(T.R_EXT), V0.Y(T.R_EXT), yv, f'eletrônica {T.X_ELET_FIM - T.X_ELET_INI:.0f} (era 114)', h=1.9)
    XA0, XA1, XB0, XB1 = 200, 440, 420, 668
    for (xa, xb, nome) in ((XA0, XA1, 'A'), (XB0, XB1, 'B')):
        y = V0.Y(-T.R_EXT) - 1.8 - (1.6 if nome == 'B' else 0)
        S.line([V0.X(xa), V0.X(xa), V0.X(xb), V0.X(xb)], [y + 1.2, y, y, y + 1.2], lw=0.45, c='#b00000')
        S.text((V0.X(xa) + V0.X(xb)) / 2 + (8 if nome == 'B' else -4), y - 0.6, f'linha {nome}', 2.0, ha='center', va='top', color='#b00000')
    # ---------- linha A ----------
    yA0 = 196.0
    VA = View(S, 25, yA0, 1.0, x0=XA0)
    S.set_clip((VA.X(XA0), yA0 - 50, VA.X(XA1), yA0 + 45))
    corte_mola(VA)
    S.set_clip(None)
    S.text(15, 248.5, 'LINHA A (1:1): base da coifa, trava e frente do pacote', 2.7, weight='bold')
    VA.line([XA0 - 4, XA1 + 2], [0, 0], lw=0.25, c='0.4', ls=(0, (8, 2, 1.5, 2)))
    for xx in (XA0, XA1):
        S.line([VA.X(xx)] * 2, [VA.Y(-44), VA.Y(44)], lw=0.3, c='0.5', ls=(0, (1, 1.5)))
    yA = VA.Y(-T.R_EXT) - 6
    S.dim_h(VA.X(250), VA.X(M.X_TRAVA), VA.Y(-T.R_EXT), VA.Y(-T.R_EXT), yA, f'{M.X_TRAVA - 250:.0f}', h=2.0)
    S.dim_h(VA.X(M.X_TRAVA), VA.X(T.X_BAIA_REC), VA.Y(-T.R_EXT), VA.Y(-4), yA, f'{T.X_BAIA_REC - M.X_TRAVA:.0f}', h=2.0)
    S.dim_h(VA.X(T.X_ESPIGA), VA.X(T.X_ESP_FIM), VA.Y(-T.R_EXT), VA.Y(-T.R_EXT), yA - 8, f'espiga {T.L_ESPIGA:.0f} ({T.X_ESP_FIM - 250:.0f} no tubo)', h=2.0)
    xp0 = M.X_PISTAO_ARM - M.T_PISTAO
    S.dim_h(VA.X(T.X_BAIA_REC), VA.X(XA1), VA.Y(-4), None, yA - 8, f'pacote {xp0 - T.X_BAIA_REC:.0f} até o pistão (continua na linha B)', h=2.0)
    for xx, lab in ((250, 'x 250'), (M.X_TRAVA, f'{M.X_TRAVA:.0f}'), (T.X_BAIA_REC, f'{T.X_BAIA_REC:.0f}')):
        S.text(VA.X(xx), VA.Y(T.R_EXT) + 1.5, lab, 1.8, ha='center', color='#1f3f7f')
    # ---------- linha B ----------
    yB0 = 84.0
    VB = View(S, 25, yB0, 1.0, x0=XB0)
    S.set_clip((VB.X(XB0), yB0 - 45, VB.X(XB1), yB0 + 45))
    corte_mola(VB)
    PM.desenha_furo_tubo(VB, M.X_FURO_VENT, 2.5, s=(1,))
    S.set_clip(None)
    S.text(15, 136.5, 'LINHA B (1:1): fim do pacote, pistão, mola armada, tampa e começo da baia de eletrônica', 2.7, weight='bold')
    VB.line([XB0 - 4, XB1 + 4], [0, 0], lw=0.25, c='0.4', ls=(0, (8, 2, 1.5, 2)))
    for xx in (XB0, XB1):
        S.line([VB.X(xx)] * 2, [VB.Y(-44), VB.Y(44)], lw=0.3, c='0.5', ls=(0, (1, 1.5)))
    yB = VB.Y(-T.R_EXT) - 9
    S.dim_h(VB.X(M.X_PISTAO_ARM), VB.X(M.X_ASSENTO), VB.Y(-30), VB.Y(-M.ASSENTO_OD / 2), yB, f'{M.L_ARMADA:.0f} mola armada', h=1.9)
    S.dim_h(VB.X(M.X_ASSENTO), VB.X(T.X_TAMPA), None, None, yB, '4', h=1.9)
    S.dim_h(VB.X(M.X_PISTAO_LIV), VB.X(M.X_ASSENTO), VB.Y(-30), None, yB - 8, f'{M.L_LIVRE:.0f} mola livre: o pistão anda {M.CURSO:.0f}', h=1.9)
    S.dim_h(VB.X(xp0), VB.X(M.X_PISTAO_ARM + M.L_SAIA), None, None, yB - 15, f'pistão {M.T_PISTAO + M.L_SAIA:.0f}', h=1.9)
    S.line([VB.X(xp0)] * 2, [VB.Y(-M.PISTAO_OD / 2) - 0.8, yB - 16.5], lw=0.25)
    S.line([VB.X(M.X_PISTAO_ARM + M.L_SAIA)] * 2, [VB.Y(-M.PISTAO_OD / 2) - 0.8, yB - 16.5], lw=0.25)
    S.text(VB.X((T.X_ELET_INI + XB1) / 2), VB.Y(0) + 4, 'BAIA DE ELETRÔNICA', 2.2, ha='center', weight='bold', color='0.35')
    S.text(VB.X((T.X_ELET_INI + XB1) / 2), VB.Y(0) - 1, f'x {T.X_ELET_INI:.0f} a {T.X_ELET_FIM:.0f}: {T.X_ELET_FIM - T.X_ELET_INI:.0f} mm até o anel\nde empuxo (antes: 114 mm)', 1.9, ha='center', va='top', color='0.35')
    for xx, lab in ((M.X_FURO_VENT, f'{M.X_FURO_VENT:.0f}'), (xp0, f'{xp0:.0f}'), (M.X_PINO_ARMAR, f'{M.X_PINO_ARMAR:.0f}'), (T.X_TAMPA, f'{T.X_TAMPA:.0f}'), (T.X_ELET_INI + 3, f'{T.X_ELET_INI:.0f}')):
        S.text(VB.X(xx), VB.Y(T.R_EXT) + 1.5, lab, 1.8, ha='center', color='#1f3f7f')
    VB.poly(PM.pistao_perfil(M.X_PISTAO_LIV), fc='none', ec='#b00000', lw=0.45, ls=(0, (6, 1.5, 1, 1.5, 1, 1.5)), z=8)
    VB.poly([(x, -y) for x, y in PM.pistao_perfil(M.X_PISTAO_LIV)], fc='none', ec='#b00000', lw=0.45, ls=(0, (6, 1.5, 1, 1.5, 1, 1.5)), z=8)
    S.text(VB.X(M.X_PISTAO_LIV) - 1, VB.Y(0) + 2, 'pistão no fim\ndo curso\n(traço-ponto)', 1.8, color='#b00000', ha='right', va='bottom')
    S.line([VB.X(M.X_PISTAO_LIV) - 0.5, VB.X(M.X_PISTAO_LIV + 4)], [VB.Y(0) + 2, VB.Y(8)], lw=0.3, c='#b00000')

    # ---------- baloes ----------
    def baloes(V, lista, yb, minsep=6.0, xmin=20, xmax=272):
        pts = sorted([(V.X(x), V.Y(y), n) for x, y, n in lista])
        xs = [p[0] for p in pts]
        for i in range(1, len(xs)):
            xs[i] = max(xs[i], xs[i - 1] + minsep)
        over = xs[-1] - xmax if xs else 0
        if over > 0:
            xs = [x - over for x in xs]
            for i in range(len(xs) - 2, -1, -1):
                xs[i] = min(xs[i], xs[i + 1] - minsep)
        for (X, Y, n), xb in zip(pts, xs):
            S.balloon(X, Y, xb, yb, n)
    d, ds = M.DX, M.X_TRAVA - 310
    baloes(VA, [(212, 37.0, 1), (204, 14, 2), (276, 35.9, 3), (285 + ds, 4, 4), (307 + ds, 3, 5), (310 + ds, 36.5, 6), (322 + d, 29, 8), (328 + d, 34, 7),
                (340 + d, 27, 10), (356 + d, 10, 9), (368 + d, 30, 13), (420 + d, 38.0, 11), (440 + d, 25, 14)], VA.Y(T.R_EXT) + 8.5)
    baloes(VA, [(339 + d, -22, 12)], VA.Y(-T.R_EXT) - 4, xmin=60)
    baloes(VB, [(M.X_FURO_VENT, 38.1, 26), (540 + d, 30, 15), (560 + d, 36.6, 24), (578 + d, 5, 16), (600 + d, 41, 25), (612 + d, 36.5, 17), (614 + d, 13.5, 20),
                (628 + d, 22, 21), (632 + d, 36.2, 19), (643 + d, 30, 22), (655, 36.4, 23)], VB.Y(T.R_EXT) + 8.5)
    X, Y = VB.P(616 + d, -30); S.balloon(X, Y, X + 10, VB.Y(-T.R_EXT) + 3.5, 18)
    # ---------- lista ----------
    xl = 285
    S.text(xl, 276, 'PEÇAS (balões das linhas A e B)', 2.8, weight='bold')
    y = 270.5
    for n, t in ITENS:
        S.circle(xl + 2.4, y, 2.2, fc='white', ec='k', lw=0.4)
        S.text(xl + 2.4, y, str(n), 1.9, ha='center', va='center')
        S.text(xl + 6, y, t, 1.95, va='center')
        y -= 5.0
    y = legend(S, xl, y - 3, ['fibra', 'petg', 'al', 'aco', 'comp', 'latao', 'nailon'], cols=2, colw=60, rowh=4.6, h=1.95,
               title='Materiais (cor e hachura)')
    for i, (k, nome) in enumerate((('servo', 'servo (comprado)'), ('mola', 'mola (arame cortado)'), ('main', 'principal'), ('cord', 'cordão'), ('drogue', 'drogue'), ('cabo', 'cabo do servo'))):
        cx = xl + (i % 2) * 60; cy = y - (i // 2) * 4.6
        S.rect(cx, cy - 1.6, cx + 7, cy + 1.6, fc=PM.COR[k]['fc'], ec=PM.COR[k]['ec'], lw=0.4, hatch='oo' if k == 'cord' else None)
        S.text(cx + 9, cy, nome, 1.95, va='center')
    S.text(xl, y - 15, 'Vermelho (nº 25): pinos de armar, tirar antes do voo.', 1.95, color='#b00000')
    S.text(xl, y - 19, 'Peças fora do plano 0°-180° aparecem tracejadas ou rebatidas.', 1.95)
    S.save(pdf, png)


if __name__ == '__main__':
    from matplotlib.backends.backend_pdf import PdfPages
    with PdfPages('saida/f1.pdf') as pdf:
        folha1(pdf, 'saida/folha1.png')
