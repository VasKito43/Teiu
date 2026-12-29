"""Folha 3 (rev. 1.6): coifa em 2 pecas: casca que sai + liberador com a trava e a base da carga util.
Os cortes saem dos STL de coifa_impressa_3D (rodar antes coifa_casca3d.py e liberador3d.py). Precisa de matplotlib e trimesh."""
import os, math
from pathlib import Path
import numpy as np, trimesh
import teiu as T, trava as TV, massas as MS
from drawlib import Sheet, View, MAT, notes

STL = Path(os.environ.get('TEIU_STL') or Path(__file__).resolve().parents[2] / 'coifa_impressa_3D')
CL = (0, (8, 2, 1.5, 2)); VERM = '#b00000'
CAS, LIB, ACO, LAT = MAT['casca'], MAT['petg'], MAT['aco'], MAT['latao']; CAR = dict(fc='#dcd0f2', ec='#5a3a9a'); X_BASE = T.X_BASE_CARGA
RHO_OG = (T.R_EXT ** 2 + T.L_COIFA ** 2) / (2 * T.R_EXT)
f_ = lambda v, d=1: f'{v:.{d}f}'.replace('.', ',')

def secao(arq, tipo, ang=0.0):
    """lacos (x, r) do corte do STL no plano que passa pelo eixo e pelo angulo ang"""
    m = trimesh.load(arq); m.apply_transform(trimesh.transformations.rotation_matrix(math.radians(ang), [0, 0, 1]))
    fx = (lambda z: T.L_COIFA - z) if tipo == 'casca' else (lambda z: z + X_BASE)
    seg = trimesh.intersections.mesh_plane(m, [1, 0, 0], [0.0005, 0, 0]); viz = {}; cv = lambda p: (round(p[1], 3), round(p[2], 3))
    for a, b in seg:
        a, b = cv(a), cv(b)
        if a != b: viz.setdefault(a, set()).add(b); viz.setdefault(b, set()).add(a)
    lacos = []
    while viz:                                   # emenda os segmentos em lacos fechados
        p0 = p = next(iter(viz)); l = [p]
        while viz.get(p):
            q = viz[p].pop(); viz[q].discard(p)
            if not viz[p]: del viz[p]
            p = q; l.append(p)
            if p == p0: break
        viz = {k: v for k, v in viz.items() if v}
        if len(l) > 3: lacos.append([(fx(z), y) for y, z in l])
    return lacos

def pinta(V, lacos, est, dx=0.0, lw=0.4, z=3):
    for l in lacos: V.poly([(x + dx, y) for x, y in l], fc=est['fc'], ec=est['ec'], hatch=est['hatch'], lw=lw, z=z)

def bal(S, V, x, y, X, Y, n):
    x, y = V.X(x), V.Y(y)
    S.line([x, X], [y, Y], lw=0.35, zorder=12); S.circle(x, y, 0.5, fc='k', ec='white', lw=0.25, z=13)
    S.circle(X, Y, 2.6, fc='white', ec='k', lw=0.45, z=14); S.text(X, Y, str(n), 2.3, ha='center', va='center', zorder=15)

def carga(V, dx=0.0):
    V.rect(X_BASE - 3 + dx, -28, X_BASE + dx, 28, fc=CAR['fc'], ec=CAR['ec'], lw=0.35, z=4); V.rect(X_BASE - 67 + dx, -23, X_BASE - 3 + dx, 23, fc=CAR['fc'], ec=CAR['ec'], lw=0.35, z=4)

