"""Como mudar o angulo do trilho: vista das posicoes, regua da garra, passo a passo"""
import math
import base as B
from comum import *
from garra3d import montagem, escala, giro, direcao
from rend import render
VM, RX = '#db4533', '#855cbd'
def base_lado(V, el, cheio=True):
    k = dict(alpha=1 if cheio else .35); ga = B.garra(el); p = B.P(el, ga, B.D_ALTO); q = (B.XB, B.Z_BAIXO); L = math.hypot(q[0] - p[0], q[1] - p[1]); ux, uz = (q[0] - p[0]) / L, (q[1] - p[1]) / L
    zz = 6 if cheio else 3
    V.poly([(p[0] - 15 * ux - 15 * uz, p[1] - 15 * uz + 15 * ux), (q[0] + 15 * ux - 15 * uz, q[1] + 15 * uz + 15 * ux), (q[0] + 15 * ux + 15 * uz, q[1] + 15 * uz - 15 * ux), (p[0] - 15 * ux + 15 * uz, p[1] - 15 * uz - 15 * ux)], fc=C_TB2, lw=.4, z=zz, **k)
    V.poly([B.P(el, s, d) for s, d in ((0, 0), (4000, 0), (4000, 40), (0, 40))], fc=C_AL, lw=.45, z=zz + .2, **k)
    V.poly([B.P(el, s, d) for s, d in ((ga - 40, 0), (ga + 40, 0), (ga + 40, -45), (ga - 40, -45))], fc=VM, lw=.4, z=zz + .4, **k)
def tira(S, x, y, el, s0=1300, s1=1560, k=.5):
    """trilho em pe visto de lado, com a garra e a regua; X = -d"""
    V = View(S, x, y - k * s0, k); ga = B.garra(el); v = direcao(el); n = math.hypot(v.x, v.y); ux, uy = v.z, v.y
    V.rect(-40, s0, 0, s1, fc=C_AL, lw=.5, z=2); V.line([-24, -24], [s0, s1], lw=.25); V.line([-16, -16], [s0, s1], lw=.25)
    V.rect(-14.5, 1369, -.5, 1541, fc='#fff8dc', lw=.3, z=3)
    for a, s in escala():
        i = a % 5 == 0; V.line([-.5, -8.5 if i else (-5.5 if a % 1 == 0 else -3.5)], [s, s], lw=.4 if i else .25, zorder=4)
        if i: S.text(V.X(-9), V.Y(s), f'{a:.0f}', 1.35, ha='right', va='center', zorder=5)
    V.rect(0, ga - 40, 6, ga + 40, fc='#5c8cc7', lw=.5, z=5); V.rect(6, ga - 20, 10.76, ga + 20, fc='#ec9e40', lw=.4, z=5); V.rect(10.76, ga - 20, 56.8, ga + 20, fc='#ec9e40', lw=.4, z=5)
    for y_ in (25, -25): V.rect(6, ga + y_ - 8, 7.6, ga + y_ + 8, fc='#444', lw=.2, z=6); V.rect(7.6, ga + y_ - 7, 13, ga + y_ + 7, fc=VM, lw=.35, z=6)
    p = (42, ga); w = lambda t, l: (p[0] + t * ux - l * uy, p[1] + t * uy + l * ux); V.poly([w(-15, -15), w(38, -15), w(38, 15), w(-15, 15)], fc=C_TB2, lw=.45, z=6); V.circle(*p, 7, fc=RX, lw=.35, z=7)
    V.line([-46, 10], [ga + 40, ga + 40], lw=.7, c=VM, zorder=8)
    S.text(V.X(-20), V.Y(s1) + 7, f'{el}°', 3.4, ha='center', weight='bold'); S.text(V.X(-20), V.Y(s1) + 2.6, f'garra a {ga:.0f}', 2.0, ha='center')
    return V
