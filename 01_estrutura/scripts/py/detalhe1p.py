"""Detalhe D5 (24/12/2026): botao de trilho redondo em UMA peca, versao impressa e versao de torno. Uso: python3 detalhe1p.py pasta"""
import sys, math
import numpy as np, cadquery as cq
from matplotlib.backends.backend_pdf import PdfPages
from drawlib import Sheet, View, MAT, notes
from botao1p import *
from detalhe_v2 import imagem, fundo
from rend import render
LAR, AMA, ALU, ACO, LAT = (.95, .55, .25), (.93, .86, .55), (.79, .83, .88), (.40, .44, .50), (.86, .68, .25)
FC, FL, FE = '#f0b48c', '#e3c05a', '#b7dcb0'
sl = lambda x, R=R_TUBO: Z_TUBO + R_TUBO - math.sqrt(R * R - x * x)
def perfil(met):
    f, c = FURO / 2, .5; r = (DP_M if met else DP_I) / 2; R = D_BASE / 2; k = (CAB - FURO) / 2
    p = [(f, Z_F + k), (CAB / 2, Z_F), (D_ABA / 2 - c, Z_F), (D_ABA / 2, Z_F + c), (D_ABA / 2, Z_ABA - c), (D_ABA / 2 - c, Z_ABA), (r, Z_ABA)]
    if met: return p + [(r, Z_OMB), (R - c, Z_OMB), (R, Z_OMB + c), (R, Z_TUBO), (f, Z_TUBO)]
    return p + [(r, Z_CONE), (R, Z_CONE + R - r)] + [(x, sl(x)) for x in np.linspace(R, f, 14)]
def peca(V, met, z=4.6):
    for q in (1, -1): V.poly([(q * x, y) for x, y in perfil(met)], fc=FL if met else FC, hatch='////' if q > 0 else '\\\\\\\\', lw=.55, z=z)
def corte(V, met):
    fundo(V); X = np.linspace(-14, 14, 30)
    V.poly([(x, sl(x)) for x in X] + [(x, sl(x, 37.55)) for x in X[::-1]], fc=MAT['fibra']['fc'], ec=MAT['fibra']['ec'], hatch='////', lw=.35, z=3)
    if met:
        xs = np.linspace(FURO / 2, 9.2, 14)
        for q in (1, -1): V.poly([(q * x, sl(x)) for x in xs] + [(q * 8, Z_TUBO), (q * FURO / 2, Z_TUBO)], fc=FE, lw=.4, z=3.5)
    peca(V, met); z = Z_F + .1
    V.poly([(-4, z), (4, z), (2, z + 2), (2, z + 20), (-2, z + 20), (-2, z + 2)], fc=MAT['aco']['fc'], lw=.4, z=7)
