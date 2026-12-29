import os
import math
import teiu as T, parts as P
from drawlib import Sheet, View, MAT, mpoly, legend, notes
from secao import corte, modulo
from fix import fixadores


def detalhe(S, x0, x1, rmin, rmax, ox, oy, s=1.0, titulo='', rclip=-2.0, frame_rmin=None):
    """janela de detalhe: desenha o corte completo recortado. devolve a View.
    ox, oy = posicao no papel do ponto (x0, r=0)."""
    V = View(S, ox, oy, s, x0=x0)
    S.set_clip((ox, oy + s * max(rmin, rclip), ox + s * (x1 - x0), oy + s * rmax))
    corte(V, lw=0.35)
    fixadores(V)
    if os.environ.get('GRID'):
        for xg in range(int(x0) // 5 * 5, int(x1) + 1, 5):
            if xg >= x0:
                V.line([xg, xg], [rclip, rmax], lw=0.1, c='r', zorder=30)
                if xg % 10 == 0:
                    S.text(V.X(xg), oy + s * rmax - 1.2, str(xg), 0.9, color='r', ha='center', zorder=31)
        for rg in range(int(rclip) // 5 * 5, int(rmax) + 1, 5):
            V.line([x0, x1], [rg, rg], lw=0.1, c='b', zorder=30)
            S.text(ox + 0.3, V.Y(rg), str(rg), 0.9, color='b', zorder=31)
    S.set_clip(None)
    fr = rmin if frame_rmin is None else frame_rmin
    S.rect(ox, oy + s * fr, ox + s * (x1 - x0), oy + s * rmax, fc='none', ec='k', lw=0.35, z=9)
    S.line([ox, ox + s * (x1 - x0)], [oy, oy], lw=0.25, c='0.35', ls=(0, (8, 2, 1.5, 2)))
    S.text(ox, oy + s * rmax + 1.5, titulo, 2.4, weight='bold')
    return V


def call(S, V, pts, h=1.75):
    """pts: lista de (x, r, X_texto, Y_texto, texto, ha)"""
    for p in pts:
        x, r, tx, ty, txt = p[:5]
        ha = p[5] if len(p) > 5 else 'left'
        X, Y = V.P(x, r)
        S.line([X, tx], [Y, ty], lw=0.25, zorder=10)
        S.circle(X, Y, 0.35, fc='k', lw=0, z=11)
        S.text(tx + (0.6 if ha == 'left' else -0.6), ty, txt, h, ha=ha, va='center', zorder=11,
               bbox=dict(fc='white', ec='none', pad=0.3, alpha=0.85))


def baloes(S, V, itens, lx, ly, ncol, col_w, row_h, rb=1.9, h=1.55, n0=1):
    """itens: ((x, r) do ponto, (x, r) do balão, texto). Legenda em ncol colunas a partir de (lx, ly)."""
    nlin = math.ceil(len(itens) / ncol)
    for k, ((x, r), (bx, br), txt) in enumerate(itens):
        X0, Y0 = V.P(x, r)
        X1, Y1 = V.P(bx, br)
        d = math.hypot(X1 - X0, Y1 - Y0)
        S.line([X0, X1 - rb * (X1 - X0) / d], [Y0, Y1 - rb * (Y1 - Y0) / d], lw=0.3, zorder=10)
        S.circle(X0, Y0, 0.4, fc='k', lw=0, z=11)
        S.circle(X1, Y1, rb, fc='white', ec='k', lw=0.35, z=12)
        S.text(X1, Y1, str(n0 + k), h * 1.1, ha='center', va='center', zorder=13, weight='bold')
        col, lin = k // nlin, k % nlin
        cx, cy = lx + col_w * col, ly - row_h * lin
        S.circle(cx, cy, 1.35, fc='white', ec='k', lw=0.3, z=12)
        S.text(cx, cy, str(n0 + k), h * 0.9, ha='center', va='center', zorder=13, weight='bold')
        S.text(cx + 2.3, cy, txt, h, va='center', zorder=13)


def secao_aleta(S, cx, cy, s=2.0):
    """corte transversal da raiz da aleta (2:1). cx, cy = papel do centro do tubo."""
    def P_(x, y):
        return (cx + s * x, cy + s * y)
    def arc(R, a0, a1, n=40, c=(0, 0)):
        return [(c[0] + R * math.cos(math.radians(a0 + (a1 - a0) * i / n)), c[1] + R * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    A = 20.0
    fv = arc(T.R_EXT, 90 - A, 90 + A) + arc(T.R_INT, 90 + A, 90 - A)
    for pts, k in ((fv, 'fibra'),):
        m = MAT[k]
        S.poly([P_(*p) for p in pts], fc=m['fc'], ec=m['ec'], hatch=m['hatch'], lw=0.3)
    h = T.T_CHAPA / 2
    rtop = 60.0
    m = MAT['g10']
    S.poly([P_(-h, T.R_EXT - 0.1), P_(h, T.R_EXT - 0.1), P_(h, rtop), P_(-h, rtop)], fc=m['fc'], ec=m['ec'], hatch=m['hatch'], lw=0.3)
    Rf = T.R_FILETE
    cyf = math.sqrt((T.R_EXT + Rf) ** 2 - (h + Rf) ** 2)
    for sg in (1, -1):
        c = (sg * (h + Rf), cyf)
        tp = (c[0] * T.R_EXT / (T.R_EXT + Rf), c[1] * T.R_EXT / (T.R_EXT + Rf))
        a_t = math.degrees(math.atan2(tp[1] - c[1], tp[0] - c[0]))
        a_f = 180.0 if sg > 0 else 0.0
        if sg > 0 and a_t < 0:
            a_t += 360.0
        fil = [(sg * h, cyf), (sg * h, math.sqrt(T.R_EXT ** 2 - h ** 2))]
        a_tube0 = math.degrees(math.atan2(math.sqrt(T.R_EXT ** 2 - h ** 2), sg * h)); a_tube1 = math.degrees(math.atan2(tp[1], tp[0]))
        fil += arc(T.R_EXT, a_tube0, a_tube1, 10)
        fil += arc(Rf, a_t, a_f, 16, c)
        me = MAT['epoxi']
        S.poly([P_(*p) for p in fil], fc=me['fc'], ec=me['ec'], lw=0.3)
        # camada de ponta a ponta
        t = 0.25 * T.N_CAMADAS_P2P * 2  # desenhada com o dobro da espessura para aparecer (0,25 real por camada)
        lay_in = arc(T.R_EXT, 90 - sg * A, a_tube1, 20) + arc(Rf, a_t, a_f, 16, c) + [(sg * h, rtop)]
        lay_out = arc(T.R_EXT + t, 90 - sg * A, a_tube1, 20) + arc(Rf - t, a_t, a_f, 16, c) + [(sg * (h + t), rtop)]
        mf = MAT['fibra']
        S.poly([P_(*p) for p in lay_in] + [P_(*p) for p in reversed(lay_out)], fc='#e8b400', ec='#7a6a10', lw=0.25, z=4)
    # linha de quebra no topo da aleta
    S.line([P_(-5, rtop)[0], P_(5, rtop)[0]], [P_(0, rtop)[1]] * 2, lw=0.3, ls=(0, (2, 1)))
    return P_


def folha2(pdf, png):
    S = Sheet('Juntas e fixações', 'Vista explodida, detalhes 1:1 de cada junta e tabela de fixação', 2, 9, '1:8, 1:1 e 2:1')
    S.text(15, 287, 'FOGUETE TEIÚ - JUNTAS E FIXAÇÕES', 4.0, weight='bold', va='top')
    # ---------------- vista explodida 1:8 ----------------
    se = 1 / 8
    ox = 18 + 330 * se
    S.text(15, 275.5, 'VISTA EXPLODIDA (CORTE, 1:8)', 2.6, weight='bold')
    yA, yB = 258, 238.4
    mods = [('coifa', -330, 'M1', 150), ('tubo_sup', -210, 'M2', 470), ('rec', -210, None, 0), ('tampa', -15, 'M3', 650),
            ('inferior', 200, 'M4', 900), ('cauda', 250, 'M6', 1150)]
    for nome, dx, tag, xl in mods:
        V = View(S, ox + dx * se, yA, se)
        modulo(V, nome, lw=0.22)
        if tag:
            X = V.X(xl); Y = yA + 9.5
            S.circle(X, Y, 2.4, fc='white', ec='k', lw=0.4, z=7)
            S.text(X, Y, tag, 1.7, ha='center', va='center', weight='bold', zorder=8)
    VB = View(S, ox + 250 * se, yB, se)
    modulo(VB, 'motor', lw=0.22)
    X = VB.X(930); S.circle(X, yB + 7.5, 2.4, fc='white', ec='k', lw=0.4, z=7); S.text(X, yB + 7.5, 'M5', 1.7, ha='center', va='center', weight='bold', zorder=8)
    S.arrow(VB.X(730), yB, VB.X(640), yB, both=False, lw=0.4)
    S.text(VB.X(640) - 1, yB, 'motor e espaçador entram por trás (M6 fora)', 1.7, ha='right', va='center')
    S.line([16, ox + 1440 * se], [yA, yA], lw=0.2, c='0.45', ls=(0, (8, 2, 1.5, 2)))
    seq = [
        'M1 coifa em 2 peças: casca (sai com 4 M3) e liberador com a carga útil, o servo,',
        '     a trava, a antepara de compensado (4 M4) e o grampo U',
        'M2 tubo superior (leva o pacote da recuperação dentro)',
        'M3 tampa da baia + assento, mola e pistão + trenó e eletrônica',
        '     (corre nas 2 barras M5, fixas no anel de empuxo)',
        'M4 tubo inferior com luva, anel de chaves, anel de empuxo e',
        '     aletas colados (peça única, não desmonta)',
        'M5 motor I360-E rev. 10, com o espaçador encaixado na frente (folha 9)',
        'M6 anel traseiro (compensado + alumínio) + cauda impressa (sai junto)',
    ]
    S.text(250, 279, 'Módulos', 2.8, weight='bold')
    for i, l in enumerate(seq):
        S.text(250, 274 - 3.1 * i, l, 1.85)
    seq2 = [
        'Eletrônica no trenó; cabo do servo pela passagem a 315° da tampa.',
        'Trenó nas barras, tampa por cima, borboletas + contraporcas.',
        'Assento + mola + pistão na tampa (3 parafusos); elo 3 no grampo U da tampa.',
        'Vestir M2 sobre a luva; 4 M4. Armar a mola e pôr os 2 pinos de armar.',
        'Dobrar o paraquedas pela boca; elo 1 no grampo U da coifa; ligar o servo.',
        'Carga útil no liberador e casca com 4 M3; coifa na boca do tubo, em "travado".',
        'Motor com o espaçador, por trás, até encostar no anel de empuxo; junta\ncerâmica nova no flange da tubeira; M6 com 3 M4 + botão traseiro.',
        'No trilho, erguido: ligar a eletrônica, confirmar "travado" e só então\ntirar os 2 pinos de armar.',
    ]
    notes(S, 18, 71, 'Montagem para o voo (ordem; detalhes no desenho da recuperação)', seq2, h=1.85, lh=3.2)

    # ---------------- detalhe A ----------------
    VA = detalhe(S, 218, 336, -22, 50, 18, 181, titulo='DETALHE A - COIFA / TUBO SUPERIOR (1:1)')
    baloes(S, VA, [
        ((231, 37.0), (224, 46.0), 'casca da coifa, PETG-CF 2,0'),
        ((240, 35.0), (236, 46.0), 'M3x8 escareado + inserto M3 (4x, 45°)'),
        ((262, 37.0), (256, 46.0), 'pino de trava ø4 aço (0° e 180°)'),
        ((265.8, 27.5), (268, 46.0), 'guia longa do pino, r 24,0'),
        ((238, 4.0), (226, 20.0), 'servo DS3235 da trava'),
        ((300, 38.0), (300, 46.0), 'tubo de fibra, 4 camadas (~1 mm)'),
        ((275, 36.0), (280, 46.0), 'liberador: espiga ø74,8 (folga 0,3)'),
        ((289, 29.0), (312, 46.0), 'M4x20 + inserto M4 (4x, r 29)'),
        ((281, 4.0), (292, 6.0), 'antepara: 2 discos de compensado 6 mm'),
        ((274.5, 13.5), (294, 22.0), 'porcas autotravantes do grampo U'),
        ((308, 10.0), (314, 24.0), 'grampo U M5 (rosca ≥ 20 mm)'),
    ], 22, 176.5, 2, 64, 3.1, rb=1.8, h=1.5)
    # ---------------- detalhe C ----------------
    VC = detalhe(S, 1094, 1186, -15, 52, 158, 177, titulo='DETALHE C - TUBO INF. / MOTOR / CAUDA (1:1)')
    baloes(S, VC, [
        ((1100, 37.9), (1100, 33.0), 'tubo inferior de fibra (4 camadas)'),
        ((1119, 35.5), (1108, 45.0), 'discos P1/P2 compensado 6 mm (furo ø57)'),
        ((1132, 30.0), (1110, 27.5), 'discos Q1-Q6 alumínio 2 mm (furo ø56)'),
        ((1142, 23.0), (1153, 23.0), 'discos Q7-Q8: lábio ø42'),
        ((1126, 32.0), (1132, 48.0), 'M3x35 passante + porca (3x)'),
        ((1125.5, 43.6), (1146, 47.5), 'botão de trilho traseiro (45°)'),
        ((1160, T._r_cauda(1160) - T.T_CAUDA / 2), (1165, 41.0), 'cauda impressa em PETG-CF, 1,2'),
        ((1166, T._r_cauda(1166) - T.T_CAUDA - 0.5), (1175, 37.5), 'forro cerâmico + fita Al'),
        ((1139.5, 26.0), (1153, 29.0), 'junta cerâmica 1 mm'),
        ((1130, 26.3), (1118, 19.0), 'anel de centragem (folha 9)'),
    ], 160.5, 173.6, 2, 46, 2.6, rb=1.7, h=1.35)
    # ---------------- secao da aleta 2:1 ----------------
    S.text(262, 228, 'DETALHE D - RAIZ DA ALETA (2:1)', 2.4, weight='bold')
    P_ = secao_aleta(S, 292, 104, s=2.0)
    for (x, y, tx, ty, txt) in ((0, 57, 302, 220, 'G10/FR-4 2,0 mm (lixa 80)'),
                                (1.6, 50, 306, 210, 'ponta a ponta: 1 camada 200 g/m² de cada lado'),
                                (3.2, 39.6, 312, 195, 'filete R6: epóxi + microesfera'),
                                (10.0, 38.0, 322, 180, 'tubo de fibra, 4 camadas')):
        X, Y = P_(x, y)
        S.line([X, tx], [Y, ty], lw=0.25, zorder=10); S.circle(X, Y, 0.35, fc='k', lw=0, z=11)
        S.text(tx + 0.6, ty, txt, 1.65, ha='left', va='center')
    S.text(330, 172, 'camada de ponta a ponta desenhada\ncom o dobro da espessura (real 0,25);\naleta pronta: 2,5 mm',
           1.55, va='top', color='0.25')
    # ---------------- detalhe B ----------------
    VB2 = detalhe(S, 586, 776, -26, 47, 18, 104, titulo='DETALHE B - TAMPA DA BAIA / ELETRÔNICA / TUBO INFERIOR / MOTOR (1:1)')
    baloes(S, VB2, [
        ((589, 22.0), (588, 6.0), 'borboleta + contraporca M5 (90°/270°)'),
        ((592, 31.0), (592, 43.0), 'assento da mola PETG-CF'),
        ((600, 8.0), (614, 5.0), 'tampa: 2 discos de compensado 6 mm'),
        ((591, 15.5), (616, 13.0), 'grampo U M5 da tampa'),
        ((672, 36.3), (676, 30.0), 'luva PETG-CF ø74,8 x 156'),
        ((666.5, 40.5), (656, 43.2), 'M4x6 + inserto M4 (4x)'),
        ((705, 38.0), (712, 43.2), 'anel de chaves ø77, furo ø5 da chave'),
        ((705, 1.0), (705, 8.0), 'trenó PETG-CF 2,5 (de perfil)'),
        ((720, 22.0), (720, 29.0), 'barra M5 x 189 (rebatida; fica a 90°/270°)'),
        ((743, 44.0), (727, 43.2), 'botão de trilho dianteiro (45°)'),
        ((759, 30.0), (764, 43.2), 'anel de empuxo: 3 discos de compensado 6 mm'),
        ((765, 16.0), (752, 8.0), 'porca M5 + arruela 5x20 cativas no disco B'),
        ((772, 25.5), (773, 4.0), 'espaçador do motor no soquete ø55,3 (disco C)'),
    ], 22, 100.0, 2, 90, 3.0, rb=1.7, h=1.45)
    # ---------------- tabela de juntas ----------------
    rows = [
        ('J1', 'coifa / tubo sup.', f'espiga ø74,8 (parte do liberador) entra {T.X_ESP_FIM - T.X_TUBO_SUP:.0f} mm no tubo; 2 pinos de aço ø4 do servo a 0° e 180°,\nx {T.X_PINO:.0f}, travam a coifa contra a mola', 'a cada voo'),
        ('J2', 'casca / liberador', 'encaixe ø71,6 x 30; 4 M3x8 escareados em insertos M3, x 240, a 45°+90°; sem cola', 'sim (carga útil)'),
        ('J3', 'antepara / liberador', '2 discos de compensado colados entre si; 4 M4x20 ISO 7380 em insertos M4 nas\nbossas do liberador (r 29; 30°, 150°, 210°, 330°)', 'sim'),
        ('J4', 'tubo sup. / luva', 'tubo desliza 90 mm sobre a luva; 4 M4x6 ISO 7380 em insertos M4 nas bossas,\nx 665, a 45°+90°', 'sim (eletrônica)'),
        ('J5', 'luva / tubo inf.', 'luva colada 46 mm no tubo inferior + anel de chaves colado sobre a luva\n(epóxi + sílica; lixar a fibra com lixa 80)', 'não'),
        ('J6', 'anel de empuxo / tubo', '3 discos colados entre si e no tubo (epóxi + sílica), x 756-774; sem parafusos', 'não'),
        ('J7', 'tampa / baia', '2 barras M5 fixas no anel (porca + arruela 5x20 presas no disco B); tampa por\nporca borboleta + contraporca; trenó corre nas barras', 'sim'),
        ('J8', 'motor / estrutura', 'empuxo: tampa do motor no espaçador de 43 mm (folha 9), e ele no soquete do disco C;\natrás: lábio de alumínio sobre o flange da tubeira (junta cerâmica)', 'sim (por trás)'),
        ('J9', 'anel traseiro / tubo', f'2 discos de compensado 12 mm no tubo; 3 M4x8 em porcas cativas + parafuso do\nbotão traseiro, x {T.X_PARAF_ANEL:.0f}; alumínio colado com JB Weld + 3 M3x35', 'sim (motor)'),
        ('J10', 'cauda / anel traseiro', 'casca de PETG-CF colada na borda dos discos Q1-Q8 com silicone de alta temperatura;\nsai junto com o anel e é trocada a cada lançamento', 'cortando a casca'),
        ('J11', 'aletas / tubo inf.', 'colagem de superfície + filetes R6 + 1 camada de ponta a ponta de cada lado', 'não'),
        ('J12', 'cordão', 'grampos U M5 na antepara da coifa e na tampa; elos rápidos 5 mm', 'sim'),
    ]
    S.text(212, 159.6, 'TABELA DE JUNTAS', 2.6, weight='bold')
    yb = S.table(212, 157.6, [('J', 7), ('Junta', 30), ('Como fixa', 136), ('Desmonta', 23)], rows, h=1.5, row_h=3.15)
    notes(S, 212, yb - 6, 'Notas', [
        'Fixadores fora do plano do corte aparecem rebatidos (posição angular na folha 1).',
        'Todos os furos radiais são marcados com a peça montada e furados juntos (gabarito na folha 4).',
        'Insertos de latão aplicados a quente (ferro de solda a 230-250 °C) antes de colar a luva.',
        'Compensado: epóxi de laminação na 1ª demão (selar), depois epóxi + sílica coloidal\nou microfibra; alumínio: JB Weld Original. Lixar (80) e limpar com álcool antes de colar.',
        'Porcas cativas (M5 no anel de empuxo, M4 no anel traseiro): pôr antes de colar o\ndisco seguinte; uma gota de epóxi trava a porca no rasgo.',
    ], h=1.75, lh=3.0)
    S.save(pdf, png)


if __name__ == '__main__':
    from matplotlib.backends.backend_pdf import PdfPages
    with PdfPages('saida/f2.pdf') as pdf:
        folha2(pdf, 'saida/f2.png')
    print('ok')
