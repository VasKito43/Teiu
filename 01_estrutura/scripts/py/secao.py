"""Corte longitudinal completo da estrutura rev. 1 (recuperacao com mola rev. 2 + discos de compensado e de aluminio 2 mm; aletas de G10/FR-4 2 mm).
Usado na folha 1 (conjunto), na vista explodida da folha 2 e nos detalhes."""
import math
import teiu as T, parts as P, mola as M, pecas_mola as PM
from drawlib import mpoly, mrect, MAT
import fix as FX

DASH = (0, (3, 2))

def pacote_rec(V, lw=0.3):
    """pacote da recuperacao rev. 2 (mesmas posicoes da folha 1 da recuperacao)"""
    c = PM.COR; d = M.DX
    V.rect(334 + d, -26, 345 + d, 26, fc=c['cord']['fc'], ec=c['cord']['ec'], lw=lw * 0.6, hatch='oo', z=1)
    V.rect(361 + d, -33, 375 + d, 33, fc=c['drogue']['fc'], ec=c['drogue']['ec'], lw=lw * 0.6, z=2)
    V.rect(375 + d, -35.5, 510 + d, 35.5, fc=c['main']['fc'], ec=c['main']['ec'], lw=lw * 0.6, z=2)
    V.rect(510 + d, -34, M.X_PISTAO_ARM - M.T_PISTAO, 34, fc=c['cord']['fc'], ec=c['cord']['ec'], lw=lw * 0.6, hatch='oo', z=2)

def pinos_armar(V, lw=0.3):
    for s in (1, -1):
        V.rect(M.X_PINO_ARMAR - 2, s * (M.PISTAO_OD / 2 - M.T_SAIA - 0.8), M.X_PINO_ARMAR + 2, s * (T.R_EXT + 2.5), fc=MAT['nailon']['fc'], ec=MAT['nailon']['ec'], lw=lw * 0.6, z=7)
        V.rect(M.X_PINO_ARMAR - 4, s * (T.R_EXT + 2.5), M.X_PINO_ARMAR + 4, s * (T.R_EXT + 4.0), fc=MAT['nailon']['fc'], ec=MAT['nailon']['ec'], lw=lw * 0.6, z=7)

def desenha_empuxo(V, lw=0.35, rebatidos=True):
    for pg in P.empuxo():
        mpoly(V, pg, 'comp', mirror=True, lw=lw)
    if rebatidos:
        xb = T.X_EMPUXO + T.T_COMP
        for s in (1, -1):
            V.rect(xb, s * T.R_HASTE - 10, xb + 1.2, s * T.R_HASTE + 10, fc=MAT['aco']['fc'], ec=MAT['aco']['ec'], lw=lw * 0.5, ls=DASH, z=5)
            V.rect(xb + 1.2, s * T.R_HASTE - 4, xb + 5.2, s * T.R_HASTE + 4, fc=MAT['aco']['fc'], ec=MAT['aco']['ec'], lw=lw * 0.5, ls=DASH, z=5)

def barras(V, lw=0.35, cheio=False):
    x1 = T.X_EMPUXO + T.T_COMP + 5.2
    for s in (1, -1):
        if cheio:
            V.rect(T.X_TAMPA - 16, s * T.R_HASTE - 2.5, x1, s * T.R_HASTE + 2.5, fc=MAT['aco']['fc'], ec=MAT['aco']['ec'], lw=lw * 0.7, z=4)
        else:
            V.rect(T.X_TAMPA - 16, s * T.R_HASTE - 2.5, x1, s * T.R_HASTE + 2.5, fc='none', ec='0.3', lw=lw * 0.7, ls=DASH, z=3)

