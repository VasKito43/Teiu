"""Pecas da recuperacao com mola (rev. 2): perfis no plano 0-180 graus (x, r) e funcoes de desenho reutilizaveis."""
import math
import teiu as T, parts as P, mola as M
from drawlib import mpoly, mrect, MAT

PI = math.pi
R_I, R_E = T.R_INT, T.R_EXT                       # tubo 37,55 / 38,5
ESP_RO, ESP_RI = T.ESPIGA_OD / 2, T.ESPIGA_ID / 2  # 37,4 / 34,4
X_ESP0, X_ESP1 = T.X_ESPIGA, T.X_ESP_FIM           # 230 / 326
X_ANT = T.X_ANT_COIFA                              # 278 (antepara 278-290, 2 discos de compensado 6 mm)
T_ANT = T.T_ANT_COIFA

# cores extras (pecas compradas e pacote)
COR = dict(servo=dict(fc='#5b5f66', ec='#202226'), chifre=dict(fc='#f4f4f4', ec='#333333'),
           drogue=dict(fc='#fdd08a', ec='#a0701a'), main=dict(fc='#f9b7a0', ec='#a04a2a'),
           cord=dict(fc='#d6c8f0', ec='#5a3a9a'), cabo=dict(fc='#e8b400', ec='#6b5200'),
           conector=dict(fc='#222222', ec='#000000'), mola=dict(fc='#8a96a8', ec='#2a2f38'))

# ---------------- espiga rev. 1 ----------------
def espiga_parede():
    return [(X_ESP0, ESP_RI), (X_ESP1, ESP_RI), (X_ESP1, ESP_RO), (X_ESP0, ESP_RO)]

def bossa_pino():
    a, t, h = M.BOSSA_PINO
    return [(M.X_TRAVA - a / 2, ESP_RI - h), (M.X_TRAVA + a / 2, ESP_RI - h), (M.X_TRAVA + a / 2 + h, ESP_RI), (M.X_TRAVA - a / 2, ESP_RI)]   # rampa de 45 graus atras (sem suporte)

def bossa_m4():
    """bossa de 1 inserto M4 (fora do plano; desenhar rebatida em r 29)"""
    r = M.R_PARAF_ANTEPARA
    return [(X_ESP1 - 8, r - 5), (X_ESP1, r - 5), (X_ESP1, ESP_RI), (X_ESP1 - 8, ESP_RI)]

def pino(r_ponta, x=M.X_TRAVA, s=1):
    d = M.PINO_D / 2
    r0 = r_ponta - M.PINO_L
    return [(x - d, s * r0), (x + d, s * r0), (x + d, s * (r_ponta - 0.5)), (x + d - 0.5, s * r_ponta), (x - d + 0.5, s * r_ponta), (x - d, s * (r_ponta - 0.5))]

