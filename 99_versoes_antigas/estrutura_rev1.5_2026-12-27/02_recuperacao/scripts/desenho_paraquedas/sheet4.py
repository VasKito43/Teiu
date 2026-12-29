import math
from common import *
from cores import C

STRIP1 = dict(fc='#ffc9bb', ec='#a3321a')
STRIP2 = dict(fc='#ffb3a1', ec='#a3321a')
TAPE = '#1f4e9c'

# gomo hemisferico equivalente (12 gomos)
So_h = 2.625
r_h = math.sqrt(So_h / (2 * math.pi)) * 1000          # 646 mm
N_g = 12
s0_h = r_h * math.asin(100.0 / r_h)                   # furo de topo de 200 mm
L_h = math.pi * r_h / 2


def gore_w(d):
    """largura acabada do gomo a d mm da borda do furo de topo"""
    return 2 * math.pi / N_g * r_h * math.sin((s0_h + d) / r_h)


def cross(S, cx, cy, W, k, tapes=True, numbers=True):
    """cruciforme visto de cima; W = lado do quadrado (mm), k = escala"""
    L = 3 * W
    a, b = L / 2 * k, W / 2 * k
    S.rect(cx - a, cy - b, cx + a, cy + b, **STRIP1, lw=0.6, z=2)
    S.rect(cx - b, cy - a, cx + b, cy + a, **STRIP2, lw=0.6, z=3)
    S.rect(cx - b, cy - b, cx + b, cy + b, fc='none', ec='#a3321a', lw=0.4, hatch='xx', z=4)
    S.rect(cx - a, cy - b, cx + a, cy + b, fc='none', ec='#a3321a', lw=0.6, z=4)
    if tapes:
        for s in (1, -1):
            S.line([cx - a, cx + a], [cy + s * b, cy + s * b], lw=1.6, c=TAPE, zorder=5)
            S.line([cx + s * b, cx + s * b], [cy - a, cy + a], lw=1.6, c=TAPE, zorder=5)
    pts = [(cx + a, cy + b), (cx + a, cy - b), (cx + b, cy - a), (cx - b, cy - a),
           (cx - a, cy - b), (cx - a, cy + b), (cx - b, cy + a), (cx + b, cy + a)]
    for i, (x, y) in enumerate(pts):
        S.circle(x, y, 1.0, fc='k', lw=0, z=6)
        if numbers:
            dx = 3.2 if x > cx else -3.2
            dy = 3.2 if y > cy else -3.2
            if abs(x - cx) > abs(y - cy):
                dy *= 0.9
            S.text(x + dx, y + dy, str(i + 1), 1.9, ha='center', va='center', color='#a3321a')
    return a, b


