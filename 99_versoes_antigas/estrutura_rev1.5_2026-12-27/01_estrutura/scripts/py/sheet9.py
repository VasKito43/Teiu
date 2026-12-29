"""Folha 9 (rev. 1.4): adaptacao da estrutura ao motor rev. 10: espacador da frente (compensado) e anel de centragem de tras (aluminio)."""
import math
import teiu as T, parts as P, laser as LZ, massas as MS
from drawlib import Sheet, View, MAT, mpoly, notes
from secao import corte
from fix import fixadores
from sheet2 import baloes
from sheet8 import desenha

f_ = lambda v, d=1: f'{v:.{d}f}'.replace('.', ',')


def janela(S, x0, x1, r0, r1, ox, y0, s, titulo):
    """corte recortado entre as estacoes x0-x1 e os raios r0-r1; (ox, y0) = canto de baixo no papel"""
    V = View(S, ox, y0 - s * r0, s, x0=x0)
    S.set_clip((ox, y0, ox + s * (x1 - x0), y0 + s * (r1 - r0)))
    corte(V, lw=0.35); fixadores(V)
    S.set_clip(None)
    S.rect(ox, y0, ox + s * (x1 - x0), y0 + s * (r1 - r0), fc='none', ec='k', lw=0.35, z=9)
    S.text(ox, y0 + s * (r1 - r0) + 1.5, titulo, 2.4, weight='bold')
    return V


