"""Detalhe D4 (24/12/2026): botao de trilho redondo, versao impressa e versao de metal com a mesma sela. Uso: python3 detalhe_v2.py pasta"""
import sys, math
import numpy as np, cadquery as cq
from matplotlib.backends.backend_pdf import PdfPages
from drawlib import Sheet, View, MAT, notes
from botao_v2 import *
from rend import render
LAR, AZU, AMA, ALU, ACO, LAT, INO = (.95, .55, .25), (.45, .66, .88), (.93, .86, .55), (.79, .83, .88), (.40, .44, .50), (.86, .68, .25), (.68, .72, .77)
FC, FA, FL, FI = '#f0b48c', '#a9d4f5', '#e3c05a', '#b9c0c9'
def imagem(S, arr, x0, y0, larg):
    k = larg / arr.shape[1]; S.ax.imshow(arr, extent=[x0, x0 + larg, y0, y0 + k * arr.shape[0]], zorder=1.5, interpolation='none', aspect='auto')
    S.ax.set_xlim(0, S.W); S.ax.set_ylim(0, S.H); S.ax.set_aspect('equal')
def fundo(V):
    bo = BOCA / 2; al = dict(fc='#c9d3e0', ec='none', lw=0, z=2)
    for q in (1, -1):
        V.rect(min(q * bo, q * 14), -AB, max(q * bo, q * 14), 0, **al); V.rect(min(q * 10.5, q * 14), -10, max(q * 10.5, q * 14), -AB + .02, **al)
        V.line([q * 14, q * bo, q * bo, q * 10.5, q * 10.5], [0, 0, -AB, -AB, -10], lw=.45, zorder=4)
    V.rect(-14, -13, 14, -9.98, **al); V.line([-10.5, 10.5], [-10, -10], lw=.45, zorder=4)
def corte(V, metal):
    fundo(V); f = FURO / 2
    sl = lambda x, R=R_TUBO: Z_TUBO + R_TUBO - math.sqrt(R * R - x * x); X = np.linspace(-14, 14, 30)
    V.poly([(x, sl(x)) for x in X] + [(x, sl(x, 37.55)) for x in X[::-1]], fc=MAT['fibra']['fc'], ec=MAT['fibra']['ec'], hatch='////', lw=.35, z=3)
    xs = np.linspace(f, D_SELA / 2, 12); r = D_SELA / 2
    for q in (1, -1):
        p = [(x, sl(x)) for x in xs] + [(r, Z_SELA + .4), (r - .4, Z_SELA), (D_ENC / 2, Z_SELA), (D_ENC / 2, Z_SELA + ENC), (f, Z_SELA + ENC)]
        V.poly([(q * x, z) for x, z in p], fc=FA, hatch='\\\\\\\\' if q > 0 else '////', lw=.55, z=4.4)
        if metal:
            V.poly([(q * x, z) for x, z in [(2, Z_ABA), (4, Z_ABA), (4, Z_ABA + MIOLO), (2, Z_ABA + MIOLO)]], fc=FL, hatch='////' if q > 0 else '\\\\\\\\', lw=.55, z=4.6)
            V.poly([(q * x, z) for x, z in [(f, Z_ABA - 1), (6, Z_ABA - 1), (6, Z_ABA), (f, Z_ABA)]], fc=FI, lw=.55, z=4.6)
        else:
            b, zf = 7, Z_ABA - T_ABA
            V.poly([(q * x, z) for x, z in [(f, Z_ABA + MIOLO), (3.9, Z_ABA + MIOLO), (3.9, Z_ABA), (6.5, Z_ABA), (7, Z_ABA - .5), (7, zf + .5), (6.5, zf), (4.3, zf), (f, zf + 2.15)]], fc=FC, hatch='////' if q > 0 else '\\\\\\\\', lw=.55, z=4.6)
    a = dict(fc=MAT['aco']['fc'], lw=.4, z=7)
    if metal:
        z = Z_ABA - 1; V.poly([(-2, z + 16), (-2, z), (-3.8, z), (-3.6, z - 1.1), (-2.5, z - 2.0), (-1.45, z - 2.2), (-1.45, z - .9), (1.45, z - .9), (1.45, z - 2.2), (2.5, z - 2.0), (3.6, z - 1.1), (3.8, z), (2, z), (2, z + 16)], **a)
    else:
        z = Z_ABA - T_ABA + .1; V.poly([(-4, z), (4, z), (2, z + 2), (2, z + 20), (-2, z + 20), (-2, z + 2)], **a)