def folha3(pdf, png):
    a1, a2 = STL / 'coifa_casca_externa_PETG-CF.stl', STL / 'liberador_PROVISORIO_PETG-CF.stl'
    c0, l0, c45, l45 = secao(a1, 'casca'), secao(a2, 'lib'), secao(a1, 'casca', 45), secao(a2, 'lib', 45)
    S = Sheet('Coifa em 2 peças', 'Casca que sai e liberador com a base da carga útil', 3, 9, '1:1, 0,9:1, 0,55:1 e 3:1')
    S.text(15, 287, 'FOGUETE TEIÚ - COIFA EM 2 PEÇAS: CASCA + LIBERADOR', 4.0, weight='bold', va='top')
    S.text(15, 280.8, 'A casca sai com 4 parafusos, por fora, com o servo e os pinos montados. A carga útil fica presa no liberador.', 2.2, va='top')
    # ---- corte montado 1:1 ----
    V = View(S, 14, 224, 1.0); S.text(15, 273, 'MONTADA, CORTE NO PLANO 0°-180° (1:1)', 2.6, weight='bold')
    S.set_clip((V.X(-5), 180, V.X(316), 266)); pinta(V, c0, CAS); pinta(V, l0, LIB); carga(V); TV.desenha_trava(V); TV.desenha_antepara(V); S.set_clip(None)
    S.line([V.X(316)] * 2, [V.Y(-40), V.Y(40)], lw=0.3, c='0.5', ls=(0, (1, 1.5)))
    fb = MAT['fibra']
    for k in (1, -1): V.rect(250, k * T.R_INT, 316, k * T.R_EXT, fc=fb['fc'], ec=fb['ec'], hatch=fb['hatch'], lw=0.3, z=2)
    V.line([-3, 318], [0, 0], lw=0.25, c='0.35', ls=CL, zorder=10)
    for x, y, X, Y, n in ((120, 27.2, 112, 265, 1), (232, 34.6, 226, 268, 2), (170, 12, 160, 268, 3), (228, 5, 206, 268, 4), (265, 14, 270, 270, 5), (281, 28, 296, 268, 9), (312, 9, 306, 252, 10), (300, 38, 316, 268, 11)):
        bal(S, V, x, y, V.X(X), Y, n)
    yb = 178
    for xa, xb, t in ((0, X_BASE, f'{X_BASE:.0f}'), (X_BASE, 250, '39'), (250, 262, '12'), (262, 278, '16'), (278, 290, '12')): S.dim_h(V.X(xa), V.X(xb), None, None, yb, t, h=2.0)
    for x, r in ((0, 0), (X_BASE, 28), (250, 38.5), (262, 38.5), (278, 38.5), (290, 37)): S.line([V.X(x)] * 2, [V.Y(-r - 0.8), yb - 1.5], lw=0.2, c='0.3', zorder=1)
    # ---- vista da frente do liberador ----
    W = View(S, 371, 224, 0.9); S.text(337, 273, 'FRENTE DO LIBERADOR (0,9:1)', 2.6, weight='bold')
    W.circle(0, 0, T.ESPIGA_OD / 2, fc='#d7eaf9', ec=LIB['ec'], lw=0.4); W.circle(0, 0, T.R_VESTE, fc=LIB['fc'], ec=LIB['ec'], lw=0.4); W.circle(0, 0, 34.6, fc='#c3e1f8', ec=LIB['ec'], lw=0.3)
    W.circle(0, 0, 5, fc='white', ec='k', lw=0.35, z=5); W.circle(0, 0, 25, fc='none', ec='0.3', lw=0.25, ls=CL, z=5)
    for a in (45, 135, 225, 315):
        u = (math.sin(math.radians(a)), math.cos(math.radians(a))); W.circle(25 * u[0], 25 * u[1], 2.0, fc=LAT['fc'], ec='k', lw=0.35, z=6); W.circle(25 * u[0], 25 * u[1], 1.25, fc='white', ec='k', lw=0.25, z=7)
        W.line([31 * u[0], 41.5 * u[0]], [31 * u[1], 41.5 * u[1]], lw=0.9, c=VERM, zorder=8)
    W.line([-41, 41], [0, 0], lw=0.25, c='0.4', ls=CL, zorder=5); W.line([0, 0], [-41, 41], lw=0.25, c='0.4', ls=CL, zorder=5)
    S.text(W.X(0), W.Y(41.5), '0°', 2.0, ha='center'); S.leader(W.X(3), W.Y(-3), W.X(10), W.Y(-10), 'ø10, fio', h=1.9)
    S.text(337, 181.5, 'amarelo: 4 insertos M3 da carga útil, em ø50', 1.9, va='top')
    S.text(337, 178.2, 'vermelho: 4 parafusos da casca, a 45°', 1.9, va='top')
    # ---- explodida ----
    e = 0.55; E = View(S, 16, 137, e); S.text(15, 168, 'COMO ABRE (0,55:1)', 2.6, weight='bold')
    d1, d2 = 122, 158
    pinta(E, c0, CAS, lw=0.3); carga(E, d1); pinta(E, l0, LIB, d2, lw=0.3); TV.desenha_trava(E, d2, lw=0.25); TV.desenha_antepara(E, d2, lw=0.25)
    E.line([-4, 484], [0, 0], lw=0.25, c='0.35', ls=CL, zorder=1)
    for x, t, c in ((118, '1. casca', CAS['ec']), (298, '2. carga útil', CAR['ec']), (412, '3. liberador (fica no foguete)', LIB['ec'])): S.text(E.X(x), 113.0, t, 2.3, ha='center', weight='bold', color=c)
    # ---- detalhe da junta ----
    s = 3.0; D = View(S, 300, 122, s, x0=226, y0=28); S.text(299, 168, 'JUNTA DA CASCA, CORTE A 45° (3:1)', 2.6, weight='bold')
    S.set_clip((D.X(226), D.Y(28), D.X(262), D.Y(40.5)))
    pinta(D, [l for l in c45 if max(p[1] for p in l) > 10], CAS); pinta(D, [l for l in l45 if max(p[1] for p in l) > 10], LIB)
    D.rect(250.05, T.R_INT, 270, T.R_EXT, fc=fb['fc'], ec=fb['ec'], hatch=fb['hatch'], lw=0.3, z=2)
    xm, rs = T.X_M3_CASCA, T.r_ogiva(T.X_M3_CASCA) - T.T_ACAB_COIFA
    D.rect(xm - 2.3, 31.65, xm + 2.3, T.R_VESTE, fc=LAT['fc'], ec=LAT['ec'], lw=0.35, z=5)
    top = rs - 0.35
    D.poly([(xm - 1.5, top - 8), (xm + 1.5, top - 8), (xm + 1.5, top - 1.5), (xm + 2.9, top - 0.1), (xm + 2.9, top), (xm - 2.9, top), (xm - 2.9, top - 0.1), (xm - 1.5, top - 1.5)], fc=ACO['fc'], ec=ACO['ec'], lw=0.4, z=6)
    S.set_clip(None); S.rect(D.X(226), D.Y(28), D.X(262), D.Y(40.5), fc='none', ec='k', lw=0.35, z=9)
    for x, r, t, c in ((230.4, 37.0, 'casca', CAS['ec']), (246.5, 34.65, 'liberador', LIB['ec']), (256, 38.02, 'tubo', '#7a6a10')): S.text(D.X(x), D.Y(r), t, 2.1, ha='center', va='center', color=c, weight='bold', zorder=12, bbox=dict(fc='white', ec='none', pad=0.5))
    S.text(299, 118.5, 'M3 x 8 escareado, cabeça abaixo da superfície, em inserto de latão M3 x 4.', 1.8, va='top')
    S.text(299, 115.3, 'Encaixe: casca ø71,6, liberador ø71,3. Parafusos em x 240, a 10 mm do tubo.', 1.8, va='top')
    # ---- pecas ----
    g = MS.alvo(); one = lambda pre: [v for k, v in g.items() if k.startswith(pre)][0]
    S.text(15, 105.5, 'PEÇAS', 2.6, weight='bold')
    S.table(15, 103.5, [('nº', 7), ('peça', 62), ('qtd', 9), ('observação', 132)], [
        ('1', 'Casca da coifa', '1', f"PETG-CF, {one('Casca da coifa'):.0f} g; imprimir com a boca na mesa, sem suporte"),
        ('2', 'Liberador (provisório)', '1', f"PETG-CF, {one('Liberador'):.0f} g; imprimir com a base na mesa, suporte só no degrau de x 250"),
        ('3', 'Carga útil', '1', 'base com 4 furos ø3,4 em círculo de ø50; cabe até ø56 x 70 mm, ou ø41 x 115 mm'),
        ('4', 'Servo DS3235', '1', 'entra por trás, antes da antepara; orelhas na face x 248'),
        ('5', 'Disco, 2 bielas e 2 pinos', '1', 'desenho da recuperação, folha 2'),
        ('6', 'Parafuso M3 x 8 escareado (ISO 10642)', '4', 'casca no liberador; aparece no detalhe da junta'),
        ('7', 'Parafuso M3 x 8', '4', 'carga útil na base, pela frente'),
        ('8', 'Inserto de latão M3 x 4, ø4,6', '8', '4 na lateral e 4 na base; furo impresso ø4,0 (testar numa sobra)'),
        ('9', 'Antepara 2 x 6 e 4 M4 x 20', '1', 'discos na folha 8; insertos M4 no liberador, r 29'),
        ('10', 'Grampo U M5', '1', 'segura o cordão no liberador; rosca no máximo 3 mm além da porca'),
        ('11', 'Tubo superior', '1', '2 furos ø4,2 em x 262 (12 mm da boca), a 0° e 180°'),
    ], h=1.9, row_h=3.9)
    notes(S, 15, 49.5, 'Montar o liberador (uma vez)', [
        'Insertos M3 e M4. Pinos nas guias, por dentro.',
        'Disco com as bielas no servo; servo por trás; bielas nos pinos.',
        'Conferir o giro de 35° à mão. Antepara e grampo U por último.',
        'Puxar 30 kgf pelo grampo U, com a base presa, antes de voar.',
    ], h=2.0, lh=3.7)
    notes(S, 122, 49.5, 'Pôr ou tirar a carga útil', [
        'Eletrônica desligada e os 2 pinos de armar no lugar.\nNinguém na frente do foguete.',
        'Tirar os 4 M3 da casca e puxar a casca para a frente.',
        'Soltar ou prender a carga na base, com 4 M3.',
        'Casca de volta, com os 4 M3. O servo não se mexe.',
        'Os pinos de armar só saem no fim do roteiro de lançamento.',
    ], h=2.0, lh=3.7)
    notes(S, 238, 105.5, 'Notas', [
        'A base recebe a força da carga útil. Os 4 M3 da casca só seguram a própria casca,\nuns 5 kgf no pior caso.',
        'No pior caso de abertura (1,5 kN no foguete de 3,2 kg), uma carga de 0,5 kg puxa a base com\nuns 25 kgf; uma de 0,8 kg, com uns 40 kgf. Ensaiar com esse peso.',
        'Impressão (K1 Max, PETG-CF): casca com 5 perímetros de 0,4 (2,0 mm), 100%, camada 0,2, com aba.',
        'Espiga ø74,8 = ø interno medido do tubo menos 0,3. Corrigir o modelo se o tubo não der 75,1.',
        'Acabamento da casca: lixar 120 (máscara PFF2), 1 demão fina de epóxi por fora e 1 por dentro,\nepóxi + microesfera nos sulcos, lixar 220, primer. Não cobrir os 4 furos.',
        'Se a casca já saiu sem os 4 furos, ela serve: furar com o liberador de gabarito.',
        'A peça 2 é provisória: medir servo, tubo e casca prontos antes de imprimir a definitiva.',
    ], h=1.8, lh=3.05)
    # ---- perfil da ogiva ----
    rows = []
    for x in range(0, 251, 50):
        r = T.r_ogiva(x); di = f_(2 * (r - T.T_ACAB_COIFA - T.T_COIFA_PETG), 2) if x < T.X_ENC else f_(2 * T.R_ENC, 2)
        rows.append((f'{x}', f_(2 * r, 2), f_(2 * max(r - T.T_ACAB_COIFA, 0), 2), 'maciço' if x <= 20 else di))
    S.text(238, 65.5, 'OGIVA (ø em x)', 2.2, weight='bold')
    S.table(270, 67.8, [('x', 10), ('ø pronto', 18), ('ø impresso', 20), ('ø interno', 18)], rows, h=1.55, row_h=2.95)
    S.text(238, 61.5, f'ogiva tangente\nR = {f_(RHO_OG)}\nr(x) = √(R² - (250 - x)²)\n         + {f_(T.R_EXT)} - R', 1.55, va='top', linespacing=1.4)
    S.text(340, 65.5, 'ø pronto: com o acabamento de 0,15.\nø interno em x 250: encaixe do\nliberador, de x 220 a 250.', 1.6, va='top', linespacing=1.4)
    S.save(pdf, png)


if __name__ == '__main__':
    from matplotlib.backends.backend_pdf import PdfPages
    with PdfPages('saida/f3.pdf') as pdf:
        folha3(pdf, 'saida/f3.png')
    print('ok')
