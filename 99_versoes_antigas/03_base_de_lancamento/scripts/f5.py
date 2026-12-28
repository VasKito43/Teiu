"""Folha 5 (so na versao com emenda): emenda do trilho em 2 barras de 2 m"""
import math
import base as B
from comum import *
def perfil(V, z=3):
    """secao simplificada do 40 x 40 canal 8, face do foguete para cima; centro em (0, 0)"""
    b, w, a, f = B.BOCA / 2, 9.0, 20 - B.ABA, 20 - B.FUNDO
    q = [(b, 20), (b, a), (w, a), (w, f + 2), (w - 2, f), (-w + 2, f), (-w, f + 2), (-w, a), (-b, a), (-b, 20), (-20, 20)]
    pts = []
    for k in range(4):
        c, s = [(1, 0), (0, 1), (-1, 0), (0, -1)][k]; pts += [(x * c - y * s, x * s + y * c) for x, y in q]
    V.poly(pts, fc=C_AL, hatch='//', lw=.5, z=z); V.circle(0, 0, 3.4, fc='white', lw=.4, z=z + .1)
def folha5(pdf, png):
    S = folha('Emenda do trilho', 'Duas barras de 2 m, chapas laterais e porcas T', 5, 'indicada')
    S.text(15, 287, 'BASE DE LANÇAMENTO DO TEIÚ - EMENDA DO TRILHO (2 x 2 m)', 4.0, weight='bold', va='top')
    # ---------- posicao no trilho 1:20
    s = 1 / 18; V = View(S, 24, 252, s); S.text(15, 276.5, 'ONDE FICA CADA COISA (1:18), trilho deitado, visto de lado', 2.6, weight='bold')
    for a, b in ((0, 2000), (2000, 4000)): V.rect(a, -20, b, 20, fc=C_AL, lw=.5, z=3)
    V.rect(340, -20 - 60, 460, 15, fc=C_ACO, lw=.4, z=4); V.rect(1335 - 40, -26, 1494 + 40, -20, fc='#d9822b', lw=.3, z=4); V.rect(1850, -16, 2150, 16, fc=C_ACO, lw=.4, z=4); V.line([2000, 2000], [-20, 20], lw=.8, zorder=6)
    S.text(V.X(400), V.Y(-95), 'dobradiça', 2.0, ha='center', va='top'); S.text(V.X(1415), V.Y(-45), 'faixa da garra', 2.0, ha='center', va='top'); S.text(V.X(2000), V.Y(-45), 'emenda', 2.0, ha='center', va='top', weight='bold')
    S.text(V.X(850), V.Y(-45), 'barra de baixo', 2.0, ha='center', va='top'); S.text(V.X(3000), V.Y(-45), 'barra de cima', 2.0, ha='center', va='top')
    S.dim_h(V.X(0), V.X(2000), V.Y(20), V.Y(20), V.Y(20) + 5, '2000'); S.dim_h(V.X(2000), V.X(4000), V.Y(20), V.Y(20), V.Y(20) + 5, '2000')
    # ---------- vista lateral 1:2
    V = View(S, 128, 196, .5); S.text(15, 230, 'EMENDA MONTADA, DE LADO (1:2)', 2.6, weight='bold')
    for sg in (1, -1):
        x1 = 200 * sg; V.poly([(0, -20), (x1, -20), (x1 + 4 * sg, -8), (x1 - 4 * sg, 6), (x1, 20), (0, 20)], fc=C_AL, lw=.5, z=3)
        for y in (B.BOCA / 2, -B.BOCA / 2): V.line([sg * 150, x1], [y, y], lw=.25, zorder=4)
    h = B.EM_H / 2; V.rect(-150, -h, 150, h, fc=C_ACO, lw=.5, z=5); V.line([0, 0], [h, 20], lw=.9, zorder=7); V.line([0, 0], [-20, -h], lw=.9, zorder=7); V.line([0, 0], [-h, h], lw=.5, ls=HID, zorder=7)
    for x in (-120, -30, 30, 120): V.circle(x, 0, 8, fc='#c3cad4', lw=.35, z=8); V.poly([(x + 7.5 * math.cos(math.radians(a)), 7.5 * math.sin(math.radians(a))) for a in range(0, 360, 60)], fc='#6b7482', lw=.4, z=9)
    S.text(V.X(-60), V.Y(22), 'face do foguete (canal livre)', 1.9, ha='center') 
    S.leader(V.X(0), V.Y(-18), V.X(16), V.Y(-46), 'junta: topos encostados,\nsem fresta', h=1.9); S.leader(V.X(-120), V.Y(0), V.X(-140), V.Y(-46), '4 x M8 x 16 + arruela\n+ porca T de cada lado', h=1.9); S.leader(V.X(136), V.Y(-8), V.X(128), V.Y(-46), 'item 15: chapa\n(2, uma de cada lado)', h=1.9)
    # ---------- chapa 1:2
    V = View(S, 128, 128, .5); S.text(15, 155, 'ITEM 15: CHAPA DA EMENDA (1:2), 2 peças, barra chata de aço 1.1/4" x 1/4" (31,75 x 6,35)', 2.6, weight='bold')
    V.rect(-150, -h, 150, h, fc=C_ACO, lw=.6, z=3); S.center(V.X(-156), V.Y(0), V.X(156), V.Y(0))
    for x in (-120, -30, 30, 120): furo(V, x, 0, 8.5)
    y0 = V.Y(-h)
    S.dim_h(V.X(-150), V.X(-120), y0, V.Y(0), y0 - 5, '30'); S.dim_h(V.X(-120), V.X(-30), V.Y(0), V.Y(0), y0 - 5, '90'); S.dim_h(V.X(-30), V.X(30), V.Y(0), V.Y(0), y0 - 5, '60'); S.dim_h(V.X(30), V.X(120), V.Y(0), V.Y(0), y0 - 5, '90'); S.dim_h(V.X(120), V.X(150), V.Y(0), y0, y0 - 5, '30'); S.dim_h(V.X(-150), V.X(150), y0, y0, y0 - 11, '300')
    S.dim_v(V.Y(-h), V.Y(h), V.X(-150), V.X(-150), V.X(-150) - 4, '31,75'); S.text(V.X(75), V.Y(h) + 1.5, '4 furos ø8,5 na linha de centro', 1.9, ha='center')
    # ---------- corte 1:1
    V = View(S, 340, 203, 1); S.text(272, 280, 'CORTE NO PARAFUSO (1:1), com o foguete passando', 2.6, weight='bold'); perfil(V)
    for sg in (1, -1):
        R = lambda a, y0, b, y1, **k: V.rect(min(sg * a, sg * b), y0, max(sg * a, sg * b), y1, **k)
        e = B.EM_E; R(20, -h, 20 + e, h, fc=C_ACO, lw=.5, z=4); R(20 + e, -8, 21.6 + e, 8, fc='#333', lw=.2, z=4); R(21.6 + e, -6.5, 26.9 + e, 6.5, fc='#6b7482', lw=.4, z=4)
        R(16.1, -3.9, 19.6, 3.9, fc='#77808f', lw=.35, z=4); R(10.8, -7.6, 16.1, 7.6, fc='#77808f', lw=.35, z=4); R(21.6 + e - 16, -4, 21.6 + e, 4, fc=C_ACO, lw=.35, z=5)
    # tubo e aletas a 45
    ax = 20 + B.FOLGA_TUBO + B.R_TUBO; an = [math.radians(a) for a in range(180, 361, 4)]
    V.poly([(38.5 * math.cos(a), ax + 38.5 * math.sin(a)) for a in an] + [(37.55 * math.cos(a), ax + 37.55 * math.sin(a)) for a in reversed(an)], fc='#f6e27a', lw=.4, z=5)
    k = math.sqrt(.5)
    for sg in (1, -1):
        a, b, t = 38.5, 88.0, B.ALETA_T / 2; V.poly([(sg * k * (r + o), ax - k * (r - o)) for r, o in ((a, t), (b, t), (b, -t), (a, -t))], fc='#e9b59f', lw=.4, z=5)
    b = BOT; topo = b['z1'] + 0; Vb = View(S, 340, 203 + 20, 1); Vb.poly([(8, .3), (8, 4.8), (0, 4), (-8, 4.8), (-8, .3), (-3.8, .3), (-3.8, -4.5), (-7, -4.5), (-7, -9.2), (7, -9.2), (7, -4.5), (3.8, -4.5), (3.8, .3)], fc='#f0b48c', lw=.4, z=6)
    c = (20 + B.EM_E, h); r = (c[0] + ax - c[1]) * k - 0; p = (k * r - k * B.ALETA_T / 2, ax - k * r - k * B.ALETA_T / 2)
    g_ = (r * 0 + ((ax - c[1]) - c[0]) * k - B.ALETA_T / 2); S.arrow(V.X(c[0]), V.Y(c[1]), V.X(c[0] + k * g_), V.Y(c[1] + k * g_)); S.leader(V.X(c[0] + k * g_ / 2), V.Y(c[1] + k * g_ / 2), V.X(47), V.Y(49), f'folga {f_(g_, 0)}', dot=False)
    S.text(V.X(0), V.Y(ax - 14), 'tubo do foguete', 2.0, ha='center'); S.leader(V.X(-50), V.Y(ax - 50), V.X(-58), V.Y(ax - 32), 'aleta', ha='right')
    S.leader(V.X(-13.5), V.Y(-5), V.X(-34), V.Y(-26), 'porca T', ha='right'); S.leader(V.X(-30.5), V.Y(-4), V.X(-42), V.Y(-14), 'M8 x 16', ha='right'); S.leader(V.X(23), V.Y(-12), V.X(34), V.Y(-26), 'item 15'); S.leader(V.X(6), V.Y(22), V.X(-40), V.Y(57), 'botão', ha='right') if False else None
    # ---------- notas
    notes(S, 15, 97, 'Como cortar e montar', ['Comprar as duas barras do mesmo lote, com corte de serra no esquadro. Encostar os topos: não pode passar luz.', 'Limar um chanfro de 0,5 mm nas quinas do canal da frente, só na junta, para o botão não enroscar.',
          'Pôr 2 porcas T em cada canal lateral, pela ponta da junta, nas duas barras (8 no total).', 'Deitar as duas barras com a face do foguete para baixo sobre uma régua reta de 1 m ou mais\n(régua de pedreiro ou mesa plana) e prender com dois grampos.', 'Colocar as duas chapas com os parafusos soltos, encostar os topos e apertar em cruz com ~12 N.m.',
          'Conferir: régua na face da frente sem balançar, degrau menor que 0,2 mm, e o botão reserva passando\nà mão pela junta sem prender. Se prender, soltar e alinhar de novo.', 'Marcar as barras (baixo, cima, frente) para montar sempre igual. No transporte, deixar as chapas\npresas na barra de baixo.'], h=2.05, lh=3.7)
    notes(S, 235, 140, 'O que muda em relação ao trilho inteiro', ['Entram 2 chapas, 8 M8 x 16 com arruela e 8 porcas T; a base pesa 1,2 kg a mais.', 'Todo o resto é igual: base em X, mastro, dobradiça, garra, escoras e defletor.', 'A emenda aguenta 3,6 vezes o maior esforço calculado antes de escorregar (56 N.m,\nsegurando o trilho só pela ponta com o foguete no meio).',
          'Se escorregar, a folga do canal deixa a ponta andar ~4 mm: por isso, reapertar\ne passar o botão reserva antes de cada voo.', 'Comprimento útil e velocidade de saída não mudam (26,4 m/s).'], h=2.05, lh=3.7)
    S.save(pdf, png, dpi=150)
