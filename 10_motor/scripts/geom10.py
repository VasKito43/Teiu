"""Geometria do motor Teiu, rev. 10 (cano 50 x 3, 320 mm, anel O do lado de fora da rosca).
Meia-secao de cada peca em (x, r), mm. Tubeira: x = 0 na frente. Tampa: x = 0 na face externa. Caixa: x = 0 na ponta da frente."""
from math import tan, radians, pi
T30, T12 = tan(radians(30)), tan(radians(12))
# ---- cano e pontas
OD, ID, LC = 50.0, 44.0, 320.0
D_SEDE = 46.4                    # assento do anel O (H8)
D_CHANF = 47.8; L_CHANF = (D_CHANF - D_SEDE) / 2 / tan(radians(20))
L_SEDE = 9.5                     # fim do assento, a partir da boca
ROSCA, PASSO = 46.0, 1.5
D_MENOR = 44.4                   # furo da rosca interna (6H: 44,376 a 44,676)
L_ROSCA_CX = 22.5; L_FURO_ROSCA = 25.0
# ---- fechos (tampa e tubeira usam a mesma ponta)
FL, D_FL = 4.0, 55.0             # flange: encaixa na estrutura do foguete
INS = 22.0                       # quanto entra no cano
G_INI, G_FIM, D_CANAL = 3.2, 7.2, 41.6
L_COLAR = 9.0; L_ALIV = 11.0; D_ALIV = 43.8; D_RAIZ = 46.0 - 1.0825 * 1.5 * 1.1339  # raiz externa ~44,16
# ---- graos
D_GR, D_NU, L_GR, N_GR = 41.7, 16.0, 65.7, 4
ESP, DISCO = 3.0, 3.0
D_LIN = 43.7
# ---- tubeira
DT, D_ENT, L_GARG, D_JUN_ENT, D_SAI = 10.0, 40.0, 3.0, 24.0, 25.5
Z_T1 = (D_ENT - DT) / 2 / T30; Z_T2 = Z_T1 + L_GARG
Z_I1 = (D_ENT - D_JUN_ENT) / 2 / T30; Z_I2 = 45.5
D_JUN_SAI = DT + 2 * (Z_I2 - Z_T2) * T12
L_TUB = Z_T2 + (D_SAI - DT) / 2 / T12
D_PESC, D_SAI_EXT, R_PESC = 32.0, 36.0, 3.0
# ---- tampa
E_PLACA, D_CAV = 9.0, 33.0
L_TAMPA = FL + INS
L_MOTOR = FL + LC + (L_TUB - INS)


def plug_ext(y0, s):             # contorno externo da ponta que entra, do flange (y0) para dentro; s = sentido
    p = [(0, D_SEDE), (G_INI, D_SEDE), (G_INI, D_CANAL), (G_FIM, D_CANAL), (G_FIM, D_SEDE), (L_COLAR, D_SEDE), (L_COLAR, D_ALIV), (L_ALIV, D_ALIV), (L_ALIV, ROSCA), (INS - 1, ROSCA), (INS, ROSCA - 2)]
    return [(y0 + s * y, d / 2) for y, d in p]


def tampa():
    return [(0, D_CAV / 2), (0, D_FL / 2), (FL, D_FL / 2)] + plug_ext(FL, 1) + [(L_TAMPA, 0), (L_TAMPA - E_PLACA, 0), (L_TAMPA - E_PLACA, D_CAV / 2)]


def tubeira():
    ext = plug_ext(INS, -1)[::-1]
    return [(0, D_ENT / 2)] + ext + [(INS, D_FL / 2), (INS + FL, D_FL / 2), (INS + FL, D_PESC / 2 + R_PESC), (INS + FL + 0.9, D_PESC / 2 + 0.9), (INS + FL + R_PESC, D_PESC / 2),
            (L_TUB, D_SAI_EXT / 2), (L_TUB, D_SAI / 2), (Z_I2, D_JUN_SAI / 2), (Z_I2, D_JUN_ENT / 2), (Z_I1, D_JUN_ENT / 2)]


def inserto():
    return [(Z_I1, D_JUN_ENT / 2), (Z_I2 - 0.1, D_JUN_ENT / 2), (Z_I2 - 0.1, D_JUN_SAI / 2), (Z_T2, DT / 2), (Z_T1, DT / 2)]


def ponta(x0, s):
    p = [(0, D_CHANF), (L_CHANF, D_SEDE), (L_SEDE, D_SEDE), (L_SEDE, ROSCA), (L_ROSCA_CX, ROSCA), (L_ROSCA_CX, D_MENOR), (L_FURO_ROSCA, D_MENOR), (L_FURO_ROSCA, ID)]
    return [(x0 + s * y, d / 2) for y, d in p]


def caixa():
    return [(0, OD / 2)] + ponta(0, 1) + ponta(LC, -1)[::-1] + [(LC, OD / 2)]


def vol(poly):                   # cm3, Pappus: V = 2 pi * integral(r dA)
    s = 0.0
    for (x1, r1), (x2, r2) in zip(poly, poly[1:] + poly[:1]):
        s += (x2 - x1) * (r1 * r1 + r1 * r2 + r2 * r2) / 6
    return abs(2 * pi * s) / 1000


AL, GRAF, PAPEL = 2.70, 1.80, 0.75


def massas():
    from math import pi as p
    m = {}
    # a rosca foi desenhada pelo diametro maior; desconta metade do filete
    fil = p * ROSCA * 0.5 * 0.92 * (INS - L_ALIV - 1) / 1000 * AL
    filc = p * ROSCA * 0.5 * 0.81 * (L_ROSCA_CX - L_SEDE) / 1000 * AL
    m['caixa'] = vol(caixa()) * AL + 2 * filc
    m['tampa'] = vol(tampa()) * AL - fil
    m['tubeira'] = vol(tubeira()) * AL - fil
    m['inserto'] = vol(inserto()) * GRAF
    m['liner'] = N_GR * p / 4 * (D_LIN**2 - D_GR**2) * L_GR / 1000 * PAPEL
    m['disco e espacadores'] = (p / 4 * D_LIN**2 * DISCO + 3 * p / 4 * (D_LIN**2 - 40**2) * ESP) / 1000 * PAPEL
    m['aneis O, graxa, vedacao'] = 8.0
    m['propelente'] = N_GR * p / 4 * (D_GR**2 - D_NU**2) * L_GR / 1000 * 1.841 * 0.95
    return m


if __name__ == '__main__':
    print(f'garganta x {Z_T1:.2f} a {Z_T2:.2f} | inserto {Z_I1:.2f} a {Z_I2:.2f}, junta de saida {D_JUN_SAI:.2f} | tubeira {L_TUB:.2f} | motor montado {L_MOTOR:.2f}')
    folga = LC - 2 * INS - DISCO - N_GR * L_GR - 3 * ESP
    print(f'folga axial dos graos {folga:.2f} mm | gola do cano no assento {(OD - D_SEDE) / 2:.2f} mm, no fundo da rosca {(OD - ROSCA) / 2:.2f} mm')
    m = massas(); [print(f'  {k:26s}{v:7.1f} g') for k, v in m.items()]
    s = sum(v for k, v in m.items() if k != 'propelente'); print(f'  vazio {s:.0f} g | carregado {s + m["propelente"]:.0f} g')
