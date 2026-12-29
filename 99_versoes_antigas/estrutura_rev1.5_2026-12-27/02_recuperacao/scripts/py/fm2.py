"""Folha 2: coifa com a trava de servo (espiga, antepara de compensado, pino). Rev. 3: geometria da estrutura rev. 1."""
import math
import teiu as T, parts as P, mola as M, pecas_mola as PM
from drawlib import Sheet, View, MAT, mpoly, legend, notes
from fm1 import RODAPE, N_FOLHAS

FANT = dict(ec='#b00000', ls=(0, (6, 1.5, 1, 1.5, 1, 1.5)))


def polar(r, ang):
    """angulo da estrutura (horario visto de tras, 0 em cima) -> (X, Y) olhando de tras"""
    a = math.radians(ang)
    return r * math.sin(a), r * math.cos(a)


def anel_pts(r0, r1, n=180):
    o = [(r1 * math.cos(2 * math.pi * k / n), r1 * math.sin(2 * math.pi * k / n)) for k in range(n + 1)]
    i = [(r0 * math.cos(2 * math.pi * k / n), r0 * math.sin(2 * math.pi * k / n)) for k in range(n, -1, -1)]
    return o + i


def barra(V, p, q, w, **kw):
    """retangulo de largura w entre os pontos p e q (vareta, pino)"""
    dx, dy = q[0] - p[0], q[1] - p[1]; L = math.hypot(dx, dy); nx, ny = -dy / L * w / 2, dx / L * w / 2
    V.poly([(p[0] + nx, p[1] + ny), (q[0] + nx, q[1] + ny), (q[0] - nx, q[1] - ny), (p[0] - nx, p[1] - ny)], **kw)


def chifre(V, phi, **kw):
    ex, ey = M.EIXO
    a = -math.radians(phi)
    pts = []
    # contorno: dois bracos de raio 10 com pontas r 3 e cubo r 6
    n = 24
    for k in range(n + 1):
        t = -math.pi / 2 + math.pi * k / n
        pts.append((ex + (M.BRACO * math.cos(a) + 3 * math.cos(a + t)), ey + (M.BRACO * math.sin(a) + 3 * math.sin(a + t))))
    for k in range(n + 1):
        t = math.pi / 2 + math.pi * k / n
        pts.append((ex + (-M.BRACO * math.cos(a) + 3 * math.cos(a + t)), ey + (-M.BRACO * math.sin(a) + 3 * math.sin(a + t))))
    V.poly(pts, **kw)


def mecanismo(V, phi, fantasma=False, lw=0.4):
    r = M.trava(phi)
    if fantasma:
        st = dict(fc='none', ec=FANT['ec'], ls=FANT['ls'], lw=lw * 0.9, z=9)
        chifre(V, phi, **st)
        barra(V, r['t1'], r['g1'], M.VARETA_D, **st)
        barra(V, r['t2'], r['g2'], M.VARETA_D, **st)
        for s, ponta in ((1, r['ponta1']), (-1, r['ponta2'])):
            V.rect(-M.PINO_D / 2, s * (ponta - M.PINO_L), M.PINO_D / 2, s * ponta, **st)
        return r
    chifre(V, phi, fc=PM.COR['chifre']['fc'], ec=PM.COR['chifre']['ec'], lw=lw, z=6)
    ex, ey = M.EIXO
    V.circle(ex, ey, 3.0, fc='#dddddd', ec='k', lw=lw * 0.7, z=7)
    V.circle(ex, ey, 1.0, fc='k', ec='k', lw=0.2, z=7)
    for s, ponta in ((1, r['ponta1']), (-1, r['ponta2'])):
        V.rect(-M.PINO_D / 2, s * (ponta - M.PINO_L), M.PINO_D / 2, s * ponta, fc=MAT['aco']['fc'], ec=MAT['aco']['ec'], lw=lw, z=6)
    barra(V, r['t1'], r['g1'], M.VARETA_D, fc='#3a3f48', ec='k', lw=lw * 0.5, z=8)
    barra(V, r['t2'], r['g2'], M.VARETA_D, fc='#3a3f48', ec='k', lw=lw * 0.5, z=8)
    for p in (r['t1'], r['t2'], r['g1'], r['g2']):
        V.circle(p[0], p[1], 0.8, fc='white', ec='k', lw=0.25, z=9)
    return r


