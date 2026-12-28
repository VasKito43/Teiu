import math
from drawlib import Sheet, View, notes, MAT
import base as B
N = 7 if B.EMENDA else 6
F_GARRA, F_ANG = N - 1, N
C_AL, C_ACO, C_TB, C_TB2, C_DEF = '#c9d3e0', '#8d96a5', '#9db4a6', '#b7c9bd', '#d8c3a0'
CL = (0, (8, 2, 1.5, 2)); HID = (0, (4, 2))
f_ = lambda v, d=1: (f'{v:.{d}f}').rstrip('0').rstrip('.').replace('.', ',') if d else f'{v:.0f}'
def folha(t, sub, n, esc): return Sheet(t, sub, n, N, esc, footer=f'Base de lançamento do Teiú - {B.REV}')
def ogiva(x, L=250., R=38.5):
    rho = (R * R + L * L) / (2 * R); return math.sqrt(max(rho * rho - (L - x) ** 2, 0)) + R - rho
def perfil_defletor(e=B.DEF_E):
    x0, z0, x1, z1 = B.DEF_X0, B.DEF_Z0, B.DEF_X1, B.DEF_Z1
    e = max(e, 3); c, s_ = math.cos(math.radians(30)), math.sin(math.radians(30))
    return [(x0, z0 + 60), (x0 - e, z0 + 60), (x0 - e, z0 + 1), (x1 - e, z1 + 1.5), (x1 - e, 0), (x1, 0), (x1, z1), (x0, z0 - 3)]
def furo(V, x, y, d, z=6, cruz=True):
    V.circle(x, y, d / 2, fc='white', lw=0.4, z=z)
    if cruz:
        e = d / 2 + 2.2 / V.s * .7
        V.line([x - e, x + e], [y, y], lw=0.18, c='0.3', zorder=z + 1); V.line([x, x], [y - e, y + e], lw=0.18, c='0.3', zorder=z + 1)
def _bal(self, x0, y0, x1, y1, n, h=2.4):
    self.line([x0, x1], [y0, y1], lw=0.35, zorder=20); self.circle(x0, y0, 0.55, fc='k', lw=0, z=20); self.circle(x1, y1, 2.7, fc='white', ec='k', lw=0.5, z=21)
    self.text(x1, y1, str(n), h, ha='center', va='center', zorder=22)
Sheet.balloon = _bal
def _lead(self, x0, y0, x1, y1, txt, h=2.0, ha='left', va='center', dot=True):
    self.line([x0, x1], [y0, y1], lw=0.3, zorder=20)
    if dot: self.circle(x0, y0, 0.45, fc='k', lw=0, z=20)
    self.text(x1 + (0.8 if ha == 'left' else -0.8), y1, txt, h, ha=ha, va=va, zorder=22, linespacing=1.25)
Sheet.leader = _lead
def parafuso(V, x, y0, y1, d, cab=None, vert=True, z=8, porca=True):
    """parafuso simples visto de lado, de y0 (cabeca) a y1 (ponta)"""
    k = .65 * d; sg = 1 if y1 > y0 else -1
    R = (lambda a, b, c, e, **q: V.rect(a, min(b, e), c, max(b, e), **q)) if vert else (lambda a, b, c, e, **q: V.rect(min(b, e), a, max(b, e), c, **q))
    R(x - d / 2, y0, x + d / 2, y1, fc=C_ACO, lw=.3, z=z); R(x - .85 * d, y0 - sg * k, x + .85 * d, y0, fc='#6b7482', lw=.3, z=z)
# botao de trilho (item 14): z = 0 na face do trilho, positivo para o foguete
BOT = dict(D1=16.0, z0=0.3, z1=4.0, Dp=7.6, z2=-4.5, D2=14.0, z3=-9.2, furo=4.3, cab=8.6)

def imagem(S, arr, x0, y0, larg, z=1.5):
    """cola uma imagem RGB no papel, canto de baixo a esquerda em (x0, y0) mm; devolve a escala (mm por pixel)"""
    k = larg / arr.shape[1]; S.ax.imshow(arr, extent=[x0, x0 + larg, y0, y0 + k * arr.shape[0]], zorder=z, interpolation='none', aspect='auto'); S.ax.set_xlim(0, S.W); S.ax.set_ylim(0, S.H); S.ax.set_aspect('equal'); return k
