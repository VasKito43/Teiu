"""Folha 4: sequencia da ejecao, cordao, montagem/armacao, eventos simulados, massas e testes."""
import math
import caminho
from matplotlib.patches import Arc
import teiu as T, parts as P, mola as M, pecas_mola as PM
from drawlib import Sheet, View, MAT, mpoly, legend, notes
from fm1 import RODAPE, N_FOLHAS

C = PM.COR


def quadro(S, V, passo, clip):
    S.set_clip(clip)
    dn = {1: 0, 2: 0, 3: -160, 4: -560}[passo]
    xf = M.X_PISTAO_ARM if passo <= 2 else M.X_PISTAO_LIV
    # coifa (contorno) deslocada
    og = [(x + dn, T.r_ogiva(x)) for x in [T.L_COIFA * k / 60 for k in range(61)]]
    V.poly(og + [(x, -r) for x, r in reversed(og)] , fc=MAT['casca']['fc'], ec='k', lw=0.3, z=3)
    V.rect(T.X_ESPIGA + dn, -37.4, T.X_ESP_FIM + dn, 37.4, fc=MAT['petg']['fc'], ec='k', lw=0.3, z=3)
    V.rect(T.X_ANT_COIFA + dn, -37, T.X_BAIA_REC + dn, 37, fc=MAT['comp']['fc'], ec='k', lw=0.3, z=3)
    V.rect(M.X_SERVO_FUNDO + dn, -10, M.X_SERVO_TOPO + dn, 10, fc=C['servo']['fc'], ec='k', lw=0.2, z=4)
    # grampo U da coifa (ponto do cordao)
    V.S.line([V.X(T.X_BAIA_REC + dn), V.X(T.X_BAIA_REC + dn + 22), V.X(T.X_BAIA_REC + dn + 22), V.X(T.X_BAIA_REC + dn)], [V.Y(9), V.Y(9), V.Y(-9), V.Y(-9)], lw=0.9, c='#33373d')
    # tubo superior + luva + tubo inferior (so contorno)
    for s in (1, -1):
        V.rect(250, s * 37.55, 700, s * 38.5, fc=MAT['fibra']['fc'], ec=MAT['fibra']['ec'], lw=0.2, z=2)
    V.rect(T.X_TAMPA, -37.4, T.X_TAMPA + 12, 37.4, fc=MAT['comp']['fc'], ec=MAT['comp']['ec'], lw=0.2, z=2)
    # pinos de trava
    pr = {1: 0, 2: 3, 3: 3, 4: 3}[passo]
    for s in (1, -1):
        V.rect(M.X_TRAVA - 2 + dn, s * (18.3 - pr), M.X_TRAVA + 2 + dn, s * (38.3 - pr), fc='#b00000', ec='k', lw=0.2, z=6)
    # mola (zigue-zague) e pistao
    n = 9; L = M.X_ASSENTO - xf
    zz = [(xf + L * k / n, 30 * (1 if k % 2 else -1)) for k in range(n + 1)]
    V.S.line([V.X(x) for x, y in zz], [V.Y(y) for x, y in zz], lw=0.6, c=C['mola']['ec'])
    V.rect(xf - 3, -37.2, xf, 37.2, fc=MAT['petg']['fc'], ec='k', lw=0.3, z=4)
    # pacote
    if passo <= 2:
        V.rect(345 + M.DX, -34, 510 + M.DX, 34, fc=C['main']['fc'], ec=C['main']['ec'], lw=0.3, z=2)
        V.rect(510 + M.DX, -33, xf - 3, 33, fc=C['cord']['fc'], ec=C['cord']['ec'], lw=0.3, hatch='oo', z=2)
    elif passo == 3:
        V.rect(345 + M.DX + dn, -34, 510 + M.DX + dn, 34, fc=C['main']['fc'], ec=C['main']['ec'], lw=0.3, z=2)
        V.rect(510 + M.DX + dn, -33, xf - 3, 33, fc=C['cord']['fc'], ec=C['cord']['ec'], lw=0.3, hatch='oo', z=2)
    else:
        # cordao esticado ate a coifa, principal saindo pela boca
        V.S.line([V.X(T.X_BAIA_REC + dn + 22), V.X(xf - 3)], [V.Y(0), V.Y(0)], lw=1.2, c=C['cord']['ec'])
        cx = 120
        V.poly([(cx - 60, 0), (cx + 40, 46), (cx + 150, 40), (cx + 150, -40), (cx + 40, -46)], fc=C['main']['fc'], ec=C['main']['ec'], lw=0.3, z=2)
        for yy in (-40, -20, 0, 20, 40):
            V.S.line([V.X(cx + 150), V.X(300)], [V.Y(yy), V.Y(0)], lw=0.25, c=C['main']['ec'])
    S.set_clip(None)
    if passo >= 2:
        for s in (1, -1):
            S.arrow(V.X(M.X_TRAVA + dn), V.Y(s * 46), V.X(M.X_TRAVA + dn), V.Y(s * 39), both=False, lw=0.4)
    if passo == 3:
        S.arrow(V.X(T.X_BAIA_REC + dn + 20), V.Y(50), V.X(T.X_BAIA_REC + dn - 60), V.Y(50), both=False, lw=0.6)
        S.arrow(V.X(560 + M.DX), V.Y(50), V.X(470 + M.DX), V.Y(50), both=False, lw=0.6)


