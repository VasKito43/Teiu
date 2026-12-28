import math
import teiu as T, massas as MS, mola as MO
from drawlib import Sheet, View, MAT, notes
import tubelib as TL

f_ = lambda v, d=1: f'{v:.{d}f}'.replace('.', ',')

FUROS_SUP = [
    dict(id='P1', x=T.X_PINO - T.X_TUBO_SUP, a=0, d=4.2, desc='pino de trava ø4 do servo (furar com a coifa montada)'),
    dict(id='P2', x=T.X_PINO - T.X_TUBO_SUP, a=180, d=4.2, desc='pino de trava ø4 do servo'),
    dict(id='V1', x=MO.X_FURO_VENT - T.X_TUBO_SUP, a=90, d=2.5, desc='respiro da baia de recuperação'),
    dict(id='A1', x=MO.X_PINO_ARMAR - T.X_TUBO_SUP, a=0, d=4.2, desc='pino de armar da mola (sai antes do voo)'),
    dict(id='A2', x=MO.X_PINO_ARMAR - T.X_TUBO_SUP, a=180, d=4.2, desc='pino de armar da mola'),
] + [dict(id=f'M{k + 1}', x=T.X_PARAF_LUVA - T.X_TUBO_SUP, a=45 + 90 * k, d=4.3, desc='M4x6 ISO 7380 no inserto da luva') for k in range(4)]


def camadas(S, x0, y0, w=120):
    """esquema das camadas sobre o molde (sem escala)."""
    lay = [('molde: tubo PVC DN75 (ø75, medir)', '#d9d9d9', '\\\\\\\\', 7.0),
           ('desmoldante: fita larga de PP em espiral + cera', '#9fd3ff', None, 1.6),
           ('4 camadas de tecido 200 g/m² + epóxi (~1,0 mm)', '#f6e27a', '////', 6.0),
           ('peel ply (tecido de nylon que sai)', '#ffffff', '....', 1.6),
           ('fita de compactação (filme esticado em espiral)', '#c8e6c9', None, 1.6)]
    y = y0
    for i, (txt, fc, hatch, h) in enumerate(lay):
        S.rect(x0, y, x0 + 40, y + h, fc=fc, ec='k', lw=0.3, hatch=hatch)
        S.line([x0 + 40, x0 + 46], [y + h / 2, y0 + 3 + i * 5.2], lw=0.25)
        S.text(x0 + 47, y0 + 3 + i * 5.2, txt, 1.65, va='center')
        y += h
    S.text(x0, y0 - 2.5, 'esquema, sem escala', 1.5, va='top', color='0.35')


