import math, sys
import teiu as T, parts as P, massas as MS, resultados as RS
from drawlib import Sheet, View, MAT, mpoly, legend, notes
from secao import corte

def spread(items, minsep):
    """items: lista de (n, X, Y, Xb) ordenada por Xb; espalha Xb para manter minsep"""
    items = sorted(items, key=lambda t: t[3])
    out = []
    for it in items:
        n, X, Y, Xb = it
        if out and Xb < out[-1][3] + minsep:
            Xb = out[-1][3] + minsep
        out.append((n, X, Y, Xb))
    # recentra para nao empurrar tudo para a direita
    shift = (sum(t[3] for t in out) - sum(t[3] for t in items)) / len(out)
    out = [(n, X, Y, Xb - shift * 0.5) for n, X, Y, Xb in out]
    # limite a direita (legenda)
    xmax = 255.0
    res = list(out)
    for i in range(len(res) - 1, -1, -1):
        lim = xmax if i == len(res) - 1 else res[i + 1][3] - minsep
        if res[i][3] > lim:
            n, X, Y, Xb = res[i]; res[i] = (n, X, Y, lim)
    return res

def folha1(pdf, png):
    S = Sheet('Conjunto geral', 'Vista externa, corte longitudinal, vista de trás e lista de peças', 1, 9, '1:5 (vista de trás 1:4)')
    ax = S.ax
    S.text(15, 287, 'FOGUETE TEIÚ - CONJUNTO GERAL - ESCALA 1:5', 4.0, weight='bold', va='top')
    s = 0.2
    X0 = 20
    # ---------------- vista externa ----------------
    V = View(S, X0, 250, s)
    S.text(15, 275.5, 'VISTA EXTERNA', 2.7, weight='bold')
    S.text(15, 271.5, '(aletas 1 e 3 no plano do papel)', 2.0)
    og = [(x, T.r_ogiva(x)) for x in [T.L_COIFA * k / 80 for k in range(81)]]
    V.poly(og + [(x, -r) for x, r in reversed(og)], fc=MAT['casca']['fc'], ec='k', lw=0.4)
    for x0, x1 in ((T.X_TUBO_SUP, T.X_BANDA), (T.X_TUBO_INF, T.X_TUBO_INF_FIM)):
        V.rect(x0, -T.R_EXT, x1, T.R_EXT, fc='#f2eaa0', ec='k', lw=0.4)
    V.rect(T.X_BANDA, -T.R_EXT, T.X_BANDA + 20, T.R_EXT, fc=MAT['petg']['fc'], ec='k', lw=0.4)
    cs = [(x, T._r_cauda(x)) for x in [T.X_TUBO_INF_FIM + 50 * k / 40 for k in range(41)]]
    V.poly(cs + [(x, -r) for x, r in reversed(cs)], fc=MAT[T.MAT_CAUDA]['fc'], ec='k', lw=0.4)
    V.rect(T.X_FIM, -20.15, T.X_SAIDA, 20.15, fc=MAT['motor']['fc'], ec='0.4', lw=0.3)
    f = P.aleta()
    V.poly(f, fc=MAT['g10']['fc'], ec='k', lw=0.4); V.poly([(x, -y) for x, y in f], fc=MAT['g10']['fc'], ec='k', lw=0.4)
    V.rect(T.X_ALETA, -T.T_ALETA / 2, T.X_ALETA + 109.7, T.T_ALETA / 2, fc=MAT['g10']['fc'], ec='k', lw=0.3)
    for xb in (T.X_BOTAO_FRENTE, T.X_PARAF_ANEL):
        V.rect(xb - 5.5, 26.9, xb + 5.5, 26.9 + 6, fc=MAT['nailon']['fc'], ec='k', lw=0.3, z=4)
    V.line([-8, T.X_SAIDA + 10], [0, 0], lw=0.25, c='0.4', ls=(0, (8, 2, 1.5, 2)))
    # cotas (embaixo)
    marks = [0, T.L_COIFA, T.X_BANDA, T.X_BANDA + 20, T.X_TUBO_INF_FIM, T.X_FIM]
    labels = ['coifa 250', 'tubo superior 440', '', 'tubo inferior 418', '50']
    for i in range(len(marks) - 1):
        S.dim_h(V.X(marks[i]), V.X(marks[i + 1]), V.Y(-T.R_EXT if i else 0), V.Y(-T.R_EXT), V.Y(-118), labels[i], h=1.9)
    S.text(V.X(T.X_BANDA + 10), V.Y(-118) + 0.8, '20', 1.7, ha='center', va='bottom')
    S.dim_h(V.X(0), V.X(T.X_FIM), None, None, V.Y(-140), f'{T.X_FIM:.0f} (a tubeira sai 0,4 além da cauda)', h=2.0)
    S.line([V.X(0), V.X(0)], [V.Y(0), V.Y(-143)], lw=0.25); S.line([V.X(T.X_FIM), V.X(T.X_FIM)], [V.Y(-30), V.Y(-143)], lw=0.25)
    S.dim_v(V.Y(-T.R_EXT), V.Y(T.R_EXT), None, None, V.X(-12), f'ø{T.D_EXT:.0f}', h=1.9)
    S.dim_v(V.Y(T.R_EXT), V.Y(T.R_EXT + 93.86), V.X(T.X_ALETA + 109.66), V.X(T.X_ALETA + 109.66), V.X(T.X_FIM + 12), '94', h=1.9, left=False)
    # CG / CP
    from matplotlib.patches import Wedge
    for x, lab, c in ((RS.CG_LANC, f'CG {RS.CG_LANC} (lançamento)', 'k'), (RS.CP, f'CP {RS.CP}', '#c00000')):
        X = V.X(x); Y = V.Y(-58)
        if c == 'k':
            S.circle(X, Y, 1.5, fc='white', ec='k', lw=0.4, z=8)
            ax.add_patch(Wedge((X, Y), 1.5, 0, 90, fc='k', zorder=9)); ax.add_patch(Wedge((X, Y), 1.5, 180, 270, fc='k', zorder=9))
        else:
            S.circle(X, Y, 1.5, fc='white', ec=c, lw=0.5, z=8); S.circle(X, Y, 0.5, fc=c, ec=c, lw=0, z=9)
        S.text(X + 2.5, Y, lab, 1.9, ha='left', va='center', color=c)
    # ---------------- corte ----------------
    yc = 165
    V2 = View(S, X0, yc, s)
    S.text(15, 204, 'CORTE LONGITUDINAL PELO PLANO DAS ALETAS 1 E 3 (0° / 180°)', 2.7, weight='bold')
    corte(V2, lw=0.28)
    V2.line([-8, T.X_SAIDA + 10], [0, 0], lw=0.25, c='0.4', ls=(0, (8, 2, 1.5, 2)))
    rc = lambda x, d=0.6: T.r_ogiva(x) - d
    B_up = [(1, 120, rc(120)), (2, 205, T.r_ogiva(205) - 0.1), (32, 232, 34.6), (6, 262, 31), (3, 284, 31), (4, 313, 6), (8, 480, 38), (12, 640, 36.4),
            (13, 700, 37.9), (14, 724, 22), (21, 740, 41), (18, 765, 32), (17, 900, 38), (20, 1055, 75), (23, 1119, 35.5),
            (26, 1131, 32), (28, 1160, T._r_cauda(1160) - T.T_CAUDA / 2)]
    B_dn = [(7, 165, -12), (5, 236, -6), (9, 400, -20), (10, 572, -18), (11, 597, -32), (16, 665, -36.4), (15, 690, -12), (19, 765, -22),
            (30, 788, -25.5), (22, 950, -20), (25, T.X_PARAF_ANEL, -35), (31, 1130, -26.4), (24, 1136, -31), (27, 1139.5, -24.5), (29, 1168, -31)]
    for lst, yb in ((B_up, yc + 31), (B_dn, yc - 31)):
        items = [(n, *V2.P(x, y), V2.X(x)) for n, x, y in lst]
        for n, X, Y, Xb in spread(items, 6.2):
            S.balloon(X, Y, Xb, yb, n, h=2.0)
    S.text(15, 126, f'estações (mm a partir da ponta):  casca da coifa 0-250 · liberador {T.X_BASE_CARGA:.0f}-{T.X_ESP_FIM:.0f} · carga útil 144-{T.X_BASE_CARGA:.0f} · antepara da coifa {T.X_ANT_COIFA:.0f}-{T.X_BAIA_REC:.0f} · '
           f'baia de recuperação {T.X_BAIA_REC:.0f}-{T.X_TAMPA:.0f}', 1.9, color='0.25')
    S.text(15, 122.5, f'tampa da baia {T.X_TAMPA:.0f}-{T.X_ELET_INI:.0f} · eletrônica {T.X_ELET_INI:.0f}-{T.X_ELET_FIM:.0f} · anel de chaves 690-710 · anel de empuxo {T.X_EMPUXO:.0f}-{T.X_EMPUXO + 18:.0f} · espaçador do motor {T.X_ESPAC:.0f}-{T.X_MOTOR + 6:.0f} · motor {T.X_MOTOR:.0f}-{T.X_SAIDA:.1f}'.replace('.', ',') + f' · aletas {T.X_ALETA:.0f}-{T.X_ALETA + 109.66:.0f}', 1.9, color='0.25')
    S.text(15, 119, f'anel traseiro {T.X_ANEL:.0f}-{T.X_ANEL_FIM:.0f} · fim do tubo inferior {T.X_TUBO_INF_FIM:.0f} · fim da cauda {T.X_FIM:.0f}', 1.9, color='0.25')
    # ---------------- vista de tras ----------------
    s3 = 1 / 4
    cx, cy = 62, 68
    S.text(15, 114, 'VISTA DE TRÁS (1:4): POSIÇÃO ANGULAR', 2.6, weight='bold')
    S.circle(cx, cy, T.R_EXT * s3, fc='#f2eaa0', ec='k', lw=0.4)
    S.circle(cx, cy, T.R_CAUDA_FIM * s3, fc=MAT[T.MAT_CAUDA]['fc'], ec='k', lw=0.3)
    S.circle(cx, cy, 18.0 * s3, fc=MAT['motor']['fc'], ec='0.4', lw=0.3)
    S.circle(cx, cy, 12.75 * s3, fc='white', ec='0.4', lw=0.3)
    for k, a in enumerate((90, 0, 270, 180)):
        r = math.radians(a)
        ux, uy = math.cos(r), math.sin(r); px, py = -uy, ux
        R0, R1 = T.R_EXT, T.R_EXT + 93.86
        p = [(cx + (R0 * ux + 1.25 * px) * s3, cy + (R0 * uy + 1.25 * py) * s3), (cx + (R1 * ux + 1.25 * px) * s3, cy + (R1 * uy + 1.25 * py) * s3),
             (cx + (R1 * ux - 1.25 * px) * s3, cy + (R1 * uy - 1.25 * py) * s3), (cx + (R0 * ux - 1.25 * px) * s3, cy + (R0 * uy - 1.25 * py) * s3)]
        S.poly(p, fc=MAT['g10']['fc'], ec='k', lw=0.3)
        S.text(cx + 140 * ux * s3, cy + 140 * uy * s3, f'aleta {k+1}\n({[0, 90, 180, 270][k]}°)', 1.8, ha='center', va='center')
    ra = math.radians(90 - 45)
    bx, by = cx + 40 * math.cos(ra) * s3, cy + 40 * math.sin(ra) * s3
    S.rect(bx - 1.8, by - 1.8, bx + 1.8, by + 1.8, fc=MAT['nailon']['fc'], ec='k', lw=0.3, z=6)
    S.leader(bx + 1.5, by + 1.5, bx + 12, by + 12, 'botões de trilho (45°)', h=1.8)
    for a in (135, 225, 315):
        ra = math.radians(90 - a)
        S.circle(cx + (T.R_EXT + 0.6) * math.cos(ra) * s3, cy + (T.R_EXT + 0.6) * math.sin(ra) * s3, 0.9, fc='0.3', ec='k', lw=0.2, z=6)
    S.text(112, 104, 'Posição angular de furos e fixações\n(ângulos no sentido horário, olhando de trás; 0° = aleta 1):\n'
           '- pinos de trava da coifa (servo) e pinos de armar: 0° e 180°\n'
           '- M4 da antepara da coifa: 30°, 150°, 210°, 330° · cabo do servo: 300°-315°\n'
           '- ventilação da baia de recuperação: 90° · M4 do tubo superior: 45°, 135°, 225°, 315°\n'
           '- chaves da eletrônica: 0° e 180° · tomadas estáticas: 90°, 210°, 330°\n'
           '- barras roscadas M5: 90° e 270° (r 22) · grampos U no plano 0°-180°\n'
           '- M4 do anel traseiro: 135°, 225°, 315° · M3 passantes: 0°, 120°, 240° (r 32)\n'
           f'- botões de trilho: 45° (dianteiro em x {T.X_BOTAO_FRENTE:.0f}, traseiro em x {T.X_PARAF_ANEL:.0f})', 1.95, va='top', linespacing=1.45)
    notes(S, 112, 64, 'Notas gerais', [
        'Cotas em mm; estações medidas a partir da ponta da coifa.',
        'Coifa (casca e liberador) e cauda impressas em PETG-CF (folhas 3 e 7).\nTubos em fibra. A cauda é descartável: uma nova por lançamento.',
        'Tubos: 4 camadas de tecido 200 g/m² laminadas sobre um\ntubo de PVC DN75 que serve de molde (folha 4).',
        'Medir o ø interno real dos tubos prontos e ajustar as peças que encaixam:\ndeslizantes = ID - 0,3; coladas = ID - 0,2 (projeto com ID 75,1).',
        'No corte, fixadores fora do plano aparecem rebatidos.',
        'Discos de compensado naval 6 mm: folhas 8 e 9 e DXF (laser ou tico-tico).\nAletas e discos quentes: gabarito 1:1 (não vão no laser).',
        'Mola, pistão, servo e trava: desenhos da recuperação rev. 4.',
        'Massas estimadas: pesar as peças e corrigir o .ork antes do voo.',
    ], h=1.8, lh=2.9)
    # ---------------- lista de pecas ----------------
    A = MS.alvo()
    def g(sub):
        return sum(v for k, v in A.items() if sub(k))
    one = lambda pre: A[[k for k in A if k.startswith(pre)][0]]
    rec = lambda *pre: sum(A[k] for k in A if k.startswith(pre))
    rows = [
        (1, 'Casca da coifa (sai com 4 M3)', 'PETG-CF impresso, parede 2,0', 1, f"{one('Casca da coifa'):.0f}", '3'),
        (2, 'Acabamento da coifa', 'epóxi + microesfera + primer', 1, f"{one('Acabamento da coifa'):.0f}", '3'),
        (3, 'Antepara da coifa (2 discos)', 'compensado naval 6+6', 1, f"{one('Antepara'):.0f}", '3, 8'),
        (4, 'Grampo U M5 (coifa e baia)', 'inox A2', 2, '44', '3, 5'),
        (5, 'Servo da trava + disco e bielas', 'DS3235 + disco 25T (comprados)', 1, f"{rec('Servo', 'Disco'):.0f}", '3, rec.'),
        (6, 'Pino de trava ø4 x 20', 'aço prata', 2, f"{rec('2 pinos de trava'):.0f}", 'rec.'),
        (7, 'Carga útil (modelo do usuário)', '-', 1, '500', '3'),
        (8, 'Tubo superior 440', 'fibra de vidro, 4 camadas', 1, f"{MS.m_fv_m * T.L_TUBO_SUP:.0f}", '4'),
        (9, 'Pacote (paraquedas, cordão, elos)', 'recuperação rev. 4', 1, f"{rec('Drogue', 'Principal', 'Cordao', '3 elos'):.0f}", 'rec.'),
        (10, 'Pistão + mola + assento', 'PETG-CF / aço mola', 1, f"{rec('Mola', 'Pistao', 'Assento'):.0f}", 'rec.'),
        (11, 'Tampa da baia (2 discos)', 'compensado naval 6+6', 1, f"{one('Tampa da baia'):.0f}", '5, 8'),
        (12, f'Luva da baia {T.X_LUVA_FIM - T.X_LUVA:.0f}', 'PETG-CF impresso', 1, f"{one('Luva'):.0f}", '5'),
        (13, 'Anel de chaves 20', 'PETG-CF impresso', 1, f"{one('Anel de chaves'):.0f}", '5'),
        (14, 'Barra roscada M5 x 189 + borboleta', 'aço zincado 4.8', 2, f"{one('2 barras roscadas'):.0f}", '5'),
        (15, 'Trenó + eletrônica + comando servo', 'PETG-CF 2,5 / estimada', 1, f"{rec('Treno', 'Eletronica', 'Reserva'):.0f}", '5'),
        (16, 'Parafuso M4x6 + inserto M4', 'aço 8.8 / latão', 4, '9', '2, 5'),
        (17, 'Tubo inferior 418', 'fibra de vidro, 4 camadas', 1, f"{MS.m_fv_m * T.L_TUBO_INF:.0f}", '6'),
        (18, 'Anel de empuxo (discos A, B, C)', 'compensado naval 3 x 6', 1, f"{one('Anel de empuxo'):.0f}", '6, 8'),
        (19, 'Porca M5 + arruela 5x20 cativas', 'aço zincado', 2, f"{one('2 porcas M5'):.0f}", '6'),
        (20, 'Aleta + filetes + ponta a ponta', 'G10/FR-4 2 mm + fibra', 4, f"{rec('4 aletas', 'Laminacao', '8 filetes'):.0f}", '6'),
        (21, 'Botão de trilho 1010 + M4', 'POM + aço', 2, '11', '6'),
        (22, 'Motor I360-E rev. 10 (ref.)', 'desenho do motor', 1, '1.185', '-'),
        (23, 'Anel traseiro: discos P1, P2', 'compensado naval 2 x 6', 1, f"{T.anel(T.ANEL_OD, T.ANEL_ALIVIO, 12) * T.RHO['COMP']:.0f}", '7, 8'),
        (24, 'Anel traseiro: discos Q1-Q8', 'alumínio 2 mm + JB Weld', 8, f"{one('Anel traseiro') - T.anel(T.ANEL_OD, T.ANEL_ALIVIO, 12) * T.RHO['COMP']:.0f}", '7, 8'),
        (25, 'Parafuso M4x8 + porca cativa', 'aço 8.8', 3, f"{one('3 parafusos M4x8'):.0f}", '7'),
        (26, 'Parafuso M3x35 ISO 7380 + porca', 'aço 8.8', 3, f"{one('3 parafusos M3x35'):.0f}", '7'),
        (27, 'Junta ø56/ø42 x 1', 'papel cerâmico', 1, '0,5', '7'),
        (28, 'Cauda descartável (casca)', 'PETG-CF impresso, parede 1,2', 1, f"{one('Casca da cauda'):.1f}".replace('.', ','), '7'),
        (29, 'Forro da cauda', 'papel cerâmico + fita Al', 1, '3', '7'),
        (30, 'Espaçador do motor (E1 a E8)', 'compensado naval 8 x 6', 1, f"{one('Espacador do motor'):.0f}", '9'),
        (31, 'Anel de centragem ø55 x ø50,2 x 8', 'alumínio torneado', 1, f"{one('Anel de centragem'):.0f}", '9'),
        (32, 'Liberador da coifa + 8 M3 (provisório)', 'PETG-CF impresso', 1, f"{one('Liberador') + one('8 insertos M3'):.0f}", '3'),
    ]
    cols = [('Nº', 6), ('Peça', 49), ('Material', 44), ('Qtd', 7), ('g', 10), ('Folha', 10)]
    yb = S.table(262, 284, cols, rows, h=1.75, row_h=3.22)
    M = sum(v for v in A.values())
    S.text(262, yb - 3.2, f'Massa sem motor: {M/1000:.2f} kg (lista, com tinta) · {RS.MASSA_OR:.2f} kg no OpenRocket'.replace('.', ','), 2.0, weight='bold')
    # ---------------- desempenho ----------------
    rows2 = [
        ('Comprimento / diâmetro', f'1.178 mm / ø{T.D_EXT:.0f} mm'),
        ('Massa sem motor / no lançamento', f'{RS.MASSA_OR:.2f} kg / {RS.LANC:.2f} kg'.replace('.', ',')),
        ('CG lanç. / fim da queima / CP', f'{RS.CG_LANC} / {RS.CG_QUEIMA} / {RS.CP} mm'),
        ('Estabilidade lanç. / fim queima', f'{RS.ESTAB_LANC:.2f} / {RS.ESTAB_QUEIMA:.2f} cal (mínima {RS.ESTAB_MIN:.2f})'.replace('.', ',')),
        ('Apogeu nominal (vento 2 m/s)', f'{RS.APO_NOM:,} m'.replace(',', '.')),
        ('Apogeu conservador', f'{RS.APO_CON} m (motor -10%, 5 m/s)'),
        ('Apogeu com trilho de 4 m', f'{RS.APO_NOM_4M:,} m nominal; {RS.APO_CON_4M} m conservador'.replace(',', '.')),
        ('Saída do trilho', f'{RS.TRILHO_2M} m/s (2 m); {RS.TRILHO_4M} (4 m)'.replace('.', ',')),
        ('Velocidade máxima', f'{RS.VMAX:.0f} m/s (Mach {RS.VMAX / 343:.2f})'.replace('.', ',')),
    ]
    S.text(262, yb - 10, 'DESEMPENHO (OpenRocket 23.09)', 2.5, weight='bold')
    y3 = S.table(262, yb - 12.5, [('Item', 50), ('Valor', 76)], rows2, h=1.8, row_h=3.35)
    legend(S, 262, y3 - 5, ['fibra', 'g10', 'casca', 'petg', 'comp', 'al', 'aco', 'jbweld', 'servo', 'mola', 'pacote', 'nailon', 'epoxi', 'ceramico', 'motor'], cols=2, colw=66, rowh=3.7, h=1.8)
    S.save(pdf, png)

if __name__ == '__main__':
    from matplotlib.backends.backend_pdf import PdfPages
    with PdfPages('saida/f1.pdf') as pdf:
        folha1(pdf, 'saida/f1.png')
