"""Motor do Teiu: SO O CONTORNO EXTERNO, para o motor aparecer como referencia nos desenhos.
O projeto do motor (tampas, roscas, tubeira, graos) nao faz parte deste pacote. Aqui ficam apenas as medidas de encaixe
que a estrutura usa: caixa o50,8 x 363, pontas e flanges o55 e o cone externo da tubeira. Tudo desenhado cheio, sem o interior."""
U_NOZ = 330.5                       # origem da tubeira, a partir da ponta dianteira da caixa


def case_region(teeth=False):       # caixa, cheia ate o eixo
    return [(0.0, 27.5), (22.0, 27.5), (25.6, 25.4), (337.4, 25.4), (341.0, 27.5), (363.0, 27.5), (363.0, 0.0), (0.0, 0.0)]


def bulk_region(teeth=False):       # flange da frente
    return [(4.0, 0.0), (4.0, 27.5), (0.0, 27.5), (0.0, 0.0)]


def noz_region(teeth=False):        # flange de tras e cone externo da tubeira
    return [(32.5, 0.0), (32.5, 27.5), (36.5, 27.5), (36.5, 16.0), (76.1, 20.0), (76.1, 0.0)]


def ins_region():                   # sem interior neste pacote
    return [(33.0, 0.0), (33.0, 0.01), (33.1, 0.01), (33.1, 0.0)]
