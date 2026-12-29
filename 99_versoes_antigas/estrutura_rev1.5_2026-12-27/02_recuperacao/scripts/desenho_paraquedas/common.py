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
    def __init__(self, title, subtitle, sheet_no, n_sheets, scale_txt, size=A3):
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
        self.text(x0 + 3, y0 + 5.5, 'Foguete Teiú - recuperação com mola - rev. 3 - 20/12/2026', 2.2, va='center')
        self.text(x0 + 123, y0 + 16.5, f'Escala {scale_txt}', 2.6, va='center')
        self.text(x0 + 123, y0 + 5.5, f'Folha {sheet_no}/{n_sheets}   A3   cotas em mm', 2.4, va='center')

    # ---------------------------------------------------------------
    def text(self, x, y, s, h=2.5, ha='left', va='baseline', **kw):
        return self.ax.text(x, y, s, fontsize=mm_font(h), ha=ha, va=va, **kw)

    def line(self, xs, ys, lw=0.5, c='k', ls='-', **kw):
        self.ax.plot(xs, ys, lw=lw, c=c, ls=ls, solid_capstyle='butt', **kw)

    def poly(self, pts, fc='none', ec='k', lw=0.5, hatch=None, ls='-', z=2, alpha=1.0):
        p = Polygon(pts, closed=True, fc=fc, ec=ec, lw=lw, hatch=hatch, ls=ls, zorder=z, alpha=alpha)
        self.ax.add_patch(p)
        return p

    def rect(self, x0, y0, x1, y1, **kw):
        return self.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], **kw)

    def circle(self, x, y, r, fc='none', ec='k', lw=0.5, ls='-', hatch=None, z=3):
        c = Circle((x, y), r, fc=fc, ec=ec, lw=lw, ls=ls, hatch=hatch, zorder=z)
        self.ax.add_patch(c)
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