def folha(d):
    S = Sheet('Botão de trilho em 1 peça', 'Detalhe D5: versão impressa e versão de torno', 1, 1, 'indicada', footer='Foguete Teiú (modelo de teste) - detalhe D5 - 24/12/2026 - PROPOSTA')
    t = S.text
    t(15, 280, 'DETALHE D5: BOTÃO REDONDO EM 1 PEÇA (canal 8, trilho 40 x 40)', 4.2, weight='bold')
    t(15, 274.5, 'Cada botão é uma peça só, presa por 1 parafuso M4 x 20. As duas versões têm a mesma altura e trocam entre si.', 2.5)
    for x0, cx, met in ((15, 68, False), (120, 173, True)):
        t(x0, 265, 'VERSÃO 2: METAL, NO TORNO' if met else 'VERSÃO 1: IMPRESSA', 3.0, weight='bold')
        a, _ = render([('p', metal() if met else impresso(), LAT if met else LAR)], (-1, -1.15, -.35 if met else -.35), (0, 0, -2.2), 24, 520, 520, cima=(0, 0, 1)); imagem(S, a, x0 + 1, 214, 46)
        s = 'ombro reto dos dois lados\nbase plana ø16\n12,8 g em latão' if met else 'abre em cone de 45° para o\nlado do foguete: imprime\nem pé, sem suporte\n1,6 g em PETG-CF'
        t(x0 + 49, 238, s, 2.2, va='center', linespacing=1.4)
        t(x0, 206, 'montado, corte 3:1', 2.4, weight='bold'); V = View(S, cx, 163, 3.0); corte(V, met)
        S.dim_v(V.Y(Z_ABA), V.Y(Z_OMB), V.X(-6), V.X(-10), V.X(-14) - 5, '4,3')
        S.dim_h(V.X(-(DP_M if met else DP_I) / 2), V.X((DP_M if met else DP_I) / 2), V.Y(-13), V.Y(-13), V.Y(-13) - 5, '')
        t(cx, V.Y(-13) - 9, f'pescoço ø{"7,9" if met else "7,8"} na boca de 8,19', 2.3, ha='center')
        if met: S.leader(V.X(7.2), V.Y(4.35), V.X(8), V.Y(10.8), 'epóxi moldado no tubo', h=2.0, ha='left')
        else: S.leader(V.X(6.5), V.Y(3.6), V.X(8), V.Y(10.8), 'sela R38,5 + cone', h=2.0, ha='left')
    # desenho do torno 4:1
    t(15, 102, 'PEÇA PARA O TORNEIRO, corte 4:1', 2.6, weight='bold'); V = View(S, 66, 66, 4.0); peca(V, True); X, Y = V.X, V.Y
    for a, z in ((FURO / 2, Z_TUBO), (FURO / 2, Z_F + 2.15), (CAB / 2, Z_F)): V.line([-a, a], [z, z], lw=.55, zorder=5)
    V.line([0, 0], [Z_F - 1.2, Z_TUBO + 1.2], lw=.3, ls='-.', zorder=8)
    S.dim_h(X(-8), X(8), Y(Z_TUBO), Y(Z_TUBO), Y(Z_TUBO) + 5, 'ø16', h=2.1); S.dim_h(X(-7), X(7), Y(Z_F), Y(Z_F), Y(Z_F) - 13, 'ø14', h=2.1); S.dim_h(X(-4.3), X(4.3), Y(Z_F), Y(Z_F), Y(Z_F) - 6, 'ø8,6 x 90°', h=2.1)
    S.dim_v(Y(Z_F), Y(Z_TUBO), X(-7), X(-8), X(-8) - 13, '13,15', h=2.1); S.dim_v(Y(Z_F), Y(Z_ABA), X(-7), X(-7), X(-8) - 5, '5,0', h=2.1)
    S.dim_v(Y(Z_ABA), Y(Z_OMB), X(7), X(8), X(8) + 5, '4,30 ±0,05', h=2.1)
    S.leader(X(DP_M / 2), Y(-1.2), X(8) + 6, Y(-7.2), 'ø7,90 ±0,05', h=2.1, ha='left'); S.leader(X(FURO / 2), Y(2.4), X(8) + 6, Y(4.6), 'furo ø4,3', h=2.1, ha='left')
    notes(S, 134, 102, 'Notas para o torneiro', ['Latão (ou inox 304). Não usar alumínio.', '4 peças: 2 do foguete e 2 de reserva.', 'Pescoço e as duas faces do canal lisos\n(Ra 0,8) e sem rebarba.', 'Quinas quebradas 0,5 x 45°; no canto\ninterno do pescoço, raio máximo 0,2.', 'Medidas sem tolerância: ±0,1.'], h=2.15, lh=3.9)
    t(134, 58, 'Por que não alumínio: o trilho também é de\nalumínio, e alumínio raspando em alumínio agarra.', 2.0, va='top', linespacing=1.4)
    x = 236; W = 170
    t(x, 264, 'QUANTO O FOGUETE MEXE NO TRILHO (total, de um lado ao outro)', 2.6, weight='bold')
    S.table(x, 261, [('', 58), ('Botão antigo', 36), ('Impressa', 36), ('Metal', 38)],
            [('Folga para os lados', '0,59 mm', '0,39 mm', '0,29 mm'), ('Folga para frente e para trás', '0,99 mm', '0,49 mm', '0,49 mm'), ('Ponta do nariz, lado / frente-trás', '2,3 / 3,9 mm', '1,5 / 1,9 mm', '1,1 / 1,9 mm'), ('Giro, medido na ponta da aleta', '6,2 mm', '4,1 mm', '3,1 mm')], h=2.05, row_h=4.9)
    t(x, 233.5, 'Botões em x 665 e x 1122, trilho nominal (boca 8,19; aba 3,81). Medir o trilho real.', 1.8, va='top')
    t(x, 225, 'FOGUETE DE 3,8 kg PRESO POR UM BOTÃO SÓ', 2.6, weight='bold')
    S.table(x, 222, [('Esforço no parafuso M4 (aguenta 450 MPa)', 82), ('Impressa', 42), ('Metal', 44)],
            [('Em pé no de trás, alguém ampara em cima', RES[0], RES[3]), ('Em pé no de trás, sem ninguém amparar', RES[1] + ' (no limite)', RES[4]), ('Deitado, só no da frente', RES[2], RES[5])], h=2.05, row_h=4.9)
    t(x, 199.5, 'Na de metal o pescoço faz a força no lugar do parafuso (até ~40 MPa; o latão aguenta ~200). Porca no compensado: 10 de\n~20 MPa. Inserto da frente: 214 de ~470 N. Contas de mão, com compensado e inserto estimados. Falta o teste de carga.', 1.8, va='top', linespacing=1.4)
    notes(S, x, 186, 'Versão impressa', ['PETG-CF, 100%, camada 0,2, em pé com a aba na mesa, como está no arquivo. Sem suporte.', 'Ligar o alisamento de topo (ironing) para a face da aba sair lisa. Não precisa de lixa.', 'As camadas dão a volta no pescoço, no sentido da subida, e não raspam no trilho.'], h=2.05, lh=3.7)
    notes(S, x, 162, 'Versão de metal: assentar no tubo', ['A base é plana e o tubo é redondo: sobra um vão de até 0,8 mm nas bordas.', 'Passar cera desmoldante no botão e no parafuso. Pôr um pouco de epóxi com microfibra no tubo.', 'Encostar o botão com o parafuso sem apertar, alinhado no trilho, e deixar curar.', 'Fica uma base certa no tubo, e o botão ainda sai para trocar.'], h=2.05, lh=3.7)
    notes(S, x, 134, 'Montagem e teste', ['Passar o botão solto pelo canal nos 4 m do trilho. Tem que correr sem agarrar.', 'Parafuso M4 x 20 cabeça chata Allen, inox. Apertar à mão, cerca de 0,4 N.m.', 'Colar a luva no tubo inferior com os dois botões encaixados num trecho reto do trilho.', 'Antes de voar: pendurar 12 kg no botão de trás por 1 min, com alguém amparando em cima.'], h=2.05, lh=3.7)
    notes(S, x, 106, 'Lubrificante do trilho', ['Spray seco de PTFE (teflon) no canal limpo, camada fina, deixar secar. Repetir no dia do voo.', 'Não usar óleo, graxa nem WD-40 comum: juntam poeira.'], h=2.05, lh=3.7)
    with PdfPages(f'{d}/detalhe_D5_botao_1_peca.pdf') as pdf: S.save(pdf, f'{d}/detalhe_D5_botao_1_peca.png', dpi=170)
if __name__ == '__main__':
    import re
    RES = [m + ' MPa' for m in re.findall(r'M4 (\d+) MPa \(450\)', open(f'{sys.argv[1]}/verificacao_botao_1_peca.txt').read())]; print(RES)
    folha(sys.argv[1])
