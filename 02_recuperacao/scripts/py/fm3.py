"""Folha 3: mola (especificacao para a fabrica), pistao, assento e montagem armada / livre sobre a tampa da baia."""
import math
import caminho
import teiu as T, parts as P, mola as M, pecas_mola as PM
from drawlib import Sheet, View, MAT, mpoly, legend, notes, PT_PER_MM
from fm1 import RODAPE, N_FOLHAS
from fm2 import polar, anel_pts

def num(v, nd=1):
    return f'{v:.{nd}f}'.replace('.', ',')


def mola_lateral(S, V, x0, L, d=M.D_ARAME, Rm=M.D_MEDIO / 2):
    """mola vista de lado: helice com o arame na espessura real. x0 = ponta da esquerda."""
    p = (L - 2 * d) / M.N_ATIVAS
    def ax(turn):
        if turn <= 1: return d / 2 + d * turn
        if turn <= 1 + M.N_ATIVAS: return d / 2 + d + p * (turn - 1)
        return d / 2 + d + p * M.N_ATIVAS + d * (turn - 1 - M.N_ATIVAS)
    n = 600
    lw = d * V.s * PT_PER_MM
    pts = []
    for k in range(n + 1):
        t = M.N_TOTAL * k / n
        a = 2 * math.pi * t
        pts.append((x0 + ax(t), Rm * math.cos(a), math.sin(a)))
    # tras primeiro, depois frente
    for front in (False, True):
        for (xa, ya, za), (xb, yb, zb) in zip(pts[:-1], pts[1:]):
            if (za + zb > 0) == front:
                S.ax.plot([V.X(xa), V.X(xb)], [V.Y(ya), V.Y(yb)], lw=lw, c='#5d6878' if front else '#b9c2cf', solid_capstyle='round', zorder=5 if front else 3)
                if front:
                    S.ax.plot([V.X(xa), V.X(xb)], [V.Y(ya), V.Y(yb)], lw=lw * 0.25, c='#c8d0db', solid_capstyle='round', zorder=6)


def montagem(S, V, armado, x0, x1):
    S.set_clip((V.X(x0), V.Y(-44), V.X(x1), V.Y(44)))
    PM.desenha_tubo(V, x0 - 2, T.X_BANDA, lw=0.35)
    mpoly(V, P.luva(), 'petg', mirror=True, lw=0.35)
    PM.desenha_baia(V, armado=armado, lw=0.35)
    xf = M.X_PISTAO_ARM if armado else M.X_PISTAO_LIV
    # cordao e elo passando no furo do pistao
    V.rect(T.X_TAMPA - 30 - 34, -4, T.X_TAMPA - 30, 4, fc='none', ec=MAT['aco']['ec'], lw=1.0, z=7)
    V.rect(x0 - 5, -6, T.X_TAMPA - 30 - 34, 6, fc=PM.COR['cord']['fc'], ec=PM.COR['cord']['ec'], lw=0.3, hatch='oo', z=1)
    if armado:
        for s in (1, -1):
            V.rect(M.X_PINO_ARMAR - 2, s * (M.PISTAO_OD / 2 - M.T_SAIA - 0.8), M.X_PINO_ARMAR + 2, s * (T.R_EXT + 2.5), fc=MAT['nailon']['fc'], ec=MAT['nailon']['ec'], lw=0.3, z=8)
            V.rect(M.X_PINO_ARMAR - 4, s * (T.R_EXT + 2.5), M.X_PINO_ARMAR + 4, s * (T.R_EXT + 4.0), fc=MAT['nailon']['fc'], ec=MAT['nailon']['ec'], lw=0.3, z=8)
    S.set_clip(None)
    V.line([x0 - 3, x1 + 3], [0, 0], lw=0.25, c='0.4', ls=(0, (8, 2, 1.5, 2)))