def folha(d):
    S = Sheet('Botão de trilho redondo, 2 versões', 'Detalhe D4: versão impressa e versão de metal', 1, 1, 'indicada', footer='Foguete Teiú (modelo de teste) - detalhe D4 - 24/12/2026 - PROPOSTA')
    t = S.text
    t(15, 280, 'DETALHE D4: BOTÃO REDONDO EM 2 VERSÕES (canal 8, trilho 40 x 40)', 4.2, weight='bold')
    t(15, 274.5, 'A sela impressa é a mesma nas duas. Só muda o miolo que corre dentro do trilho. Nenhuma peça impressa precisa de lixa.', 2.5)
    # explodidas
    m = lambda o, dz: o.translate((0, 0, dz))
    v, u = (-1, -1.15, .5), (0, 0, 1)
    for x0, tit, pecas, rot in ((15, 'VERSÃO 1: IMPRESSA', [('s', sela(), AZU), ('p', m(pino(), -9), LAR), ('f', m(m4_chata(), -31), ACO)], ((251, 'sela impressa'), (233, 'pino impresso\n(aba + pescoço)'), (205, 'M4 x 20\ncabeça chata'))),
                                (120, 'VERSÃO 2: METAL', [('s', sela(), AZU), ('b', m(bucha(), -7), LAT), ('a', m(arruela(), -14), INO), ('f', m(m4_abaulada(), -31), ACO)], ((251, 'sela impressa'), (236, 'bucha de latão\n4 x 8 x 5'), (223, 'arruela inox M4\naba larga, ø12 x 1'), (205, 'M4 x 16\ncabeça abaulada')))):
        t(x0, 265, tit, 3.0, weight='bold')
        a, _ = render(pecas, v, (0, 0, -17), 58, 420, 640, cima=u); imagem(S, a, x0 + 2, 194, 43)
        for y, s in rot: t(x0 + 47, y, s, 2.2, va='center', linespacing=1.3)
    # cortes
    for x0, cx, met in ((15, 68, False), (120, 173, True)):
        t(x0, 184, 'montado, corte 3:1', 2.4, weight='bold'); V = View(S, cx, 142, 3.0); corte(V, met)
        S.dim_v(V.Y(Z_ABA), V.Y(Z_SELA), V.X(-6), V.X(-10), V.X(-14) - 5, '4,3')
        S.dim_h(V.X(-4 if met else -3.9), V.X(4 if met else 3.9), V.Y(-13), V.Y(-13), V.Y(-13) - 5, '')
        t(cx, V.Y(-13) - 9, 'miolo ø8,0 na boca de 8,19' if met else 'miolo ø7,8 na boca de 8,19', 2.3, ha='center')
        S.leader(V.X(8.5), V.Y(2.2), V.X(9), V.Y(10.6), 'sela ø20', h=2.0)
        S.leader(V.X(5.3), V.Y(Z_ABA - (.5 if met else 3)), V.X(7.5), V.Y(-11.6), 'arruela ø12' if met else 'aba ø14', h=2.0)
    # dentro do trilho
    tubo = cq.Workplane('YZ', origin=(-30, 0, Z_TUBO + R_TUBO)).circle(R_TUBO).circle(37.55).extrude(60).intersect(cq.Workplane('XY').rect(70, 46).extrude(14))
    a, _ = render([('trilho', trilho(), ALU), ('s', sela(), AZU), ('b', bucha(), LAT), ('a', arruela(), INO), ('f', m4_abaulada(), ACO), ('tubo', tubo, AMA)], (-1, -.55, .3), (0, 0, -5), 60, 860, 560, cima=u, transl={'tubo': .35}); imagem(S, a, 15, 20, 88)
    t(59, 79, 'versão de metal encaixada no trilho', 2.3, ha='center')
    # tabela lista
    x = 228
    t(x, 264, 'O QUE COMPRAR (para 2 botões e reservas)', 2.6, weight='bold')
    S.table(x, 261, [('Peça', 62), ('Versão', 24), ('Usa', 18), ('Detalhe', 74)],
            [('Sela impressa', '1 e 2', '2', 'PETG-CF, arquivo sela.stl'), ('Pino impresso', '1', '2', 'PETG-CF, arquivo pino_impresso.stl'), ('Parafuso M4 x 20 cabeça chata', '1', '2', 'Allen, inox'),
             ('Bucha de latão 4 x 8 x 5', '2', '2', 'furo 4, fora 8, comprimento 5'), ('Arruela M4 aba larga', '2', '2', 'inox, ø12 por fora, 1 mm (DIN 9021)'), ('Parafuso M4 x 16 cabeça abaulada', '2', '2', 'Allen, inox (ISO 7380)')], h=2.05, row_h=4.9)
    t(x, 221, 'QUANTO O FOGUETE MEXE NO TRILHO (total, de um lado ao outro)', 2.6, weight='bold')
    S.table(x, 218, [('', 60), ('Botão antigo', 38), ('Impressa', 38), ('Metal', 42)],
            [('Folga para os lados', '0,59 mm', '0,39 mm', '0,19 mm'), ('Folga para frente e para trás', '0,99 mm', '0,49 mm', '0,49 mm'), ('Ponta do nariz, lado / frente-trás', '2,3 / 3,9 mm', '1,5 / 1,9 mm', '0,7 / 1,9 mm'), ('Giro, medido na ponta da aleta', '6,2 mm', '2,7 mm', '2,9 mm')], h=2.05, row_h=4.9)
    t(x, 190.5, 'Botões em x 665 e x 1122, trilho nominal (boca 8,19; aba 3,81). Medir o trilho real.', 1.8, va='top')
    t(x, 183, 'FOGUETE DE 3,8 kg PRESO POR UM BOTÃO SÓ', 2.6, weight='bold')
    S.table(x, 180, [('Onde é mais exigido', 66), ('Impressa', 34), ('Metal', 34), ('Aguenta cerca de', 44)],
            [('Pescoço ou bucha, sem contar o M4', '7 MPa', '4 MPa', '20 / 200 MPa'), ('M4, sem contar o resto', '130 MPa', '106 MPa', '450 MPa'), ('Arruela inox, sem ninguém amparar', '-', '129 MPa', '205 MPa'), ('Porca no compensado, sem amparar', '8 MPa', '8 MPa', '~20 MPa'), ('Inserto da frente, foguete deitado', '180 N', '180 N', '~470 N')], h=2.05, row_h=4.9)
    t(x, 147.5, 'Contas de mão. Compensado e inserto são estimativas: testar com 12 kg pendurados num botão por 1 min.', 1.8, va='top')
    notes(S, x, 140, 'Impressão', ['PETG-CF, 100%, camada 0,2, sem suporte, na posição do arquivo. A face da sela que\ncorre no trilho fica contra a mesa.', 'Pino: ligar o alisamento de topo (ironing) para a face da aba sair lisa.', 'As camadas do pescoço ficam no sentido da subida, então não raspam no trilho.'], h=2.05, lh=3.7)
    notes(S, x, 112, 'Montagem', ['Passar a bucha solta pelo canal, nos 4 m do trilho. Tem que correr sem agarrar.\nSe agarrar, girar a bucha num M4 preso na furadeira e lixar 0,1 mm.', 'Montar sela, bucha, arruela e parafuso. Apertar à mão, cerca de 0,3 N.m.', 'Colar a luva no tubo inferior com os dois botões encaixados num trecho reto do trilho.'], h=2.05, lh=3.7)
    t(112, 79, 'LUBRIFICANTE DO TRILHO', 2.6, weight='bold')
    t(112, 74, 'Spray SECO de PTFE (teflon), dentro do\ncanal e nos dois lados da boca.\n1. Limpar com pano e álcool isopropílico.\n2. Passar uma camada fina e deixar secar.\n3. Tirar o excesso com pano limpo.\n4. Repetir no dia de cada lançamento.\nNão usar óleo, graxa ou WD-40 comum:\njuntam poeira.', 2.15, va='top', linespacing=1.5)
    with PdfPages(f'{d}/detalhe_D4_botao_2_versoes.pdf') as pdf: S.save(pdf, f'{d}/detalhe_D4_botao_2_versoes.png', dpi=170)
if __name__ == '__main__': folha(sys.argv[1])
