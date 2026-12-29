import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, Circle, FancyArrowPatch, Arc, PathPatch
from matplotlib.path import Path

matplotlib.rcParams['hatch.linewidth'] = 0.35
matplotlib.rcParams['font.family'] = 'DejaVu Sans'

A3 = (420.0, 297.0)
PT_PER_MM = 72 / 25.4


def mm_font(h):
    """altura de letra em mm -> pontos"""
    return h * PT_PER_MM / 0.72


class Sheet:
    def __init__(self, title, subtitle, sheet_no, n_sheets, scale_txt, size=A3, footer='Foguete Teiú (modelo de teste) - estrutura - rev. 1.6 - 29/12/2026'):
        self.W, self.H = size
        self.fig = plt.figure(figsize=(self.W / 25.4, self.H / 25.4))
        self.ax = self.fig.add_axes([0, 0, 1, 1])
        self.ax.set_xlim(0, self.W)
        self.ax.set_ylim(0, self.H)
        self.ax.set_aspect('equal')
        self.ax.axis('off')
        ax = self.ax
        ax.add_patch(Rectangle((10, 10), self.W - 20, self.H - 20, fill=False, lw=0.9, ec='k'))
        # carimbo
        x0, y0, w, h = self.W - 190, 10, 180, 34
        ax.add_patch(Rectangle((x0, y0), w, h, fill=False, lw=0.8))
        ax.plot([x0, x0 + w], [y0 + 22, y0 + 22], lw=0.5, c='k')
        ax.plot([x0, x0 + w], [y0 + 11, y0 + 11], lw=0.5, c='k')
        ax.plot([x0 + 120, x0 + 120], [y0, y0 + 22], lw=0.5, c='k')
        self.text(x0 + 3, y0 + 28, title, 4.0, weight='bold', va='center')
        self.text(x0 + 3, y0 + 16.5, subtitle, 2.6, va='center')
        self.text(x0 + 3, y0 + 5.5, footer, 2.2, va='center')
        self.text(x0 + 123, y0 + 16.5, f'Escala {scale_txt}', 2.6, va='center')
        self.text(x0 + 123, y0 + 5.5, f'Folha {sheet_no}/{n_sheets}   A3   cotas em mm', 2.4, va='center')
        self._clip = None

    def set_clip(self, box=None):
        """box = (x0, y0, x1, y1) no papel; None desliga"""
        if box is None:
            self._clip = None
        else:
            x0, y0, x1, y1 = box
            self._clip = Rectangle((x0, y0), x1 - x0, y1 - y0, transform=self.ax.transData, fill=False)

    def _c(self, art):
        if self._clip is not None:
            art.set_clip_path(self._clip)
        return art

    # ---------------------------------------------------------------
    def text(self, x, y, s, h=2.5, ha='left', va='baseline', **kw):
        return self.ax.text(x, y, s, fontsize=mm_font(h), ha=ha, va=va, **kw)

    def line(self, xs, ys, lw=0.5, c='k', ls='-', **kw):
        for l in self.ax.plot(xs, ys, lw=lw, c=c, ls=ls, solid_capstyle='butt', **kw):
            self._c(l)

    def poly(self, pts, fc='none', ec='k', lw=0.5, hatch=None, ls='-', z=2, alpha=1.0):
        p = Polygon(pts, closed=True, fc=fc, ec=ec, lw=lw, hatch=hatch, ls=ls, zorder=z, alpha=alpha)
        self.ax.add_patch(p)
        self._c(p)
        return p

    def rect(self, x0, y0, x1, y1, **kw):
        return self.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], **kw)

    def circle(self, x, y, r, fc='none', ec='k', lw=0.5, ls='-', hatch=None, z=3):
        c = Circle((x, y), r, fc=fc, ec=ec, lw=lw, ls=ls, hatch=hatch, zorder=z)
        self.ax.add_patch(c)
        self._c(c)
        return c

    def center(self, x0, y0, x1, y1, lw=0.3):
        self.line([x0, x1], [y0, y1], lw=lw, c='0.35', ls=(0, (8, 2, 1.5, 2)))

    def arrow(self, x0, y0, x1, y1, lw=0.35, both=True, ms=1.6):
        st = '<|-|>' if both else '-|>'
        a = FancyArrowPatch((x0, y0), (x1, y1), arrowstyle=f'{st},head_length={ms},head_width={ms*0.35}', lw=lw, color='k',
                            shrinkA=0, shrinkB=0, mutation_scale=1, zorder=6)
        self.ax.add_patch(a)

    def dim_h(self, x0, x1, y_ref0, y_ref1, y, txt, h=2.3, ext=1.5, above=True):
        """cota horizontal entre x0 e x1, linhas de chamada desde y_ref0/y_ref1 ate y"""
        for x, yr in ((x0, y_ref0), (x1, y_ref1)):
            if yr is not None:
                s = 1 if y > yr else -1
                self.line([x, x], [yr + s * 0.8, y + s * ext], lw=0.25)
        self.arrow(x0, y, x1, y)
        ty = y + (0.8 if above else -0.8 - h)
        self.text((x0 + x1) / 2, ty, txt, h, ha='center', va='bottom')

    def dim_v(self, y0, y1, x_ref0, x_ref1, x, txt, h=2.3, ext=1.5, left=True):
        for yy, xr in ((y0, x_ref0), (y1, x_ref1)):
            if xr is not None:
                s = 1 if x > xr else -1
                self.line([xr + s * 0.8, x + s * ext], [yy, yy], lw=0.25)
        self.arrow(x, y0, x, y1)
        tx = x - 0.8 if left else x + 0.8
        self.text(tx, (y0 + y1) / 2, txt, h, ha='right' if left else 'left', va='center', rotation=90 if False else 0)

    def leader(self, x0, y0, x1, y1, txt, h=2.3, ha='left', va='center', dot=True):
        self.line([x0, x1], [y0, y1], lw=0.3, zorder=8)
        if dot:
            self.circle(x0, y0, 0.45, fc='k', lw=0, z=9)
        self.text(x1 + (0.8 if ha == 'left' else -0.8), y1, txt, h, ha=ha, va=va)

    def balloon(self, x0, y0, x1, y1, n, h=2.4):
        self.line([x0, x1], [y0, y1], lw=0.3)
        self.circle(x0, y0, 0.45, fc='k', lw=0)
        self.circle(x1, y1, 2.6, fc='white', ec='k', lw=0.45, z=7)
        self.text(x1, y1, str(n), h, ha='center', va='center', zorder=8)

    def table(self, x, y_top, cols, rows, h=2.2, row_h=4.2, header_fill='0.88'):
        """cols: lista de (titulo, largura)"""
        W = sum(c[1] for c in cols)
        yy = y_top
        self.rect(x, yy - row_h, x + W, yy, fc=header_fill, ec='k', lw=0.4, z=1)
        cx = x
        for t, w in cols:
            self.text(cx + 1.0, yy - row_h / 2, t, h, va='center', weight='bold')
            cx += w
        yy -= row_h
        for r in rows:
            nl = max(str(v).count('\n') + 1 for v in r)
            rh = row_h * (1 + 0.62 * (nl - 1))
            self.rect(x, yy - rh, x + W, yy, fc='none', ec='k', lw=0.3, z=1)
            cx = x
            for v, (t, w) in zip(r, cols):
                self.text(cx + 1.0, yy - rh / 2, str(v), h, va='center', linespacing=1.05)
                cx += w
            yy -= rh
        cx = x
        for t, w in cols[:-1]:
            cx += w
            self.line([cx, cx], [y_top, yy], lw=0.3)
        return yy

    def save(self, pdf, png=None, dpi=150):
        pdf.savefig(self.fig)
        if png:
            self.fig.savefig(png, dpi=dpi)
        plt.close(self.fig)