def folha3(pdf, png):
    S = Sheet('Mola, pistão e assento', 'Especificação da mola, peças impressas, montagem', 3, N_FOLHAS, '1:1 / 1:2 / 2:1', footer=RODAPE)
    S.text(15, 287, 'FOGUETE TEIÚ - MOLA DE EJEÇÃO, PISTÃO E ASSENTO', 4.0, weight='bold', va='top')
    # ================= montagens =================
    ya = 231
    XA0 = 580 + M.DX; XA1 = 652 + M.DX; XF0 = M.X_PISTAO_LIV - 10; XF1 = T.X_TAMPA + 12
    VA = View(S, 20, ya, 1.0, x0=XA0)
    S.text(15, 277, 'ARMADA (1:1)', 2.7, weight='bold')
    montagem(S, VA, True, XA0, XA1)
    S.dim_h(VA.X(M.X_PISTAO_ARM), VA.X(M.X_ASSENTO), VA.Y(-28), VA.Y(-28), VA.Y(-T.R_EXT) - 5, f'{M.L_ARMADA:.0f}', h=2.0)
    S.dim_h(VA.X(M.X_ASSENTO), VA.X(T.X_TAMPA), None, None, VA.Y(-T.R_EXT) - 5, '4', h=2.0)
    S.dim_h(VA.X(M.X_PISTAO_ARM - 3), VA.X(M.X_PISTAO_ARM), VA.Y(-M.PISTAO_OD / 2), VA.Y(-M.PISTAO_OD / 2), VA.Y(-T.R_EXT) - 12, '3', h=2.0)
    S.text(VA.X(M.X_PINO_ARMAR) + 6, VA.Y(T.R_EXT) + 2, 'pinos de armar (0° e 180°)', 1.9, color='#b00000')
    S.text(VA.X(XA0), VA.Y(-T.R_EXT) - 15.5, f'{M.F_ARMADA:.0f} N, {num(M.ENERGIA_J)} J', 2.2, weight='bold')

    VF = View(S, 108, ya, 1.0, x0=XF0)
    S.text(103, 277, 'LIVRE, DEPOIS DA EJEÇÃO (1:1)', 2.7, weight='bold')
    montagem(S, VF, False, XF0, XF1)
    S.dim_h(VF.X(M.X_PISTAO_LIV), VF.X(M.X_ASSENTO), VF.Y(-28), VF.Y(-28), VF.Y(-T.R_EXT) - 5, f'{M.L_LIVRE:.0f} (livre)', h=2.0)
    S.dim_h(VF.X(M.X_PISTAO_LIV), VF.X(M.X_PISTAO_ARM), None, None, VF.Y(-T.R_EXT) - 12, f'curso do pistão {M.CURSO:.0f}', h=2.0)
    S.line([VF.X(M.X_PISTAO_ARM)] * 2, [VF.Y(-T.R_EXT) - 1, VF.Y(-T.R_EXT) - 13.5], lw=0.25)
    for xx, lab in ((M.X_PISTAO_LIV, f'x {M.X_PISTAO_LIV:.0f}'), (T.X_TAMPA, f'{T.X_TAMPA:.0f}')):
        S.text(VF.X(xx), VF.Y(T.R_EXT) + 1.5, lab, 1.8, ha='center', color='#1f3f7f')
    S.text(VF.X(XF0), VF.Y(-T.R_EXT) - 17.5, f'o pistão fica preso na mola e para em x {M.X_PISTAO_LIV:.0f}: não sai do tubo', 2.0)
    # ================= tabela da mola =================
    xt = 288
    S.text(xt, 278, 'MOLA COMPRADA (sob encomenda, AliExpress)', 2.6, weight='bold')
    rows = [
        ('Tipo', 'compressão, helicoidal cilíndrica'),
        ('Material', 'aço mola 65Mn (pedido ao vendedor)'),
        ('Diâmetro do arame d', num(M.D_ARAME) + ' mm'),
        ('Diâmetro externo De', num(M.D_EXT_MOLA) + ' mm (máx. 63,0)'),
        ('Diâmetro interno Di', num(M.D_INT_MOLA) + ' mm (mín. 54,0: porcas)'),
        ('Espiras ativas / totais', f'{M.N_ATIVAS:.0f} / {M.N_TOTAL:.0f}'),
        ('Pontas', 'fechadas e retificadas'),
        ('Comprimento livre L0', f'{M.L_LIVRE:.0f} ± 3 mm'),
        ('Força a 40 mm (armada)', f'{M.F_ARMADA:.0f} N (aceitar 130 a 195)'),
        ('Constante k', num(M.K, 2) + ' N/mm (calculada)'),
        ('Comprimento sólido', f'{num(M.L_SOLIDA)} mm'),
        ('Tensão a 40 mm / sólido', f'{M.tau(M.F_ARMADA):.0f} / {M.tau(M.F_SOLIDA):.0f} MPa ({M.tau(M.F_ARMADA)/M.SUT*100:.0f}% / {M.tau(M.F_SOLIDA)/M.SUT*100:.0f}% Sut est.)'),
        ('Assentamento', 'comprimir até o sólido 3 vezes antes de medir'),
        ('Massa / energia armada', f'~{M.M_MOLA:.0f} g / {num(M.ENERGIA_J)} J'),
        ('Índice D/d, L0/D', f'{num(M.C)} (estável: L0/D {num(M.ESBELTEZ, 2)} < 5,2)'),
    ]
    rows.append(('Onde', 'AliExpress, Ustinian-xhb Store, 2 peças'))
    S.table(xt, 274, [('item', 40), ('valor', 76)], rows, h=1.95, row_h=4.0)

    # ================= mola de lado (1:2) =================
    yc = 126
    VM = View(S, 20, yc, 0.5)
    S.text(15, 170, 'MOLA LIVRE (1:2)', 2.6, weight='bold')
    mola_lateral(S, VM, 0, M.L_LIVRE)
    VM.line([-4, M.L_LIVRE + 4], [0, 0], lw=0.25, c='0.4', ls=(0, (8, 2, 1.5, 2)))
    S.dim_h(VM.X(0), VM.X(M.L_LIVRE), VM.Y(-M.D_EXT_MOLA / 2), VM.Y(-M.D_EXT_MOLA / 2), VM.Y(-M.D_EXT_MOLA / 2) - 5, f'L0 = {M.L_LIVRE:.0f}', h=2.1)
    S.dim_v(VM.Y(-M.D_EXT_MOLA / 2), VM.Y(M.D_EXT_MOLA / 2), VM.X(M.L_LIVRE), VM.X(M.L_LIVRE), VM.X(M.L_LIVRE) + 4, f'De {num(M.D_EXT_MOLA)}', h=2.0, left=False)
    p = M.PASSO
    x1 = M.D_ARAME * 1.5 + p * 1; x2 = x1 + p
    S.dim_h(VM.X(x1), VM.X(x2), VM.Y(M.D_MEDIO / 2), VM.Y(M.D_MEDIO / 2), VM.Y(M.D_EXT_MOLA / 2) + 4, f'passo ~{num(p)}', h=2.0)
    S.text(VM.X(0), VM.Y(-M.D_EXT_MOLA / 2) - 14, f'arame ø{num(M.D_ARAME)} 65Mn, pontas fechadas e retificadas;\n{M.N_ATIVAS:.0f} espiras ativas, {M.N_TOTAL:.0f} totais', 2.0)

    # ================= pistao (corte) =================
    x0p = 122
    VP = View(S, x0p, yc, 1.0, x0=0)
    S.text(112, 170, 'PISTÃO (PETG-CF): CORTE 1:1', 2.6, weight='bold')
    pp = PM.pistao_perfil(0.0)
    mpoly(VP, [(x + 3, y) for x, y in pp], 'petg', mirror=True, lw=0.4)
    VP.line([-3, 37], [0, 0], lw=0.25, c='0.4', ls=(0, (8, 2, 1.5, 2)))
    for sgn in (1, -1):
        VP.rect(3 + 10 - 2.15, sgn * (M.PISTAO_OD / 2 - M.T_SAIA), 3 + 10 + 2.15, sgn * M.PISTAO_OD / 2, fc='white', ec='k', lw=0.3, z=4)
    mpoly(VP, [(x + 3, y) for x, y in PM.garra_pistao(0.0)], 'petg', lw=0.3, ls=(0, (2, 1)), z=5)
    S.dim_h(VP.X(0), VP.X(3), VP.Y(-M.PISTAO_OD / 2), VP.Y(-M.PISTAO_OD / 2), VP.Y(-M.PISTAO_OD / 2) - 4, '3', h=1.9)
    S.dim_h(VP.X(0), VP.X(33), None, VP.Y(-M.PISTAO_OD / 2), VP.Y(-M.PISTAO_OD / 2) - 10, '33', h=1.9)
    S.dim_h(VP.X(3), VP.X(13), VP.Y(M.PISTAO_OD / 2), VP.Y(M.PISTAO_OD / 2), VP.Y(M.PISTAO_OD / 2) + 3.0, '10', h=1.9)
    S.dim_v(VP.Y(-M.FURO_PISTAO / 2), VP.Y(M.FURO_PISTAO / 2), VP.X(3), VP.X(3), VP.X(36), 'ø24', h=2.0, left=False)
    S.dim_v(VP.Y(-M.PISTAO_OD / 2), VP.Y(M.PISTAO_OD / 2), VP.X(33), VP.X(33), VP.X(44), 'ø74,5', h=2.0, left=False)
    S.text(VP.X(14), VP.Y(24), 'ø70,5\n(saia 2)', 1.9)
    S.leader(VP.X(13), VP.Y(-M.PISTAO_OD / 2 + 1), VP.X(19), VP.Y(-27), 'furo ø4,3\n(0° e 180°)', h=1.8)
    S.text(VP.X(16), VP.Y(-13), 'garra\n(rebatida)', 1.8)

    # ================= pistao, vista de tras =================
    VPt = View(S, 218, yc, 1.0)
    S.text(186, 170, 'PISTÃO, VISTA DE TRÁS', 2.4, weight='bold')
    ro = M.PISTAO_OD / 2; ri = ro - M.T_SAIA
    VPt.poly(anel_pts(M.FURO_PISTAO / 2, ro), fc='#d7eaf9', ec=MAT['petg']['ec'], lw=0.35, z=2)
    VPt.poly(anel_pts(ri, ro), fc=MAT['petg']['fc'], ec=MAT['petg']['ec'], hatch=MAT['petg']['hatch'], lw=0.35, z=3)
    for ang in M.ANG_GARRAS:
        pts = [polar(ri, ang + t) for t in range(-7, 8)] + [polar(M.R_GARRA_LABIO, ang + t) for t in range(7, -8, -1)]
        VPt.poly(pts, fc=MAT['petg']['fc'], ec=MAT['petg']['ec'], lw=0.35, z=4)
    a = math.radians(M.ANG_CABO)
    w = M.ENTALHE[0] / 2
    ux, uy = math.sin(a), math.cos(a); vx, vy = math.cos(a), -math.sin(a)
    VPt.poly([(ux * (ro - M.ENTALHE[1]) + vx * w, uy * (ro - M.ENTALHE[1]) + vy * w), (ux * (ro + 0.3) + vx * w, uy * (ro + 0.3) + vy * w),
              (ux * (ro + 0.3) - vx * w, uy * (ro + 0.3) - vy * w), (ux * (ro - M.ENTALHE[1]) - vx * w, uy * (ro - M.ENTALHE[1]) - vy * w)], fc='white', ec='k', lw=0.3, z=5)
    for sgn in (1, -1):
        VPt.rect(-2.15, sgn * ri, 2.15, sgn * ro, fc='white', ec='k', lw=0.3, ls=(0, (2, 1)), z=5)
    VPt.circle(0, 0, M.D_MEDIO / 2, fc='none', ec='0.45', lw=0.25, ls=(0, (6, 1.5, 1, 1.5)), z=5)
    VPt.line([-41, 41], [0, 0], lw=0.25, c='0.4', ls=(0, (8, 2, 1.5, 2))); VPt.line([0, 0], [-40, 40], lw=0.25, c='0.4', ls=(0, (8, 2, 1.5, 2)))
    S.text(VPt.X(0), VPt.Y(39.5), '0°', 1.9, ha='center'); S.text(VPt.X(39), VPt.Y(-1), '90°', 1.9)
    X, Y = polar(37, M.ANG_CABO); S.leader(VPt.X(X), VPt.Y(Y), VPt.X(-34), VPt.Y(40.5), 'entalhe 6 x 3,5 a 315°', h=1.9, ha='right')
    X, Y = polar(33, 150); S.leader(VPt.X(X), VPt.Y(Y), VPt.X(22), VPt.Y(-42), '3 garras (30°, 150°, 270°)', h=1.9)
    S.text(VPt.X(0), VPt.Y(-47), f'traço-ponto: ø{num(M.D_MEDIO)} médio da mola', 1.8, ha='center')

    # ================= assento =================
    VS = View(S, 315, yc, 1.0)
    S.text(281, 170, 'ASSENTO (PETG-CF 4 mm), VISTA DA FRENTE', 2.4, weight='bold')
    ro = M.ASSENTO_OD / 2; ri = M.ASSENTO_ID / 2
    VS.poly(anel_pts(ri, ro), fc=MAT['petg']['fc'], ec=MAT['petg']['ec'], hatch=MAT['petg']['hatch'], lw=0.35, z=2)
    def pf(r, ang):  # vista da frente: 90 graus a esquerda
        X, Y = polar(r, ang); return (-X, Y)
    for ang in M.ANG_GARRAS:
        pts = [pf(M.R_GARRA_LABIO, ang + t) for t in range(-7, 8)] + [pf(35.2, ang + t) for t in range(7, -8, -1)]
        VS.poly(pts, fc='#d7eaf9', ec=MAT['petg']['ec'], lw=0.35, z=4)
    for ang in M.ANG_PARAF_ASSENTO:
        X, Y = pf(M.R_PARAF_ASSENTO, ang)
        VS.circle(X, Y, 3.6, fc='#eeeeee', ec='k', lw=0.3, z=5); VS.circle(X, Y, 1.9, fc='white', ec='k', lw=0.3, z=6)
    a = M.ANG_CABO
    pts = [pf(ro - M.ENTALHE[1], a - 4.6), pf(ro + 0.3, a - 4.6), pf(ro + 0.3, a + 4.6), pf(ro - M.ENTALHE[1], a + 4.6)]
    VS.poly(pts, fc='white', ec='k', lw=0.3, z=6)
    VS.line([-41, 41], [0, 0], lw=0.25, c='0.4', ls=(0, (8, 2, 1.5, 2))); VS.line([0, 0], [-40, 40], lw=0.25, c='0.4', ls=(0, (8, 2, 1.5, 2)))
    S.text(VS.X(0), VS.Y(39.5), '0°', 1.9, ha='center'); S.text(VS.X(-39), VS.Y(-1), '90°', 1.9, ha='right')
    S.text(VS.X(0), VS.Y(-44.5), f'ø74,5 / ø{M.ASSENTO_ID:.0f}; garras para a frente', 1.9, ha='center')
    X, Y = pf(M.R_PARAF_ASSENTO, 210); S.leader(VS.X(X), VS.Y(Y), VS.X(30), VS.Y(-36), '3 furos ø3,8 escareados\n90°, 210°, 330°, r 34,5', h=1.8)
    X, Y = pf(ro - 2, M.ANG_CABO); S.leader(VS.X(X), VS.Y(Y), VS.X(30), VS.Y(41), 'entalhe a 315°', h=1.8)

    # ================= garra 2:1 =================
    VG = View(S, 380, 122, 2.0, x0=0, y0=28)
    S.text(362, 152, 'GARRA (corte, 2:1)', 2.4, weight='bold')
    mpoly(VG, PM.garra_pistao(0.0), 'petg', lw=0.4)
    VG.rect(-3, 28, 0, 37.25, fc=MAT['petg']['fc'], ec=MAT['petg']['ec'], hatch=MAT['petg']['hatch'], lw=0.4)
    VG.circle(M.D_ARAME / 2, M.D_MEDIO / 2, M.D_ARAME / 2, fc=PM.COR['mola']['fc'], ec='k', lw=0.3, z=6)
    S.dim_h(VG.X(0), VG.X(M.D_ARAME + 0.5), VG.Y(28), VG.Y(M.R_GARRA_LABIO), VG.Y(26.2), num(M.D_ARAME + 0.5), h=1.9, above=False)
    S.dim_v(VG.Y(M.R_GARRA_LABIO), VG.Y(M.R_GARRA_PAREDE), VG.X(M.D_ARAME + 4), VG.X(M.D_ARAME + 4), VG.X(M.D_ARAME + 4) + 3, num(M.R_GARRA_PAREDE - M.R_GARRA_LABIO), h=1.8, left=False)
    S.text(VG.X(-3), VG.Y(38.2), 'fundo do pistão / face do assento', 1.8)
    S.text(VG.X(-6), VG.Y(23.0), f'r interno do lábio {num(M.R_GARRA_LABIO, 2)};\na última espira gira\npara baixo do lábio', 1.8, va='top')

    # ================= forca x comprimento =================
    rows = []
    for L in (40, 70, 100, 130, 150):
        F = M.K * (M.L_LIVRE - L); E = 0.5 * M.K * (M.L_LIVRE - L) ** 2 / 1000
        rows.append((f'{L}', f'{F:.0f}', num(E), f'{M.X_ASSENTO - L:.0f}'))
    S.text(236, 74, 'Força da mola ao longo do curso', 2.5, weight='bold')
    S.table(236, 70.5, [('compr. (mm)', 30), ('força (N)', 26), ('energia (J)', 28), ('pistão em x', 30)], rows, h=1.9, row_h=3.9)

    # ================= notas =================
    notes(S, 15, 72, 'Notas', [
        'Mola comprada sob encomenda (tabela). Na chegada, conferir L0, De ≤ 63 e a força a 40 mm: 130 a 195 N (prensa + balança).',
        'Pistão e assento em PETG-CF, 4 perímetros, 50% de preenchimento, garras com suporte só sob o lábio.\nLixar o ø74,5 até o pistão deslizar no tubo sem prender (ID medido - 0,6).',
        'Cartucho: girar a mola para as pontas entrarem sob as 3 garras do assento e do pistão. Assento na tampa com\n3 parafusos para madeira 3,5 x 10 cabeça chata (o de 16 rompe o disco de baixo da tampa). Para abrir a baia: tirar os 3 parafusos e o cartucho inteiro.',
        f'Grampo U (20), borboletas e contraporcas (21) ficam dentro da mola: asas na tangente, face do sextavado para fora (r ≤ 26,6; mola r {num(M.D_INT_MOLA / 2)}).',
        'Cordão: elo de baixo no grampo U, passa pelo furo ø24 do pistão. Cabo do servo pelos entalhes a 315°.',
        f'Separação: {num(M.ENERGIA_J)} J entre coifa + pacote (1,27 kg) e corpo (1,96 kg): ~{num((2 * M.ENERGIA_J / 0.77) ** 0.5)} m/s sem perdas, ~4 m/s esperado.',
    ], h=2.0, lh=3.4)
    S.save(pdf, png)


if __name__ == '__main__':
    from matplotlib.backends.backend_pdf import PdfPages
    with PdfPages('saida/f3.pdf') as pdf:
        folha3(pdf, 'saida/folha3.png')
