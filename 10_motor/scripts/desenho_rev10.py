"""Desenho do motor Teiu rev. 10, folha A3 unica, no formato da rev. 9. Uso: python desenho_rev10.py saida.pdf [previa.png]
Todas as medidas vem de geom10.py. Coordenadas da folha em mm."""
import sys
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, Rectangle, Wedge, Arc
import geom10 as G

AZ, VM, PT = '#1f35e0', '#d62020', 'black'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'hatch.linewidth': 0.35, 'pdf.fonttype': 42})
fig = plt.figure(figsize=(420 / 25.4, 297 / 25.4))
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 420); ax.set_ylim(0, 297); ax.axis('off')
MM = 72 / 25.4


def n(v, c=1):
    s = f'{v:.{c}f}'.replace('.', ',')
    return s.rstrip('0').rstrip(',') if ',' in s else s


def txt(x, y, s, h=1.9, c=AZ, **k):
    k.setdefault('va', 'center'); ax.text(x, y, s, fontsize=h * MM / 0.73, color=c, zorder=9, linespacing=1.35, **k)


def lin(p, c=PT, lw=0.9, ls='-', z=4):
    p = np.array(p); ax.plot(p[:, 0], p[:, 1], color=c, lw=lw, ls=ls, zorder=z, solid_joinstyle='miter', solid_capstyle='butt')


def seta(x, y, dx, dy, c=AZ, L=1.7):
    d = np.hypot(dx, dy); u = np.array([dx, dy]) / d; v = np.array([-u[1], u[0]]); p = np.array([x, y])
    ax.add_patch(Polygon([p, p - L * u + 0.3 * v, p - L * u - 0.3 * v], closed=True, fc=c, ec=c, lw=0.2, zorder=8))


def cota_h(x1, x2, y, s, de1=None, de2=None, c=AZ, h=1.9, fora=None, dy=1.5):
    for x, d in ((x1, de1), (x2, de2)):
        if d is not None: lin([(x, d), (x, y + (0.8 if y > d else -0.8))], c, 0.45, z=5)
    if fora is None and abs(x2 - x1) > 5:
        lin([(x1, y), (x2, y)], c, 0.5); seta(x1, y, -1, 0, c); seta(x2, y, 1, 0, c); txt((x1 + x2) / 2, y + dy, s, h, c, ha='center')
    else:
        lin([(x1 - 4, y), (x2 + 4, y)], c, 0.5); seta(x1, y, 1, 0, c); seta(x2, y, -1, 0, c)
        if fora == 'e': txt(x1 - 4.6, y, s, h, c, ha='right')
        elif fora == 'd' : txt(x2 + 4.6, y, s, h, c, ha='left')
        else: txt((x1 + x2) / 2, y + dy, s, h, c, ha='center')


def cota_v(y1, y2, x, s, de1=None, de2=None, c=AZ, h=1.9, lado=-1):
    for y, d in ((y1, de1), (y2, de2)):
        if d is not None: lin([(d, y), (x + (0.8 if x > d else -0.8), y)], c, 0.45, z=5)
    lin([(x, y1), (x, y2)], c, 0.5); seta(x, y1, 0, -1, c); seta(x, y2, 0, 1, c)
    txt(x + lado * 1.5, (y1 + y2) / 2, s, h, c, ha='center', rotation=90)


def chama(x, y, xt, yt, s, c=AZ, h=1.9, ha=None, ponto=False):
    lin([(xt, yt), (x, y)], c, 0.5, z=7)
    if ponto: ax.add_patch(Circle((x, y), 0.4, fc=c, ec=c, zorder=8))
    else: seta(x, y, x - xt, y - yt, c)
    ha = ha or ('left' if xt >= x else 'right'); txt(xt + (0.8 if ha == 'left' else -0.8), yt, s, h, c, ha=ha)


def dentes(p):                   # troca o trecho reto da rosca por filetes
    o = []
    for (x1, r1), (x2, r2) in zip(p, p[1:] + p[:1]):
        o.append((x1, r1))
        if abs(r1 - G.ROSCA / 2) < 1e-6 and abs(r2 - r1) < 1e-6 and abs(x2 - x1) > 5:
            k = int(abs(x2 - x1) / G.PASSO); s = np.sign(x2 - x1); prof = 0.85
            for i in range(k): o += [(x1 + s * (i + .5) * G.PASSO, r1 - prof), (x1 + s * (i + 1) * G.PASSO, r1)]
    return o


