import math
import teiu as T, massas as MS
from drawlib import Sheet, View, MAT, mpoly, notes
from sheet2 import detalhe, call

f_ = lambda v, d=1: f'{v:.{d}f}'.replace('.', ',')
A = MS.alvo()


def pol(cx, cy, r, a_deg):
    """vista de tras: angulo no sentido horario a partir do topo (0 graus em cima, 90 a direita)"""
    a = math.radians(90 - a_deg)
    return cx + r * math.cos(a), cy + r * math.sin(a)


def polf(cx, cy, r, a_deg):
    """vista da frente (espelhada): 90 graus a esquerda"""
    x, y = pol(cx, cy, r, a_deg)
    return 2 * cx - x, y


def folha5(pdf, png):
    import mola as MO
    from sheet2 import baloes
    S = Sheet('Baia de eletrônica', 'Luva, anel de chaves, tampa, trenó e barras', 5, 9, '1:1 e 1:2')
    S.text(15, 287, 'FOGUETE TEIÚ - BAIA DE ELETRÔNICA', 4.0, weight='bold', va='top')
    # ---------------- corte da baia ----------------
    V = detalhe(S, 582, 778, -44, 46, 18, 230, titulo='CORTE DA BAIA MONTADA (1:1)', rclip=-44)
    T_, B_ = 42.6, -42.4
    baloes(S, V, [
        ((588, 22.0), (586, T_), 'porca borboleta + contraporca M5 (rebatidas)'),
        ((592, 33.0), (596, T_), 'assento da mola PETG-CF + 3 parafusos 3,5 x 10'),
        ((585, -30.0), (586, B_), 'mola armada (ponta; ver a recuperação)'),
        ((585, -15.5), (594, B_), 'grampo U M5 da tampa (cordão)'),
        ((600, -25.0), (604, B_), 'tampa: 2 discos de compensado naval 6 mm'),
        ((608, -15.5), (614, B_), 'porcas autotravantes do grampo U'),
        ((645, -36.4), (640, B_), f'luva PETG-CF ø{f_(T.LUVA_OD)} x {T.X_LUVA_FIM - T.X_LUVA:.0f}'),
        ((665, 40.0), (668, T_), 'M4x6 ISO 7380 + inserto M4 (4x)'),
        ((700, 38.0), (705, T_), 'anel de chaves ø77 x 20 (furo ø5 da chave)'),
        ((690, -1.0), (680, B_), f'trenó PETG-CF {T.X_ELET_FIM - T.X_ELET_INI - 8:.0f} x 58 x 2,5 (de perfil)'),
        ((730, -22.0), (722, B_), 'barra roscada M5 x 189 (rebatida; 90°/270°)'),
        ((700, -15.0), (700, B_), 'eletrônica (reserva de espaço, tracejada)'),
        ((743, 44.5), (752, T_), 'botão de trilho dianteiro (45°)'),
        ((759, -30.0), (757, B_), 'anel de empuxo: discos A, B, C (compensado 6 mm)'),
        ((766, 22.0), (766, T_), 'porca M5 + arruela 5x20 cativas no disco B'),
        ((775, -25.5), (775, B_), 'espaçador do motor, no soquete do disco C'),
        ((650, 37.9), (650, T_), 'tubo superior de fibra'),
        ((725, 37.9), (725, T_), 'tubo inferior de fibra'),
    ], 20, 181, 3, 66, 3.0, rb=1.6, h=1.4)
    # ---------------- tampa vista de frente ----------------
    cx, cy = 255, 230
    S.text(218, 281.5, 'TAMPA DA BAIA (vista do lado da recuperação, 1:1)', 2.3, weight='bold')
    mc = MAT['comp']
    S.circle(cx, cy, T.D_TAMPA_FLANGE / 2, fc=mc['fc'], ec=mc['ec'], hatch=mc['hatch'], lw=0.4)
    S.circle(cx, cy, T.D_TAMPA_ENC / 2, fc='none', ec='0.35', lw=0.25, ls=(0, (3, 2)), z=3)
    S.circle(cx, cy, MO.ASSENTO_ID / 2, fc='none', ec='#1f5f8b', lw=0.5, ls=(0, (5, 2)), z=3)
    S.circle(cx, cy, MO.ASSENTO_OD / 2, fc='none', ec='#1f5f8b', lw=0.5, ls=(0, (5, 2)), z=3)
    for a in (90, 270):
        S.circle(*polf(cx, cy, T.R_HASTE, a), 2.75, fc='white', ec='k', lw=0.3, z=4)
    for a in (0, 180):
        S.circle(*polf(cx, cy, 15.5, a), 2.65, fc='white', ec='k', lw=0.3, z=4)
    for a in MO.ANG_PARAF_ASSENTO:
        S.circle(*polf(cx, cy, MO.R_PARAF_ASSENTO, a), 1.25, fc='white', ec='k', lw=0.3, z=4)
    S.circle(*polf(cx, cy, MO.R_PASSAGEM_CABO, MO.ANG_CABO), 3.0, fc='white', ec='k', lw=0.3, z=4)
    S.line([cx - 42, cx + 42], [cy, cy], lw=0.2, c='0.35', ls=(0, (8, 2, 1.5, 2)))
    S.line([cx, cx], [cy - 42, cy + 42], lw=0.2, c='0.35', ls=(0, (8, 2, 1.5, 2)))
    S.text(cx, cy + 42.5, '0°', 1.6, ha='center', va='bottom'); S.text(cx - 42.5, cy, '90°', 1.6, ha='right', va='center')
    S.text(cx + 42.5, cy, '270°', 1.6, ha='left', va='center'); S.text(cx, cy - 42.5, '180°', 1.6, ha='center', va='top')
    lab = [('A', polf(cx, cy, 22, 90)), ('B', polf(cx, cy, 15.5, 0)), ('C', polf(cx, cy, MO.R_PARAF_ASSENTO, 210)), ('D', polf(cx, cy, MO.R_PASSAGEM_CABO, 315))]
    for t, (x, y) in lab:
        S.text(x + 2.4, y + 1.8, t, 1.7, weight='bold', zorder=8)
    S.text(310, 276, 'A  2x ø5,5 barras M5 (r 22, 90°/270°): borboleta +\n'
                     '    contraporca do lado da recuperação\n'
                     'B  2x ø5,3 grampo U M5 (31 entre centros, 0°-180°)\n'
                     f'C  3x ø2,5 piloto dos parafusos do assento (r {f_(MO.R_PARAF_ASSENTO)};\n'
                     '    90°, 210°, 330°): usar 3,5 x 10 cabeça chata; o de 16\n'
                     '    sai pela borda do disco de baixo\n'
                     f'D  ø6 passagem do cabo do servo (315°, r {MO.R_PASSAGEM_CABO:.0f}); no disco\n'
                     '    de baixo vira entalhe na borda\n'
                     'azul tracejado: assento da mola (ø74,5 / ø56)\n\n'
                     f'Disco de cima ø{f_(T.D_TAMPA_FLANGE)} x 6 (apoia na boca da luva),\n'
                     f'disco de baixo ø{f_(T.D_TAMPA_ENC)} x 6 (tracejado, entra na luva),\n'
                     'colados com epóxi + sílica; furos cortados a laser\n'
                     '(folha 8): A, B, D nos 2 discos, C só no de cima.\n'
                     'Sem junta de vedação: a ejeção é por mola,\n'
                     'não há gás quente entrando na baia.', 1.55, va='top', linespacing=1.35)
    # ---------------- luva 1:1 ----------------
    yl = 118
    S.text(15, 160, 'LUVA (PETG-CF, meio corte 1:1) com o anel de chaves colado', 2.4, weight='bold')
    VL = View(S, 22, yl, 1.0, x0=T.X_LUVA)
    mp = MAT['petg']
    s = 1
    VL.rect(T.X_LUVA, s * T.LUVA_ID / 2, T.X_LUVA_FIM, s * T.LUVA_OD / 2, fc=mp['fc'], ec=mp['ec'], hatch=mp['hatch'], lw=0.35)
    VL.rect(T.X_BANDA, s * T.BANDA_ID / 2, T.X_BANDA + T.L_BANDA, s * T.R_EXT, fc=mp['fc'], ec=mp['ec'], hatch=mp['hatch'], lw=0.35)
    for xb in (T.X_PARAF_LUVA, T.X_BOTAO_FRENTE):
        rb = T.LUVA_ID / 2
        VL.poly([(xb - 6, s * rb), (xb + 6, s * rb), (xb + 5, s * (rb - 4)), (xb - 5, s * (rb - 4))], fc=mp['fc'], ec=mp['ec'], hatch=mp['hatch'], lw=0.3)
        VL.rect(xb - 2.8, s * (T.LUVA_OD / 2), xb + 2.8, s * (T.LUVA_OD / 2 - 6), fc='white', ec='k', lw=0.25, z=4)
    VL.rect(T.X_FUROS_BANDA - 2.5, s * T.LUVA_ID / 2, T.X_FUROS_BANDA + 2.5, s * T.R_EXT, fc='white', ec='k', lw=0.25, z=4)
    VL.line([T.X_LUVA - 4, T.X_LUVA_FIM + 4], [0, 0], lw=0.25, c='0.35', ls=(0, (8, 2, 1.5, 2)))
    yd = yl + 30
    X = VL.X
    S.dim_h(X(T.X_LUVA), X(T.X_PARAF_LUVA), VL.Y(T.LUVA_ID / 2), VL.Y(T.LUVA_ID / 2 - 4), yd - 3.5, f'{T.X_PARAF_LUVA - T.X_LUVA:.0f}', h=1.5)
    S.dim_h(X(T.X_LUVA), X(T.X_BANDA), None, None, yd - 8, f'{T.X_BANDA - T.X_LUVA:.0f} (tubo superior)', h=1.5)
    S.dim_h(X(T.X_BANDA), X(T.X_BANDA + 20), None, None, yd - 8, '20', h=1.5)
    S.dim_h(X(T.X_BANDA + 20), X(T.X_LUVA_FIM), None, None, yd - 8, f'{T.X_LUVA_FIM - T.X_TUBO_INF:.0f} colada', h=1.5)
    S.dim_h(X(T.X_LUVA), X(T.X_BOTAO_FRENTE), None, None, yd - 12.5, f'{T.X_BOTAO_FRENTE - T.X_LUVA:.0f}', h=1.5)
    S.dim_h(X(T.X_LUVA), X(T.X_LUVA_FIM), None, VL.Y(T.LUVA_ID / 2), yd - 17, f'{T.X_LUVA_FIM - T.X_LUVA:.0f}', h=1.6)
    S.line([X(T.X_LUVA), X(T.X_LUVA)], [VL.Y(T.LUVA_ID / 2), yd - 18.5], lw=0.25)
    S.line([X(T.X_LUVA_FIM), X(T.X_LUVA_FIM)], [VL.Y(T.LUVA_ID / 2), yd - 18.5], lw=0.25)
    S.line([X(T.X_BOTAO_FRENTE), X(T.X_BOTAO_FRENTE)], [VL.Y(T.LUVA_ID / 2 - 4), yd - 13.5], lw=0.2, ls=(0, (2, 1)))
    S.text(X(T.X_LUVA_FIM) + 2, yl + 41, f'ø{T.D_EXT:.0f} / ø{f_(T.BANDA_ID)} (anel)\nø{f_(T.LUVA_OD)} / ø{f_(T.LUVA_ID)} (luva)', 1.5, va='center')
    # ---------------- treno 1:2 ----------------
    k = 0.5
    Lt = T.X_ELET_FIM - T.X_ELET_INI - 8
    S.text(200, 160, f'TRENÓ (PETG-CF 2,5, face A, 1:2)', 2.4, weight='bold')
    tx, ty = 205, 120
    S.rect(tx, ty, tx + Lt * k, ty + 58 * k, fc=mp['fc'], ec=mp['ec'], hatch=mp['hatch'], lw=0.35)
    for yy in (ty + (29 - T.R_HASTE) * k, ty + (29 + T.R_HASTE) * k):
        S.line([tx - 2, tx + Lt * k + 2], [yy, yy], lw=0.25, c='0.3', ls=(0, (6, 1.5, 1, 1.5)))
        for xa in (tx, tx + (Lt - 6) * k):
            S.rect(xa, yy - 4 * k, xa + 6 * k, yy + 4 * k, fc='#7cb9e8', ec=mp['ec'], lw=0.3, z=4)
    S.rect(tx + 6 * k, ty + 31 * k, tx + 56 * k, ty + 52 * k, fc='none', ec='0.3', lw=0.3, ls=(0, (2, 1.5)), z=4)
    S.text(tx + 31 * k, ty + 41.5 * k, 'altímetro', 1.3, ha='center', va='center')
    S.rect(tx + 62 * k, ty + 33 * k, tx + 98 * k, ty + 50 * k, fc='none', ec='0.3', lw=0.3, ls=(0, (2, 1.5)), z=4)
    S.text(tx + 80 * k, ty + 41.5 * k, 'bateria', 1.3, ha='center', va='center')
    S.rect(tx + 102 * k, ty + 31 * k, tx + 134 * k, ty + 52 * k, fc='none', ec='#1f5f8b', lw=0.3, ls=(0, (2, 1.5)), z=4)
    S.text(tx + 118 * k, ty + 41.5 * k, 'servo:\ncomando', 1.2, ha='center', va='center', color='#1f5f8b')
    S.rect(tx + (T.X_FUROS_BANDA - T.X_ELET_INI - 4 - 5) * k, ty + 6 * k, tx + (T.X_FUROS_BANDA - T.X_ELET_INI - 4 + 5) * k, ty + 18 * k, fc='none', ec='#c00000', lw=0.35, ls=(0, (2, 1.5)), z=4)
    S.text(tx + (T.X_FUROS_BANDA - T.X_ELET_INI + 4) * k, ty + 12 * k, 'chave em x 700', 1.3, va='center', color='#c00000')
    S.dim_h(tx, tx + Lt * k, ty, ty, ty - 4, f'{Lt:.0f}', h=1.6)
    S.dim_v(ty, ty + 58 * k, tx + Lt * k, tx + Lt * k, tx + Lt * k + 4, '58', h=1.6, left=False)
    S.text(tx, ty - 8, f'4 luvas ø8/ø5,5 x 6 impressas com a placa (x {T.X_ELET_INI + 4:.0f} e {T.X_ELET_FIM - 10:.0f}),\n'
           'furos das barras a 44 entre centros; face B (atrás):\n2º altímetro (opcional), bateria e chave 2 (180°)', 1.45, va='top')
    # ---------------- anel de chaves (corte transversal) ----------------
    S.text(330, 160, 'FUROS EM x 700 (1:2, olhando de trás)', 2.3, weight='bold')
    ax_, ay_ = 362, 128
    k = 0.5
    S.circle(ax_, ay_, T.R_EXT * k, fc=mp['fc'], ec=mp['ec'], hatch=mp['hatch'], lw=0.35)
    S.circle(ax_, ay_, T.LUVA_ID / 2 * k, fc='white', ec=mp['ec'], lw=0.3)
    for a, d, t in ((0, 5, 'S1'), (180, 5, 'S2'), (90, 2.3, 'E1'), (210, 2.3, 'E2'), (330, 2.3, 'E3')):
        x0, y0 = pol(ax_, ay_, T.R_EXT * k + 0.3, a); x1, y1 = pol(ax_, ay_, T.LUVA_ID / 2 * k - 0.3, a)
        S.line([x0, x1], [y0, y1], lw=max(d * k * 2.2, 0.8), c='white', zorder=5)
        S.line([x0, x1], [y0, y1], lw=0.25, c='k', zorder=6)
        xt, yt = pol(ax_, ay_, T.R_EXT * k + 4, a)
        S.text(xt, yt, t, 1.6, ha='center', va='center', weight='bold')
    S.line([ax_ - 25, ax_ + 25], [ay_, ay_], lw=0.2, c='0.35', ls=(0, (8, 2, 1.5, 2)))
    S.line([ax_, ax_], [ay_ - 25, ay_ + 25], lw=0.2, c='0.35', ls=(0, (8, 2, 1.5, 2)))
    S.text(ax_ + 27, ay_ + 18, 'S = chaves (ø5)\nE = tomadas\nestáticas (ø2,3)\n0° = aleta 1', 1.5, va='top')
    # ---------------- tabela de furos ----------------
    rows = [('S1, S2', 'ø5,0', '700', '0°, 180°', 'anel + luva', 'acesso às chaves de parafuso'),
            ('E1-E3', 'ø2,3', '700', '90°, 210°, 330°', 'anel + luva', 'tomadas estáticas do altímetro'),
            ('I1-I4', 'ø5,6 x 6', '665', '45° + 90°', 'luva (bossa)', 'insertos M4 dos parafusos do tubo superior'),
            ('I5', 'ø5,6 x 6', '740', '45°', 'luva (bossa)', 'inserto M4 do botão de trilho dianteiro'),
            ('T1-T4', 'ø4,3', '665', '45° + 90°', 'tubo superior', 'passagem dos M4 (folha 4)'),
            ('T5', 'ø4,3', '740', '45°', 'tubo inferior', 'passagem do botão dianteiro (folha 6)')]
    S.text(232, 96, 'FUROS DA BAIA', 2.4, weight='bold')
    S.table(232, 94, [('Furo', 13), ('ø', 15), ('x', 10), ('ângulo', 25), ('peça', 22), ('para', 88)], rows, h=1.55, row_h=3.1)
    vol = math.pi / 4 * T.LUVA_ID ** 2 * (T.X_ELET_FIM - T.X_ELET_INI) / 1000
    notes(S, 15, 96, 'Notas da baia', [
        f'Luva: K1 Max, PETG-CF, em pé, 5 perímetros (2 mm maciços); bossas com\nchanfro 45° embaixo (sem suporte). ø{f_(T.LUVA_OD)} = ID do tubo - 0,3.',
        f'Anel de chaves: ø77 x ø{f_(T.BANDA_ID)} x 20, colado sobre a luva com epóxi\nem x 690-710; furar S e E depois de colar (anel + luva juntos).',
        f'Luva colada {T.X_LUVA_FIM - T.X_TUBO_INF:.0f} mm no tubo inferior com o anel encostado na boca; o\nanel de empuxo é colado depois, encostado na luva (folha 6).',
        'Barras M5 x 189 presas no anel de empuxo por porca + arruela 5x20\ncativas no disco B (trava-rosca forte); trenó corre nas barras; tampa por cima.',
        f'Tomadas estáticas: 3 x ø2,3 = 12,5 mm² para ~{vol:.0f} cm³ (regra: ~8 mm² por 400 cm³).',
        'Comando do servo: o RRC3 não gera sinal de servo; reservar placa com saída\nPWM + regulador 5-6 V / 3 A (30 g na massa). Circuito a definir.',
        'Medidas da eletrônica são reserva de espaço: conferir com as placas reais.',
        'No corte, barras e parafusos fora do plano aparecem rebatidos.',
    ], h=1.6, lh=2.85)
    S.save(pdf, png)


if __name__ == '__main__':
    from matplotlib.backends.backend_pdf import PdfPages
    with PdfPages('saida/f5.pdf') as pdf:
        folha5(pdf, 'saida/f5.png')
    print('ok')