def folha9(pdf, png):
    S = Sheet('Encaixe do motor rev. 10', 'Espaçador da frente e anel de centragem de trás', 9, 9, '1:1 e 2:1')
    S.text(15, 287, 'FOGUETE TEIÚ - ENCAIXE DO MOTOR REV. 10', 4.0, weight='bold', va='top')
    # ---------------- corte da frente ----------------
    V = janela(S, 748, 868, -44, 46, 18, 186, 1.0, 'FRENTE DO MOTOR MONTADA (1:1)')
    V.line([748, 868], [0, 0], lw=0.25, c='0.35', ls=(0, (8, 2, 1.5, 2)))
    a, b = 42.4, -40.6
    baloes(S, V, [
        ((759, 31.0), (756, a), 'anel de empuxo: discos A, B, C (colados no tubo)'),
        ((783, 25.5), (783, a), 'E1 a E6: anéis ø55 x ø47'),
        ((808, 32.0), (802, a), 'E7: guia ø74,8 x ø47 (desliza no tubo)'),
        ((814.5, 29.6), (822, a), 'E8: soquete ø63 x ø55,3'),
        ((850, 37.9), (850, a), 'tubo inferior de fibra'),
        ((765, -20.0), (768, b), 'porca M5 + arruela cativas no disco B'),
        ((813, -20.0), (812, b), 'flange da tampa do motor ø55 x 4'),
        ((845, -18.0), (848, b), 'motor: cano ø50 x 320'),
    ], 21, 182, 2, 66, 3.1, rb=1.8, h=1.5)
    # ---------------- espacador pronto ----------------
    S.text(160, 277.5, 'ESPAÇADOR PRONTO (corte 1:1)', 2.4, weight='bold')
    VE = View(S, 178, 226, 1.0, x0=T.X_ESPAC)
    for pg in P.espacador():
        mpoly(VE, pg, 'comp', mirror=True, lw=0.35)
    for sg in (1, -1):              # arestas vistas alem do corte
        for x, r in ((T.X_ESPAC, T.ESPAC_ID / 2), (T.X_MOTOR, T.ESPAC_ID / 2), (T.X_MOTOR + 6, T.ESPAC_SOQ_ID / 2)):
            VE.line([x, x], [0, sg * r], lw=0.3)
    X, Y = VE.X, VE.Y; xm, xs = T.X_MOTOR, T.X_MOTOR + T.T_COMP
    VE.line([T.X_ESPAC - 4, xs + 4], [0, 0], lw=0.25, c='0.35', ls=(0, (8, 2, 1.5, 2)))
    rg = T.ESPAC_GUIA_OD / 2
    S.dim_h(X(T.X_ESPAC), X(xm), Y(T.ESPAC_OD / 2 - 1), Y(rg), Y(rg) + 4, '43,0 ± 0,2', h=1.7)
    S.dim_h(X(T.X_ESPAC), X(xs), None, Y(T.ESPAC_SOQ_OD / 2), Y(rg) + 9, '49', h=1.7)
    S.line([X(T.X_ESPAC)] * 2, [Y(rg) + 4, Y(rg) + 10.5], lw=0.25)
    x6 = T.X_ESPAC + 6 * T.L_ESPAC / 7
    S.dim_h(X(T.X_ESPAC), X(x6), Y(-T.ESPAC_OD / 2), None, Y(-rg) - 4, '', h=1.5)
    S.text(X(T.X_ESPAC + 18), Y(-rg) - 6.6, 'E1 a E6 (6 x 6 + cola)', 1.5, ha='center', va='center')
    S.text(X((x6 + xm) / 2), Y(33), 'E7', 1.5, ha='center', va='center', weight='bold', zorder=9, bbox=dict(fc='white', ec='none', pad=0.3, alpha=0.85))
    S.leader(X(xm + 3), Y(29.6), X(xs) + 5, Y(34.5), 'E8', h=1.5)
    for r, x, t in ((T.ESPAC_ID / 2, -4.5, f'ø{f_(T.ESPAC_ID, 0)}'), (T.ESPAC_OD / 2, -11.5, f'ø{f_(T.ESPAC_OD, 0)}')):
        S.dim_v(Y(-r), Y(r), X(T.X_ESPAC), X(T.X_ESPAC), X(T.X_ESPAC) + x, '', h=1.6)
        S.text(X(T.X_ESPAC) + x - 0.7, Y(3 if x > -5 else -5), t, 1.6, ha='right', va='center', bbox=dict(fc='white', ec='none', pad=0.2))
    for r, x, t, yy in ((T.ESPAC_SOQ_ID / 2, 4.5, f'ø{f_(T.ESPAC_SOQ_ID)}', 6), (T.ESPAC_SOQ_OD / 2, 13, f'ø{f_(T.ESPAC_SOQ_OD, 0)}', -2), (rg, 19.5, f'ø{f_(2 * rg)}', -10)):
        x0 = X(xs) if r != rg else X(xm)
        S.dim_v(Y(-r), Y(r), x0, x0, X(xs) + x, '', h=1.6)
        S.text(X(xs) + x + 0.7, Y(yy), t, 1.6, ha='left', va='center', bbox=dict(fc='white', ec='none', pad=0.2))
    # ---------------- centragem de tras ----------------
    VC = janela(S, 1106, 1148, 15, 40, 262, 226, 2.0, 'CENTRAGEM DE TRÁS (2:1)')
    baloes(S, VC, [
        ((1131, 26.4), (1125, 20.0), 'anel de centragem: alumínio ø55 x ø50,2 x 8'),
        ((1111, 23.5), (1113, 18.5), 'cano do motor ø50 x 3'),
        ((1137, 25.0), (1133, 18.5), 'flange da tubeira ø55 x 4'),
        ((1133, 29.3), (1144.5, 27.0), 'discos Q1-Q6, furo ø56 (0,5 de folga por lado)'),
        ((1118.5, 29.6), (1110, 27.5), 'discos P1, P2, furo ø57'),
        ((1139.5, 22.5), (1145, 19.0), 'junta de papel cerâmico 1 mm'),
    ], 265, 222, 2, 55, 3.1, rb=1.8, h=1.5)
    # ---------------- anel de centragem ----------------
    S.text(362, 277.5, 'ANEL DE CENTRAGEM (1:1)', 2.2, weight='bold')
    VA = View(S, 383, 243, 1.0, x0=T.X_CENTR)
    mpoly(VA, P.anel_centragem(), 'al', mirror=True, lw=0.35)
    X, Y = VA.X, VA.Y; ro, ri = T.CENTR_OD / 2, T.CENTR_ID / 2
    for x, r in ((T.X_CENTR, ri), (T.X_FLANGE_TUB, ri)):
        VA.line([x, x], [-r, r], lw=0.3)
    VA.line([T.X_CENTR - 4, T.X_FLANGE_TUB + 4], [0, 0], lw=0.25, c='0.35', ls=(0, (8, 2, 1.5, 2)))
    S.dim_h(X(T.X_CENTR), X(T.X_FLANGE_TUB), Y(ro - 1), Y(ro), Y(ro) + 3, '8', h=1.6)
    S.dim_v(Y(-ri), Y(ri), X(T.X_CENTR), X(T.X_CENTR), X(T.X_CENTR) - 5, '', h=1.6); S.text(X(T.X_CENTR) - 5.7, Y(4), 'ø50,2*', 1.6, ha='right', va='center')
    S.dim_v(Y(-ro), Y(ro), X(T.X_FLANGE_TUB), X(T.X_FLANGE_TUB), X(T.X_FLANGE_TUB) + 5, '', h=1.6); S.text(X(T.X_FLANGE_TUB) + 5.7, Y(4), 'ø55,0', 1.6, ha='left', va='center')
    S.leader(X(T.X_CENTR + 0.5), Y(-ro + 0.5), X(T.X_CENTR) - 7, Y(-ro) - 2, '1 x 45°', h=1.5, ha='right')
    # ---------------- gabaritos ----------------
    S.text(15, 163, 'ANÉIS DO ESPAÇADOR: COMPENSADO NAVAL 6 mm, CORTE A LASER (1:1)', 2.4, weight='bold')
    for p, cx in zip(LZ.espacador(), (48, 124, 204)):
        desenha(S, p, cx, 116)
    notes(S, 15, 58, 'Contas', [
        'Empuxo máximo do motor, 379 N: 0,6 MPa nos anéis ø55 x ø47 e 0,8 MPa contra o disco B, já sem\nos 2 furos ø21. Com a garganta ø9,50 (459 N): 0,7 e 1,0 MPa. A madeira aguenta uns 5 MPa\nnesse sentido (estimativa; compensado sem laudo).',
        f'Massas: espaçador {MS.M_ESPAC:.0f} g; anel de centragem {MS.M_CENTR:.0f} g.',
        'DXF: compensado_6mm_espacador_do_motor.dxf (chapa de 295 x 140) ou um arquivo por peça em dxf/pecas.\nA chapa das outras peças não mudou.',
        'Se o motor voltar a ter 363 mm de cano, o espaçador sai e o resto da estrutura serve como está.',
    ], h=1.6, lh=2.8)
    # ---------------- notas ----------------
    notes(S, 250, 204, 'Fabricação do espaçador', [
        'Cortar 7 anéis E1-E6 (um é reserva), 1 E7 e 1 E8. Lixar o carvão das bordas e selar com epóxi.',
        'Colar E1 a E7 com epóxi + sílica, alinhados por um cilindro ø47 com filme plástico. Prensar e\ncurar 24 h. Colar o E8 por último, centrado por uma peça ø55 (o flange da tampa, com filme).',
        'Medir da face da frente ao fundo do soquete: 43,0 ± 0,2. Se passar, lixar o E1. Se faltar,\ncolar um calço de cartão. Com chapa mais fina que 6 mm, usar o anel reserva e lixar.',
        'Quebrar 1 mm o canto da frente do E1.',
        'Provar a seco: o E1 entra no soquete do disco C e o E7 desliza no tubo inferior inteiro.\nSe prender, lixar. Não colar no foguete.',
    ], h=1.65, lh=2.95)
    notes(S, 250, 154, 'Anel de centragem', [
        '* Furo = diâmetro medido do cano + 0,1 a 0,2. Alumínio, torneado.',
        'Vestir no cano antes de rosquear a tubeira e encostar no flange dela. Prender com 3 pontos\nde silicone de alta temperatura, para não correr para a frente.',
    ], h=1.65, lh=2.95)
    notes(S, 250, 128, 'Montagem e troca do motor', [
        'Fora do foguete, encaixar o E8 no flange da tampa e prender com 3 tiras de fita até o cano.',
        'Entrar com o motor e o espaçador juntos por trás, até o E1 encostar no disco B.',
        'Conferir: a face de trás do flange da tubeira fica 11,0 ± 0,3 mm para fora da boca do tubo\n(x 1139). Se não der, acertar o comprimento do espaçador.',
        'Junta cerâmica nova, anel traseiro com a cauda, 3 M4x8 e o botão (folha 7).',
        'Depois do voo, o espaçador sai junto com o motor. Trocar se estiver queimado ou amassado.',
    ], h=1.65, lh=2.95)
    S.save(pdf, png)


if __name__ == '__main__':
    from matplotlib.backends.backend_pdf import PdfPages
    with PdfPages('saida/f9.pdf') as pdf:
        folha9(pdf, 'saida/f9.png')
    print('ok')
