"""Pecas da recuperacao com mola (rev. 3): perfis no plano 0-180 graus (x, r) e funcoes de desenho reutilizaveis."""
import math
import teiu as T, parts as P, mola as M
from drawlib import mpoly, mrect, MAT

PI = math.pi
R_I, R_E = T.R_INT, T.R_EXT                       # tubo 37,55 / 38,5
X_ANT = T.X_ANT_COIFA                              # 278 (antepara 278-290, 2 discos de compensado 6 mm)
T_ANT = T.T_ANT_COIFA

# cores extras (pecas compradas e pacote)
COR = dict(servo=dict(fc='#5b5f66', ec='#202226'), chifre=dict(fc='#f4f4f4', ec='#333333'),
           drogue=dict(fc='#fdd08a', ec='#a0701a'), main=dict(fc='#f9b7a0', ec='#a04a2a'),
           cord=dict(fc='#d6c8f0', ec='#5a3a9a'), cabo=dict(fc='#e8b400', ec='#6b5200'),
           conector=dict(fc='#222222', ec='#000000'), mola=dict(fc='#8a96a8', ec='#2a2f38'))

# ---------------- coifa em 2 pecas + trava rev. 4 ----------------
from trava import desenha_coifa_trava

def desenha_tubo(V, x0, x1, lw=0.35):
    mpoly(V, P.tubo(x0, x1), 'fibra', mirror=True, lw=lw)

def desenha_furo_tubo(V, x, d, lw=0.3, s=(1, -1)):
    for k in s:
        V.rect(x - d / 2, k * R_I, x + d / 2, k * R_E, fc='white', ec='k', lw=lw * 0.6, z=3)

# ---------------- pistao, mola, assento ----------------
def pistao_perfil(xf):
    """meio corte do pistao; xf = face de tras do fundo (onde a mola apoia)."""
    ro = M.PISTAO_OD / 2; ri = ro - M.T_SAIA; rf = M.FURO_PISTAO / 2
    x0 = xf - M.T_PISTAO; x1 = xf + M.L_SAIA
    return [(x0, rf), (x0, ro - 0.5), (x0 + 0.5, ro), (x1, ro), (x1, ri), (xf, ri), (xf, rf)]

def garra_pistao(xf):
    """garra (fora do plano, rebatida) que prende a ultima espira contra o fundo do pistao"""
    ri = M.PISTAO_OD / 2 - M.T_SAIA
    d = M.D_ARAME
    rl, rp = M.R_GARRA_LABIO, M.R_GARRA_PAREDE
    return [(xf, ri), (xf + d + 4.0, ri), (xf + d + 4.0, rl), (xf + d + 0.5, rl), (xf + d + 0.5, rp), (xf, rp)]

def assento_perfil():
    ro = M.ASSENTO_OD / 2; ri = M.ASSENTO_ID / 2
    return [(M.X_ASSENTO, ri), (M.X_TAMPA, ri), (M.X_TAMPA, ro), (M.X_ASSENTO + 0.5, ro), (M.X_ASSENTO, ro - 0.5)]

def garra_assento():
    ri = M.ASSENTO_ID / 2
    d = M.D_ARAME
    xa = M.X_ASSENTO
    rl, rp = M.R_GARRA_LABIO, M.R_GARRA_PAREDE
    return [(xa, rp), (xa - d - 0.5, rp), (xa - d - 0.5, rl), (xa - d - 4.0, rl), (xa - d - 4.0, 35.2), (xa, 35.2)]

def mola_secao(V, x_topo, x_base, lw=0.3, plano=True):
    """mola no corte: circulos do arame dos dois lados (0 e 180 graus) com o passo correto para o comprimento x_base - x_topo.
    x_topo = face do pistao (menor x), x_base = face do assento. As espiras de ponta sao fechadas."""
    L = x_base - x_topo
    d = M.D_ARAME; Rm = M.D_MEDIO / 2
    p = (L - 2 * d) / M.N_ATIVAS          # passo das espiras ativas
    # posicao axial do centro do arame em funcao do angulo da helice (voltas): 0..N_TOTAL
    def xa(turn):
        # 1a volta fechada (passo d), ativas, ultima fechada
        if turn <= 1: return x_base - d / 2 - d * turn
        if turn <= 1 + M.N_ATIVAS: return x_base - d / 2 - d - p * (turn - 1)
        return x_base - d / 2 - d - p * M.N_ATIVAS - d * (turn - 1 - M.N_ATIVAS)
    pts = []
    n = 0.0
    out = []
    # cortes: angulo 0 grau (lado +r) a cada volta inteira; 180 graus (lado -r) a cada meia volta
    t = 0.0
    while t <= M.N_TOTAL + 1e-6:
        x = xa(t)
        s = 1 if abs((t % 1.0)) < 1e-6 else -1
        if x_topo + d / 2 - 0.01 <= x <= x_base - d / 2 + 0.01:
            out.append((x, s * Rm))
        t += 0.5
    for x, y in out:
        V.circle(x, y, d / 2, fc=COR['mola']['fc'], ec=COR['mola']['ec'], lw=lw * 0.7, z=6)
    # linhas de fundo (lado de tras das espiras), finas
    for (xa_, ya_), (xb_, yb_) in zip(out[:-1], out[1:]):
        V.line([xa_, xb_], [ya_, yb_], lw=0.25, c='0.55', zorder=2)
    return out

def desenha_baia(V, armado=True, lw=0.35, pacote=True, tampa=True, rebatidos=True):
    """pistao + mola + assento + tampa + grampo U + porcas borboleta (corte 0-180)"""
    xf = M.X_PISTAO_ARM if armado else M.X_PISTAO_LIV
    mpoly(V, pistao_perfil(xf), 'petg', mirror=True, lw=lw)
    mpoly(V, assento_perfil(), 'petg', mirror=True, lw=lw)
    if rebatidos:
        mpoly(V, garra_pistao(xf), 'petg', lw=lw * 0.7, ls=(0, (2, 1)), z=5)
        mpoly(V, garra_assento(), 'petg', lw=lw * 0.7, ls=(0, (2, 1)), z=5)
    mola_secao(V, xf, M.X_ASSENTO, lw=lw)
    if tampa:
        t1, t2 = P.tampa()
        mpoly(V, t1, 'comp', mirror=True, lw=lw)
        mpoly(V, t2, 'comp', mirror=True, lw=lw)
        for pg in P.grampo_u(T.X_TAMPA, -1):
            mpoly(V, pg, 'aco', lw=lw * 0.7, z=4)
        # porcas borboleta + contraporcas a 90/270 (fora do plano: tracejado em r 22)
        for s in (1, -1):
            V.rect(T.X_TAMPA - 13, s * 22 - 4, T.X_TAMPA, s * 22 + 4, fc='none', ec='0.3', lw=lw * 0.6, ls=(0, (2, 1.2)), z=5)
            V.rect(T.X_TAMPA - 16, s * 22 - 2.5, T.X_TAMPA + 12, s * 22 + 2.5, fc='none', ec='0.3', lw=lw * 0.6, ls=(0, (2, 1.2)), z=5)
