"""Teiu - recuperacao rev. 3 (20/12/2026): ejecao por mola com trava de servo na coifa.
Rev. 2: servo e trava na base da coifa (pinos em x 262), espiga 56, tudo da baia 40 mm mais para a frente.
Rev. 4 (29/12/2026): trava nova (servo DS3235, disco e 2 bielas), em 01_estrutura/scripts/py/trava.py; coifa em 2 pecas. A mola nao mudou.
Rev. 3: mola comprada pronta (AliExpress, Ustinian-xhb, sob encomenda): 65Mn, arame 3,5, Dext 62, L0 150, 7 espiras (5 ativas),
pontas fechadas e retificadas; armada 40 mm como na rev. 2. Geometria da estrutura rev. 1 (antepara da coifa de compensado 2 x 6,
espiga 48, tampa de 2 discos de compensado, assento com parafusos 3,5 x 10).
Fonte unica dos numeros da mola, do pistao, do assento, da trava e das massas. Estacoes x em mm da ponta da coifa.
Angulos: a partir da aleta 1 (0 graus), sentido horario visto de tras (mesma convencao da estrutura rev. 0)."""
import math
import caminho
import teiu as T
PI = math.pi

# ---------------- mola comprada (aco mola 65Mn, sob encomenda no AliExpress) ----------------
# rev. 1/2: A228 d 3,5 x Dext 63,5 x L0 140, 4,3 ativas (sob medida, nao achada pronta)
G_MPA = 78500.0          # 65Mn
D_ARAME = 3.5            # d
D_EXT_MOLA = 62.0
D_MEDIO = D_EXT_MOLA - D_ARAME      # 58,5
N_ATIVAS = 5.0
N_TOTAL = N_ATIVAS + 2   # 7: pontas fechadas e retificadas
L_LIVRE = 150.0
L_ARMADA = 40.0
CURSO = L_LIVRE - L_ARMADA
D_INT_MOLA = D_MEDIO - D_ARAME      # 55
R_PORCAS = 26.6                      # borboleta + contraporca M5 em r 22 (canto do sextavado da contraporca)
FOLGA_PORCAS = D_INT_MOLA / 2 - R_PORCAS
C = D_MEDIO / D_ARAME
K = G_MPA * D_ARAME ** 4 / (8 * D_MEDIO ** 3 * N_ATIVAS)        # N/mm
F_ARMADA = K * CURSO
L_SOLIDA = N_TOTAL * D_ARAME
F_SOLIDA = K * (L_LIVRE - L_SOLIDA)
KW = (4 * C - 1) / (4 * C - 4) + 0.615 / C
def tau(F): return KW * 8 * F * D_MEDIO / (PI * D_ARAME ** 3)
SUT = 1570.0                          # MPa: fio de mola 65Mn 3,5 mm, estimativa conservadora (nao ha certificado do vendedor)
ENERGIA_J = 0.5 * K * CURSO ** 2 / 1000
PASSO = (L_LIVRE - 2 * D_ARAME) / N_ATIVAS
L_ARAME = PI * D_MEDIO * N_TOTAL
M_MOLA = PI / 4 * D_ARAME ** 2 * L_ARAME * 7.85e-3
ESBELTEZ = L_LIVRE / D_MEDIO