class View:
    """mapeia coordenadas do modelo (mm) para o papel: P = O + s*(p - p0)"""
    def __init__(self, sheet, ox, oy, s, x0=0.0, y0=0.0):
        self.S, self.ox, self.oy, self.s, self.x0, self.y0 = sheet, ox, oy, s, x0, y0

    def P(self, x, y):
        return (self.ox + self.s * (x - self.x0), self.oy + self.s * (y - self.y0))

    def X(self, x):
        return self.ox + self.s * (x - self.x0)

    def Y(self, y):
        return self.oy + self.s * (y - self.y0)

    def poly(self, pts, **kw):
        return self.S.poly([self.P(*p) for p in pts], **kw)

    def rect(self, x0, y0, x1, y1, **kw):
        return self.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], **kw)

    def rect_sym(self, x0, x1, r0, r1, **kw):
        """retangulo espelhado nos dois lados do eixo (corte longitudinal)"""
        self.rect(x0, r0, x1, r1, **kw)
        self.rect(x0, -r1, x1, -r0, **kw)

    def circle(self, x, y, r, **kw):
        return self.S.circle(*self.P(x, y), r * self.s, **kw)

    def line(self, xs, ys, **kw):
        self.S.line([self.X(x) for x in xs], [self.Y(y) for y in ys], **kw)