HX = {'al': ('white', '////'), 'al2': ('white', '\\\\\\\\'), 'graf': ('#d9d9d9', 'xxxxx'), 'knsb': ('#ffe3e0', 'xxx'), 'papel': ('#ead9b0', None), 'oring': ('black', None), 'liso': ('white', None)}


def corte(poly, x0, y0, e, mat='al', dois=True, inv=False, ec=PT, lw=0.9, hec=None):
    fc, h = HX[mat]
    for s in ((1, -1) if dois else (1,)):
        q = [(x0 + (-x if inv else x) * e, y0 + s * r * e) for x, r in poly]
        ax.add_patch(Polygon(q, closed=True, fc=fc, ec=hec or '#444444', hatch=h, lw=0, zorder=2))
        ax.add_patch(Polygon(q, closed=True, fc='none', ec=ec, lw=lw, zorder=4, joinstyle='miter'))


def eixo(x1, x2, y): lin([(x1, y), (x2, y)], PT, 0.5, (0, (9, 2, 1.5, 2)), 6)


def quadro(x, y, w, h, c='#9a9a9a', lw=0.9): ax.add_patch(Rectangle((x, y), w, h, fc='none', ec=c, lw=lw, zorder=1))


def circ(x, y, d, **k): ax.add_patch(Circle((x, y), d / 2, **{**dict(fc='none', ec=PT, lw=0.9, zorder=4), **k}))


def cruz(x, y, r): eixo(x - r, x + r, y); lin([(x, y - r), (x, y + r)], PT, 0.5, (0, (9, 2, 1.5, 2)), 6)


def triang(x, y, k):
    ax.add_patch(Polygon([(x - 2.3, y - 1.5), (x + 2.3, y - 1.5), (x, y + 2.4)], closed=True, fc='white', ec=VM, lw=0.8, zorder=8)); txt(x, y - 0.35, str(k), 1.5, VM, ha='center')


R_FURO = 23.2                    # raio dos 2 furos da chave de pino
# ======================================================================= TUBEIRA
quadro(6, 193, 290, 99); txt(75, 198, 'TUBEIRA', 3.2, ha='center')
T = G.tubeira(); y0 = 246; x0 = 20
ext = [p for p in T[1:T.index((G.L_TUB, G.D_SAI_EXT / 2)) + 1]]
for s in (1, -1): lin([(x0 + x, y0 + s * r) for x, r in ext], lw=1.0)
lin([(x0, y0 - 20), (x0, y0 + 20)])
for i, (x, r) in enumerate(ext):
    if i and ext[i - 1][0] == x: r = max(r, ext[i - 1][1])
    lin([(x0 + x, y0 - r), (x0 + x, y0 + r)], lw=0.6)