# ---------------- estacoes da mola, pistao e assento ----------------
X_TAMPA = T.X_TAMPA                  # 634: face de cima da tampa da baia
T_ASSENTO = 4.0
X_ASSENTO = X_TAMPA - T_ASSENTO      # 630: face de cima do assento (apoio da mola)
ASSENTO_OD, ASSENTO_ID = T.D_DESLIZ - 0.3, 56.0     # 74,5 / 56: a espira (r 27,5-31) apoia 3 dos 3,5 mm; livra as porcas (r 26,6)
PISTAO_OD = ASSENTO_OD
T_PISTAO = 3.0                        # fundo
L_SAIA = 30.0                         # saia para tras, em volta da mola
T_SAIA = 2.0
FURO_PISTAO = 24.0                    # passagem do cordao e do elo
X_PISTAO_ARM = X_ASSENTO - L_ARMADA   # 590: face de tras do fundo (armado)
X_PISTAO_LIV = X_ASSENTO - L_LIVRE    # 490: idem, mola livre
X_PINO_ARMAR = X_PISTAO_ARM + 10      # 600: 2 pinos de armar (0 e 180 graus), saem antes do voo
ANG_CABO = 315.0                      # cabo do servo: passagem na tampa, entalhes do assento e do pistao
R_PASSAGEM_CABO = 33.0
ENTALHE = (6.0, 3.5)                  # largura x profundidade do entalhe do cabo (assento e pistao)
ANG_GARRAS = (30.0, 150.0, 270.0)     # 3 garras que prendem a ultima espira (pistao e assento)
R_GARRA_PAREDE = D_EXT_MOLA / 2 + 1.25  # 32,25: face de dentro da parede da garra (rev. 1/2: 33,0)
R_GARRA_LABIO = D_EXT_MOLA / 2 - 1.25   # 29,75: raio interno do labio, cobre 1,25 do arame (rev. 1/2: 30,5)
ANG_PARAF_ASSENTO = (90.0, 210.0, 330.0)
R_PARAF_ASSENTO = 34.5

# ---------------- trava da coifa (rev. 4: medidas e contas em trava.py) ----------------
import trava as TV
SERVO, GIRO, PINO_D, PINO_L = TV.SERVO, TV.GIRO, TV.PINO_D, TV.PINO_L
X_TRAVA = TV.X_TRAVA                  # 262: plano dos pinos
DX = T.DESLOC_REC                     # -40: deslocamento da baia de recuperacao na rev. 2
X_FURO_VENT = 485.0 + DX              # 445: furo de ventilacao o2,5 (90 graus)
L_CARGA = 67.0
X_CARGA = T.X_BASE_CARGA - L_CARGA    # 144: carga util de 0,5 kg (modelo), presa na base do liberador (x 211)
X_SERVO_TOPO, X_SERVO_FUNDO, X_ORELHA = TV.X_TOPO, TV.X_FUNDO, TV.X_ORELHA      # 258 / 219,5 / 248
EIXO = (TV.EX, 0.0)                   # eixo do servo no corte (X para 90 graus, Y para 0 grau), olhando de tras
R_PINO_PONTA, R_GANCHO = TV.RP, TV.RG # 38,3 / 20,6
ANG_PARAF_ANTEPARA = (30.0, 150.0, 210.0, 330.0)
R_PARAF_ANTEPARA = 29.0               # PCD 58; 4 M4
ANG_FURO_CABO_ANT = 300.0
R_FURO_CABO_ANT = 22.0

# ---------------- massas (g) ----------------
def anel(D, d, L): return PI / 4 * (D * D - d * d) * L
RHO_PETG = 1.27e-3
V_PISTAO = anel(PISTAO_OD, FURO_PISTAO, T_PISTAO) + anel(PISTAO_OD, PISTAO_OD - 2 * T_SAIA, L_SAIA) + 3 * 300.0
M_PISTAO = V_PISTAO * RHO_PETG * 0.92
V_ASSENTO = anel(ASSENTO_OD, ASSENTO_ID, T_ASSENTO) + 3 * 300.0
M_ASSENTO = V_ASSENTO * RHO_PETG + 3 * 1.0            # + 3 parafusos para madeira 3,5 x 10 (estrutura rev. 1: o de 16 rompe o disco de baixo)