# ---------------- materiais: cor e hachura (mesma convencao das folhas da recuperacao e do motor) ----------------
MAT = {
    'fibra':      dict(fc='#f6e27a', hatch='////', ec='#7a6a10', nome='fibra de vidro + epóxi'),
    'petg':       dict(fc='#a9d4f5', hatch='----', ec='#1f5f8b', nome='PETG impresso'),
    'casca':      dict(fc='#f8cf9a', hatch='////', ec='#8a4b08', nome='PETG-CF impresso (casca da coifa)'),
    'pvc':        dict(fc='#d9d9d9', hatch='\\\\', ec='#444444', nome='tubo PVC DN75'),
    'comp':       dict(fc='#f0d9b0', hatch='||||', ec='#8a6a30', nome='compensado naval de virola 6 mm'),
    'al':         dict(fc='#c9d3e0', hatch='xxx', ec='#3a4a60', nome='alumínio (discos quentes, centragem)'),
    'fvp':        dict(fc='#e9f1dc', hatch='\\\\', ec='#56703a', nome='placa de fibra de vidro 2 mm (poliéster; aletas)'),
    'aco':        dict(fc='#7f8896', hatch=None, ec='#2a2f38', nome='aço / inox (fixadores)'),
    'celeron':    dict(fc='#d9a77a', hatch='++', ec='#6b3d14', nome='celeron (fenolite de algodão)'),
    'g10':        dict(fc='#b9e3b0', hatch='\\\\', ec='#2f6b2a', nome='G10/FR-4 2 mm (aletas)'),
    'epoxi':      dict(fc='#3c8d3c', hatch=None, ec='#1d4d1d', nome='epóxi (cola e filetes)'),
    'nailon':     dict(fc='#ff6b6b', hatch=None, ec='#8b1a1a', nome='náilon / POM (pinos, botões)'),
    'ceramico':   dict(fc='#ffffff', hatch='....', ec='#555555', nome='papel cerâmico 1 mm'),
    'fita_al':    dict(fc='#aab4be', hatch=None, ec='#555555', nome='fita de alumínio'),
    'motor':      dict(fc='#e8e8e8', hatch=None, ec='#777777', nome='motor I360-E rev. 10 (referência)'),
    'grafite':    dict(fc='#555555', hatch=None, ec='#222222', nome='grafite (inserto)'),
    'durepoxi':   dict(fc='#bdb38f', hatch='..', ec='#5c5535', nome='massa epóxi (durepoxi)'),
    'latao':      dict(fc='#d4b44a', hatch=None, ec='#6b5a12', nome='latão (insertos)'),
    'servo':      dict(fc='#5b5f66', hatch=None, ec='#202226', nome='servo DS3235 (comprado)'),
    'mola':       dict(fc='#8a96a8', hatch=None, ec='#2a2f38', nome='mola (arame de aço)'),
    'jbweld':     dict(fc='#6e6e6e', hatch=None, ec='#333333', nome='JB Weld (epóxi de alta temperatura)'),
    'pacote':     dict(fc='#f9b7a0', hatch=None, ec='#a04a2a', nome='paraquedas / cordão (pacote)'),
}

def mpoly(V, pts, mat, lw=0.4, z=2, mirror=False, ls='-'):
    """poligono no modelo com material; mirror=True desenha tambem o espelho (r -> -r)"""
    m = MAT[mat]
    V.poly(pts, fc=m['fc'], ec=m['ec'], lw=lw, hatch=m['hatch'], z=z, ls=ls)
    if mirror:
        V.poly([(x, -y) for x, y in pts], fc=m['fc'], ec=m['ec'], lw=lw, hatch=m['hatch'], z=z, ls=ls)

def mrect(V, x0, x1, r0, r1, mat, mirror=True, **kw):
    mpoly(V, [(x0, r0), (x1, r0), (x1, r1), (x0, r1)], mat, mirror=mirror, **kw)

def legend(S, x, y, keys, cols=2, colw=62, rowh=5.2, h=2.3, title='Legenda de materiais (cor e hachura)'):
    S.text(x, y, title, 2.8, weight='bold')
    y -= 6
    for i, k in enumerate(keys):
        cx = x + (i % cols) * colw
        cy = y - (i // cols) * rowh
        m = MAT[k]
        S.rect(cx, cy - 1.6, cx + 7, cy + 1.6, fc=m['fc'], ec=m['ec'], lw=0.4, hatch=m['hatch'])
        S.text(cx + 9, cy, m['nome'], h, va='center')
    return y - ((len(keys) + cols - 1) // cols) * rowh

def notes(S, x, y, title, lines, h=2.25, lh=3.9, wrap=None):
    S.text(x, y, title, 2.8, weight='bold')
    y -= 5
    for i, l in enumerate(lines):
        parts = l.split('\n')
        for j, p in enumerate(parts):
            S.text(x + (0 if j == 0 else 3.5), y, (f'{i+1}. ' if j == 0 else '') + p, h)
            y -= lh
    return y