for k in range(int((G.INS - G.L_ALIV - 1) / G.PASSO)): lin([(x0 + 1.2 + k * G.PASSO, y0 - 22.9), (x0 + 2.0 + k * G.PASSO, y0 + 22.9)], '#777777', 0.35)
eixo(x0 - 5, x0 + G.L_TUB + 5, y0)
cota_h(x0, x0 + G.L_TUB, y0 + 40, n(G.L_TUB), y0 + 21, y0 + 18.5)
cota_h(x0, x0 + G.INS, y0 + 31.5, n(G.INS) + ' (no cano)', y0 + 23, y0 + 28, h=1.7)
cota_h(x0 + G.INS, x0 + G.INS + G.FL, y0 + 35.5, n(G.FL), None, None, fora='d')
chama(x0 + 0.5, y0 - 22.4, x0 - 6, y0 - 31, 'chanfro 1 × 45°', ha='left')
chama(x0 + G.INS - 5.2, y0 - 20.9, x0 + 19, y0 - 38, 'canal do anel O, junto do flange', ha='left')
for xx in (x0 - 8, x0 + G.L_TUB + 8): txt(xx, y0 + 4.2, 'A', 2.6); seta(xx + .3, y0 + 2.6, 0, 1); lin([(xx + .3, y0), (xx + .3, y0 + 1.4)], AZ, 0.6)
cx = 134; cruz(cx, y0, 31)
circ(cx, y0, G.D_FL, lw=1.0); circ(cx, y0, G.D_SAI_EXT); circ(cx, y0, G.D_SAI)
circ(cx, y0, G.D_JUN_SAI, fc='#d9d9d9', hatch='xxxxx', ec='#444444', zorder=2); circ(cx, y0, G.D_JUN_SAI); circ(cx, y0, G.DT, fc='white', zorder=3); circ(cx, y0, G.DT)
for s in (1, -1): circ(cx, y0 + s * R_FURO, 5)
a = np.radians(35); chama(cx + 27.5 * np.cos(a), y0 + 27.5 * np.sin(a), cx + 27, y0 + 20.5, 'ø ' + n(G.D_FL))
chama(cx + 1.8, y0 + R_FURO + 1.8, cx + 5, y0 + 39, '2 furos ø 5 × 3,5 no ø ' + n(2 * R_FURO) + '\n(chave de pino)', h=1.7)
a = np.radians(215); chama(cx + 18 * np.cos(a), y0 + 18 * np.sin(a), cx - 22, y0 - 24.5, 'ø ' + n(G.D_SAI_EXT))
a = np.radians(-38); chama(cx + 12.75 * np.cos(a), y0 + 12.75 * np.sin(a), cx + 23, y0 - 22, 'ø ' + n(G.D_SAI) + ' ±0,1')
a = np.radians(-60); chama(cx + 8.5 * np.cos(a), y0 + 8.5 * np.sin(a), cx + 15, y0 - 29, 'ø 17,0 (junta)')
txt(cx, y0 - 35, 'saída', 1.8, PT, ha='center')
# corte A-A
x0 = 196; corte(dentes(T), x0, y0, 1); corte(G.inserto(), x0, y0, 1, 'graf'); eixo(x0 - 6, x0 + G.L_TUB + 8, y0)
for z, r in ((0, 20), (G.Z_I1, 12), (G.Z_T1, 5), (G.Z_T2, 5), (G.Z_I2, 8.5), (G.L_TUB, G.D_SAI / 2)): lin([(x0 + z, y0 - r), (x0 + z, y0 + r)], lw=0.5)
xf = x0 + G.INS
cota_v(y0 - 20, y0 + 20, x0 - 6, 'ø ' + n(G.D_ENT), x0, x0)
cota_v(y0 - 12.75, y0 + 12.75, x0 + G.L_TUB + 6, 'ø 25,50', x0 + G.L_TUB, x0 + G.L_TUB, lado=1)
cota_h(x0, x0 + G.Z_I1, y0 + 4.2, n(G.Z_I1), None, None, h=1.7)
cota_h(x0, x0 + G.Z_I2, y0 - 1.6, n(G.Z_I2), None, None, h=1.7, dy=-1.5)
yb = y0 - 23.2
cota_h(xf - G.G_INI, xf, yb - 5, n(G.G_INI), yb, yb - 4.5, fora='d', h=1.7)
cota_h(xf - G.G_FIM, xf - G.G_INI, yb - 5, '4 +0,1', yb, None, fora='e', h=1.7)
cota_h(xf - G.L_COLAR, xf, yb - 9.5, n(G.L_COLAR), yb + .6, yb - 9, h=1.7)
cota_h(xf - G.L_ALIV, xf, yb - 13.5, n(G.L_ALIV), yb + .6, yb - 13, h=1.7)
cota_h(xf - G.INS, xf, yb - 17.5, n(G.INS), yb + 1.6, yb - 17, h=1.7)
chama(xf - 1.6, y0 + 23.2, xf - 12, y0 + 34.5, 'colar ø 46,40 f7', ha='right')
chama(xf - 5.2, y0 + 20.8, xf - 18, y0 + 30.5, 'canal: fundo ø 41,6 h9', ha='right')
chama(xf - 10, y0 + 21.9, xf - 24, y0 + 26.5, 'alívio ø 43,8', ha='right')
chama(xf - 13, y0 + 23.0, xf - 5, y0 + 42.5, 'rosca M46 × 1,5 - 6g (nota 4)', ha='left')
chama(x0 + 40, y0 + 12, x0 + 45, y0 + 31.5, 'furo ø 24 H7 × 45,5 (nota 10)')
chama(x0 + G.INS + G.FL + 0.7, y0 + 17, x0 + 29, y0 + 37, 'R 3; pescoço ø 32')
chama(x0 + 58, y0 + 17.4, x0 + 63, y0 + 25, 'por fora: cone\nø 32 a ø 36', h=1.7)
chama(x0 + G.Z_I2, y0 - 10.5, x0 + 47, y0 - 22.5, 'junta no mesmo\nângulo (nota 11)', h=1.7)
chama(x0 + 30, y0 - 8, x0 + 39, y0 - 31, 'inserto de grafite\n(detalhe ao lado)', h=1.7)
txt(x0 + 5.2, y0 - 9.6, '30°', 1.8); txt(x0 + 53, y0 + 8.0, '12°', 1.8)
txt(x0 + 62, 198, 'Corte A-A', 2.6, PT, ha='center')
# ======================================================================= INSERTO
quadro(299, 193, 115, 99); txt(356, 198, 'INSERTO (grafite)', 3.2, ha='center')
e = 1.5; y1 = 250; cx = 324; cruz(cx, y1, 21)
circ(cx, y1, 24 * e, fc='#d9d9d9', hatch='xxxxx', ec='#444444', zorder=2); circ(cx, y1, 24 * e); circ(cx, y1, G.DT * e, fc='white', zorder=3); circ(cx, y1, G.DT * e)
chama(cx - 18 * .8, y1 + 18 * .6, cx - 14, y1 + 22, 'ø 24 g6', ha='left'); chama(cx + 7.5 * .7, y1 - 7.5 * .7, cx + 8, y1 - 23, 'ø 10,00 ±0,03')
txt(cx, y1 - 29, 'frente', 1.8, PT, ha='center')
xi = 356; I = [(x - G.Z_I1, r) for x, r in G.inserto()]; corte(I, xi, y1, e, 'graf'); eixo(xi - 4, xi + 31.6 * e + 6, y1)
L1, L2, L3 = G.Z_T1 - G.Z_I1, G.Z_T2 - G.Z_I1, G.Z_I2 - 0.1 - G.Z_I1
for z, r in ((0, 12), (L1, 5), (L2, 5), (L3, 8.5)): lin([(xi + z * e, y1 - r * e), (xi + z * e, y1 + r * e)], lw=0.5)
cota_h(xi, xi + L3 * e, y1 + 25, '31,6 -0,05 / -0,15', y1 + 18, y1 + 18)
cota_h(xi, xi + L1 * e, y1 + 1.4, n(L1, 2), None, None, h=1.7)
cota_h(xi + L1 * e, xi + L2 * e, y1 - 3.5, '3', None, None, fora='d', h=1.7)
cota_v(y1 - 8.5 * e, y1 + 8.5 * e, xi + L3 * e + 5, 'ø 17,00 -0,1', xi + L3 * e, xi + L3 * e, lado=1)
chama(xi + L1 * e + .3, y1 + 7.6, xi + 24, y1 + 21, 'R4 (nota 1)', h=1.7)
txt(xi + 3.2, y1 - 6.5, '30°', 1.8); txt(xi + 35, y1 - 6.6, '12°', 1.8)
txt(356, 212.5, 'Tarugo de grafite ø 25 × 150 → 4 insertos.\nQuebrar as arestas externas 0,2; a ponta fina da entrada\npede cuidado no manuseio. Garganta ø 9,50: ver nota 13.', 1.7, ha='center')
# ======================================================================= TAMPA
quadro(6, 101, 150, 89); txt(38, 106, 'TAMPA', 3.2, ha='center')
P = G.tampa(); y2 = 150; cx = 42; cruz(cx, y2, 31)
circ(cx, y2, G.D_FL, lw=1.0); circ(cx, y2, G.D_CAV)
for s in (1, -1): circ(cx, y2 + s * R_FURO, 5)
txt(20, 186, 'face externa', 1.8, PT, ha='center')
a = np.radians(35); chama(cx + 27.5 * np.cos(a), y2 + 27.5 * np.sin(a), cx + 25, y2 + 24, 'ø 55'); a = np.radians(215); chama(cx + 16.5 * np.cos(a), y2 + 16.5 * np.sin(a), cx - 25, y2 - 24, 'ø 33', ha='left')
chama(cx + 1.5, y2 - R_FURO - 2, cx + 6, y2 - 33.5, '2 furos ø 5 × 3,5 no ø 46,4')
x0 = 92; corte(dentes(P), x0, y2, 1); eixo(x0 - 5, x0 + G.L_TAMPA + 7, y2)
for s in (1, -1): ax.add_patch(Rectangle((x0, y2 + s * R_FURO - 2.5), 3.5, 5, fc='white', ec=PT, lw=0.8, zorder=5))
lin([(x0, y2 - 16.5), (x0, y2 + 16.5)], lw=0.8)
xf = x0 + G.FL; yt = y2 + 23.2; yb = y2 - 23.2
cota_h(x0, x0 + G.L_TAMPA, y2 + 36, n(G.L_TAMPA), y2 + 28, yt - .6)
cota_h(x0, xf, y2 + 31, n(G.FL), None, y2 + 28, fora='e')
cota_h(x0, x0 + G.L_TAMPA - G.E_PLACA, y2 + 3.4, n(G.L_TAMPA - G.E_PLACA), None, None)
cota_h(x0 + G.L_TAMPA - G.E_PLACA, x0 + G.L_TAMPA, y2 + 31, '9', y2 + 16.5, None)
cota_h(xf, xf + G.G_INI, yb - 7, n(G.G_INI), yb - 5, yb, fora='e', h=1.7)
cota_h(xf + G.G_INI, xf + G.G_FIM, yb - 7, '4 +0,1', None, yb, fora='d', h=1.7)
cota_h(xf, xf + G.L_COLAR, yb - 10.8, n(G.L_COLAR), None, yb, h=1.7)
cota_h(xf, xf + G.L_ALIV, yb - 14.6, n(G.L_ALIV), None, yb, h=1.7)
cota_h(xf, xf + G.INS, yb - 18.4, n(G.INS), yb - 5, yb + 1, h=1.7)
xl = 124
chama(xf + 1.6, y2 + 23.2, xl, y2 + 34.5, 'colar ø 46,40 f7', h=1.7); chama(xf + 5.2, y2 + 20.8, xl, y2 + 30.6, 'canal: fundo ø 41,6 h9', h=1.7)
chama(xf + 10, y2 + 21.9, xl, y2 + 26.7, 'alívio ø 43,8', h=1.7); chama(xf + 16, y2 + 22.9, xl, y2 + 21.0, 'rosca M46 × 1,5\n- 6g (nota 4)', h=1.7)
chama(x0 + 21, y2 + 9, xl, y2 + 11, 'placa fechada,\nsem furo', h=1.7)
txt(xl, y2 - 12, 'Tampa de teste (2A):\nigual, com furo\n1/8" NPT passante\nno centro (nota 8)', 1.7, ha='left')
# ======================================================================= CAIXA
quadro(159, 101, 255, 89); txt(349, 104.6, 'CAIXA', 3.2, ha='center')
e = 2.5; xc = 172; yc = 176 - 25 * e      # raio 25 na altura 176
Q = [(0, 25)] + G.ponta(0, 1) + [(30, 22), (30, 25)]
corte(dentes(Q), xc, yc, e, 'al2', dois=False)
Y = lambda r: yc + r * e
txt(165, 186.5, 'Detalhe C (2,5:1) · ponta do cano (as duas iguais)', 1.9, PT, ha='left')
cota_h(xc, xc + 9.5 * e, Y(21.2), '9,5 (assento)', Y(23.2), Y(22.6), h=1.7)
cota_h(xc, xc + 22.5 * e, Y(19.4), '22,5 (rosca)', None, Y(22.0), h=1.7)
cota_h(xc, xc + 25 * e, Y(17.6), '25 (furo ø 44,4)', None, Y(21.8), h=1.7)
lin([(xc, Y(23.8)), (xc, Y(17.3))], AZ, 0.45)
chama(xc + 1.0 * e, Y(23.55), xc + 6, Y(15.4), 'entrada 20° de ø 47,8 a ø 46,4', h=1.7, ha='left')
chama(xc + 7 * e, Y(23.2), xc + 21, Y(13.9), 'assento do anel O ø 46,40 H8 (Ra 0,8)', h=1.7, ha='left')
chama(xc + 17 * e, Y(22.7), xc + 47, Y(15.4), 'rosca M46 × 1,5 - 6H', h=1.7, ha='left')
cota_v(Y(22), Y(25), xc + 30 * e + 3.5, '3', xc + 30 * e, xc + 30 * e, lado=1)
# detalhe D: junta montada
e = 2.5; xd = 283; yd = yc; YD = lambda r: yd + r * e; mb = 0
corte(dentes(Q), xd, yd, e, 'al2', dois=False)
D = [(x - G.FL, r) for x, r in P if r >= 0]; D = [(-4, 17.2), (-4, 27.5), (0, 27.5)] + [(x, r) for x, r in G.plug_ext(0, 1)] + [(22, 17.2)]
corte(dentes(D), xd, yd, e, 'al', dois=False)
ax.add_patch(matplotlib.patches.Ellipse((xd + 5.2 * e, YD(22.0)), 3.3 * e, 2.4 * e, fc='black', ec='black', zorder=6))
txt(268, 186.5, 'Detalhe D (2,5:1) · anel O do lado de fora da rosca', 1.9, PT, ha='left')
chama(xd + 5.2 * e, YD(21.2), xd + 2, Y(15.2), 'anel O 41 × 3', VM, 1.8, ha='left', ponto=True)
chama(xd + 16 * e, YD(22.4), xd + 31, Y(15.2), 'rosca (lado da pressão)', VM, 1.8, ha='left', ponto=True)
txt(xd - 11.5, YD(23.4), 'fora', 1.8, PT, ha='right'); lin([(xd - 11, YD(22.4)), (xd - 17, YD(22.4))], PT, 0.6); seta(xd - 17, YD(22.4), -1, 0, PT)
txt(xd + 30 * e + 2, YD(21.2), 'grãos', 1.8, PT, ha='left'); lin([(xd + 30 * e + 2, YD(20.2)), (xd + 30 * e + 8, YD(20.2))], PT, 0.6); seta(xd + 30 * e + 8, YD(20.2), 1, 0, PT)
# corte B-B
e = 0.5; xb = 172; yv = 119.5; corte(dentes(G.caixa()), xb, yv, e, 'al2'); eixo(xb - 5, xb + 320 * e + 5, yv)
for x in (0, 9.5, 22.5, 25, 295, 297.5, 310.5, 320): lin([(xb + x * e, yv - 22 * e), (xb + x * e, yv + 22 * e)], lw=0.4)
cota_h(xb, xb + 320 * e, yv + 17, '320 0 / -0,3 (máximo pedido: 32 cm)', yv + 12.6, yv + 12.6)
txt(xb + 80, yv + 3.8, 'Corte B-B', 2.6, PT, ha='center')
txt(xb + 80, yv - 5.5, 'cano ø 50 × 3 (furo ø 44); só as pontas são usinadas', 1.7, ha='center')
ax.add_patch(Circle((xb + 4, yv + 8), 7.5, fc='none', ec=AZ, lw=0.6, ls=':', zorder=6)); txt(xb - 7.2, yv + 13.5, 'C', 2.4)
cx = 380; cruz(cx, yv + 1, 17); circ(cx, yv + 1, 25, lw=1.0); circ(cx, yv + 1, 23.9, lw=0.6); circ(cx, yv + 1, 22)
chama(cx + 12.5 * .7, yv + 1 + 12.5 * .7, cx + 14, yv + 15, 'ø 50'); chama(cx + 11 * .7, yv + 1 - 11 * .7, cx + 14, yv - 12, 'ø 44')
# ======================================================================= MONTAGEM
e = 0.5; xm = 14; ym = 55; xk = xm + G.FL * e; xt = xk + (G.LC - G.INS) * e
corte(G.caixa(), xk, ym, e, 'liso'); corte(P, xm, ym, e, 'al'); corte(T, xt, ym, e, 'al'); corte(G.inserto(), xt, ym, e, 'graf')
xg = xm + G.L_TAMPA * e
corte([(0, 0), (0, 21.85), (3, 21.85), (3, 0)], xg, ym, e, 'papel', ec='#8a6d1f', lw=0.7)
xg += 3 * e; ini = xg
for i in range(4):
    corte([(0, 8), (0, 20.85), (G.L_GR, 20.85), (G.L_GR, 8)], xg, ym, e, 'knsb', ec=VM, lw=0.8, hec=VM)
    for s in (1, -1): ax.add_patch(Rectangle((xg, ym + s * 21.35 * e - .25), G.L_GR * e, .5, fc='#c9a24a', ec='none', zorder=5))
    xg += G.L_GR * e
    if i < 3:
        for s in (1, -1): ax.add_patch(Rectangle((xg, ym + s * 20.9 * e - .5), 3 * e, 1.0, fc=PT, ec='none', zorder=5))
        xg += 3 * e