NOVOS_TUBO_SUP = [   # (nome, g, x_ini, L, raio de empacotamento m)
    ('Servo da trava DS3235', SERVO['massa'], X_SERVO_FUNDO, SERVO['H_CAIXA'], 0.02),
    ('Disco 25T o20 + 2 bielas + parafusos M2 e M2,5 da trava', 10.0, X_SERVO_TOPO, 9.5, 0.012),
    ('2 pinos de trava o4 x 20 (aco)', 2 * PI * 4 * 20 * 7.85e-3, X_TRAVA - 2, 4.0, 0.03),
    ('Cabo do servo na coifa + conector de separacao', 4.0, X_SERVO_FUNDO, T.X_BAIA_REC + 24 - X_SERVO_FUNDO, 0.02),
    ('Mola de compressao o62 x 150 (65Mn, arame 3,5, 7 espiras)', M_MOLA, X_PISTAO_ARM, L_ARMADA, 0.032),
    ('Pistao PETG o74,5 com saia de 30 mm', M_PISTAO, X_PISTAO_ARM - T_PISTAO, T_PISTAO + L_SAIA, 0.036),
    ('Assento da mola PETG + 3 parafusos', M_ASSENTO, X_ASSENTO, T_ASSENTO, 0.036),
    ('Cabo do servo na baia de recuperacao (3 vias)', 5.0, T.X_BAIA_REC, X_TAMPA - T.X_BAIA_REC, 0.036),
]
NOVOS_BANDA = [
    ('Reserva: comando do servo (placa + regulador 5-6 V), eletronica fora do escopo', 30.0, T.X_ELET_INI, 114.0, 0.029),
]
PACOTE = {   # (x_ini, comprimento) no .ork = posicoes do desenho (folha 1); rev. 2: + DX
    'Drogue cruciforme 0,48 m (W 160 mm)': (361.0 + DX, 14.0),
    'Principal cruciforme 2,10 m (W 700 mm)': (375.0 + DX, 135.0),
    'Cordao de choque 4,0 m (fita tubular de nailon 16 mm)': (510.0 + DX, 60.0),
    'Lacadas costuradas do cordao': (510.0 + DX, 60.0),
    '3 elos rapidos 5 mm + destorcedor': (570.0 + DX, 35.0),
}

if __name__ == '__main__':
    print(f'mola: k {K:.3f} N/mm, C {C:.1f}, Kw {KW:.3f}, F_armada {F_ARMADA:.0f} N, tau {tau(F_ARMADA):.0f} MPa ({tau(F_ARMADA)/SUT*100:.0f}% Sut {SUT:.0f}),'
          f' Ls {L_SOLIDA:.1f}, F_solida {F_SOLIDA:.0f} N tau_s {tau(F_SOLIDA):.0f} ({tau(F_SOLIDA)/SUT*100:.0f}%), E {ENERGIA_J:.2f} J, passo {PASSO:.1f},'
          f' arame {L_ARAME:.0f} mm, massa {M_MOLA:.1f} g, L0/D {ESBELTEZ:.2f}')
    for phi in (0, 5, 10, 15, 20, 25, 30, 35):
        a, b = TV.pos(phi)
        print(f'giro {phi:2d}: recuo pino 0 grau {a["rec"]:.2f} (ponta r {TV.RP - a["rec"]:.2f}), pino 180 {b["rec"]:.2f} (ponta r {TV.RP - b["rec"]:.2f})')
    for F in (F_ARMADA + 10, 195.0 + 10):
        t, b = TV.torque(F, 0.3)
        print(f'trava com {F:.0f} N e atrito 0,3: torque {t:.1f} kg.cm, biela {b:.0f} N; servo de {SERVO["torque_kgcm"]:.0f} kg.cm: folga de {SERVO["torque_kgcm"] / t:.1f} vezes')
    print(f'pinos saem do tubo com {TV.giro_saida(0):.0f} e {TV.giro_saida(1):.0f} graus; com atrito 0,3 emperra a partir de {TV.giro_emperra(0.3):.0f} graus')
    print(f'pistao {M_PISTAO:.1f} g, assento {M_ASSENTO:.1f} g, mola {M_MOLA:.1f} g')
