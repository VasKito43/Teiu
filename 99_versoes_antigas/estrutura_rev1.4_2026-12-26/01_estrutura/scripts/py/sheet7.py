import math
import teiu as T, parts as P, massas as MS
from drawlib import Sheet, View, MAT, mpoly, notes
from sheet2 import detalhe

f_ = lambda v, d=1: f'{v:.{d}f}'.replace('.', ',')


def folha7(pdf, png):
    import secao as SC
    S = Sheet('Cauda e retenção do motor', 'Anel traseiro (compensado + alumínio), cauda e junta', 7, 9, '2:1 e 1:1')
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
        ((1158.0, T._r_cauda(1158) - 0.35), (1159.0, 41.5), 'cauda: 3 camadas de fibra (0,7)'),
        ((1172.0, T._r_cauda(1172) - 1.2), (1177.0, 38.0), 'forro: papel cerâmico 1 + fita Al'),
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
    S.text(330, yb - 1.5, 'ø ext. do disco = ø interno da cauda na face\nde trás de cada disco (degraus de ~0,2)', 1.35, va='top', color='0.3')
    S.text(222, 175, f'P1, P2: rasgo {f_(T.RASGO_PORCA_M4[0])} x {f_(T.RASGO_PORCA_M4[1])} (aberto para o furo ø{T.ANEL_ALIVIO:.0f}) a 45°, 135°, 225° e 315° nos 2 discos;\n'
           f'furo radial ø4,3 em x {T.X_PARAF_ANEL:.0f} (junta P1/P2) furado com o anel no tubo (gabarito da folha 6);\n'
           'a porca M4 é colada no rasgo com uma gota de epóxi.\n'
           f'Todos os discos: 3 furos ø3,4 a 0°, 120°, 240° (r {T.R_M3_ANEL:.0f}); M3x35 ISO 7380 com a cabeça no lábio\n'
           'e porca + arruela na frente do P1 (aperto leve: só segura a pilha). Parede entre o furo do M3\n'
           f'e o furo ø{T.ANEL_ALIVIO:.0f}: 1,8 mm (não abrir o furo grande além de ø{T.ANEL_ALIVIO:.0f}).\n'
           'Colagem: P1 + P2 com epóxi + sílica; Q1-Q8 (lixados com 80) entre si e no P2 com JB Weld,\n'
           'alinhados pelos 3 M3 e por um tubo ø56 de gabarito; curar 24 h antes de apertar.', 1.5, va='top', linespacing=1.4)
    # ---------------- molde e perfil ----------------
    S.text(18, 146, 'MOLDE DA CAUDA (PETG, 1:1)', 2.4, weight='bold')
    VM = View(S, 24, 100, 1.0, x0=T.X_TUBO_INF_FIM - 12)
    xs = [T.X_TUBO_INF_FIM + 50 * k / 50 for k in range(51)]
    mold = [(T.X_TUBO_INF_FIM - 12, 0), (T.X_TUBO_INF_FIM - 12, T.R_EXT - 0.75), (T.X_TUBO_INF_FIM, T.R_EXT - 0.75)] + \
           [(x, T._r_cauda(x) - 0.75) for x in xs] + [(T.X_FIM + 10, T.R_CAUDA_FIM - 0.75), (T.X_FIM + 10, 0)]
    mp = MAT['petg']
    VM.poly(mold, fc=mp['fc'], ec=mp['ec'], hatch=mp['hatch'], lw=0.35)
    VM.poly([(x, T._r_cauda(x)) for x in xs] + [(x, T._r_cauda(x) - 0.7) for x in reversed(xs)], fc=MAT['fibra']['fc'], ec=MAT['fibra']['ec'], lw=0.3, z=3)
    VM.line([T.X_TUBO_INF_FIM - 14, T.X_FIM + 12], [0, 0], lw=0.25, c='0.35', ls=(0, (8, 2, 1.5, 2)))
    S.dim_h(VM.X(T.X_TUBO_INF_FIM), VM.X(T.X_FIM), VM.Y(T.R_EXT), VM.Y(T.R_CAUDA_FIM), VM.Y(T.R_EXT) + 3, '50 (cauda pronta)', h=1.5)
    S.dim_h(VM.X(T.X_TUBO_INF_FIM - 12), VM.X(T.X_FIM + 10), VM.Y(0), VM.Y(0), VM.Y(0) - 4, '72 (molde, com 12 + 10 de sobra para aparar)', h=1.5)
    S.text(VM.X(T.X_TUBO_INF_FIM + 5), VM.Y(14), 'molde maciço ou oco\n(3 perímetros, 15%);\nfita de PP + cera\ndesmoldante por fora', 1.5, va='center')
    rows = [(f'{x - T.X_TUBO_INF_FIM:.0f}', f_(2 * T._r_cauda(x), 2), f_(2 * (T._r_cauda(x) - 0.75), 2)) for x in range(int(T.X_TUBO_INF_FIM), int(T.X_FIM) + 1, 5)]
    S.text(112, 146, 'PERFIL DA CAUDA', 2.0, weight='bold')
    S.table(112, 143, [('x', 9), ('ø cauda', 16), ('ø molde', 16)], rows, h=1.5, row_h=2.9)
    S.text(112, 143 - 12 * 2.9 - 2, f'x a partir de x 1128;\nHaack (C = 0) recortada,\nø{T.D_EXT:.0f} -> ø{2 * T.R_CAUDA_FIM:.0f} em 50 mm\n(igual ao OpenRocket)', 1.45, va='top')
    # ---------------- junta ----------------
    S.text(162, 146, 'JUNTA (1:1)', 2.2, weight='bold')
    jx, jy = 182, 118
    S.circle(jx, jy, 27.7, fc='white', ec='k', lw=0.35, hatch='....')
    S.circle(jx, jy, 21.0, fc='white', ec='k', lw=0.35)
    S.text(jx, jy - 31, 'papel cerâmico 1 mm\nø55,4 / ø42; uma nova\na cada queima', 1.45, ha='center', va='top')
    # ---------------- notas ----------------
    notes(S, 222, 146, 'Cauda: fabricação', [
        'Imprimir o molde (PETG) pelo perfil da tabela; lixar; fita de PP em\nespiral + 3 demãos de cera desmoldante.',
        'Laminar 3 camadas de tecido 200 g/m² (cortadas em viés, 4 gomos\npor camada, emendas desencontradas); peel ply; curar 24 h.',
        'Tirar a casca puxando o molde pela boca larga (frente); aparar para\n50 mm (x 1128 a 1178) com o molde ainda dentro.',
        'Colar a casca na borda dos discos Q1-Q8 com JB Weld (os degraus\nseguram a cola): anel + cauda viram uma peça só (unidade M6).',
        'Forro: papel cerâmico 1 mm colado com silicone de alta temperatura\nde x 1144 até 1 mm antes da ponta; fita de alumínio por cima.',
    ], h=1.55, lh=2.75)
    notes(S, 18, 54, 'Troca do motor (cada voo)', [
        'Tirar o botão traseiro e os 3 M4 (as porcas ficam no anel); puxar\nanel + cauda para trás.',
        'Encaixar o espaçador na tampa do motor e entrar com os dois pela\nboca de trás, até o espaçador encostar no disco B (folha 9).',
        'Junta cerâmica nova no flange da tubeira; recolocar anel + cauda;\n3 M4x8 + botão (M4x14 cabeça chata). O lábio aperta o flange.',
    ], h=1.55, lh=2.75)
    A = MS.alvo()
    S.text(222, 62, f"massas: anel traseiro {[v for k, v in A.items() if k.startswith('Anel traseiro')][0]:.0f} g (compensado 12, alumínio {MS.V_G10_AT * T.RHO['AL']:.0f}, JB Weld 5); casca {[v for k, v in A.items() if k.startswith('Casca de fibra')][0]:.0f} g; "
           f"forro {[v for k, v in A.items() if k.startswith('Forro')][0]:.0f} g; parafusos 15 g",
           1.5, color='0.25')
    S.text(222, 57, 'temperaturas (conta do motor rev. 9; a tubeira da rev. 10 é mais leve e pode esquentar mais): flange ~180-190 °C.\n'
           'O motor só toca o alumínio pela junta cerâmica (lábio) e fica 0,5 mm afastado do furo ø56: entram ~30 W\n'
           'no começo, e os 8 discos (~90 g) espalham o calor. Estimativa simples: anel ~35 °C no apogeu, ~70 °C no pouso e\n'
           'pico de ~100 °C (65 a 130) uns 10 min depois do voo. Esperar esfriar antes de mexer. Por isso a cauda não é em PETG.\n'
           'JB Weld aguenta ~260 °C. Medir a temperatura do anel e da cauda depois do 1º teste estático.', 1.5, va='top', color='0.25')
    S.save(pdf, png)


if __name__ == '__main__':
    from matplotlib.backends.backend_pdf import PdfPages
    with PdfPages('saida/f7.pdf') as pdf:
        folha7(pdf, 'saida/f7.png')
    print('ok')