def desenha_coifa_trava(V, lw=0.35, carga=True, rebatidos=True, cabo=True, destravado=False):
    """corte no plano 0-180 da base da coifa: espiga rev. 1, servo, chifre, pinos, antepara, grampo U."""
    mpoly(V, P.coifa_petg(), 'petg', mirror=True, lw=lw)
    mpoly(V, P.coifa_fibra(), 'epoxi', mirror=True, lw=lw * 0.3)      # acabamento 0,15 (rev. 1.3: sem fibra; casca e espiga numa peca so)
    mpoly(V, bossa_pino(), 'petg', mirror=True, lw=lw)
    for k in range(2):
        xa = X_ANT + k * T.T_COMP
        mpoly(V, [(xa, T.D_ANT_COIFA / 2), (xa + T.T_COMP, T.D_ANT_COIFA / 2), (xa + T.T_COMP, 0), (xa, 0)], 'comp', mirror=True, lw=lw)
    for pg in P.grampo_u(X_ANT + T_ANT, +1):
        mpoly(V, pg, 'aco', lw=lw * 0.7, z=4)
    # porcas do grampo U (face da frente da antepara)
    for s in (1, -1):
        V.rect(X_ANT - 6, s * 15.5 - 4.5, X_ANT, s * 15.5 + 4.5, fc=MAT['aco']['fc'], ec=MAT['aco']['ec'], lw=lw * 0.6, z=4)
        V.rect(X_ANT - 9, s * 15.5 - 2.5, X_ANT - 6, s * 15.5 + 2.5, fc=MAT['aco']['fc'], ec=MAT['aco']['ec'], lw=lw * 0.6, z=4)
    if rebatidos:
        # bossa + inserto + parafuso M4 rebatidos (r 29)
        for s in (1, -1):
            mpoly(V, [(x, s * y) for x, y in bossa_m4()], 'petg', lw=lw * 0.7, ls=(0, (2, 1)))
            V.rect(X_ESP1 - 6, s * (M.R_PARAF_ANTEPARA - 2.5), X_ESP1, s * (M.R_PARAF_ANTEPARA + 2.5), fc=MAT['latao']['fc'], ec=MAT['latao']['ec'], lw=lw * 0.5, z=4)
            V.rect(X_ESP1 - 9, s * (M.R_PARAF_ANTEPARA - 1.7), X_ANT + T_ANT, s * (M.R_PARAF_ANTEPARA + 1.7), fc=MAT['aco']['fc'], ec=MAT['aco']['ec'], lw=lw * 0.5, z=5)
            V.rect(X_ANT + T_ANT, s * (M.R_PARAF_ANTEPARA - 3.5), X_ANT + T_ANT + 2.2, s * (M.R_PARAF_ANTEPARA + 3.5), fc=MAT['aco']['fc'], ec=MAT['aco']['ec'], lw=lw * 0.5, z=5)
    # nervuras do servo (atras do plano, tracejadas)
    V.rect(M.X_ORELHA - M.L_NERVURA, -11, M.X_ORELHA, 11, fc='none', ec='0.25', lw=lw * 0.7, ls=(0, (2.5, 1.5)), z=3)
    # servo (comprado: sem hachura), cortado no meio da largura
    Sv = M.SERVO
    V.rect(M.X_SERVO_FUNDO, -Sv['W'] / 2, M.X_SERVO_TOPO, Sv['W'] / 2, fc=COR['servo']['fc'], ec=COR['servo']['ec'], lw=lw, z=4)
    # orelhas vistas (atras do plano): faixa
    V.rect(M.X_ORELHA, -Sv['W'] / 2 + 1, M.X_ORELHA + Sv['T_ORELHA'], Sv['W'] / 2 - 1, fc='#7d828a', ec=COR['servo']['ec'], lw=lw * 0.5, z=5)
    # cubo do chifre e bracos (vistos de lado)
    V.rect(M.X_SERVO_TOPO, -4, M.X_TRAVA - 2.5, 4, fc=COR['chifre']['fc'], ec=COR['chifre']['ec'], lw=lw * 0.6, z=5)
    V.rect(M.X_TRAVA - 2.5, -4, M.X_TRAVA, 4, fc=COR['chifre']['fc'], ec=COR['chifre']['ec'], lw=lw * 0.6, z=5)
    r = M.trava(M.GIRO if destravado else 0)
    for g, s in ((r['g1'], 1), (r['g2'], -1)):
        # vareta (projecao no plano): do chifre ao gancho do pino
        V.line([M.X_TRAVA + 0.75, M.X_TRAVA + 0.75], [0, g[1]], lw=1.0, c='#2a2f38', zorder=6)
    for s, ponta in ((1, r['ponta1']), (-1, r['ponta2'])):
        mpoly(V, pino(ponta, s=s), 'aco', lw=lw * 0.6, z=7)
    if carga:
        V.rect(M.X_CARGA, -T.D_CARGA_MAX / 2, M.X_CARGA + M.L_CARGA, T.D_CARGA_MAX / 2, fc='none', ec='0.3', lw=lw * 0.7, ls=(0, (3, 2)), z=3)
    if cabo:
        # cabo do servo: do servo, pela antepara (300 graus, rebatido em cima) ao conector
        V.line([M.X_SERVO_FUNDO + 4, M.X_SERVO_FUNDO + 4, X_ANT + T_ANT], [Sv['W'] / 2, 26.5, 26.5], lw=0.9, c=COR['cabo']['ec'], zorder=6)
        V.rect(X_ANT + T_ANT, 23, X_ANT + T_ANT + 10, 30, fc=COR['conector']['fc'], ec='k', lw=lw * 0.6, z=6)
        V.rect(X_ANT + T_ANT + 10, 23, X_ANT + T_ANT + 20, 30, fc='#555555', ec='k', lw=lw * 0.6, z=6)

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
    return [(xf, ri), (xf + d + 4.0, ri), (xf + d + 4.0, 30.5), (xf + d + 0.5, 30.5), (xf + d + 0.5, 33.0), (xf, 33.0)]

def assento_perfil():
    ro = M.ASSENTO_OD / 2; ri = M.ASSENTO_ID / 2
    return [(M.X_ASSENTO, ri), (M.X_TAMPA, ri), (M.X_TAMPA, ro), (M.X_ASSENTO + 0.5, ro), (M.X_ASSENTO, ro - 0.5)]

def garra_assento():
    ri = M.ASSENTO_ID / 2
    d = M.D_ARAME
    xa = M.X_ASSENTO
    return [(xa, 33.0), (xa - d - 0.5, 33.0), (xa - d - 0.5, 30.5), (xa - d - 4.0, 30.5), (xa - d - 4.0, 35.2), (xa, 35.2)]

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