def folha2(pdf, png):
    S = Sheet('Coifa com trava de servo', 'Espiga, servo, pinos de trava, antepara de compensado', 2, N_FOLHAS, '1,5:1 / 1,8:1 / 1:1 / 3:1', footer=RODAPE)
    S.text(15, 287, 'FOGUETE TEIÚ - COIFA COM TRAVA DE SERVO', 4.0, weight='bold', va='top')
    S.text(15, 281.5, 'Números nos balões = peças da folha 1. Letras = detalhes desta folha.', 2.3, va='top')
    # ================= corte longitudinal 1,5:1 =================
    s = 1.5
    XL0, XL1 = 203, 324
    VL = View(S, 20, 207, s, x0=XL0)
    S.set_clip((VL.X(XL0), 145, VL.X(XL1), 268))
    PM.desenha_coifa_trava(VL, lw=0.35)
    PM.desenha_tubo(VL, T.X_TUBO_SUP, XL1 + 8, lw=0.35)
    # comeco do cordao (trecho A) no grampo U da coifa
    VL.line([T.X_BAIA_REC + 29, XL1 + 2], [0, 0], lw=2.2, c=PM.COR['cord']['ec'], zorder=6)
    PM.desenha_furo_tubo(VL, M.X_TRAVA, 4.2)
    S.set_clip(None)
    S.text(15, 273.0, 'CORTE NO PLANO 0°-180° (1,5:1), TRAVADO', 2.7, weight='bold')
    VL.line([XL0 - 2, XL1 + 3], [0, 0], lw=0.25, c='0.4', ls=(0, (8, 2, 1.5, 2)))
    S.line([VL.X(XL1)] * 2, [VL.Y(-42), VL.Y(42)], lw=0.3, c='0.5', ls=(0, (1, 1.5)))
    VL.line([T.X_BAIA_REC + 29, 329], [0, 0], lw=2.4, c=PM.COR['cord']['ec'], zorder=6)
    from matplotlib.patches import Ellipse
    S.ax.add_patch(Ellipse((VL.X(T.X_BAIA_REC + 31), VL.Y(0)), 5.0, 3.2, fill=False, lw=1.0, ec='#33373d', zorder=7))
    S.leader(VL.X(327), VL.Y(0), VL.X(XL1 - 16), VL.Y(-47), 'elo 1 + cordão (trecho A) no grampo U (9):\na coifa fica presa ao foguete', h=1.9, ha='left')
    # cotas
    yb = VL.Y(-T.R_EXT) - 5
    S.dim_h(VL.X(250), VL.X(M.X_TRAVA), VL.Y(-T.R_EXT), VL.Y(-T.R_EXT), yb, f'{M.X_TRAVA - 250:.0f}', h=2.1)
    S.dim_h(VL.X(M.X_TRAVA), VL.X(T.X_ESP_FIM), VL.Y(-T.R_EXT), VL.Y(-T.R_EXT), yb, f'{T.X_ESP_FIM - M.X_TRAVA:.0f}', h=2.1)
    S.dim_h(VL.X(T.X_ESP_FIM), VL.X(T.X_BAIA_REC), None, VL.Y(-T.D_ANT_COIFA / 2), yb, f'{T.T_ANT_COIFA:.0f}', h=2.1)
    S.dim_h(VL.X(T.X_ESPIGA), VL.X(T.X_ESP_FIM), VL.Y(-T.R_EXT), None, yb - 7, f'{T.L_ESPIGA:.0f} espiga', h=2.1)
    S.dim_h(VL.X(250), VL.X(T.X_ESP_FIM), None, None, yb - 7, f'{T.X_ESP_FIM - 250:.0f} no tubo', h=2.1) if False else None
    S.dim_h(VL.X(M.X_SERVO_FUNDO), VL.X(M.X_SERVO_TOPO), VL.Y(-M.SERVO['W'] / 2), VL.Y(-M.SERVO['W'] / 2), VL.Y(-22), f'{M.SERVO["H_CAIXA"]:.1f}'.replace('.', ','), h=1.9)
    S.dim_h(VL.X(M.X_ORELHA - M.L_NERVURA), VL.X(M.X_ORELHA), VL.Y(11), VL.Y(11), VL.Y(20), '10', h=1.9)
    S.text(15, yb - 13, f'x {M.X_SERVO_FUNDO:.0f} fundo do servo · 230 espiga · {M.X_ORELHA - M.L_NERVURA:.0f}-{M.X_ORELHA:.0f} nervuras (A) · 250 boca do tubo · '
           f'{M.X_SERVO_TOPO:.0f} eixo · {M.X_TRAVA:.0f} pinos · {T.X_ANT_COIFA:.0f} antepara', 2.0)
    S.dim_v(VL.Y(-T.ESPIGA_ID / 2), VL.Y(T.ESPIGA_ID / 2), VL.X(271), VL.X(271), VL.X(271), 'ø68,8', h=2.0, left=False)
    S.text(VL.X(M.X_TRAVA) - 2, VL.Y(T.R_EXT) + 3.2, 'furo ø4,2 no tubo (0° e 180°)', 2.0, ha='right')
    S.line([VL.X(M.X_TRAVA), VL.X(M.X_TRAVA) - 1.6], [VL.Y(T.R_EXT) + 0.3, VL.Y(T.R_EXT) + 3.0], lw=0.3)
    # baloes e letras
    def bal(V, x, y, n, X, Y):
        S.balloon(*V.P(x, y), X, Y, n)
    ds, da = M.X_TRAVA - 310, T.X_ANT_COIFA - 326
    bal(VL, 285 + ds, -6, 4, VL.X(276 + ds), VL.Y(-30))
    bal(VL, 307.5 + ds, 2, 5, VL.X(300 + ds), VL.Y(-30))
    bal(VL, 311 + ds, -30, 6, VL.X(316 + ds), VL.Y(-24))
    bal(VL, 327 + da, 10, 7, VL.X(297), VL.Y(4))
    bal(VL, 322 + da, -29, 8, VL.X(297), VL.Y(-27))
    bal(VL, 323 + da, -15.5, 9, VL.X(297), VL.Y(-17))
    bal(VL, 335 + da, 26, 10, VL.X(301), VL.Y(34))
    bal(VL, 276, 36.0, 3, VL.X(278), VL.Y(41.5))
    bal(VL, 210, 36.8, 1, VL.X(205), VL.Y(41.5))
    bal(VL, 204, 12, 2, VL.X(212), VL.Y(17))
    for (x, y, L, X, Y) in ((288 + ds, -10.5, 'A', 288 + ds, -16), (310 + ds, 32.5, 'B', 250, 21), (322 + da, 29, 'C', 316 + da, 21), (M.X_ORELHA + 1, 5, 'D', 250, 12)):
        S.line([VL.X(x), VL.X(X)], [VL.Y(y), VL.Y(Y)], lw=0.3)
        S.circle(VL.X(x), VL.Y(y), 0.45, fc='k', lw=0)
        S.rect(VL.X(X) - 2.3, VL.Y(Y) - 2.3, VL.X(X) + 2.3, VL.Y(Y) + 2.3, fc='white', ec='k', lw=0.45, z=7)
        S.text(VL.X(X), VL.Y(Y), L, 2.2, ha='center', va='center', weight='bold', zorder=8)

    # ================= corte A-A 2:1 =================
    s2 = 1.8
    cx, cy = 290, 194
    VA = View(S, cx, cy, s2)
    S.text(212, 282.5, f'CORTE A-A EM x {M.X_TRAVA + 1:.0f}, OLHANDO PARA A FRENTE (1,8:1)', 2.7, weight='bold')
    S.text(212, 278.5, 'travado em traço cheio; destravado (giro de 30°) em traço-ponto vermelho', 2.0)
    VA.poly(anel_pts(T.R_INT, T.R_EXT), fc=MAT['fibra']['fc'], ec=MAT['fibra']['ec'], hatch=MAT['fibra']['hatch'], lw=0.4, z=2)
    VA.poly(anel_pts(T.ESPIGA_ID / 2, T.ESPIGA_OD / 2), fc=MAT['petg']['fc'], ec=MAT['petg']['ec'], hatch=MAT['petg']['hatch'], lw=0.4, z=2)
    # bossas dos pinos (cortadas)
    for sgn in (1, -1):
        a, t, h = M.BOSSA_PINO
        VA.rect(-t / 2, sgn * (T.ESPIGA_ID / 2 - h), t / 2, sgn * (T.ESPIGA_ID / 2 + 0.3), fc=MAT['petg']['fc'], ec=MAT['petg']['ec'], hatch=MAT['petg']['hatch'], lw=0.4, z=3)
    # nervuras (vistas, a frente do corte) e orelhas do servo
    Sv = M.SERVO
    for sgn in (1, -1):
        xa = sgn * 21.0
        xr = math.sqrt((T.ESPIGA_ID / 2) ** 2 - 11 ** 2)
        VA.poly([(xa, -11), (sgn * xr, -11), (sgn * T.ESPIGA_ID / 2, 0), (sgn * xr, 11), (xa, 11)], fc='#d7eaf9', ec=MAT['petg']['ec'], lw=0.35, z=2)
    L2 = Sv['L'] / 2; W2 = Sv['W'] / 2; LO = Sv['L_ORELHAS'] / 2
    VA.rect(-LO, -W2 + 0.85, LO, W2 - 0.85, fc='#7d828a', ec='k', lw=0.35, z=4)
    VA.rect(-L2, -W2, L2, W2, fc=PM.COR['servo']['fc'], ec='k', lw=0.4, z=4)
    for sx in (1, -1):
        for sy in (1, -1):
            VA.circle(sx * Sv['FURO_ORELHA'][0] / 2, sy * Sv['FURO_ORELHA'][1] / 2, 1.3, fc='#c0c0c0', ec='k', lw=0.3, z=5)
    VA.circle(M.EIXO[0], 0, 6.5, fc='#4a4e55', ec='k', lw=0.3, z=5)
    mecanismo(VA, 0)
    r30 = mecanismo(VA, M.GIRO, fantasma=True)
    # seta do giro
    ex = M.EIXO[0]
    arc = [(ex + 15 * math.cos(-math.radians(t)), 15 * math.sin(-math.radians(t))) for t in range(-8, 32, 2)]
    VA.S.line([VA.X(p[0]) for p in arc], [VA.Y(p[1]) for p in arc], lw=0.5, c='#b00000')
    p1, p0 = arc[-1], arc[-2]
    S.arrow(VA.X(p0[0]), VA.Y(p0[1]), VA.X(p1[0]), VA.Y(p1[1]), both=False, lw=0.5)
    S.text(VA.X(0), VA.Y(-47.5), 'destravar: girar 30° no sentido horário (olhando de trás); recuo dos pinos 3,8 (0°) e 5,1 (180°)', 2.0, color='#b00000', ha='center')
    # eixos e angulos
    VA.line([-44, 44], [0, 0], lw=0.25, c='0.4', ls=(0, (8, 2, 1.5, 2)))
    VA.line([0, 0], [-44, 44], lw=0.25, c='0.4', ls=(0, (8, 2, 1.5, 2)))
    for ang, lab in ((0, '0° (aleta 1)'), (90, '90°'), (180, '180°'), (270, '270°')):
        X, Y = polar(42.0, ang)
        S.text(VA.X(X), VA.Y(Y), lab, 2.1, ha='center', va='center', bbox=dict(fc='white', ec='none', pad=0.3))
    # cotas do mecanismo
    S.dim_h(VA.X(0), VA.X(M.EIXO[0]), VA.Y(-6.5), VA.Y(-6.5), VA.Y(-27.5), '10,2', h=1.9)
    S.text(VA.X(M.EIXO[0] + M.BRACO + 3.5), VA.Y(2.5), 'R10', 1.9)
    S.dim_v(VA.Y(0), VA.Y(M.R_GANCHO), None, None, VA.X(-7), f'{M.R_GANCHO:.1f}'.replace('.', ','), h=1.9)
    S.dim_v(VA.Y(0), VA.Y(M.R_PINO_PONTA), None, None, VA.X(-12.5), f'{M.R_PINO_PONTA:.1f}'.replace('.', ','), h=1.9)
    # baloes
    for (x, y, n, X, Y) in ((0, 30, 6, -14, 31), (13, 1, 5, 18, -24), (-14, 5, 4, -24, -18), (-26, -26, 3, -33, -36), (-24, -28.7, 11, -38, -26)):
        S.balloon(VA.X(x), VA.Y(y), VA.X(X), VA.Y(Y), n)
    for (x, y, L, X, Y) in ((-27, 9.5, 'A', -32, 20), (0, -33, 'B', 9, -42), (-25, -5, 'D', -36, -14)):
        S.line([VA.X(x), VA.X(X)], [VA.Y(y), VA.Y(Y)], lw=0.3)
        S.circle(VA.X(x), VA.Y(y), 0.45, fc='k', lw=0)
        S.rect(VA.X(X) - 2.3, VA.Y(Y) - 2.3, VA.X(X) + 2.3, VA.Y(Y) + 2.3, fc='white', ec='k', lw=0.45, z=7)
        S.text(VA.X(X), VA.Y(Y), L, 2.2, ha='center', va='center', weight='bold', zorder=8)

    # ================= antepara de compensado (1:1) =================
    V1 = View(S, 54, 84, 1.0)
    S.text(15, 126, 'ANTEPARA (COMPENSADO 2 × 6, 1:1)', 2.5, weight='bold')
    V1.circle(0, 0, T.D_ANT_COIFA / 2, fc=MAT['comp']['fc'], ec=MAT['comp']['ec'], hatch=MAT['comp']['hatch'], lw=0.4, z=2)
    for ang in M.ANG_PARAF_ANTEPARA:
        X, Y = polar(M.R_PARAF_ANTEPARA, ang); V1.circle(X, Y, 2.25, fc='white', ec='k', lw=0.35)
    for sy in (1, -1):
        V1.circle(0, sy * 15.5, 2.65, fc='white', ec='k', lw=0.35)
    X, Y = polar(M.R_FURO_CABO_ANT, M.ANG_FURO_CABO_ANT); V1.circle(X, Y, 4.0, fc='white', ec='k', lw=0.35)
    # suporte do conector (tracejado) e grampo U
    V1.rect(X - 12, Y - 1.5, X - 2, Y + 5.5, fc='none', ec='0.2', lw=0.35, ls=(0, (2, 1)), z=4)
    V1.line([-44, 44], [0, 0], lw=0.25, c='0.4', ls=(0, (8, 2, 1.5, 2))); V1.line([0, 0], [-42, 42], lw=0.25, c='0.4', ls=(0, (8, 2, 1.5, 2)))
    V1.circle(0, 0, M.R_PARAF_ANTEPARA, fc='none', ec='0.4', lw=0.25, ls=(0, (6, 1.5, 1, 1.5)))
    for (x, y, L, X, Y) in ((*polar(M.R_PARAF_ANTEPARA, 30), 'E', 30, 34), (0, 15.5, 'F', -22, 37), (*polar(M.R_FURO_CABO_ANT, 300), 'G', -38, 30), (-24, 15, 'H', -40, 8)):
        S.line([V1.X(x), V1.X(X)], [V1.Y(y), V1.Y(Y)], lw=0.3)
        S.rect(V1.X(X) - 2.1, V1.Y(Y) - 2.1, V1.X(X) + 2.1, V1.Y(Y) + 2.1, fc='white', ec='k', lw=0.4, z=7)
        S.text(V1.X(X), V1.Y(Y), L, 2.0, ha='center', va='center', weight='bold', zorder=8)
    S.dim_h(V1.X(-T.D_ANT_COIFA / 2), V1.X(T.D_ANT_COIFA / 2), V1.Y(0), V1.Y(0), V1.Y(-40), 'ø74,0', h=2.0)
    S.text(V1.X(0), V1.Y(-37.5), '0°', 1.9, ha='center', va='bottom') if False else None
    S.text(V1.X(0), V1.Y(39), '0°', 1.9, ha='center')
    S.text(V1.X(39.5), V1.Y(-1), '90°', 1.9)

    # ================= espiga rev. 1, vista de tras (1:1) =================
    V2 = View(S, 140, 84, 1.0)
    S.text(98, 126, 'ESPIGA (PETG-CF, 1:1)', 2.5, weight='bold')
    V2.poly(anel_pts(T.ESPIGA_ID / 2, T.ESPIGA_OD / 2), fc=MAT['petg']['fc'], ec=MAT['petg']['ec'], hatch=MAT['petg']['hatch'], lw=0.4, z=2)
    for ang in M.ANG_PARAF_ANTEPARA:
        X, Y = polar(M.R_PARAF_ANTEPARA, ang)
        V2.circle(X, Y, 5.0, fc=MAT['petg']['fc'], ec=MAT['petg']['ec'], lw=0.4, z=3)
        V2.circle(X, Y, 2.8, fc=MAT['latao']['fc'], ec='k', lw=0.3, z=4)
        V2.circle(X, Y, 1.8, fc='white', ec='k', lw=0.3, z=5)
    for sgn in (1, -1):
        a, t, h = M.BOSSA_PINO
        V2.rect(-t / 2, sgn * (T.ESPIGA_ID / 2 - h), t / 2, sgn * (T.ESPIGA_ID / 2 + 0.2), fc='#d7eaf9', ec=MAT['petg']['ec'], lw=0.35, z=3)
        V2.rect(-2.05, sgn * (T.ESPIGA_ID / 2 - h), 2.05, sgn * T.ESPIGA_OD / 2, fc='none', ec='k', lw=0.3, ls=(0, (2, 1)), z=4)
        xa = sgn * 21.0
        xr = math.sqrt((T.ESPIGA_ID / 2) ** 2 - 11 ** 2)
        V2.poly([(xa, -11), (sgn * xr, -11), (sgn * T.ESPIGA_ID / 2, 0), (sgn * xr, 11), (xa, 11)], fc='#d7eaf9', ec=MAT['petg']['ec'], lw=0.35, z=3)
        for sy in (1, -1):
            V2.circle(sgn * M.SERVO['FURO_ORELHA'][0] / 2, sy * M.SERVO['FURO_ORELHA'][1] / 2, 1.0, fc='white', ec='k', lw=0.3, z=4)
    V2.line([-44, 44], [0, 0], lw=0.25, c='0.4', ls=(0, (8, 2, 1.5, 2))); V2.line([0, 0], [-42, 42], lw=0.25, c='0.4', ls=(0, (8, 2, 1.5, 2)))
    for (x, y, L, X, Y) in ((27, 6, 'A', 40, 30), (0, 33, 'B', 12, 41), (*polar(29, 330), 'C', -36, 32), (24.75, -5, 'D', 40, -30)):
        S.line([V2.X(x), V2.X(X)], [V2.Y(y), V2.Y(Y)], lw=0.3)
        S.rect(V2.X(X) - 2.1, V2.Y(Y) - 2.1, V2.X(X) + 2.1, V2.Y(Y) + 2.1, fc='white', ec='k', lw=0.4, z=7)
        S.text(V2.X(X), V2.Y(Y), L, 2.0, ha='center', va='center', weight='bold', zorder=8)
    S.dim_h(V2.X(21), V2.X(-21), V2.Y(-11), V2.Y(-11), V2.Y(-40), '42 entre nervuras', h=2.0)

    # ================= letras =================
    y = notes(S, 15, 38, 'Detalhes (letras)', [
        f'A nervuras do servo, x {M.X_ORELHA - M.L_NERVURA:.0f}-{M.X_ORELHA:.0f}, impressas com a espiga; D 4 furos ø2,2 para M2,5 x 10 nas orelhas (49,5 x 10; medir o servo).',
        f'B bossas dos pinos 12 x 10 x 3, x {M.X_TRAVA:.0f}, furo ø4,1 radial (0° e 180°).   C 4 bossas ø10 com inserto M4 x 8 (furo ø5,6), PCD 58.',
        'E 4 furos ø4,5 (M4x20) a 30°, 150°, 210°, 330°.   F 2 furos ø5,3 do grampo U (0°-180°, 31 entre centros).   Discos colados com epóxi.',
        'G furo ø8 a 300°, r 22, com passa-fio de borracha.   H suporte impresso do conector (colar com epóxi), lado de trás.'], h=2.0, lh=3.5)

    # ================= pino 3:1 (vertical) =================
    VP = View(S, 390, 160, 3.0)
    S.text(369, 248, 'PINO DE TRAVA', 2.4, weight='bold')
    S.text(369, 244.2, 'aço prata ø4 h8', 2.0)
    S.text(369, 240.8, '2 peças, 3:1', 2.0)
    L = M.PINO_L; r = M.PINO_D / 2; c = 0.5
    VP.poly([(-r, 0), (-r, L - c), (-r + c, L), (r - c, L), (r, L - c), (r, 0)], fc=MAT['aco']['fc'], ec='k', lw=0.4)
    gx = M.R_GANCHO - M.R_PINO_FUNDO
    VP.rect(-r, gx - 0.8, r, gx + 0.8, fc='white', ec='k', lw=0.3, z=4)
    VP.line([0, 0], [-2, L + 2], lw=0.25, c='0.4', ls=(0, (8, 2, 1.5, 2)))
    S.dim_v(VP.Y(0), VP.Y(L), VP.X(-r), VP.X(-r), VP.X(-r) - 5, '20', h=2.1)
    S.dim_v(VP.Y(0), VP.Y(gx), VP.X(r), VP.X(r), VP.X(r) + 4, f'{gx:.1f}'.replace('.', ','), h=2.0, left=False)
    S.dim_h(VP.X(-r), VP.X(r), VP.Y(L), VP.Y(L), VP.Y(L) + 4, 'ø4 h8', h=2.0)
    S.text(VP.X(r) + 2, VP.Y(gx) + 7, 'furo ø1,6\n(vareta)', 1.9)
    S.text(VP.X(r) + 2, VP.Y(L) - 4, 'chanfro\n0,5x45°', 1.9)
    S.text(VP.X(0), VP.Y(0) - 3, 'lado do servo', 1.9, ha='center', va='top')
    S.text(VP.X(0), VP.Y(L) + 10, 'ponta (vai no tubo)', 1.9, ha='center')
    # ================= notas =================
    notes(S, 222, 104, 'Notas da trava', [
        f'Espiga: {T.L_ESPIGA:.0f} de comprimento ({T.X_ESP_FIM - 250:.0f} no tubo, mais a antepara de {T.T_ANT_COIFA:.0f}); sem ressalto; entram A, B e C. Imprimir em pé, 100% na parede.',
        f'Furar o tubo ø4,2 em x {M.X_TRAVA:.0f} ({M.X_TRAVA - 250:.0f} da boca) com a coifa montada e alinhada pela marca de 0°. Pino desliza na bossa (ø4,1).',
        f'Servo entra por trás, sem o chifre; a caixa avança {230 - M.X_SERVO_FUNDO:.0f} mm para dentro da coifa; orelhas na face x {M.X_ORELHA:.0f} das nervuras.\nVaretas de corda de piano ø1,5 com dobra em Z: 28,9 entre centros (pino 0°) e 20,6 (pino 180°). Travado = chifre na linha 90°-270°.',
        f'Carga nos pinos: mola {M.F_ARMADA:.0f} N + inércia ~10 N. Esmagamento na fibra 22 MPa. Para soltar (atrito 0,3) o servo precisa\nde ~' + f'{5.2 * (M.F_ARMADA + 10) / 170:.1f}'.replace('.', ',') + ' kg·cm; o MG996R dá 9,4 a 4,8 V (FS ' + f'{9.4 / (5.2 * (M.F_ARMADA + 10) / 170):.1f}'.replace('.', ',') + '). Lubrificar os pinos com PTFE seco.',
        f'A carga útil (0,5 kg no modelo) vai para x {M.X_CARGA:.0f}-{M.X_CARGA + M.L_CARGA:.0f}, na frente do servo, num suporte colado na coifa (sai a barra M5 central).',
        'O grampo U (9) amarra a coifa no cordão: depois da ejeção ela continua presa ao foguete e desce junto (folha 4).',
    ], h=2.0, lh=3.45)
    S.save(pdf, png)


if __name__ == '__main__':
    from matplotlib.backends.backend_pdf import PdfPages
    with PdfPages('saida/f2.pdf') as pdf:
        folha2(pdf, 'saida/folha2.png')
