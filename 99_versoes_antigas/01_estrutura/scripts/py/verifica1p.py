"""Botao em 1 peca: 1 botao so segurando o foguete, e folga. 24/12/2026. Contas de mao (N, mm, MPa)."""
import math
from botao1p import *
W = 3.783 * 9.81; CG, XF, XT = 697., 665., 1122.; D_CG = 38.5 + Z_TUBO; Z4 = math.pi / 32 * 3.14 ** 3
I = lambda D, d: math.pi / 64 * (D ** 4 - d ** 4)
zc = Z_ABA - T_ABA / 2; m2 = W * (Z_TUBO - zc); braco = .42 * D_BASE; F = W * (D_CG - zc) / (.85 * D_ABA); mt = W * (D_CG - Z_TUBO) + m2
print(f'peso {W:.1f} N')
for n, Dp, zt in (('impressa', DP_I, Z_CONE), ('metal', DP_M, Z_OMB)):
    m1 = W * (zt - zc); k = 1 + 2 * XF / (XT - XF); a, b = BOCA - Dp, CANAL - AB; g = b / (D_ABA / 2 + (BOCA if n == 'impressa' else D_BASE) / 2)
    print(f'{n}: A vertical amparado: pescoco sozinho {m1 * Dp / 2 / I(Dp, FURO):.1f} MPa, M4 sozinho {m2 / Z4:.0f} MPa')
    print(f'   B vertical sem amparo: borda da aba {F:.0f} N, flexao da aba {F * 2.2 / (9 * T_ABA ** 2 / 6):.1f} MPa; pescoco sozinho {(W * (D_CG - zt) + m1) * Dp / 2 / I(Dp, FURO):.0f} MPa')
    print(f'   folga lado {a:.2f}, frente-tras {b:.2f} | nariz {a * k:.1f} e {b * k:.1f} | giro {math.degrees(g):.2f} graus = {g * 93.9:.1f} na ponta da aleta')
print(f'B: M4 puxa {mt / braco:.0f} N, porca no compensado {mt / braco / 27.9:.1f} MPa (~20) | C deitado, so o da frente: {W + W * (CG - XF) / braco:.0f} N no inserto (~470)')
# pescoco e M4 dobram juntos: cada um leva a parte da sua rigidez (EI). PETG-CF entre camadas ~2500 MPa, latao 100000, inox 193000
for n, Dp, E, zt in (('impressa', DP_I, 2500, Z_CONE), ('metal', DP_M, 100000, Z_OMB)):
    ep, eb = E * I(Dp, FURO), 193000 * I(3.3, 0); q = eb / (ep + eb)
    for caso, M in (('A vertical amparado', W * (zt - zc)), ('B vertical sem amparo', W * (D_CG - zc)), ('C deitado, so o da frente', W * (CG - XF))):
        print(f'{n:9s} {caso:26s} momento {M / 1000:.2f} N.m: M4 {q * M / Z4:.0f} MPa (450), pescoco {(1 - q) * M * Dp / 2 / I(Dp, FURO):.0f} MPa ({"20" if n == "impressa" else "200"})')
