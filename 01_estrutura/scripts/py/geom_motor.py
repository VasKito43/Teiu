"""Motor I360-E rev. 10: SO O CONTORNO EXTERNO, para o motor aparecer como referencia nos desenhos da estrutura.
Medidas de encaixe: cano o50 x 320 reto, flanges o55 x 4 nas duas pontas e o cone externo da tubeira. Tudo desenhado cheio, sem o interior.
O projeto do motor esta em 10_motor (medidas em 10_motor/scripts/geom10.py)."""
U_NOZ = 298.0                       # origem da tubeira, a partir da ponta dianteira do cano (320 - 22)


def case_region(teeth=False):       # cano, cheio ate o eixo
    return [(0.0, 25.0), (320.0, 25.0), (320.0, 0.0), (0.0, 0.0)]


def bulk_region(teeth=False):       # flange da frente
    return [(4.0, 0.0), (4.0, 27.5), (0.0, 27.5), (0.0, 0.0)]


def noz_region(teeth=False):        # flange de tras e cone externo da tubeira
    return [(22.0, 0.0), (22.0, 27.5), (26.0, 27.5), (26.0, 19.0), (26.9, 16.9), (29.0, 16.0), (65.4, 18.0), (65.4, 0.0)]


def ins_region():                   # sem interior aqui
    return [(23.0, 0.0), (23.0, 0.01), (23.1, 0.01), (23.1, 0.0)]