def desenha_anel_traseiro(V, lw=0.35, rebatidos=True):
    for pg, mat in P.anel_traseiro():
        mpoly(V, pg, mat, mirror=True, lw=lw)
    # parafuso M3 passante a 0 grau (no plano): cabeca ISO 7380 na face de tras do labio, porca + arruela na frente do disco 1
    r = T.R_M3_ANEL
    V.rect(T.X_ANEL - 6.0, r - 1.5, T.X_ANEL_FIM, r + 1.5, fc=MAT['aco']['fc'], ec=MAT['aco']['ec'], lw=lw * 0.5, z=5.5)
    V.rect(T.X_ANEL_FIM, r - 2.85, T.X_ANEL_FIM + 1.65, r + 2.85, fc=MAT['aco']['fc'], ec=MAT['aco']['ec'], lw=lw * 0.5, z=6)
    V.rect(T.X_ANEL - 2.9, r - 2.75, T.X_ANEL, r + 2.75, fc=MAT['aco']['fc'], ec=MAT['aco']['ec'], lw=lw * 0.5, z=6)
    if rebatidos:
        # parafuso M4 radial (135/225/315 rebatido embaixo) na porca cativa do rasgo, na junta dos 2 discos (x 1122)
        x = T.X_PARAF_ANEL
        FX.paraf_radial(V, x, T.R_EXT, 8, 4, s=-1, lw=lw * 0.8)
        # porca M4 cativa do botao traseiro (45 graus, rebatida em cima)
        V.rect(x - 3.5, T.R_PORCA_M4 - 3.2, x + 3.5, T.R_PORCA_M4, fc=MAT['aco']['fc'], ec='k', lw=lw * 0.6, z=8)
        V.rect(x - 3.5, -T.R_PORCA_M4, x + 3.5, -(T.R_PORCA_M4 - 3.2), fc=MAT['aco']['fc'], ec='k', lw=lw * 0.6, z=8)

def desenha_cauda(V, lw=0.35):
    """casca impressa (rev. 1.5) e forro. Em cima (0 grau) o corte passa num dos recortes do forro; embaixo (180) o forro e inteiro"""
    mpoly(V, P.cauda_casca(), T.MAT_CAUDA, mirror=True, lw=lw * 0.7)
    mpoly(V, P.cauda_forro(recorte=True), 'ceramico', lw=lw * 0.5)
    mpoly(V, [(x, -r) for x, r in P.cauda_forro()], 'ceramico', lw=lw * 0.5)

def corte(V, motor=True, rec=True, elet=True, lw=0.35, aletas=True, detalhe=True):
    # coifa em 2 pecas com a trava rev. 4 (trava.py) e antepara de compensado
    PM.desenha_coifa_trava(V, lw=lw, carga=True, rebatidos=detalhe, cabo=detalhe)
    # tubos, anel de chaves, luva
    for x0, x1 in ((T.X_TUBO_SUP, T.X_BANDA), (T.X_TUBO_INF, T.X_TUBO_INF_FIM)):
        mpoly(V, P.tubo(x0, x1), 'fibra', mirror=True, lw=lw)
    mpoly(V, P.banda(), 'petg', mirror=True, lw=lw)
    mpoly(V, P.luva(), 'petg', mirror=True, lw=lw)
    # pistao + mola armada + assento + tampa + grampo U + borboletas
    PM.desenha_baia(V, armado=True, lw=lw, rebatidos=detalhe)
    if rec:
        pacote_rec(V, lw)
    if detalhe:
        pinos_armar(V, lw)
    desenha_empuxo(V, lw, rebatidos=detalhe)
    barras(V, lw)
    if elet:
        V.rect(T.X_ELET_INI + 4, -1.25, T.X_ELET_FIM - 4, 1.25, fc=MAT['petg']['fc'], ec=MAT['petg']['ec'], lw=lw, z=3)
        for s in (1, -1):
            V.rect(T.X_ELET_INI + 12, s * 1.25, T.X_ELET_FIM - 14, s * 24, fc='none', ec='0.35', lw=lw * 0.7, ls=(0, (2, 1.5)), z=3)
    if motor:
        for pg, k in ((P.motor_caixa(), 'motor'), (P.motor_tampa(), 'motor'), (P.motor_tubeira(), 'motor'), (P.motor_inserto(), 'grafite')):
            mpoly(V, pg, k, mirror=True, lw=lw * 0.7)
        for pg in P.espacador():
            mpoly(V, pg, 'comp', mirror=True, lw=lw * 0.8, z=3)
        mpoly(V, P.anel_centragem(), 'al', mirror=True, lw=lw * 0.6, z=3)
    desenha_anel_traseiro(V, lw, rebatidos=detalhe)
    mpoly(V, P.junta(), 'ceramico', mirror=True, lw=lw * 0.6, z=4)
    desenha_cauda(V, lw)
    if detalhe:
        # botoes de trilho (45 graus) rebatidos no lado de cima
        FX.botao_trilho(V, T.X_BOTAO_FRENTE, L_paraf=14, lw=lw * 0.8)
        FX.botao_trilho(V, T.X_PARAF_ANEL, L_paraf=14, lw=lw * 0.8)
    if aletas:
        f = P.aleta()
        mpoly(V, f, 'g10', lw=lw)
        mpoly(V, [(x, -y) for x, y in f], 'g10', lw=lw)
        for s in (1, -1):
            V.poly([(T.X_ALETA - 6, s * T.R_EXT), (T.X_ALETA, s * T.R_EXT), (T.X_ALETA, s * (T.R_EXT + 6))], fc=MAT['epoxi']['fc'], ec=MAT['epoxi']['ec'], lw=0.2, z=3)