def folha4(pdf, png):
    S = Sheet('Tubo superior', 'Tubo de fibra sobre molde de PVC: vistas, furação e laminação', 4, 8, '1:2, 1:3 e 1:1')
    S.text(15, 287, 'FOGUETE TEIÚ - TUBO SUPERIOR (FIBRA DE VIDRO)', 4.0, weight='bold', va='top')
    L = T.L_TUBO_SUP
    s = 0.5
    ox = 30
    # vista externa
    S.text(15, 277, 'VISTA EXTERNA (1:2), olhando do lado de 90°', 2.5, weight='bold')
    oy = 252
    TL.vista_externa(S, ox, oy, s, L, FUROS_SUP)
    S.text(ox - 2, oy + T.R_EXT * s, '0°', 1.6, ha='right', va='center')
    S.text(ox - 2, oy - T.R_EXT * s, '180°', 1.6, ha='right', va='center')
    S.text(ox + 8, oy + T.R_EXT * s + 1.5, 'frente (coifa)', 1.6, va='bottom')
    S.text(ox + L * s, oy + T.R_EXT * s + 2, 'trás (baia de eletrônica)', 1.6, ha='right', va='bottom')
    for h in (FUROS_SUP[2], FUROS_SUP[5]):
        X = ox + h['x'] * s
        Y = oy + T.R_EXT * math.cos(math.radians(h['a'])) * s
        S.text(X + 1.3, Y + (1.2 if h['a'] < 90 else -0.5), h['id'], 1.5, weight='bold', va='bottom' if h['a'] < 90 else 'top')
    yd = oy - T.R_EXT * s
    S.dim_h(ox, ox + FUROS_SUP[0]['x'] * s, yd, yd, yd - 5, '12', h=1.6)
    S.dim_h(ox, ox + FUROS_SUP[2]['x'] * s, None, yd, yd - 10, f"{FUROS_SUP[2]['x']:.0f}", h=1.6)
    S.dim_h(ox + FUROS_SUP[2]['x'] * s, ox + FUROS_SUP[3]['x'] * s, None, yd, yd - 10, f"{FUROS_SUP[3]['x'] - FUROS_SUP[2]['x']:.0f}", h=1.6)
    S.dim_h(ox, ox + FUROS_SUP[5]['x'] * s, None, yd, yd - 15, f"{FUROS_SUP[5]['x']:.0f}", h=1.6)
    S.dim_h(ox, ox + L * s, None, yd, yd - 20, f'{L:.0f}', h=1.8)
    S.line([ox, ox], [yd, yd - 21.5], lw=0.25)
    S.dim_v(oy - T.R_EXT * s, oy + T.R_EXT * s, ox + L * s, ox + L * s, ox + L * s + 6, f'ø{T.D_EXT:.0f}', h=1.7, left=False)
    # corte
    S.text(15, 207, 'CORTE (1:2) com as peças que entram no tubo (tracejadas)', 2.5, weight='bold')
    oy2 = 183
    ghosts = [(0, T.X_ESP_FIM - T.X_TUBO_SUP, T.ESPIGA_ID / 2, T.ESPIGA_OD / 2, 'espiga'),
              (T.X_ANT_COIFA - T.X_TUBO_SUP, T.X_BAIA_REC - T.X_TUBO_SUP, 0, T.D_ANT_COIFA / 2, 'antepara'),
              (T.X_LUVA - T.X_TUBO_SUP - 6, L, T.LUVA_ID / 2, T.LUVA_OD / 2, 'luva')]
    TL.corte_tubo(S, ox, oy2, s, L, holes_plano=FUROS_SUP[:2] + FUROS_SUP[3:5], ghosts=ghosts)
    S.text(ox + 20 * s, oy2 + 23 * s, 'espiga +\nantepara', 1.4, ha='center', va='center')
    S.text(ox + (T.X_BAIA_REC - T.X_TUBO_SUP + T.L_BAIA_REC / 2) * s, oy2, f'baia de recuperação {T.L_BAIA_REC:.0f} (paraquedas, cordão, pistão e mola)', 1.6, ha='center', va='center')
    S.text(ox + (L - 45) * s, oy2, 'luva + tampa', 1.6, ha='center', va='center')
    yd = oy2 - T.R_EXT * s
    S.dim_h(ox, ox + (T.X_BAIA_REC - T.X_TUBO_SUP) * s, yd, None, yd - 4, f'{T.X_BAIA_REC - T.X_TUBO_SUP:.0f}', h=1.5)
    S.dim_h(ox + (T.X_LUVA - T.X_TUBO_SUP) * s, ox + L * s, None, yd, yd - 4, f'{T.X_BANDA - T.X_LUVA:.0f} luva', h=1.5)
    S.dim_v(oy2 - T.R_INT * s, oy2 + T.R_INT * s, ox + L * s, ox + L * s, ox + L * s + 6, f'ø{f_(T.TUBO_ID)}', h=1.7, left=False)
    # planificada
    S.text(15, 154, 'SUPERFÍCIE PLANIFICADA (1:3), vista de fora: gabarito de furação', 2.5, weight='bold')
    H = TL.planificada(S, ox, 150, 1 / 3, L, FUROS_SUP)
    S.text(ox + L / 3 + 4, 150, f'circunferência:\nπ x {T.D_EXT:.0f} = {f_(math.pi * T.D_EXT)} mm\n\nimprimir a faixa em 1:1\n({L:.0f} x {math.pi * T.D_EXT:.0f} mm), enrolar\nno tubo com o 0° sobre\numa linha reta riscada\ncom cantoneira e marcar\nos furos com punção.\n\nângulos no sentido\nhorário olhando de trás', 1.6, va='top')
    rows = [('ø interno', f'{f_(T.TUBO_ID)} ± 0,15', '3 pontos, 2 direções'), ('ø externo', f'{T.D_EXT:.1f} ± 0,3'.replace('.', ','), 'depois de lixar'),
            ('parede', '0,9 a 1,1 mm', 'nas pontas cortadas'), ('retidão', 'flecha < 1 mm', 'rolar sobre mesa plana'),
            ('pontas', 'esquadro < 0,5 mm', 'esquadro + luz'), ('massa', f'{MS.m_fv_m * L:.0f} ± 15 g', 'balança'),
            ('laminado', 'sem bolhas', 'bater com moeda: som oco = defeito')]
    S.text(15, 61, 'CONTROLE DO TUBO PRONTO', 2.5, weight='bold')
    S.table(15, 59, [('Item', 22), ('Aceitar', 34), ('Como medir', 58)], rows, h=1.6, row_h=3.1)
    # coluna da direita
    S.text(262, 277, 'LAMINAÇÃO SOBRE O MOLDE', 2.5, weight='bold')
    camadas(S, 262, 247)
    S.text(262, 238, 'FURAÇÃO', 2.5, weight='bold')
    yb = TL.tabela_furos(S, 262, 236, FUROS_SUP)
    S.text(262, yb - 2, 'x a partir da boca da frente; arco medido na superfície a partir de 0° (aleta 1)', 1.45, va='top', color='0.3')
    notes(S, 262, yb - 8, 'Fabricação dos tubos (os dois saem do mesmo molde)', [
        f'Molde: tubo de PVC esgoto DN75 de 1,2 m, reto. Medir o ø externo\n(projeto: 75,0). Lixar leve (lixa 400) só para tirar rebarbas.',
        'Desmoldante: fita larga de empacotamento (PP) em espiral, 10 mm\nde sobreposição, sem rugas; por cima 3 demãos de cera desmoldante.',
        f'Laminar ~950 mm de uma vez (tubo superior {T.L_TUBO_SUP:.0f} + inferior {T.L_TUBO_INF:.0f} +\nsobras): 1 peça de tecido 200 g/m² enrolada 4 voltas (~990 mm).',
        'Epóxi de laminação, rolete; 50% de resina em massa. Peel ply e filme\nesticado em espiral por cima para compactar e tirar bolhas.',
        'Cura 24 h a 25 °C. Não pós-curar acima de 50 °C (o PVC amolece).',
        'Desmoldar: tirar peel ply; 1 h no freezer (o PVC encolhe mais que a\nfibra); empurrar o tubo para fora, girando. Tirar a fita de dentro.',
        'Cortar em esquadro com gabarito (cortar 2 mm a mais e lixar). Lixar\nas pontas por dentro (quina 0,3x45°). Lixa 220 por fora e primer.',
        f'Medir o ø interno em 3 pontos (projeto {f_(T.TUBO_ID)}) e ajustar as peças\nimpressas: deslizantes = ID - 0,3; coladas = ID - 0,2.',
        f'Massa: {MS.m_fv_m * L:.0f} g (tubo superior, {f_(MS.m_fv_m, 3)} g/mm); parede {f_(T.T_TUBO, 2)} mm.',
    ], h=1.6, lh=2.72)
    # corte B-B em x 665 (1:1), olhando de tras
    cx, cy = 300, 89
    S.text(262, 139.5, f'CORTE EM x {T.X_PARAF_LUVA:.0f} (1:1), olhando de trás', 2.5, weight='bold')
    mf, mp = MAT['fibra'], MAT['petg']
    S.circle(cx, cy, T.R_EXT, fc=mf['fc'], ec=mf['ec'], hatch=mf['hatch'], lw=0.35)
    S.circle(cx, cy, T.R_INT, fc=mp['fc'], ec=mp['ec'], hatch=mp['hatch'], lw=0.3)
    S.circle(cx, cy, T.LUVA_ID / 2, fc='white', ec=mp['ec'], lw=0.3)
    from drawlib import MAT as M_
    for k in range(4):
        a_ = math.radians(90 - (45 + 90 * k))
        ux, uy = math.cos(a_), math.sin(a_); px, py = -uy, ux
        def P(r, t):
            return (cx + r * ux + t * px, cy + r * uy + t * py)
        rb = T.LUVA_ID / 2
        S.poly([P(rb + 0.3, -6), P(rb + 0.3, 6), P(rb - 4, 5), P(rb - 4, -5)], fc=mp['fc'], ec=mp['ec'], hatch=mp['hatch'], lw=0.3)
        S.poly([P(T.LUVA_OD / 2, -2.85), P(T.LUVA_OD / 2, 2.85), P(T.LUVA_OD / 2 - 6, 2.85), P(T.LUVA_OD / 2 - 6, -2.85)], fc=M_['latao']['fc'], ec=M_['latao']['ec'], lw=0.3, z=4)
        S.poly([P(T.R_EXT, -2), P(T.R_EXT, 2), P(T.R_EXT - 6, 2), P(T.R_EXT - 6, -2)], fc=M_['aco']['fc'], ec=M_['aco']['ec'], lw=0.3, z=5)
        S.poly([P(T.R_EXT, -3.8), P(T.R_EXT, 3.8), P(T.R_EXT + 2.2, 2.5), P(T.R_EXT + 2.2, -2.5)], fc=M_['aco']['fc'], ec=M_['aco']['ec'], lw=0.3, z=5)
        S.text(*P(T.R_EXT + 5, 0), f'M{k + 1}', 1.6, ha='center', va='center', weight='bold')
    # barras e treno
    for sx in (1, -1):
        S.circle(cx + sx * T.R_HASTE, cy, 2.5, fc=M_['aco']['fc'], ec=M_['aco']['ec'], lw=0.3, z=4)
        S.circle(cx + sx * T.R_HASTE, cy, 4.0, fc=mp['fc'], ec=mp['ec'], lw=0.3, z=3)
    S.rect(cx - 29, cy - 1.25, cx + 29, cy + 1.25, fc=mp['fc'], ec=mp['ec'], lw=0.3, hatch=mp['hatch'], z=3)
    for sy in (1, -1):
        S.rect(cx - 20, cy + sy * 1.25, cx + 20, cy + sy * 20, fc='none', ec='0.4', lw=0.25, ls=(0, (2, 1.5)), z=3)
    S.line([cx - 44, cx + 44], [cy, cy], lw=0.2, c='0.35', ls=(0, (8, 2, 1.5, 2)))
    S.line([cx, cx], [cy - 44, cy + 44], lw=0.2, c='0.35', ls=(0, (8, 2, 1.5, 2)))
    S.text(cx, cy + 44.5, '0°', 1.6, ha='center', va='bottom'); S.text(cx + 44.5, cy, '90°', 1.6, ha='left', va='center')
    S.leader(cx + 35.8, cy - 13.0, 348, 121, 'tubo de fibra ø77 x 0,95', h=1.6)
    S.leader(cx + 35.9, cy - 6.3, 348, 116, f'luva PETG ø{f_(T.LUVA_OD)} x 2', h=1.6)
    S.leader(cx + 24, cy - 24, 348, 111, 'bossa + inserto M4 de latão', h=1.6)
    S.leader(cx + T.R_HASTE + 2, cy + 2.5, 348, 106, 'barra M5 (90°/270°) e luva do trenó', h=1.6)
    S.leader(cx + 10, cy + 0.8, 348, 101, 'trenó PETG 2,5 (no plano 90°-270°)', h=1.6)
    S.leader(cx - 10, cy + 15, 348, 96, 'eletrônica (dos 2 lados do trenó)', h=1.6)
    S.save(pdf, png)


if __name__ == '__main__':
    from matplotlib.backends.backend_pdf import PdfPages
    with PdfPages('saida/f4.pdf') as pdf:
        folha4(pdf, 'saida/f4.png')
    print('ok')
