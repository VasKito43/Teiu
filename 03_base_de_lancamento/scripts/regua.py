"""Regua de angulo da garra, tamanho real, A4. Uso: python3 regua.py saida.pdf"""
import sys, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from garra3d import escala
fig = plt.figure(figsize=(210 / 25.4, 297 / 25.4)); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 210); ax.set_ylim(0, 297); ax.axis('off'); T = lambda x, y, s, h=8, **k: ax.text(x, y, s, fontsize=h, **k)
T(20, 280, 'Régua de ângulo da garra - base de lançamento do Teiú, rev. 1', 12, weight='bold')
T(20, 272, 'Imprimir em 100% (tamanho real, sem "ajustar à página"). Conferir a barra de 100 mm com uma régua antes de recortar.', 8)
ax.plot([20, 120], [262, 262], 'k', lw=.8); [ax.plot([x, x], [260, 264], 'k', lw=.6) for x in range(20, 121, 10)]; T(123, 261, '100 mm')
E = escala(); s85 = dict(E)[85.0]
for i, x0 in enumerate((25, 62)):
    X = (lambda u: x0 + 14 - u) if i == 0 else (lambda u: x0 + u); ha = 'right' if i == 0 else 'left'; bx = lambda u: X(u)
    y = lambda s: 96 + s - s85; lo, hi = min(s for a, s in E) - 6, max(s for a, s in E) + 6
    ax.add_patch(Rectangle((x0, y(lo)), 14, hi - lo, fc='none', ec='k', lw=.6))
    for a, s in E:
        c = a % 5 == 0; d = a % 1 == 0; w = 7 if c else (4.5 if d else 2.8); ax.plot([X(w), X(0)], [y(s)] * 2, c='#c0392b' if a == 85 else 'k', lw=.7 if c else .35)
        if c: T(X(w + .8), y(s), f'{a:.0f}°', 9, ha=ha, va='center', weight='bold', color='#c0392b' if a == 85 else 'k')
        elif d: T(X(w + .6), y(s), f'{a:.0f}', 5.5, ha=ha, va='center', color='.3')
    T(x0 + 7, y(hi) + 2, 'foguete à esquerda\n(ponta de cima aqui)' if i == 0 else 'foguete à direita\n(ponta de cima aqui)', 6.5, ha='center')
T(92, 215, 'Como colar', 11, weight='bold')
for i, t in enumerate(('Montar a base nivelada, com a garra no trilho.', 'Pôr o trilho a 85° pelo nível digital e apertar a garra (12 N.m).', 'Escolher a régua do lado do trilho que você olha: com o foguete à sua esquerda\nou à sua direita. As marcas ficam do lado da garra. Recortar.', 'Alinhar o traço vermelho de 85° com a borda de cima da chapa da garra e colar\nna lateral do trilho, encostada na quina de trás. Cobrir com fita transparente.', 'Conferir em mais um ângulo: correr a garra até 80° e medir com o nível.\nSe a escala ficar fora por mais de 0,5°, conferir a medida das escoras (1970 entre furos).')): T(92, 206 - i * 11, f'{i+1}. {t}', 7.5, va='top', linespacing=1.4)
fig.savefig(sys.argv[1]); fig.savefig(sys.argv[1].replace('.pdf', '.png'), dpi=110)