def modulo(V, nome, lw=0.3):
    """desenha so um modulo (vista explodida)."""
    if nome == 'coifa':
        PM.desenha_coifa_trava(V, lw=lw, carga=True, rebatidos=False, cabo=False)
    elif nome == 'tubo_sup':
        mpoly(V, P.tubo(T.X_TUBO_SUP, T.X_BANDA), 'fibra', mirror=True, lw=lw)
    elif nome == 'rec':
        pacote_rec(V, lw)
    elif nome == 'tampa':
        PM.desenha_baia(V, armado=True, lw=lw, rebatidos=False)
        V.rect(T.X_ELET_INI + 4, -1.25, T.X_ELET_FIM - 4, 1.25, fc=MAT['petg']['fc'], ec=MAT['petg']['ec'], lw=lw, z=3)
        for s in (1, -1):
            V.rect(T.X_ELET_INI + 12, s * 1.25, T.X_ELET_FIM - 14, s * 24, fc='none', ec='0.35', lw=lw * 0.7, ls=(0, (2, 1.5)), z=3)
        barras(V, lw, cheio=True)
    elif nome == 'inferior':
        mpoly(V, P.tubo(T.X_TUBO_INF, T.X_TUBO_INF_FIM), 'fibra', mirror=True, lw=lw)
        mpoly(V, P.banda(), 'petg', mirror=True, lw=lw)
        mpoly(V, P.luva(), 'petg', mirror=True, lw=lw)
        desenha_empuxo(V, lw, rebatidos=False)
        f = P.aleta()
        mpoly(V, f, 'g10', lw=lw); mpoly(V, [(x, -y) for x, y in f], 'g10', lw=lw)
    elif nome == 'motor':
        for pg, k in ((P.motor_caixa(), 'motor'), (P.motor_tampa(), 'motor'), (P.motor_tubeira(), 'motor'), (P.motor_inserto(), 'grafite')):
            mpoly(V, pg, k, mirror=True, lw=lw * 0.7)
        for pg in P.espacador(-30.0):
            mpoly(V, pg, 'comp', mirror=True, lw=lw * 0.8, z=3)
        mpoly(V, P.anel_centragem(), 'al', mirror=True, lw=lw * 0.6, z=3)
    elif nome == 'cauda':
        desenha_anel_traseiro(V, lw, rebatidos=False)
        mpoly(V, P.junta(), 'ceramico', mirror=True, lw=lw * 0.6, z=4)
        desenha_cauda(V, lw)
