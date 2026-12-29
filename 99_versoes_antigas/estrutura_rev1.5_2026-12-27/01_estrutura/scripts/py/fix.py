"""Fixadores rebatidos para o plano do corte (0/180 graus) e pecas pequenas que so aparecem nos detalhes."""
import math
import teiu as T
from drawlib import mpoly, MAT

# ISO 7380 (cabeca abaulada): d -> (dk, k)
ISO7380 = {3: (5.7, 1.65), 4: (7.6, 2.2), 5: (9.5, 2.75)}


def paraf_radial(V, x, r_face, L, d, s=+1, lw=0.3, z=6):
    """parafuso ISO 7380 radial; cabeca apoiada em r_face (lado s = +1 em cima, -1 embaixo)."""
    dk, k = ISO7380[d]
    # cabeca abaulada
    n = 14
    head = [(x - dk / 2, s * r_face)]
    for i in range(n + 1):
        a = math.pi * i / n
        head.append((x - dk / 2 * math.cos(a), s * (r_face + k * (0.35 + 0.65 * math.sin(a)))))
    head.append((x + dk / 2, s * r_face))
    mpoly(V, head, 'aco', lw=lw, z=z)
    mpoly(V, [(x - d / 2, s * r_face), (x + d / 2, s * r_face), (x + d / 2, s * (r_face - L)), (x - d / 2, s * (r_face - L))], 'aco', lw=lw, z=z)
    # linhas de rosca (diametro menor tracejado)
    V.line([x - d * 0.4, x - d * 0.4], [s * r_face, s * (r_face - L)], lw=0.15, c='w', zorder=z + 1)
    V.line([x + d * 0.4, x + d * 0.4], [s * r_face, s * (r_face - L)], lw=0.15, c='w', zorder=z + 1)


def inserto(V, x, r_out, L=6.0, D=5.7, s=+1, lw=0.3, z=5):
    mpoly(V, [(x - D / 2, s * r_out), (x + D / 2, s * r_out), (x + D / 2, s * (r_out - L)), (x - D / 2, s * (r_out - L))], 'latao', lw=lw, z=z)


def bossa(V, x, r_in_luva=T.LUVA_ID / 2, alt=4.0, w=12.0, s=+1, lw=0.3):
    mpoly(V, [(x - w / 2, s * r_in_luva), (x + w / 2, s * r_in_luva), (x + w / 2 - 1, s * (r_in_luva - alt)), (x - w / 2 + 1, s * (r_in_luva - alt))], 'petg', lw=lw, z=3)


def botao_trilho(V, x, r_face=T.R_EXT, s=+1, lw=0.3, L_paraf=12.0):
    """botao de trilho 1010 (POM) simplificado + parafuso M4 de cabeca chata escondido."""
    h1, h2, h3 = 1.6, 2.6, 2.0
    D1, D2 = 11.1, 7.9
    pts = [(x - D1 / 2, r_face), (x + D1 / 2, r_face), (x + D1 / 2, r_face + h1), (x + D2 / 2, r_face + h1), (x + D2 / 2, r_face + h1 + h2),
           (x + D1 / 2, r_face + h1 + h2), (x + D1 / 2, r_face + h1 + h2 + h3), (x - D1 / 2, r_face + h1 + h2 + h3), (x - D1 / 2, r_face + h1 + h2),
           (x - D2 / 2, r_face + h1 + h2), (x - D2 / 2, r_face + h1), (x - D1 / 2, r_face + h1)]
    mpoly(V, [(px, s * py) for px, py in pts], 'nailon', lw=lw, z=6)
    top = r_face + h1 + h2 + h3
    # parafuso M4 cabeca chata (embutido no botao)
    mpoly(V, [(x - 2, s * (top - 0.3)), (x + 2, s * (top - 0.3)), (x + 2, s * (top - 0.3 - L_paraf)), (x - 2, s * (top - 0.3 - L_paraf))], 'aco', lw=lw, z=7)
    mpoly(V, [(x - 3.8, s * (top - 0.3)), (x + 3.8, s * (top - 0.3)), (x + 2, s * (top - 2.5)), (x - 2, s * (top - 2.5))], 'aco', lw=lw, z=7)
    return top


def porca(V, x0, x1, r, w=8.0, lw=0.3, z=6):
    for s in (1, -1):
        mpoly(V, [(x0, s * r - w / 2), (x1, s * r - w / 2), (x1, s * r + w / 2), (x0, s * r + w / 2)], 'aco', lw=lw, z=z)


def furo(V, x, r0, r1, d, s=+1, z=8):
    """furo passante (apaga a parede) em branco com contorno"""
    V.rect(x - d / 2, s * r0, x + d / 2, s * r1, fc='white', ec='k', lw=0.25, z=z)


def fixadores(V, lw=0.3):
    """rev. 1: a coifa (M4 da antepara, porcas do grampo) e as borboletas ja vem de pecas_mola; o anel de empuxo nao tem parafusos;
    os botoes de trilho e o M4 do anel traseiro vem do secao.corte."""
    # --- tampa da baia: porcas do grampo U do lado da eletronica, barras M5 (rebatidas a 90/270)
    porca(V, T.X_LUVA + T.T_TAMPA_ENC, T.X_LUVA + T.T_TAMPA_ENC + 5, 15.5)
    x1 = T.X_EMPUXO + T.T_COMP + 5.2
    for s in (1, -1):
        r = T.R_HASTE * s
        mpoly(V, [(T.X_TAMPA - 16, r - 2.5), (x1, r - 2.5), (x1, r + 2.5), (T.X_TAMPA - 16, r + 2.5)], 'aco', lw=lw, z=4)
        # luvas do treno nas barras
        for xa in (T.X_ELET_INI + 4, T.X_ELET_FIM - 10):
            mpoly(V, [(xa, r - 4), (xa + 6, r - 4), (xa + 6, r + 4), (xa, r + 4)], 'petg', lw=lw, z=5)
        # arruela 5x20 + porca M5 cativas no disco B (solidas aqui, a barra esta rebatida)
        xb = T.X_EMPUXO + T.T_COMP
        mpoly(V, [(xb, r - 10), (xb + 1.2, r - 10), (xb + 1.2, r + 10), (xb, r + 10)], 'aco', lw=lw, z=6)
        mpoly(V, [(xb + 1.2, r - 4), (xb + 5.2, r - 4), (xb + 5.2, r + 4), (xb + 1.2, r + 4)], 'aco', lw=lw, z=6)
    # --- luva: 4 M4 do tubo superior (rebatidos), bossas e insertos
    for s in (1, -1):
        bossa(V, T.X_PARAF_LUVA, s=s)
        inserto(V, T.X_PARAF_LUVA, T.LUVA_OD / 2, s=s)
        paraf_radial(V, T.X_PARAF_LUVA, T.R_EXT, 6, 4, s=s)
    # bossa e inserto do botao de trilho dianteiro (45 graus, rebatido em cima)
    bossa(V, T.X_BOTAO_FRENTE, s=+1)
    inserto(V, T.X_BOTAO_FRENTE, T.LUVA_OD / 2, s=+1)
    # furos das chaves (0 e 180 graus, no plano do corte)
    for s in (1, -1):
        furo(V, T.X_FUROS_BANDA, T.LUVA_ID / 2, T.R_EXT, 5.0, s=s)
