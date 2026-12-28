import math
import teiu as T, parts as P, massas as MS
from drawlib import Sheet, View, MAT, mpoly, notes
from sheet2 import detalhe

f_ = lambda v, d=1: f'{v:.{d}f}'.replace('.', ',')


def folha7(pdf, png):
    import secao as SC
    S = Sheet('Cauda e retenção do motor', 'Anel traseiro (compensado + alumínio), cauda impressa e junta', 7, 9, '2:1, 1:1 e 1:2')
    S.text(15, 287, 'FOGUETE TEIÚ - CAUDA E RETENÇÃO DO MOTOR', 4.0, weight='bold', va='top')
    # ---------------- conjunto 2:1 ----------------
    V = detalhe(S, 1092, 1186, -14, 48, 18, 177, s=2.0, titulo='CORTE DA PONTA DE TRÁS MONTADA (2:1)', rclip=-2)
    itens = [  # (x, r) do ponto, (x, r) do balão, texto
        ((1094.0, 37.9), (1095.5, 33.6), 'tubo inferior de fibra (4 camadas)'),
        ((1109.0, 46.2), (1116.5, 46.6), 'aleta de G10 (fuga em x 1113)'),
        ((1124.5, 43.5), (1133.0, 46.0), 'botão de trilho traseiro 1010 (45°)'),
        ((1119.0, 36.5), (1104.0, 41.0), f'discos P1, P2: compensado 6 mm, furo ø{T.ANEL_ALIVIO:.0f}'),
        ((1120.0, 33.4), (1104.0, 34.5), 'porca M4 cativa + M4x14 do botão (45°)'),
        ((1130.0, 26.4), (1097.0, 28.6), 'anel de centragem ø55 x ø50,2 (folha 9)'),
        ((1133.0, 29.0), (1104.5, 22.5), 'discos Q1-Q6: alumínio 2 mm, furo ø56'),
        ((1136.0, 32.0), (1152.0, 36.0), 'M3x35 passante + porca e arruela (3x)'),
        ((1137.0, 26.6), (1152.0, 31.0), 'flange da tubeira ø55 x 4'),
        ((1139.5, 24.2), (1152.0, 26.2), 'junta de papel cerâmico 1 mm'),
        ((1142.0, 22.3), (1152.0, 21.6), 'discos Q7-Q8: lábio ø42 (segura o motor)'),
        ((1158.0, T._r_cauda(1158) - T.T_CAUDA / 2), (1159.0, 41.5), f'cauda impressa em PETG-CF ({f_(T.T_CAUDA)})'),
        ((1172.0, T._r_cauda(1172) - T.T_CAUDA - T.T_FORRO / 2), (1177.0, 38.0), 'forro: papel cerâmico 1 + fita Al'),
        ((1171.0, 16.8), (1168.0, 24.6), 'tubeira rev. 10 (sai 0,4 além da cauda)'),
        ((1108.0, 19.5), (1101.0, 15.0), 'cano do motor ø50 x 3'),
    ]
    rb = 2.1
    for k, ((x, r), (bx, br), txt) in enumerate(itens, 1):
        X0, Y0 = V.P(x, r)
        X1, Y1 = V.P(bx, br)
        d = math.hypot(X1 - X0, Y1 - Y0)
        S.line([X0, X1 - rb * (X1 - X0) / d], [Y0, Y1 - rb * (Y1 - Y0) / d], lw=0.3, zorder=10)
        S.circle(X0, Y0, 0.4, fc='k', lw=0, z=11)
        S.circle(X1, Y1, rb, fc='white', ec='k', lw=0.35, z=12)
        S.text(X1, Y1, str(k), 1.8, ha='center', va='center', zorder=13, weight='bold')
        col, lin = (k - 1) // 5, (k - 1) % 5
        lx, ly = 21 + 63 * col, 170.5 - 4.0 * lin
        S.circle(lx, ly, 1.6, fc='white', ec='k', lw=0.3, z=12)
        S.text(lx, ly, str(k), 1.45, ha='center', va='center', zorder=13, weight='bold')
        S.text(lx + 2.6, ly, txt, 1.55, va='center', zorder=13)
    # ---------------- anel traseiro 2:1 ----------------
    S.text(222, 280, 'ANEL TRASEIRO (meio corte 2:1, no plano 0°)', 2.4, weight='bold')
    VA = View(S, 230, 178, 2.0, x0=T.X_ANEL)
    S.set_clip((VA.X(T.X_ANEL - 8), VA.Y(18), VA.X(T.X_ANEL_FIM + 4), VA.Y(40)))
    SC.desenha_anel_traseiro(VA, lw=0.4, rebatidos=False)
    S.set_clip(None)
    # rasgo da porca M4 e furo radial (rebatidos de 45 graus), tracejados
    VA.rect(T.X_ANEL, T.ANEL_ALIVIO / 2, T.X_TUBO_INF_FIM, T.ANEL_ALIVIO / 2 + T.RASGO_PORCA_M4[1], fc='none', ec='k', lw=0.3, ls=(0, (2, 1)), z=7)
    VA.rect(T.X_PARAF_ANEL - 2.15, T.ANEL_ALIVIO / 2 + T.RASGO_PORCA_M4[1], T.X_PARAF_ANEL + 2.15, T.ANEL_OD / 2, fc='none', ec='k', lw=0.3, ls=(0, (2, 1)), z=7)
    S.text(VA.X(T.X_ANEL_FIM) + 10, VA.Y(18), '(eixo 18 mm abaixo)', 1.3, va='center', color='0.35')
    X, Y = VA.X, VA.Y
    ytop = Y(T.ANEL_OD / 2) + 4
    S.dim_h(X(T.X_ANEL), X(T.X_TUBO_INF_FIM), Y(T.ANEL_OD / 2), Y(T.ANEL_OD / 2), ytop, 'P1 + P2: 6 + 6', h=1.5)
    S.dim_h(X(T.X_TUBO_INF_FIM), X(T.X_LABIO), Y(2 * 0 + P.r_disco_q(0)), Y(P.r_disco_q(5)), ytop, 'Q1-Q6: 6 x 2', h=1.5)
    S.dim_h(X(T.X_LABIO), X(T.X_ANEL_FIM), Y(P.r_disco_q(6)), Y(P.r_disco_q(7)), ytop + 4.5, '4', h=1.5)
    S.dim_h(X(T.X_ANEL), X(T.X_ANEL_FIM), None, None, ytop + 9, f'{T.X_ANEL_FIM - T.X_ANEL:.0f} (x {T.X_ANEL:.0f} a {T.X_ANEL_FIM:.0f})', h=1.6)
    S.line([X(T.X_ANEL), X(T.X_ANEL)], [Y(T.ANEL_OD / 2), ytop + 10], lw=0.2); S.line([X(T.X_ANEL_FIM), X(T.X_ANEL_FIM)], [Y(P.r_disco_q(7)), ytop + 10], lw=0.2)
    S.dim_h(X(T.X_ANEL), X(T.X_PARAF_ANEL), Y(T.ANEL_ALIVIO / 2), None, Y(T.ANEL_ALIVIO / 2) - 7, f'{T.X_PARAF_ANEL - T.X_ANEL:.0f} (furo M4)', h=1.4)
    S.line([X(T.X_PARAF_ANEL), X(T.X_PARAF_ANEL)], [Y(T.ANEL_ALIVIO / 2), Y(T.ANEL_ALIVIO / 2) - 8], lw=0.2, ls=(0, (2, 1)))
    S.line([X(T.X_ANEL), X(T.X_ANEL)], [Y(T.ANEL_ALIVIO / 2), Y(T.ANEL_ALIVIO / 2) - 8], lw=0.2)
    tx = X(T.X_ANEL_FIM) + 10
    for r, t, dy in ((T.ANEL_OD / 2, f'ø{f_(T.ANEL_OD)} P1/P2 (desliza no tubo)', 0), (T.R_PORCA_M4, 'rasgo M4 até r 34,4 (45°)', 0),
                     (T.R_M3_ANEL, f'M3 a r {T.R_M3_ANEL:.0f} (0°, 120°, 240°)', 0), (T.ANEL_ALIVIO / 2, f'ø{T.ANEL_ALIVIO:.0f} P1/P2 (folga 1 mm)', 1.6),
                     (T.ANEL_FURO / 2, f'ø{T.ANEL_FURO:.0f} Q1-Q6 (centra o motor)', -1.6), (T.ANEL_LABIO_ID / 2, f'ø{T.ANEL_LABIO_ID:.0f} Q7-Q8 (lábio)', 0)):
        S.line([X(T.X_ANEL_FIM) + 1, tx - 3, tx - 0.5], [Y(r), Y(r), Y(r) + dy], lw=0.2, ls=(0, (2, 1)))
        S.text(tx, Y(r) + dy, t, 1.45, va='center')
    # tabela dos discos
    rows = [('P1, P2', 'compensado 6', f_(T.ANEL_OD), f'{T.ANEL_ALIVIO:.0f}', f'{T.X_ANEL:.0f}, {T.X_ANEL + 6:.0f}')]
    for k in range(T.N_Q_FURO + T.N_Q_LABIO):
        di = T.ANEL_FURO if k < T.N_Q_FURO else T.ANEL_LABIO_ID
        rows.append((f'Q{k + 1}', 'alumínio 2', f_(2 * P.r_disco_q(k), 2), f'{di:.0f}', f'{T.X_ANEL_FURO + 2 * k:.0f}'))
    S.text(330, 280, 'DISCOS DO ANEL TRASEIRO', 2.2, weight='bold')
    yb = S.table(330, 278, [('disco', 13), ('mat./mm', 19), ('ø ext.', 14), ('ø int.', 12), ('x', 17)], rows, h=1.45, row_h=2.8)
    S.text(330, yb - 1.5, 'ø ext. = ø interno da cauda na face de trás do disco,\nmenos 0,15 de folga por lado para o silicone', 1.35, va='top', color='0.3')
    S.text(330, yb - 7.5, 'MEDIDAS NOVAS NA REV. 1.5: Q1 a Q8 têm\n1,2 mm a menos no ø externo. Não cortar\nos discos pela medida antiga.', 1.6, va='top', color='#b00000', weight='bold', linespacing=1.3)
    S.text(222, 175, f'P1, P2: rasgo {f_(T.RASGO_PORCA_M4[0])} x {f_(T.RASGO_PORCA_M4[1])} (aberto para o furo ø{T.ANEL_ALIVIO:.0f}) a 45°, 135°, 225° e 315° nos 2 discos;\n'
           f'furo radial ø4,3 em x {T.X_PARAF_ANEL:.0f} (junta P1/P2) furado com o anel no tubo (gabarito da folha 6);\n'
           'a porca M4 é colada no rasgo com uma gota de epóxi.\n'
           f'Todos os discos: 3 furos ø3,4 a 0°, 120°, 240° (r {T.R_M3_ANEL:.0f}); M3x35 ISO 7380 com a cabeça no lábio\n'
           'e porca + arruela na frente do P1 (aperto leve: só segura a pilha). Parede entre o furo do M3\n'
           f'e o furo ø{T.ANEL_ALIVIO:.0f}: 1,8 mm (não abrir o furo grande além de ø{T.ANEL_ALIVIO:.0f}).\n'
           'Colagem: P1 + P2 com epóxi + sílica; Q1-Q8 (lixados com 80) entre si e no P2 com JB Weld,\n'
           'alinhados pelos 3 M3 e por um tubo ø56 de gabarito; curar 24 h antes de apertar.', 1.5, va='top', linespacing=1.4)
    # ---------------- cauda impressa e perfil ----------------
    pt = MAT[T.MAT_CAUDA]; ce = MAT['ceramico']; al = MAT['al']; aco = MAT['aco']
    x0, x1 = T.X_TUBO_INF_FIM, T.X_FIM
    re_ = lambda x: T._r_cauda(x)
    ri_ = lambda x: T._r_cauda(x) - T.T_CAUDA
    S.text(18, 145.2, 'CAUDA IMPRESSA EM PETG-CF (corte 1:1)', 2.4, weight='bold')
    VM = View(S, 42, 98, 1.0, x0=x0)
    xs = [x0 + T.L_CAUDA * k / 50 for k in range(51)]
    for sg in (1, -1):
        VM.poly([(x, sg * re_(x)) for x in xs] + [(x, sg * ri_(x)) for x in reversed(xs)], fc=pt['fc'], ec=pt['ec'], lw=0.35, z=3)
    for x in (x0, x1):
        VM.line([x, x], [-ri_(x), ri_(x)], lw=0.3)
    VM.line([x0 - 4, x1 + 4], [0, 0], lw=0.25, c='0.35', ls=(0, (8, 2, 1.5, 2)))
    S.dim_h(VM.X(x0), VM.X(x1), VM.Y(re_(x0)), VM.Y(re_(x1)), VM.Y(re_(x0)) + 3, f'{T.L_CAUDA:.0f} (x {x0:.0f} a {x1:.0f})', h=1.5)

    def cota_d(r, x_ref, xp):          # cota de diâmetro, com o texto em pé ao lado da linha
        for sg in (1, -1):
            d = 1 if xp > x_ref else -1
            S.line([x_ref + d * 0.8, xp + d * 1.2], [VM.Y(sg * r)] * 2, lw=0.25)
        S.arrow(xp, VM.Y(-r), xp, VM.Y(r))
        S.text(xp - 0.7, VM.Y(0) + 9, 'ø' + f_(2 * r, 2), 1.5, ha='right', va='center', rotation=90)
    cota_d(re_(x0), VM.X(x0), VM.X(x0) - 15); cota_d(ri_(x0), VM.X(x0), VM.X(x0) - 7.5)
    cota_d(ri_(x1), VM.X(x1), VM.X(x1) + 7.5); cota_d(re_(x1), VM.X(x1), VM.X(x1) + 14)
    xm = x0 + 9
    S.leader(*VM.P(xm, ri_(xm) + T.T_CAUDA / 2), VM.X(x0) + 14, VM.Y(24), f'parede {f_(T.T_CAUDA)}\n({T.N_PERIM_CAUDA} perímetros de {f_(T.L_PERIM)})', h=1.5)
    S.text(VM.X(x0) + 3, VM.Y(-13), 'esta boca vai na\nmesa da impressora;\nsem suporte', 1.5, va='center')
    rows = [(f'{x - x0:.0f}', f_(2 * re_(x), 2), f_(2 * ri_(x), 2)) for x in range(int(x0), int(x1) + 1, 5)]
    S.text(114, 145.2, 'PERFIL DA CAUDA', 2.0, weight='bold')
    S.table(114, 143, [('dist.', 9), ('ø externo', 15), ('ø interno', 15)], rows, h=1.5, row_h=2.9)
    S.text(114, 143 - 12 * 2.9 - 2, f'dist. a partir da frente (x {x0:.0f});\nHaack (C = 0) recortada,\nø{T.D_EXT:.0f} -> ø{2 * T.R_CAUDA_FIM:.0f} em 50 mm\n(por fora não mudou)\nSTL e STEP: cauda_impressa_3D', 1.45, va='top')
    # ---------------- recortes do forro (vista de trás) ----------------
    S.text(112, 74.5, 'FORRO: 3 RECORTES PARA A CABEÇA DOS M3', 2.0, weight='bold')
    lr, cr = T.RECORTE_FORRO
    s5 = 0.5; fx, fy = 137, 50
    xq = T.X_ANEL_FIM; xc_ = xq + cr
    S.circle(fx, fy, re_(xq) * s5, fc=pt['fc'], ec=pt['ec'], lw=0.35, z=2)
    S.circle(fx, fy, ri_(xq) * s5, fc=ce['fc'], ec=ce['ec'], hatch=ce['hatch'], lw=0.3, z=3)
    S.circle(fx, fy, (ri_(xq) - T.T_FORRO) * s5, fc=al['fc'], ec='k', lw=0.3, z=4)
    S.circle(fx, fy, T.ANEL_LABIO_ID / 2 * s5, fc='white', ec='k', lw=0.3, z=5)
    for a in T.ANG_M3_ANEL:
        ux, uy = math.sin(math.radians(a)), math.cos(math.radians(a)); px, py = uy, -ux
        r0, r1 = ri_(xq) - T.T_FORRO - 0.6, ri_(xq)
        S.poly([(fx + (r * ux + w * px) * s5, fy + (r * uy + w * py) * s5) for r, w in ((r0, -lr / 2), (r1 - 0.35, -lr / 2), (r1, 0), (r1 - 0.35, lr / 2), (r0, lr / 2))], fc=al['fc'], ec='none', lw=0, z=6)
        for w in (-lr / 2, lr / 2):
            S.line([fx + (r * ux + w * px) * s5 for r in (r0 + 0.6, r1 - 0.35)], [fy + (r * uy + w * py) * s5 for r in (r0 + 0.6, r1 - 0.35)], lw=0.4, zorder=7)
        S.circle(fx + T.R_M3_ANEL * ux * s5, fy + T.R_M3_ANEL * uy * s5, 2.85 * s5, fc=aco['fc'], ec='k', lw=0.3, z=8)
        rt = 24.5
        S.text(fx + rt * ux * (0.45 if a else 0.98), fy + rt * uy * (0.45 if a else 0.90), f'{a:.0f}°', 1.5, ha='center', va='center', zorder=9)
    S.text(fx, fy - 22.5, 'vista de trás (1:2)', 1.4, ha='center', va='center')
    # detalhe planificado de um recorte (2:1)
    gx, gy = 168, 44; ab = 8        # ab: largura das abas desenhadas ao lado do recorte
    S.poly([(gx, gy), (gx + ab, gy), (gx + ab, gy + 2 * cr), (gx + ab + 2 * lr, gy + 2 * cr), (gx + ab + 2 * lr, gy), (gx + 2 * ab + 2 * lr, gy),
            (gx + 2 * ab + 2 * lr, gy + 19), (gx, gy + 19)], fc=ce['fc'], ec='k', hatch=ce['hatch'], lw=0.35)
    S.circle(gx + ab + lr, gy, 2.85 * 2, fc='none', ec='0.4', lw=0.3, ls=(0, (2, 1)), z=4)
    S.dim_h(gx + ab, gx + ab + 2 * lr, gy, gy, gy - 9, f'{lr:.0f}', h=1.5, above=False)
    S.dim_v(gy, gy + 2 * cr, gx + ab + 2 * lr, gx + ab + 2 * lr, gx + 2 * ab + 4 + 2 * lr, f'{cr:.0f}', h=1.5, left=False)
    S.text(gx + ab + lr, gy + 20.2, 'recorte aberto (2:1); borda do Q8 embaixo', 1.4, ha='center', va='bottom')
    S.text(gx - 4, gy - 14.5, f'Sem o recorte, a cabeça do M3 (até r 34,85)\nencosta no forro (r ~{f_(ri_(xq + 1.65) - T.T_FORRO)}).', 1.45, va='top')
    # ---------------- junta ----------------
    S.text(162, 145.2, 'JUNTA (1:1)', 2.2, weight='bold')
    jx, jy = 182, 115
    S.circle(jx, jy, 27.7, fc='white', ec='k', lw=0.35, hatch='....')
    S.circle(jx, jy, 21.0, fc='white', ec='k', lw=0.35)
    S.text(jx, jy - 29, 'papel cerâmico 1 mm\nø55,4 / ø42; uma nova\na cada queima', 1.45, ha='center', va='top')
    # ---------------- notas ----------------
    notes(S, 222, 146, 'Cauda: impressão e colagem', [
        'Imprimir em PETG-CF na K1 Max: boca larga na mesa, 3 perímetros\nde 0,4, sem suporte. Conferir os ø da tabela com paquímetro.',
        'Provar a seco: a casca entra por trás e a borda da frente fica\nrente à face da frente do Q1.',
        'Lixar com 120 os 16 mm da frente, por dentro; limpar com álcool\na casca e a borda dos discos.',
        'Colar a casca na borda dos discos Q1-Q8 com silicone de alta\ntemperatura (não usar JB Weld aqui). Alinhar com o tubo; 24 h.',
        'Forro: papel cerâmico 1 mm com silicone, de x 1144 até 1 mm\nantes da ponta, com os 3 recortes; fita de alumínio por cima.',
        'Lixar de leve por fora (220). Sem massa: o ø já sai no tamanho.',
    ], h=1.55, lh=2.75)
    notes(S, 318, 146, 'Troca da cauda (a cada lançamento)', [
        'Esperar esfriar. Tirar o anel com a cauda.',
        'Cortar a casca e o silicone com estilete, sem\nriscar os discos. Descartar casca e forro.',
        'Limpar os discos com álcool, até sair todo\no silicone. Conferir os 3 M3 e o JB Weld.',
        'Colar uma cauda nova. O anel é reaproveitado.',
        'Levar ao menos uma cauda reserva por\nlançamento. O silicone pede 24 h: para trocar\nno mesmo dia, só com um 2º anel já montado.',
        'Deixar o foguete na sombra até a hora de\nlançar: o PETG-CF amolece perto de 70 °C.',
    ], h=1.55, lh=2.75)
    notes(S, 18, 54, 'Troca do motor (cada voo)', [
        'Tirar o botão traseiro e os 3 M4 (as porcas ficam no anel); puxar\nanel + cauda para trás.',
        'Encaixar o espaçador na tampa do motor e entrar com os dois pela\nboca de trás, até o espaçador encostar no disco B (folha 9).',
        'Junta cerâmica nova no flange da tubeira; recolocar o anel com a cauda\nnova; 3 M4x8 + botão (M4x14 cabeça chata). O lábio aperta o flange.',
    ], h=1.55, lh=2.75)
    A = MS.alvo()
    S.text(222, 62, f"massas: anel traseiro {[v for k, v in A.items() if k.startswith('Anel traseiro')][0]:.0f} g (compensado 12, alumínio {MS.V_G10_AT * T.RHO['AL']:.0f}, JB Weld 5); casca {f_([v for k, v in A.items() if k.startswith('Casca da cauda')][0])} g; "
           f"forro {[v for k, v in A.items() if k.startswith('Forro')][0]:.0f} g; parafusos 15 g",
           1.5, color='0.25')
    S.text(222, 58.5, 'temperaturas (estimativa, sem medição; conta do motor rev. 9, a tubeira da rev. 10 é mais leve e pode esquentar mais):\n'
           f'flange ~180-190 °C. O motor só toca o alumínio pela junta cerâmica e fica 0,5 mm afastado do furo ø56; os 8 discos (~{MS.V_G10_AT * T.RHO['AL']:.0f} g)\n'
           'espalham o calor. Anel e colagem da cauda: ~35 °C no apogeu, ~70 °C no pouso e pico de ~100 °C (65 a 130) uns 10 min depois.\n'
           'O PETG-CF amolece perto de 70 °C: a cauda pode deformar depois do pouso, e por isso é trocada a cada lançamento.\n'
           'Fazer a queima estática com uma cauda montada, medir a temperatura do anel e da casca e ver como ela sai.', 1.5, va='top', color='0.25')
    S.save(pdf, png)


if __name__ == '__main__':
    from matplotlib.backends.backend_pdf import PdfPages
    with PdfPages('saida/f7.pdf') as pdf:
        folha7(pdf, 'saida/f7.png')
    print('ok')
