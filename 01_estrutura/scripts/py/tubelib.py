"""Vistas de tubo (externa, corte, planificada) para as folhas 4 e 6."""
import math
import teiu as T
from drawlib import MAT, mpoly
from matplotlib.patches import Ellipse

R = T.R_EXT
CIRC = 2 * math.pi * R          # 238,76


def _ell(S, X, Y, w, h, ls='-', lw=0.3, fc='white', z=6):
    e = Ellipse((X, Y), w, max(h, 0.15), fc=fc, ec='k', lw=lw, ls=ls, zorder=z)
    S.ax.add_patch(e)


def vista_externa(S, ox, oy, s, L, holes, fins=None, fc='#f2eaa0'):
    """vista do lado de 90 graus: 0 graus em cima, 180 embaixo. x local da boca da frente."""
    S.rect(ox, oy - R * s, ox + L * s, oy + R * s, fc=fc, ec='k', lw=0.45)
    S.line([ox - 4, ox + L * s + 4], [oy, oy], lw=0.25, c='0.35', ls=(0, (8, 2, 1.5, 2)))
    for h in holes:
        th = math.radians(h['a'])
        vis = math.sin(th) >= -1e-6    # 0..180 visivel (lado de 90)
        Y = oy + R * math.cos(th) * s
        X = ox + h['x'] * s
        _ell(S, X, Y, h['d'] * s, h['d'] * abs(math.sin(th)) * s if abs(math.sin(th)) > 0.05 else h['d'] * 0.25 * s,
             ls='-' if vis else (0, (1.5, 1)), lw=0.35 if vis else 0.25, fc='white' if vis else 'none')
    if fins:
        for (x0, x1, a) in fins:
            th = math.radians(a)
            Y = oy + R * math.cos(th) * s
            ls = '-' if math.sin(th) >= -1e-6 else (0, (2, 1))
            S.line([ox + x0 * s, ox + x1 * s], [Y, Y], lw=0.5, c='#2f6b2a', ls=ls)


def corte_tubo(S, ox, oy, s, L, holes_plano=(), ghosts=()):
    m2 = MAT['fibra']
    for sg in (1, -1):
        S.poly([(ox, oy + sg * T.R_INT * s), (ox + L * s, oy + sg * T.R_INT * s), (ox + L * s, oy + sg * T.R_EXT * s), (ox, oy + sg * T.R_EXT * s)],
               fc=m2['fc'], ec=m2['ec'], hatch=m2['hatch'], lw=0.3)
    for h in holes_plano:
        sg = 1 if abs(h['a']) < 1 else -1
        S.rect(ox + (h['x'] - h['d'] / 2) * s, oy + sg * (T.R_INT - 0.2) * s, ox + (h['x'] + h['d'] / 2) * s, oy + sg * (T.R_EXT + 0.2) * s, fc='white', ec='k', lw=0.25, z=5)
    for (x0, x1, rr0, rr1, txt) in ghosts:
        for sg in (1, -1):
            S.rect(ox + x0 * s, oy + sg * rr0 * s, ox + x1 * s, oy + sg * rr1 * s, fc='none', ec='0.45', lw=0.25, ls=(0, (3, 1.5)), z=4)
    S.line([ox - 4, ox + L * s + 4], [oy, oy], lw=0.25, c='0.35', ls=(0, (8, 2, 1.5, 2)))


def planificada(S, ox, oy_top, s, L, holes, fins=None, emenda=None):
    """superficie planificada vista de fora: x para a direita, angulo para baixo (0 no topo, 360 embaixo)."""
    H = CIRC * s
    S.rect(ox, oy_top - H, ox + L * s, oy_top, fc='#fbf6d8', ec='k', lw=0.45)
    for a in range(0, 361, 45):
        Y = oy_top - a / 360 * H
        S.line([ox, ox + L * s], [Y, Y], lw=0.2 if a % 90 else 0.35, c='0.55' if a % 90 else '0.3', ls=(0, (4, 2)) if a % 90 else '-')
        S.text(ox - 1.2, Y, f'{a}°', 1.5, ha='right', va='center')
    if fins:
        for (x0, x1, a) in fins:
            Y = oy_top - a / 360 * H
            for yy in ([Y] if a not in (0, 360) else [oy_top, oy_top - H]):
                S.rect(ox + x0 * s, yy - 1.25 * s, ox + x1 * s, yy + 1.25 * s, fc=MAT['g10']['fc'], ec='#2f6b2a', lw=0.3, z=3)
    if emenda is not None:
        Y = oy_top - emenda / 360 * H
        S.rect(ox, Y - 10 * s, ox + L * s, Y + 10 * s, fc='none', ec='#7a6a10', lw=0.25, ls=(0, (1, 1)), z=3)
    for h in holes:
        X = ox + h['x'] * s
        Y = oy_top - h['a'] / 360 * H
        S.circle(X, Y, max(h['d'] * s / 2, 0.6), fc='white', ec='k', lw=0.35, z=6)
        S.line([X - 2.2, X + 2.2], [Y, Y], lw=0.2, zorder=7); S.line([X, X], [Y - 2.2, Y + 2.2], lw=0.2, zorder=7)
        S.text(X + 1.6, Y + 1.0, h['id'], 1.5, ha='left', va='bottom', weight='bold', zorder=8)
    return H


def tabela_furos(S, x, y, holes, h=1.6, row_h=3.1):
    rows = [(hh['id'], f"ø{hh['d']:.1f}".replace('.', ','), f"{hh['x']:.1f}".replace('.', ',').replace(',0', ''),
             f"{hh['a']:.0f}°", f"{hh['a'] / 360 * CIRC:.1f}".replace('.', ','), hh['desc']) for hh in holes]
    return S.table(x, y, [('Furo', 9), ('ø', 9), ('x', 12), ('ângulo', 12), ('arco', 11), ('Para', 90)], rows, h=h, row_h=row_h)
