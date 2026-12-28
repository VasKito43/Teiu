"""Folha A4 so da peca de torno (botao de trilho em 1 peca), para mandar ao torneiro. Uso: python3 folha_torneiro.py pasta"""
import sys, shutil
from matplotlib.backends.backend_pdf import PdfPages
from detalhe1p import *
d = sys.argv[1]
S = Sheet('Botão guia torneado', 'Peça única, 4 unidades iguais, latão', 1, 1, '6:1', size=(297, 210), footer='24/12/2026')
for a in S.ax.texts:
    if 'A3' in a.get_text(): a.set_text(a.get_text().replace('A3', 'A4'))
t = S.text; V = View(S, 88, 126, 6.0); X, Y = V.X, V.Y; peca(V, True)
for a, z in ((FURO / 2, Z_TUBO), (FURO / 2, Z_F + 2.15), (CAB / 2, Z_F)): V.line([-a, a], [z, z], lw=.55, zorder=5)
V.line([0, 0], [Z_F - 1, Z_TUBO + 1], lw=.3, ls='-.', zorder=8)
t(18, 188, 'CORTE 6:1', 3.0, weight='bold')
S.dim_h(X(-8), X(8), Y(Z_TUBO), Y(Z_TUBO), Y(Z_TUBO) + 9, 'ø16', h=2.8); S.dim_h(X(-4.3), X(4.3), Y(Z_F), Y(Z_F), Y(Z_F) - 9, 'ø8,6 x 90°', h=2.8); S.dim_h(X(-7), X(7), Y(Z_F), Y(Z_F), Y(Z_F) - 18, 'ø14', h=2.8)
S.dim_v(Y(Z_F), Y(Z_TUBO), X(-7), X(-8), X(-8) - 14, '13,15', h=2.8); S.dim_v(Y(Z_F), Y(Z_ABA), X(-7), X(-7), X(-8) - 3, '5,00', h=2.8)
S.dim_v(Y(Z_ABA), Y(Z_OMB), X(7), X(8), X(8) + 6, '4,30 ±0,05', h=2.8, left=False)
S.leader(X(DP_M / 2), Y(-1), X(8) + 9, Y(-6.5), 'ø7,90 ±0,05', h=2.8); S.leader(X(FURO / 2), Y(2.6), X(8) + 9, Y(5), 'furo ø4,3 passante', h=2.8)
a, _ = render([('p', metal(), LAT)], (-1, -1.15, -.35), (0, 0, -2.4), 24, 560, 500, cima=(0, 0, 1)); imagem(S, a, 196, 132, 62)
notes(S, 194, 122, 'Notas', ['Material: latão. Alternativa: inox 304.', 'Quantidade: 4 peças iguais.', 'Pescoço ø7,90 e as duas faces do canal de 4,30\nlisos (Ra 0,8) e sem rebarba.', 'Quinas externas quebradas 0,5 x 45°.', 'Cantos internos do pescoço: raio máximo 0,2.', 'Furo ø4,3 com escareado para parafuso M4\ncabeça chata, no lado da aba ø14.', 'Medidas sem tolerância: ±0,1.'], h=2.6, lh=4.7)
with PdfPages(f'{d}/botao_guia_torneado.pdf') as pdf: S.save(pdf, f'{d}/botao_guia_torneado.png', dpi=170)
shutil.copy(f'{d}/botao_1_peca_metal_torno.step', f'{d}/botao_guia_torneado.step')