def folha4(pdf, png):
    S = Sheet('Sequência, montagem e eventos', 'Sequência, cordão, armação, voo, massas e testes', 4, N_FOLHAS, 'esquemas (sem escala)', footer=RODAPE)
    S.text(15, 287, 'FOGUETE TEIÚ - EJEÇÃO POR MOLA: SEQUÊNCIA, CORDÃO, MONTAGEM E EVENTOS', 4.0, weight='bold', va='top')
    # ================= A: sequencia =================
    S.text(15, 278, 'A - SEQUÊNCIA DA EJEÇÃO (corte esquemático, de x -540 a 700)', 2.7, weight='bold')
    txt = {1: f'1. No trilho: mola armada ({M.F_ARMADA:.0f} N), coifa presa pelos 2 pinos.',
           2: '2. Apogeu + 1 s: o servo gira 35°, os pinos recolhem 2 a 3 mm.',
           3: f'3. A mola empurra pistão, pacote e coifa (~4 m/s); o pistão para em x {M.X_PISTAO_LIV:.0f}.',
           4: '4. A coifa sai, mas fica presa no cordão; o principal abre e tudo desce junto.'}
    for passo in (1, 2, 3, 4):
        col = (passo - 1) % 2; row = (passo - 1) // 2
        x0 = 15 + col * 196; yax = 258 - row * 31
        sc = 190.0 / 1240.0
        V = View(S, x0 + 540 * sc, yax, sc, x0=0)
        quadro(S, V, passo, (x0, yax - 9, x0 + 190, yax + 9))
        S.text(x0, yax + 11.5, txt[passo], 2.1)
    # ================= B: cordao =================
    yc = 190
    S.text(15, 210, 'B - CORDÃO DE CHOQUE E PONTOS DE FIXAÇÃO (esquema)', 2.7, weight='bold')
    k = 50.0
    xA, xB, xC = 62, 62 + 1.3 * k, 62 + 4.0 * k
    S.poly([(16, yc), (28, yc + 7), (44, yc + 8.5), (44, yc - 8.5), (28, yc - 7)], fc=MAT['petg']['fc'], ec='k', lw=0.5)
    S.rect(44, yc - 8, 52, yc + 8, fc=MAT['petg']['fc'], ec='k', lw=0.5)
    S.rect(52, yc - 8, 53.2, yc + 8, fc=MAT['comp']['fc'], ec='k', lw=0.5)
    S.ax.add_patch(Arc((55.5, yc), 4.5, 6, theta1=-90, theta2=90, lw=1.4, color='#1b1b1b'))
    S.text(32, yc - 12.5, 'coifa', 2.0, ha='center')
    # corpo com pistao e tampa
    xp = xC + 14
    S.rect(xp, yc - 10, 330, yc + 10, fc=MAT['fibra']['fc'], ec=MAT['fibra']['ec'], lw=0.5)
    S.rect(xp, yc - 9, xp + 1.6, yc - 2.5, fc=MAT['petg']['fc'], ec='k', lw=0.4, z=4)
    S.rect(xp, yc + 2.5, xp + 1.6, yc + 9, fc=MAT['petg']['fc'], ec='k', lw=0.4, z=4)
    zz = [(xp + 1.6 + 14 * j / 8, (7 if j % 2 else -7)) for j in range(9)]
    S.line([x for x, y in zz], [yc + y for x, y in zz], lw=0.6, c=C['mola']['ec'])
    S.rect(xp + 15.6, yc - 9, xp + 18, yc + 9, fc=MAT['comp']['fc'], ec='k', lw=0.4, z=4)
    S.ax.add_patch(Arc((xp + 13.2, yc), 4.5, 6, theta1=90, theta2=270, lw=1.4, color='#1b1b1b'))
    S.line([57.6, xp + 11.5], [yc, yc], lw=2.4, c='#5b3c99')
    S.ax.add_patch(Arc((xA - 1.2, yc), 3.0, 4.5, lw=1.4, color='#1b1b1b'))
    S.text(318, yc - 14, 'corpo + motor', 2.0, ha='center')
    S.leader(xp + 0.8, yc + 6, xp + 8, yc + 16, 'pistão (furo ø24)', 1.9)
    S.leader(xp + 13.2, yc - 2.5, xp + 6, yc - 15, 'grampo U da tampa + elo 3', 1.9, ha='right')
    for x in (xA, xB, xC):
        S.line([x, x], [yc + 4, yc + 15.5], lw=0.25)
    S.dim_h(xA, xB, None, None, yc + 8, '1,3 m (trecho A)', h=2.0)
    S.dim_h(xB, xC, None, None, yc + 8, '2,7 m (trechos B-C)', h=2.0)
    S.dim_h(xA, xC, None, None, yc + 14, '4,0 m de fita tubular de náilon 16 mm (15 kN)', h=2.0)
    S.ax.add_patch(Arc((xB, yc - 2.0), 3.0, 4.5, lw=1.4, color='#5b3c99'))
    # principal na lacada B
    mcx, mcy = xB + 28, yc - 17
    for dx in (-12, -6, 0, 6, 12):
        S.line([xB, mcx + dx], [yc - 4.5, mcy + 3.5], lw=0.3, c='#a3321a')
    S.poly([(mcx + 13 * math.cos(t), mcy + 3.5 - 6 * math.sin(t)) for t in [i * math.pi / 30 for i in range(31)]], fc=C['main']['fc'], ec='#a3321a', lw=0.6)
    S.text(mcx + 15, mcy + 1, 'principal 2,10 m na laçada B (elo 2 + destorcedor)', 1.9, va='center')
    # drogue no elo 1
    dcx, dcy = 74, yc - 16
    for dx in (-5, -2, 2, 5):
        S.line([57.5, dcx + dx], [yc - 1, dcy + 2.2], lw=0.3, c='#a35a00')
    S.poly([(dcx + 6 * math.cos(t), dcy + 2.2 - 4 * math.sin(t)) for t in [i * math.pi / 20 for i in range(21)]], fc=C['drogue']['fc'], ec='#a35a00', lw=0.6)
    S.text(dcx + 8, dcy, 'drogue 0,48 m no elo 1\n(só config. B)', 1.9, va='center')
    S.text(36, yc + 10.5, 'grampo U da coifa + elo 1:\na coifa fica amarrada', 1.9, ha='center', va='bottom')
    S.line([46, 55.5], [yc + 10.3, yc + 3.2], lw=0.3)
    S.text(xC - 2, yc + 2.2, 'laçada C', 1.9, ha='right', va='bottom')
    nd = ['A coifa nunca se solta: fica presa do', 'grampo U da coifa ao grampo U da tampa', 'e desce pendurada no mesmo cordão.', 'Sem manta nem protetor de Nomex:', 'não há gás quente.', 'Laçadas costuradas (3 travetes).', 'O elo 3 passa pelo furo ø24 do', 'pistão: a carga vai para a tampa.']
    for i, t in enumerate(nd):
        S.text(338, yc + 14 - i * 3.6, t, 1.9)

    # ================= C: montagem e armacao =================
    S.text(15, 163, 'C - MONTAGEM E ARMAÇÃO (nesta ordem)', 2.7, weight='bold')
    passos = [
        ('1', f'Bancada: mola com L0 {M.L_LIVRE:.0f} ± 3 e 130 a 195 N a 40 mm; garras inteiras; servo trava e destrava 3 vezes; elos e costuras bons.'),
        ('2', 'Baia de eletrônica fechada e tubo superior preso (4 M4). Cartucho pistão + mola + assento na tampa (3 parafusos);\nelo 3 no grampo U da tampa, passando pelo furo ø24 do pistão.'),
        ('3', f'Cabo do servo: passagem a 315° da tampa, entalhes do assento e do pistão, fita na parede até x {340 + M.DX:.0f} (30 de folga).'),
        ('4', f'Armar: empurrar o pistão com um tubo de PVC DN50 de 400 mm até x {M.X_PISTAO_ARM:.0f} e pôr os 2 pinos de armar (0° e 180°,\nx {M.X_PINO_ARMAR:.0f}). A mola armada guarda {M.ENERGIA_J:.0f} J: ninguém na frente do tubo.'),
        ('5', 'Empacotar pela boca: cordão B-C em Z, principal dobrado (burrito, sem manta), drogue (só config. B), trecho A.'),
        ('6', 'Elo 1 no grampo U da coifa (é ele que mantém a coifa presa ao foguete). Ligar o conector do servo na antepara.'),
        ('7', f'Servo em "destravado"; encaixar a coifa na marca de 0°; servo em "travado": ver os 2 pinos nos furos de x {M.X_TRAVA:.0f}.'),
        ('8', 'Carga útil: 4 M3 na base do liberador, depois a casca com 4 M3. Dá para trocar a qualquer hora, desde que a eletrônica\nesteja desligada e os 2 pinos de armar no lugar.'),
        ('9', 'No trilho, apontado para cima: ligar a eletrônica e confirmar "travado".'),
        ('10', 'Só então tirar os 2 pinos de armar (fita vermelha). A mola passa a empurrar a coifa contra os pinos de trava.'),
        ('11', 'Depois do voo: conferir pinos, bielas e garras; rearmar sempre pelo passo 4.'),
    ]
    yb = S.table(15, 159, [('#', 6), ('Etapa', 204)], passos, h=1.9, row_h=3.9)

    # ================= F: testes =================
    S.text(15, yb - 6, 'F - TESTES EM SOLO (antes do 1º voo)', 2.7, weight='bold')
    testes = [
        'Mola: medir L0 e a força a 40 mm; comprimir até o sólido 3 vezes e medir de novo (não pode encurtar > 2 mm).',
        'Trava: 20 ciclos com a mola armada e a coifa posta, medindo a corrente do servo; a coifa tem que sair sozinha em todos.',
        'Ejeção completa sem motor, foguete na horizontal sobre roletes e pacote real: coifa ≥ 2 m e cordão esticado (filmar).',
        'Choque: foguete armado e travado, bater a base de 10 cm de altura num tapete 10 vezes: a trava não pode soltar.',
        'Repetir o teste de trava depois de 1 h ao sol (servo e PETG quentes).',
        'Amarração: pendurar 30 kg no cordão preso ao grampo U da coifa montada, com a base da carga útil presa: nada pode trincar.',
    ]
    y = yb - 11
    for i, t in enumerate(testes):
        S.text(15, y, f'{i + 1}. {t}', 1.95); y -= 3.7
    S.text(15, y - 3, 'Comando do servo fora deste desenho: o RRC3 não aciona servo. Na lista de compras: placa própria (ESP32-C3 + BMP280)', 1.95, weight='bold')
    S.text(15, y - 6.7, 'com UBEC de 5-6 V e LiPo 2S. No OpenRocket segue a reserva de 30 g para ela.', 1.95, weight='bold')

    # ================= D: eventos =================
    S.text(232, 163, 'D - EVENTOS DO VOO (OpenRocket 23.09, estrutura rev. 1.6, motor rev. 10)', 2.7, weight='bold')
    cols = [('Evento', 41), ('A nominal', 32), ('A conserv.', 32), ('B nominal', 32), ('B conserv.', 32)]
    rows = [
        ('Saída do trilho 2 m / 4 m', '18,8 / 26,9 m/s', '17,7 / 25,4 m/s', '18,8 m/s', '17,7 m/s'),
        ('Fim da queima (1,75 s)', '136 m', '119 m', '136 m', '122 m'),
        ('Apogeu', '1.025 m, 14,6 s', '835 m, 13,3 s', '1.024 m, 14,6 s', '835 m, 13,4 s'),
        ('Ejeção (apogeu + 1 s)', '19,6 m/s', '25,8 m/s', '20 m/s', '25 m/s'),
        ('Abre na ejeção', 'principal', 'principal', 'drogue', 'drogue'),
        ('Descida sob o drogue', '-', '-', '23,3 m/s', '23,3 m/s'),
        ('Principal a 200 m', '-', '-', 'a 23,1 m/s', 'a 23,1 m/s'),
        ('Descida sob o principal', '5,3 m/s', '5,3 m/s', '5,1 m/s', '5,1 m/s'),
        ('Pouso / deriva', '206 s / 93 m', '170 s / 414 m', '87 s / 195 m', '78 s / 109 m'),
        ('Estabilidade mínima', '2,51 cal', '1,95 cal', '2,50 cal', '1,97 cal'),
    ]
    yb2 = S.table(232, 159, cols, rows, h=1.85, row_h=3.8)
    S.text(232, yb2 - 3.3, 'média de 3 rodadas; nominal: motor I360-E, vento 2 m/s; conserv.: motor 10% mais fraco, vento 5 m/s com rajadas', 1.8, color='0.25')
    S.text(232, yb2 - 6.6, '(o apogeu conservador varia ~±15 m entre rodadas). Descida = velocidade vertical. Trilho a 5°.', 1.8, color='0.25')

    # ================= E: massas =================
    ye = yb2 - 13
    S.text(232, ye, 'E - MASSA: O QUE MUDA DA REV. 3 (coifa de peça única e MG996R)', 2.7, weight='bold')
    rows = [
        ('Coifa em 2 peças: casca 102 g + liberador 81 g (era 146 g)', '+36,7 g'),
        ('8 insertos e 8 parafusos M3 (casca e carga útil)', '+7,6 g'),
        ('Servo DS3235 65 g (era MG996R, 55 g)', '+10,0 g'),
        ('Disco, bielas, pinos e parafusos (era chifre e varetas)', '+5,0 g'),
        ('Total', '+59,3 g'),
    ]
    ye2 = S.table(232, ye - 3.5, [('Item', 136), ('Δ massa', 37)], rows, h=1.85, row_h=3.8)
    S.text(232, ye2 - 3.6, 'Sem motor 2,49 kg; lançamento 3,67 kg, CG 678 / 624 (fim da queima), CP 900: estabilidade 2,88 cal no', 1.85)
    S.text(232, ye2 - 7.0, 'lançamento e 3,58 no fim da queima; mín. em voo 1,95 cal. Apogeu -22 m (estrutura rev. 1.5: 1.047 m).', 1.85)
    S.save(pdf, png)


if __name__ == '__main__':
    from matplotlib.backends.backend_pdf import PdfPages
    with PdfPages('saida/f4.pdf') as pdf:
        folha4(pdf, 'saida/folha4.png')