def angulo(pdf, png):
    S = folha('Ajuste do ângulo', 'Correr a garra no trilho muda a inclinação', F_ANG, 'indicada')
    S.text(15, 287, 'BASE DE LANÇAMENTO DO TEIÚ - COMO MUDAR O ÂNGULO', 4.0, weight='bold', va='top')
    # ---------- base de lado, tres posicoes
    V = View(S, 46, 72, 1 / 24); S.text(15, 276.5, 'A ESCORA TEM TAMANHO FIXO (1:24)', 2.6, weight='bold')
    V.line([-800, 1500], [0, 0], lw=.8, c='#6d7a4c')
    for sx in (1, -1): V.rect(min(sx * 21, sx * 739), B.Z_PE, max(sx * 21, sx * 739), B.Z_PE_T, fc=C_TB, lw=.4, z=3); V.rect(sx * 680 - 11, 0, sx * 680 + 11, B.Z_PE, fc=C_ACO, lw=.25, z=2.5)
    V.rect(-125, B.Z_PE_T, 125, B.Z_CH, fc=C_ACO, lw=.4, z=4); V.rect(-20, B.Z_CH, 20, B.Z_PIV + 25, fc=C_TB, lw=.5, z=4); V.poly(perfil_defletor(), fc=C_DEF, lw=.35, z=4)
    for el in (70, 90): base_lado(V, el, False)
    base_lado(V, 85); V.circle(0, B.Z_PIV, 16, fc='white', lw=.5, z=9)
    for el, dx in ((90, -5), (85, 5), (70, 5)): p = B.P(el, 4000, 20); S.text(V.X(p[0]) + (dx if el != 90 else -3), V.Y(p[1]) + 2.5, f'{el}°', 2.8, ha='center', weight='bold')
    S.leader(V.X(0), V.Y(B.Z_PIV), 20, 128, 'dobradiça\n(gira)', ha='left') if False else S.leader(V.X(0), V.Y(B.Z_PIV), 33, 122, 'dobradiça\n(gira)', ha='right')
    p = B.P(85, B.garra(85), -30); S.leader(V.X(p[0]), V.Y(p[1]), 85, 172, 'garra (corre\nno trilho)'); S.leader(V.X(B.XB), V.Y(B.Z_BAIXO), 92, 92, 'pé da escora\n(não sai do lugar)')
    S.text(15, 62, 'Garra mais PERTO da dobradiça: trilho mais em pé.\nGarra mais LONGE da dobradiça: trilho mais deitado.', 2.5, va='top', linespacing=1.45, weight='bold')
    S.text(15, 49, 'Perto de 85°, cada 7 mm de garra mudam 1°.', 2.3, va='top')
    # ---------- regua
    S.text(128, 276.5, 'RÉGUA NO LADO DO TRILHO (1:2,4)', 2.6, weight='bold')
    for i, el in enumerate((90, 85, 75)): V = tira(S, 148 + i * 53, 138, el, k=1 / 2.4)
    S.text(128, 127, 'Linha vermelha: a borda de cima da garra aponta o ângulo na régua.', 2.1, va='top')
    S.table(128, 118, [('Trilho', 15), ('Garra a (mm)', 24), ('A partir de 85°', 30), ('Uso', 32)], [(f'{e}°', f'{B.garra(e):.0f}', '0' if e == 85 else f'{abs(B.garra(e)-B.garra(85)):.0f} mm para ' + ('cima' if e < 85 else 'baixo'), u) for e, u in ((90, 'vertical'), (85, 'voo de teste'), (80, 'nominal da LASC'), (75, 'limite normal'), (70, 'mínimo da LASC'))], h=2.0, row_h=4.6)
    S.text(128, 86.5, 'Garra: do centro da chapa até a ponta de baixo do trilho.', 1.95, va='top')
    notes(S, 128, 74, 'Primeira vez: colar a régua', ['Imprimir regua_angulo_garra.pdf em tamanho real (100%).', 'Pôr o trilho a 85° pelo nível digital e apertar a garra.', 'Colar a régua no lado do trilho, com o 85 na borda\nde cima da garra. Proteger com fita transparente.'], h=2.05, lh=3.7)
    # ---------- passo a passo
    W, H, x0, y0, L = 1500, 1150, 284, 190, 112
    a, pr = render(montagem(85, 0, -95, 125, 95), (.62, .55, 1), (0, 6, 20), 285, W, H, lw=2.2); k = imagem(S, a, x0, y0, L); Q = lambda p: (x0 + pr(p)[0] * k, y0 + (H - pr(p)[1]) * k)
    S.text(284, 276.5, 'O QUE SOLTAR', 2.6, weight='bold')
    q = Q((0, 25, 13)); S.leader(q[0], q[1], 312, 262, 'VERMELHO (2):\nmuda o ângulo', ha='right', h=2.1); g = math.radians(giro(85)); q = Q((-(40 - 14 * math.cos(g)), -14 * math.sin(g), 42)); S.leader(q[0], q[1], 322, 194, 'ROXO (2):\ndeita o trilho', h=2.1)
    A0, A1 = Q((48, 52, 6)), Q((48, 104, 6)); S.arrow(A0[0], A0[1], A1[0], A1[1], lw=1.6, ms=3.4); S.text(A1[0] + 3, (A0[1] + A1[1]) / 2, 'a garra corre\nno canal', 2.0, va='center')
    y = notes(S, 284, 178, 'Para mudar o ângulo (sem foguete no trilho)', ['Uma pessoa segura o trilho. A outra tira os 2 M8 x 50\ndas borboletas (roxo). As escoras soltam da garra.', 'Deitar o trilho no cavalete. A garra fica por baixo, a\n~1 m do chão.', 'Afrouxar os 2 M8 x 16 (vermelho) meia volta, com\nchave 13. Não precisa tirar.',
              'Correr a garra até o ângulo desejado na régua e\napertar os 2 com 12 N.m.', 'Levantar o trilho e prender as escoras de novo com\nos M8 x 50 e as borboletas.', 'Conferir com o nível digital encostado no trilho. Se\nfaltar 1°, repetir correndo a garra ~7 mm.'], h=2.05, lh=3.75)
    y = notes(S, 284, y - 5, 'Cuidados', ['Só para carregar o foguete: soltar apenas o roxo. A\ngarra fica no lugar e o ângulo volta igual.', 'Não afrouxar o vermelho com o trilho em pé: perto de\n85° ele pode cair para qualquer lado.', 'Acertar o ângulo antes de instalar o ignitor.'], h=2.05, lh=3.75)
    S.save(pdf, png, dpi=150)
folha7 = angulo