for xx in (xk + 5.2 * e, xk + (G.LC - 5.2) * e):
    for s in (1, -1): ax.add_patch(Rectangle((xx - 1, ym + s * 22 * e - .6), 2, 1.2, fc=PT, ec='none', zorder=6))
eixo(xm - 4, xm + G.L_MOTOR * e + 6, ym)
c = VM; yT = ym + 13
chama(xk + 5.2 * e, ym + 11.4, xk + 5, ym + 33, 'Anel O 41 × 3, fora da rosca', c, ha='left'); triang(xk + 46, ym + 33.2, 2)
chama(xk + 16 * e, ym + 11.3, xk + 14, ym + 26.5, 'Rosca M46 × 1,5', c, ha='left'); triang(xk + 40, ym + 26.7, 3)
chama(ini - .8, ym + 6, ini + 9, ym + 20, 'Disco isolante', c, ha='left')
chama(ini + 46, ym + 7, ini + 44, ym + 17.5, '', c, ha='left'); txt(ini + 38, ym + 20.5, '4 grãos de KNSB\n(BATES, colados no liner)', c=c, ha='left')
chama(ini + 2 * 34.35 - 1 + 34.5, ym + 10.4, ini + 95, ym + 33, 'Espaçador (3)', c, ha='left')
chama(ini + 115, ym + 10.7, ini + 117, ym + 26.5, 'Liner (4 segmentos)', c, ha='left')
chama(xt + 14, ym + 5.3, xt + 9, ym + 20, 'Inserto de grafite', c, ha='left')
chama(xm + 1, ym - 9, xm + 2, ym - 24, 'Tampa', c, ha='left')
chama(xk + 110, ym - 12, xk + 103, ym - 22, 'Caixa: cano ø 50 × 3', c, ha='right')
chama(xt + .6, ym - 10.4, xt - 12, ym - 19, 'Vedação na borda', c, ha='right'); triang(xt - 39.5, ym - 19, 3)
chama(xk + (G.LC - 5.2) * e, ym - 11.4, xt + 3, ym - 24, 'Anel O 41 × 3, fora da rosca', c, ha='right')
chama(xt + 18, ym - 8.4, xt + 16.5, ym - 19, 'Tubeira', c, ha='left')
cota_h(xm, xm + G.L_MOTOR * e, ym - 33, n(G.L_MOTOR) + ' (motor montado)', ym - 14.5, ym - 9.5)
txt(xm + 92, 11, 'Montagem · corte · caixa, tampa e tubeira em alumínio; inserto da garganta em grafite', 1.9, PT, ha='center')
# ======================================================================= NOTAS
quadro(215, 5, 130, 93, AZ, 1.1); txt(218, 95.4, 'Notas:', 2.1, ha='left')
NOTAS = '''1. Entrada da garganta bem arredondada (R4).
2. Anel O 41 × 3 na boca do cano, do lado de fora da rosca; na montagem ele não passa pelos filetes. Graxa de
    silicone. Tubeira em FKM (Viton), tampa em NBR 70. O 40 × 3 também serve (estica 4%).
3. Com o anel O por fora, a rosca trabalha com a pressão e com o gás da câmara. Encher os filetes de graxa de
    silicone e pôr massa de vedação na borda de dentro da tampa e da tubeira, contra o liner e o cano.
4. Roscas M46 × 1,5 abertas no torno: caixa 6H, tampa e tubeira 6g. Pasta antiengripante sem cobre. Apertar à
    mão até o flange encostar; chave de pino só para soltar.
5. Disco e espaçadores: papelão 3 mm. Liner: kraft ou fenólico, 4 segmentos ø 43,7 × ø 41,7 × 65,7.
6. Caixa: cano de alumínio ø 50 × 3. LIGA A CONFIRMAR: 6061-T6 ou 6351-T6 (recomendadas); 6063-T5 fica no limite.
    Centrar pelo ø externo. Recusar ponta com parede menor que 2,7 ou furo maior que 44,3.
7. Tampa e tubeira: tarugo Al 6061-T6 ø 2 1/4". Opcional: anodização dura (rosca 6e).
8. Tampa de voo fechada. Tampa de teste (2A): igual, com furo 1/8" NPT no centro, para o hidrostático com água a
    6,3 MPa, com o inserto montado. Pressão prevista: 3,7 MPa; com variação do propelente, até 4,3 MPa.
9. Após cada queima: desmontar frio, lavar as roscas com água quente, secar e engraxar; anéis O novos.
    Trocar o inserto se trincar ou se a garganta passar de ø 10,20.
10. Inserto: grafite isostático de grão fino (densidade ≥ 1,75, compressão ≥ 80 MPa). Tornear o ø 24 pelo furo
    medido, folga 0,01 a 0,03; a ponta fica 0,05 a 0,15 atrás do fim do cone de alumínio. Colar com filme fino de
    RTV de alta temperatura. Usinar com aspiração e máscara (pó de grafite conduz eletricidade).
11. Ângulos do Epoch: 30° na entrada e 12° na saída, com as juntas grafite/alumínio no mesmo ângulo (ø 24 e
    ø 17); na saída, alumínio 0 a +0,1 maior, nunca menor.
12. Sem escala: valem as cotas (mm). ISO 2768-m; cantos 0,3.
13. Opção para passar de 1 km: inserto com garganta ø 9,50 (trecho reto de 1,3), só com cano 6061-T6 ou 6351-T6,
    depois de um estático bom com a ø 10,00 e de novo hidrostático a 8,4 MPa.'''
