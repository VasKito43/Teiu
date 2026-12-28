import math
import teiu as T, massas as MS
from drawlib import Sheet, View, MAT, mpoly, notes
import tubelib as TL
import parts as P

f_ = lambda v, d=1: f'{v:.{d}f}'.replace('.', ',')
X0 = T.X_TUBO_INF
FIN_X0 = T.X_ALETA - X0
FIN_X1 = FIN_X0 + T.FIN_CR

FUROS_INF = ([dict(id='B1', x=T.X_BOTAO_FRENTE - X0, a=45, d=4.3, desc='botão de trilho dianteiro (inserto M4 na bossa da luva)')]
             + [dict(id='B2', x=T.X_PARAF_ANEL - X0, a=45, d=4.3, desc='botão de trilho traseiro (porca M4 cativa no anel traseiro)')]
             + [dict(id=f'R{k + 1}', x=T.X_PARAF_ANEL - X0, a=a, d=4.3, desc='M4x8 ISO 7380 na porca cativa do anel traseiro') for k, a in enumerate((135, 225, 315))])
FINS = [(FIN_X0, FIN_X1, a) for a in (0, 90, 180, 270, 360)]


def folha6(pdf, png):
    S = Sheet('Tubo inferior e aletas', 'Tubo de fibra, furação, aletas e anel de empuxo', 6, 9, '1:3, 1:2 e 1:1')
    S.text(15, 287, 'FOGUETE TEIÚ - TUBO INFERIOR E ALETAS', 4.0, weight='bold', va='top')
    L = T.L_TUBO_INF
    s = 1 / 3
    ox = 25
    # vista externa 1:3
    S.text(15, 277, 'VISTA EXTERNA (1:3), olhando do lado de 90°', 2.4, weight='bold')
    oy = 228
    TL.vista_externa(S, ox, oy, s, L, FUROS_INF, fins=[(FIN_X0, FIN_X1, 90)])
    mg = MAT['g10']
    for sg in (1, -1):
        S.poly([(ox + (FIN_X0 + x) * s, oy + sg * (T.R_EXT + y) * s) for x, y in T.FIN_PTS], fc=mg['fc'], ec='k', lw=0.35)
    S.text(ox - 1.5, oy + T.R_EXT * s, '0°', 1.5, ha='right', va='center'); S.text(ox - 1.5, oy - T.R_EXT * s, '180°', 1.5, ha='right', va='center')
    S.text(ox, oy + T.R_EXT * s + 1.2, 'frente (luva)', 1.5, va='bottom')
    yd = oy - (T.R_EXT + 94) * s
    for xx, lab, dy in ((T.X_BOTAO_FRENTE - X0, '30', 2.5), (T.X_EMPUXO - X0, f'{T.X_EMPUXO - X0:.0f}', 5.3), (FIN_X0, f_(FIN_X0), 8.1), (FIN_X1, f_(FIN_X1), 10.9),
                        (T.X_PARAF_ANEL - X0, f_(T.X_PARAF_ANEL - X0), 13.7), (L, f'{L:.0f}', 16.5)):
        S.dim_h(ox, ox + xx * s, None, oy - T.R_EXT * s if xx < FIN_X0 or xx > FIN_X1 + 1 else None, yd - dy, lab, h=1.45)
    S.line([ox, ox], [oy - T.R_EXT * s, yd - 17.5], lw=0.25)
    S.dim_v(oy + T.R_EXT * s, oy + (T.R_EXT + 93.86) * s, ox + (FIN_X0 + 109.66) * s, ox + (FIN_X0 + 109.66) * s, ox + L * s + 5, '93,9', h=1.5, left=False)
    # corte 1:3
    S.text(15, 162.5, 'CORTE (1:3) com as peças coladas', 2.4, weight='bold')
    oy2 = 145
    S.set_clip((ox - 0.2, oy2 - 20, ox + (L + 20) * s, oy2 + 20))
    ghosts = [(T.X_ANEL - X0, L + 16, 28, T.ANEL_OD / 2, 'anel'), (T.X_ESPAC - X0, T.X_MOTOR - X0, T.ESPAC_ID / 2, T.ESPAC_OD / 2, 'espaçador')]
    TL.corte_tubo(S, ox, oy2, s, L, ghosts=ghosts)
    V = View(S, ox, oy2, s, x0=X0)
    for pg in P.empuxo():
        mpoly(V, pg, 'comp', mirror=True, lw=0.3)
    mpoly(V, P.luva(), 'petg', mirror=True, lw=0.3)
    S.set_clip(None)
    S.text(ox + 25 * s, oy2, 'luva', 1.4, ha='center', va='center')
    S.text(ox + 82 * s, oy2, 'espaçador', 1.4, ha='center', va='center', color='0.3')
    S.text(ox + 230 * s, oy2, 'motor (folha do motor)', 1.5, ha='center', va='center', color='0.3')
    S.text(ox + 410 * s, oy2 + 14, 'anel traseiro', 1.4, ha='center', va='bottom')
    S.text(ox + 64 * s + 3, oy2 + 14, 'anel de empuxo (3 discos)', 1.4, ha='left', va='bottom')
    # planificada 1:3
    S.text(15, 127, 'SUPERFÍCIE PLANIFICADA (1:3): furos e linhas das aletas', 2.4, weight='bold')
    H = TL.planificada(S, ox, 123, s, L, FUROS_INF, fins=FINS)
    S.text(ox, 123 - H - 2.5, f'imprimir em 1:1 ({L:.0f} x {math.pi * T.D_EXT:.0f}) como gabarito;\nângulos no sentido horário olhando de trás', 1.45, va='top')
    # aleta 1:1
    S.text(186, 283, 'ALETA (G10/FR-4 2,0 mm, 1:1, 4 peças)', 2.4, weight='bold')
    VA = View(S, 196, 179, 1.0)
    pts = T.FIN_PTS
    VA.poly(pts, fc=mg['fc'], ec=mg['ec'], hatch=mg['hatch'], lw=0.4)
    S.dim_h(VA.X(0), VA.X(T.FIN_CR), VA.Y(0), VA.Y(0), VA.Y(-5), f'raiz {f_(T.FIN_CR)}', h=1.6)
    S.dim_h(VA.X(pts[1][0]), VA.X(pts[2][0]), VA.Y(pts[1][1]), VA.Y(pts[2][1]), VA.Y(98.5), f'ponta {f_(pts[2][0] - pts[1][0])}', h=1.6)
    S.dim_h(VA.X(0), VA.X(pts[1][0]), VA.Y(0), VA.Y(pts[1][1]), VA.Y(98.5), f_(pts[1][0]), h=1.6)
    S.dim_v(VA.Y(0), VA.Y(pts[2][1]), VA.X(pts[3][0]), VA.X(pts[2][0]), VA.X(pts[2][0]) + 5, f_(pts[2][1]), h=1.6, left=False)
    S.dim_v(VA.Y(0), VA.Y(pts[1][1]), VA.X(0), VA.X(pts[1][0]), VA.X(0) - 4, f_(pts[1][1]), h=1.6)
    S.text(VA.X(28), VA.Y(30), 'bordos de ataque, fuga e\nponta arredondados (R1);\nraiz reta (colada);\nenvergadura 93,9', 1.5, ha='left', va='center')
    # anel de empuxo: 3 discos 1:2 + corte 1:1
    import fix as FX
    S.text(318, 283, 'ANEL DE EMPUXO: 3 DISCOS (1:2)', 2.4, weight='bold')
    mc = MAT['comp']; k = 0.5
    R = T.D_EMPUXO / 2
    def disco(cx, cy, furos, ri=0.0, nome=''):
        S.circle(cx, cy, R * k, fc=mc['fc'], ec=mc['ec'], hatch=mc['hatch'], lw=0.35)
        if ri:
            S.circle(cx, cy, ri * k, fc='white', ec='k', lw=0.3, z=4)
        for a_, d in furos:
            x = cx + T.R_HASTE * k * math.sin(math.radians(a_)); y = cy + T.R_HASTE * k * math.cos(math.radians(a_))
            S.circle(x, y, d / 2 * k, fc='white', ec='k', lw=0.3, z=4)
        S.line([cx - R * k - 2, cx + R * k + 2], [cy, cy], lw=0.2, c='0.35', ls=(0, (8, 2, 1.5, 2)))
        S.line([cx, cx], [cy - R * k - 2, cy + R * k + 2], lw=0.2, c='0.35', ls=(0, (8, 2, 1.5, 2)))
        S.text(cx, cy + R * k + 2.3, nome, 1.6, ha='center', va='bottom', weight='bold')
    disco(336, 256, [(90, T.EMP_FURO_BARRA), (270, T.EMP_FURO_BARRA)], nome='A (frente)')
    disco(380, 256, [(90, T.EMP_REBAIXO), (270, T.EMP_REBAIXO)], nome='B')
    disco(336, 211.5, [], ri=T.D_EMPUXO_SOQ / 2, nome='C (trás)')
    S.text(318, 190.5, f'ø{f_(T.D_EMPUXO)} (colado = ID - 0,2), vistos de trás\nA: 2x ø{f_(T.EMP_FURO_BARRA)} das barras (r 22, 90°/270°)\nB: 2x ø{T.EMP_REBAIXO:.0f} para arruela 5x20 + porca M5\nC: soquete ø{f_(T.D_EMPUXO_SOQ)} do espaçador do motor', 1.4, va='top')
    # corte 1:1 do anel montado (no plano 90-270, com a barra)
    VR = View(S, 376, 192, 1.0, x0=T.X_EMPUXO)
    Rr = T.D_EMPUXO / 2
    S.set_clip((VR.X(T.X_EMPUXO - 8), VR.Y(-0.5), VR.X(T.X_EMPUXO + 30), VR.Y(Rr + 2)))
    for pg in P.empuxo():
        mpoly(VR, pg, 'comp', lw=0.35)
    xb = T.X_EMPUXO + T.T_COMP
    VR.rect(xb, T.R_HASTE - T.EMP_REBAIXO / 2, xb + T.T_COMP, T.R_HASTE + T.EMP_REBAIXO / 2, fc='white', ec='k', lw=0.3, z=3)
    mpoly(VR, [(xb, T.R_HASTE - 10), (xb + 1.2, T.R_HASTE - 10), (xb + 1.2, T.R_HASTE + 10), (xb, T.R_HASTE + 10)], 'aco', lw=0.3, z=5)
    mpoly(VR, [(xb + 1.2, T.R_HASTE - 4), (xb + 5.2, T.R_HASTE - 4), (xb + 5.2, T.R_HASTE + 4), (xb + 1.2, T.R_HASTE + 4)], 'aco', lw=0.3, z=5)
    mpoly(VR, [(T.X_EMPUXO - 8, T.R_HASTE - 2.5), (xb + 5.2, T.R_HASTE - 2.5), (xb + 5.2, T.R_HASTE + 2.5), (T.X_EMPUXO - 8, T.R_HASTE + 2.5)], 'aco', lw=0.3, z=4)
    VR.rect(T.X_EMPUXO - 8, T.R_INT, T.X_EMPUXO + 30, T.R_EXT, fc=MAT['fibra']['fc'], ec=MAT['fibra']['ec'], hatch=MAT['fibra']['hatch'], lw=0.3)
    for pg in P.espacador():
        mpoly(VR, pg, 'comp', lw=0.3, z=3)
    VR.rect(T.X_EMPUXO - 8, T.LUVA_ID / 2, T.X_EMPUXO, T.LUVA_OD / 2, fc=MAT['petg']['fc'], ec=MAT['petg']['ec'], hatch=MAT['petg']['hatch'], lw=0.3)
    S.set_clip(None)
    VR.line([T.X_EMPUXO - 9, T.X_EMPUXO + 31], [0, 0], lw=0.2, c='0.35', ls=(0, (8, 2, 1.5, 2)))
    S.text(VR.X(T.X_EMPUXO + 11), VR.Y(Rr + 4.5), 'corte 1:1 (90°)', 1.4, ha='center')
    for xa, xb_, t in ((T.X_EMPUXO, T.X_EMPUXO + 6, 'A'), (T.X_EMPUXO + 6, T.X_EMPUXO + 12, 'B'), (T.X_EMPUXO + 12, T.X_EMPUXO + 18, 'C')):
        S.text(VR.X((xa + xb_) / 2), VR.Y(31.5), t, 1.4, ha='center', va='center', weight='bold', zorder=9)
    S.text(VR.X(T.X_EMPUXO + 21), VR.Y(12), 'espaçador\ndo motor\n(folha 9)', 1.3, ha='center', va='center', color='0.3', zorder=9)
    # tabela de furos
    S.text(186, 168, 'FURAÇÃO DO TUBO INFERIOR', 2.4, weight='bold')
    yb = TL.tabela_furos(S, 186, 166, FUROS_INF, h=1.5, row_h=2.95)
    S.text(186, yb - 1.5, f'x a partir da boca da frente (x {X0:.0f} no foguete); aletas a 0°, 90°, 180° e 270°, de x {f_(FIN_X0)} a {f_(FIN_X1)}', 1.4, va='top', color='0.3')
    notes(S, 186, yb - 7, 'Aletas: colagem e laminação de ponta a ponta', [
        'Riscar as 4 linhas das aletas com cantoneira (gabarito planificado). Lixar a\nfibra (lixa 80) numa faixa de 25 mm em volta de cada linha.',
        'Colar as aletas com epóxi + microfibra, usando 2 anéis-guia impressos com\n4 rasgos de 2,4 mm a 90° (um na frente e um atrás das aletas).',
        'Filetes R6 com epóxi + microesfera (arrastar uma bola/tubo ø12).',
        'Ponta a ponta: 1 camada 200 g/m² de cada lado, da ponta de uma aleta à\nponta da vizinha, passando pelo tubo (4 peças); peel ply; lixar.',
        'Aleta pronta 2,5 mm; flutter estimado ~290 m/s (vmáx. 157 m/s).',
        'G10/FR-4 2 mm, chapa de 235 x 235 (4 aletas em 2 x 2): conferir espessura e\npeso (~200 g a chapa). Cortar com tico-tico ou disco fino, molhando, com\nmáscara PFF2; não vai no laser (a resina solta fumaça tóxica).',
        'Aletas: cortar as 4 empilhadas e presas; lixar juntas. Bordo de\nfuga a 15 mm da ponta de trás do tubo (x 1113).',
        'Tubo inferior: mesma laminação do superior (folha 4).',
    ], h=1.55, lh=2.8)
    notes(S, 300, 124, 'Montagem do tubo inferior (ordem)', [
        'Tubo cortado e furado (B1, B2, R1-R3) com gabarito.',
        f'Colar a luva (anel de chaves já colado e furado) nos {T.X_LUVA_FIM - T.X_TUBO_INF:.0f} mm da frente.',
        'Anel de empuxo fora do tubo: barras M5 com arruela 5x20 + porca\n(trava-rosca forte) nos rebaixos do disco B; colar A + B + C\n(epóxi selando + epóxi com sílica), alinhados pelas barras.',
        'Colar o anel no tubo encostado na luva (epóxi + sílica, filete\nnas duas faces); as barras ficam fixas, a 90°/270°.',
        'Aletas, filetes e ponta a ponta; lixar, primer e pintura.',
        'Anel traseiro e cauda: folha 7.',
    ], h=1.55, lh=2.8)
    S.text(186, 47, f'massa: tubo {MS.m_fv_m * L:.0f} g; anel de empuxo {sum(v for k, v in MS.alvo().items() if k.startswith(("Anel de empuxo", "2 porcas M5"))):.0f} g; aletas + filetes + ponta a ponta {sum(v for k, v in MS.alvo().items() if "aletas de G10" in k or "ponta a ponta" in k or "filetes" in k):.0f} g',
           1.5, va='bottom', color='0.25')
    S.save(pdf, png)


if __name__ == '__main__':
    from matplotlib.backends.backend_pdf import PdfPages
    with PdfPages('saida/f6.pdf') as pdf:
        folha6(pdf, 'saida/f6.png')
    print('ok')