def make(pdf, png):
    S = Sheet('Paraquedas', 'Moldes do principal, do drogue e do gomo hemisférico', 5, 5, '1:25 e indicadas')
    S.text(20, 282, 'PARAQUEDAS CRUCIFORMES E MOLDE DO GOMO HEMISFÉRICO', 3.2, weight='bold')

    # ---------------- A: principal montado 1:20 ----------------
    S.text(20, 274, 'A - PRINCIPAL CRUCIFORME (1:25)', 2.7, weight='bold')
    cx, cy, k = 62, 222, 1 / 25
    a, b = cross(S, cx, cy, 700, k)
    S.dim_h(cx - a, cx + a, cy + b, cy + b, cy + a + 3, '2.100 (L = 3 W)', h=2.0)
    S.dim_v(cy - b, cy + b, cx + a, cx + a, cx + a + 4, '700', h=2.0, left=False)
    S.text(cx + a + 1.5, cy - b - 6, 'W = 700', 1.9, color='0.3')
    for i, t in enumerate(['quadrado central em camada dupla (xx)', 'fitas de 12 mm em azul, de ponta a ponta',
                           '1 a 8: pontos das linhas', 'área de tecido 5 W² = 2,45 m²; massa 220 g']):
        S.text(20, cy - a - 6 - i * 3.8, t, 1.95)

    # ---------------- B: tira (corte) 1:20 ----------------
    S.text(142, 274, 'B - TIRA, CORTAR 2 (1:20)', 2.7, weight='bold')
    x0, y0, k2 = 145, 228, 1 / 20
    S.rect(x0, y0, x0 + 2140 * k2, y0 + 740 * k2, **STRIP1, lw=0.6)
    S.rect(x0 + 20 * k2, y0 + 20 * k2, x0 + 2120 * k2, y0 + 720 * k2, fc='none', ec='k', lw=0.4, ls=(0, (3, 1.5)))
    S.dim_h(x0, x0 + 2140 * k2, y0 + 37, y0 + 37, y0 + 41, '2.140 de corte (2.100 acabado)', h=2.0)
    S.dim_v(y0, y0 + 37, x0 + 107, x0 + 107, x0 + 111, '740', h=2.0, left=False)
    S.text(x0, y0 - 4.5, 'tracejado = linha da bainha dupla de 10 mm (20 mm de tecido por borda)', 1.9)
    S.text(x0, y0 - 8.4, 'fio do tecido paralelo ao comprimento da tira', 1.9)

    # ---------------- D: linhas (esquema) ----------------
    S.text(142, 212, 'D - LINHAS E CONFLUÊNCIA (SEM ESCALA)', 2.7, weight='bold')
    dx0, dy0 = 186, 202
    S.poly([(dx0 + 32 * math.cos(t), dy0 - 6 + 9 * math.sin(t)) for t in [i * math.pi / 30 for i in range(31)]],
           fc=C['main']['fc'], ec='#a3321a', lw=0.7)
    conf = (dx0, 172)
    for xx in (-32, -18, -6, 6, 18, 32):
        S.line([dx0 + xx, conf[0]], [dy0 - 6, conf[1]], lw=0.35, c='#a3321a')
    S.ax.add_patch(Arc((conf[0], conf[1] - 2.2), 2.6, 4.4, lw=1.0, color='0.25'))
    S.rect(conf[0] - 1.6, conf[1] - 9.5, conf[0] + 1.6, conf[1] - 4.4, **C['aco'], lw=0.3)
    S.line([conf[0], conf[0]], [conf[1] - 9.5, conf[1] - 13], lw=2.0, c='#5b3c99')
    S.leader(dx0 + 24, 188, 226, 195, '8 linhas de 2.100 mm (1,0 L)', 1.9)
    S.text(226.8, 191.3, 'náilon trançado 2 mm, 100 kgf', 1.9, va='center')
    S.leader(conf[0] + 1.3, conf[1] - 2, 226, 179, 'elo rápido 4 mm', 1.9)
    S.leader(conf[0] + 1.6, conf[1] - 7, 226, 173, 'destorcedor', 1.9)
    S.leader(conf[0], conf[1] - 12, 226, 167, 'ao cordão (laçada B)', 1.9)

    # ---------------- C: ponta do braco 1:2 ----------------
    S.text(282, 274, 'C - PONTA DO BRAÇO (1:2)', 2.7, weight='bold')
    V = View(S, 285, 250, 0.5)
    V.rect(0, -100, 100, 0, **STRIP1, lw=0.6)
    V.poly([(0, 0), (60, 0), (0, -60)], fc='#ff9e88', ec='#a3321a', lw=0.5, hatch='..')
    V.line([10, 100], [-10, -10], lw=0.4, ls=(0, (2, 1)))
    V.line([10, 10], [-10, -100], lw=0.4, ls=(0, (2, 1)))
    V.rect(0, -100, 12, 0, fc='#c7d6f2', ec=TAPE, lw=0.6)
    zz = []
    for i in range(21):
        zz.append((3 if i % 2 else 9, -100 + i * 5))
    V.line([p[0] for p in zz], [p[1] for p in zz], lw=0.3, c='k')
    V.poly([(0, 0), (0, 22), (3, 28), (9, 28), (12, 22), (12, 0)], fc='none', ec=TAPE, lw=1.0)
    V.line([6, 6], [30, 40], lw=0.8, c='0.2')
    V.circle(6, 27, 3.2, fc='none', ec='0.2', lw=0.6)
    lx = V.X(100) + 4
    S.leader(V.X(6), V.Y(37), lx, V.Y(37), 'linha: lais de guia + meia-volta', 1.9)
    S.leader(V.X(10), V.Y(24), lx, V.Y(25), 'laçada da fita: 25 mm, 3 travetes', 1.9)
    S.leader(V.X(20), V.Y(-18), lx, V.Y(12), 'reforço triangular 60 mm (tecido duplo)', 1.9)
    S.leader(V.X(6), V.Y(-70), lx, V.Y(-20), 'fita de náilon 12 mm em zigue-zague', 1.9)
    S.leader(V.X(80), V.Y(-10), lx, V.Y(-40), 'bainha dupla de 10 mm', 1.9)
    S.leader(V.X(70), V.Y(-75), lx, V.Y(-60), 'ripstop 40 a 45 g/m²', 1.9)
    S.dim_h(V.X(0), V.X(12), V.Y(-100), V.Y(-100), V.Y(-108), '12', h=1.9, above=False)
    S.dim_h(V.X(0), V.X(60), V.Y(0), V.Y(0), V.Y(-118), '60', h=1.9, above=False)
    S.text(V.X(0), V.Y(-132), 'borda comprida da tira à esquerda; ponta do braço em cima', 1.85, color='0.3')

    # ---------------- E: drogue 1:5 ----------------
    S.text(20, 154, 'E - DROGUE CRUCIFORME (1:10)', 2.7, weight='bold')
    ex, ey, k5 = 48, 120, 1 / 10
    a, b = cross(S, ex, ey, 160, k5, numbers=False)
    S.dim_h(ex - a, ex + a, ey - b, ey - b, ey - a - 4, '480', h=2.0, above=False)
    S.dim_v(ey - b, ey + b, ex + a, ex + a, ex + a + 4, '160', h=2.0, left=False)
    for i, t in enumerate(['2 tiras de 520 x 200 de corte', 'mesma bainha, fitas e reforços',
                           '8 linhas de 480 mm; massa 27 g']):
        S.text(ex + 34, ey + a - 3 - i * 3.9, t, 1.9)

    # ---------------- F: gomo hemisferico 1:5 ----------------
    S.text(128, 154, 'F - GOMO DO HEMISFÉRICO, ALTERNATIVA (1:5, CORTAR 12)', 2.7, weight='bold')
    gx0, gy0, k5 = 128, 112, 1 / 5
    Lnet = L_h - s0_h
    ds = [i * Lnet / 60 for i in range(61)]
    up = [(gx0 + d * k5, gy0 + gore_w(d) / 2 * k5) for d in ds]
    dn = [(gx0 + d * k5, gy0 - gore_w(d) / 2 * k5) for d in reversed(ds)]
    S.poly(up + dn, fc='#ffe0d6', ec='#a3321a', lw=0.7)
    upc = [(gx0 - 10 * k5 + d * k5, gy0 + (gore_w(d) / 2 + 10) * k5) for d in ds]
    dnc = [(gx0 - 10 * k5 + d * k5, gy0 - (gore_w(d) / 2 + 10) * k5) for d in reversed(ds)]
    xe = gx0 + (Lnet + 20) * k5
    S.poly([(upc[0][0], upc[0][1])] + upc[1:] + [(xe, upc[-1][1]), (xe, dnc[0][1])] + dnc,
           fc='none', ec='k', lw=0.4, ls=(0, (3, 1.5)))
    S.center(gx0 - 6, gy0, xe + 5, gy0)
    S.dim_h(gx0, gx0 + Lnet * k5, gy0 - gore_w(Lnet) / 2 * k5, gy0 - gore_w(Lnet) / 2 * k5, gy0 - 42,
            f'{Lnet:.0f} acabado, da borda do furo de topo até a boca', h=2.0, above=False)
    S.dim_v(gy0 - gore_w(Lnet) / 2 * k5, gy0 + gore_w(Lnet) / 2 * k5, gx0 + Lnet * k5, gx0 + Lnet * k5,
            xe + 4, f'{gore_w(Lnet):.0f}', h=2.0, left=False)
    S.leader(gx0 + 2, gy0 + 4, gx0 + 4, gy0 + 24, f'topo: {gore_w(0):.0f} (furo Ø200)', 1.9)
    for d in range(100, 901, 100):
        x = gx0 + d * k5
        S.line([x, x], [gy0 - gore_w(d) / 2 * k5, gy0 + gore_w(d) / 2 * k5], lw=0.25, c='0.4')
    S.text(gx0, gy0 - 53, 'tracejado = corte: +10 mm de costura nos lados e no topo, +20 mm de bainha na boca', 1.9)

    cols = [('d (mm)', 16), ('larg. acabada', 31), ('larg. de corte', 31)]
    rows = []
    for d in list(range(0, 901, 100)) + [round(Lnet)]:
        w = gore_w(min(d, Lnet))
        rows.append((f'{d}', f'{w:.0f}', f'{w + 20:.0f}'))
    yb = S.table(330, 150, cols, rows, h=1.9, row_h=3.6)
    for i, t in enumerate(['d: distância ao longo do eixo do gomo,', 'medida a partir da borda do furo de topo.',
                           f'Raio do hemisfério {r_h:.0f} mm; área 2,62 m².', 'Drogue hemisférico: multiplicar tudo',
                           'por 0,229 (raio 148 mm, furo Ø46).']):
        S.text(330, yb - 4 - i * 3.6, t, 1.85)
    notas = [
        'NOTAS',
        '1. Tecido: ripstop de náilon calandrado de 40 a 45 g/m², baixa porosidade; cortar com faca quente para não desfiar.',
        '2. Linha de poliéster, ponto zigue-zague; fazer a bainha dupla de 10 mm em todas as bordas antes de juntar as tiras.',
        '3. Juntar as tiras costurando o contorno do quadrado central e as duas diagonais dele.',
        '4. Fitas de 12 mm sobre as bordas compridas, de ponta a ponta, com laçada de 25 mm em cada ponta (8 laçadas).',
        '5. Linhas do mesmo comprimento (±10 mm), medidas esticadas; pontas derretidas para não desfiar.',
        '6. Prova: pendurar 50 kg na confluência com o paraquedas preso pelas 8 laçadas, por 10 s, sem abrir costura.',
    ]
    for i, t in enumerate(notas):
        S.text(15, 52 - i * 4.4, t, 2.05 if i else 2.4, weight='bold' if i == 0 else 'normal')
    S.save(pdf, png)