ax.text(218, 93, NOTAS, fontsize=1.53 * MM / 0.73, color=AZ, va='top', linespacing=1.4, zorder=9)
# ======================================================================= LISTA E LEGENDA
quadro(348, 56, 66, 42)
L = [('Peça', 'Qtd'), ('Caixa (cano Al ø 50 × 3 × 320)', '1'), ('Tampa / teste 2A (Al 6061-T6)', '1 / 1'), ('Tubeira (Al 6061-T6)', '1'), ('Inserto da garganta (grafite)', '1'),
     ('Anel O 41 × 3: tampa NBR 70 / tubeira FKM', '1 / 1'), ('Grão KNSB 41,7 × 16 × 65,7', '4'), ('Espaçador / disco isolante', '3 / 1'), ('Liner (segmento de 65,7)', '4')]
for i, (a, b) in enumerate(L):
    w = 'bold' if i == 0 else 'normal'; txt(350, 95 - i * 4.55, a, 1.62, PT, ha='left', weight=w); txt(410.5, 95 - i * 4.55, b, 1.62, PT, ha='center', weight=w)
quadro(348, 5, 66, 48, '#777777'); g = '#555555'
txt(351, 47.5, 'Motor-foguete Teiú I360-E (rosca)', 2.3, g, ha='left')
for i, (a, b) in enumerate([('Projeto:', 'adaptado do Epoch (R. A. Nakka)\npara 4 grãos de KNSB, com rosca'), ('Rev.:', '10 (cano 50 × 3 × 320,\nanel O fora da rosca)'), ('Data:', '2026/12/26'), ('Folha:', 'A3, única')]):
    y = (40.5, 29.5, 19, 11.5)[i]; txt(351, y, a, 1.8, g, ha='left', va='center'); txt(365, y, b, 1.8, g, ha='left')
fig.savefig(sys.argv[1])
if len(sys.argv) > 2: fig.savefig(sys.argv[2], dpi=170)
print('ok', sys.argv[1])
