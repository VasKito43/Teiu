"""Teiu - recuperacao rev. 3 (20/12/2026): ejecao por mola com trava de servo na coifa.
Rev. 2: servo e trava na base da coifa (pinos em x 262), espiga 56, tudo da baia 40 mm mais para a frente.
Rev. 3: mola comprada pronta (AliExpress, Ustinian-xhb, sob encomenda): 65Mn, arame 3,5, Dext 62, L0 150, 7 espiras (5 ativas),
pontas fechadas e retificadas; armada 40 mm como na rev. 2. Geometria da estrutura rev. 1 (antepara da coifa de compensado 2 x 6,
espiga 48, tampa de 2 discos de compensado, assento com parafusos 3,5 x 10).
Fonte unica dos numeros da mola, do pistao, do assento, da trava e das massas. Estacoes x em mm da ponta da coifa.
Angulos: a partir da aleta 1 (0 graus), sentido horario visto de tras (mesma convencao da estrutura rev. 0)."""
import math, json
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

# ---------------- trava da coifa (servo na espiga) ----------------
X_TRAVA = T.X_PINO                    # 262: plano dos pinos e do chifre (rev. 1: 310)
DX = T.DESLOC_REC                     # -40: deslocamento da baia de recuperacao na rev. 2
X_FURO_VENT = 485.0 + DX              # 445: furo de ventilacao o2,5 (90 graus)
X_CARGA, L_CARGA = 140.0, 67.0        # carga util de 0,5 kg (modelo) na frente do servo (rev. 1: 185-252)
SERVO = dict(nome='MG996R (ou equivalente, >= 9 kg.cm, engrenagem metalica)', L=40.7, W=19.7, H_CAIXA=36.8, H_TOTAL=42.9,
             L_ORELHAS=54.5, T_ORELHA=2.5, ORELHA_ABAIXO_TOPO=10.0, EIXO_OFF=10.2, FURO_ORELHA=(49.5, 10.0), massa=55.0,
             torque_kgcm=9.4)
X_SERVO_TOPO = X_TRAVA - 6.0          # 304: face do eixo (o eixo aponta para tras, para a antepara)
X_SERVO_FUNDO = X_SERVO_TOPO - SERVO['H_CAIXA']   # 267,2
X_ORELHA = X_SERVO_TOPO - SERVO['ORELHA_ABAIXO_TOPO']   # 294: face de apoio das orelhas na nervura
L_NERVURA = 10.0
BRACO = 10.0                          # raio do furo do chifre duplo
EIXO = (SERVO['EIXO_OFF'], 0.0)       # eixo do servo no corte (X para 90 graus, Y para 0 grau), olhando de tras
PINO_D, PINO_L = 4.0, 20.0
R_PINO_PONTA = T.R_EXT - 0.2          # 38,3: ponta do pino travado (0,2 abaixo da superficie)
R_PINO_FUNDO = R_PINO_PONTA - PINO_L  # 18,3
R_GANCHO = R_PINO_FUNDO + 2.3         # furo o1,6 da vareta (20,6)
VARETA_D = 1.5
BOSSA_PINO = (12.0, 10.0, 3.0)        # axial x tangencial x altura (para dentro da espiga)
ANG_PARAF_ANTEPARA = (30.0, 150.0, 210.0, 330.0)
R_PARAF_ANTEPARA = 29.0               # PCD 58 como na rev. 0; 4 M4 no lugar de 6 M3
ANG_FURO_CABO_ANT = 300.0
R_FURO_CABO_ANT = 22.0
GIRO = 30.0                           # graus de giro do chifre para destravar (recuos 3,8 e 5,1 mm)

def trava(phi_deg):
    """posicao dos 2 pinos (raio da ponta) para o giro phi (sentido horario olhando de tras). Pino 1 em 0 grau (Y+), pino 2 em 180."""
    ex, ey = EIXO
    L1 = math.hypot(ex + BRACO - 0, 0 - R_GANCHO)
    L2 = math.hypot(ex - BRACO - 0, 0 + R_GANCHO)
    p = math.radians(phi_deg)
    t1 = (ex + BRACO * math.cos(p), ey - BRACO * math.sin(p))
    t2 = (ex - BRACO * math.cos(p), ey + BRACO * math.sin(p))
    y1 = t1[1] + math.sqrt(L1 ** 2 - t1[0] ** 2)
    y2 = t2[1] - math.sqrt(L2 ** 2 - t2[0] ** 2)
    rec1 = R_GANCHO - y1; rec2 = R_GANCHO + y2
    return dict(t1=t1, t2=t2, g1=(0, y1), g2=(0, y2), L1=L1, L2=L2, recuo1=rec1, recuo2=rec2,
                ponta1=R_PINO_PONTA - rec1, ponta2=R_PINO_PONTA - rec2)

# ---------------- massas (g) ----------------
def anel(D, d, L): return PI / 4 * (D * D - d * d) * L
RHO_PETG = 1.27e-3
V_RESSALTO = anel(T.ESPIGA_ID, 50.0, 8.0)
V_BOSSAS_M4 = 4 * PI * 5.0 ** 2 * 8.0 * 0.6          # 4 bossas o10 x 8 (parte fora da parede)
V_NERVURAS = 2 * 13.0 * 22.0 * L_NERVURA
DELTA_ESPIGA = (-V_RESSALTO + V_BOSSAS_M4 + V_NERVURAS) * RHO_PETG
V_PISTAO = anel(PISTAO_OD, FURO_PISTAO, T_PISTAO) + anel(PISTAO_OD, PISTAO_OD - 2 * T_SAIA, L_SAIA) + 3 * 300.0
M_PISTAO = V_PISTAO * RHO_PETG * 0.92
V_ASSENTO = anel(ASSENTO_OD, ASSENTO_ID, T_ASSENTO) + 3 * 300.0
M_ASSENTO = V_ASSENTO * RHO_PETG + 3 * 1.0            # + 3 parafusos para madeira 3,5 x 10 (estrutura rev. 1: o de 16 rompe o disco de baixo)

NOVOS_TUBO_SUP = [   # (nome, g, x_ini, L, raio de empacotamento m)
    ('Servo da trava (MG996R ou equivalente)', SERVO['massa'], X_SERVO_FUNDO, SERVO['H_CAIXA'], 0.02),
    ('Chifre duplo + 4 parafusos M2,5 das orelhas', 4.0, X_SERVO_TOPO, 8.0, 0.012),
    ('2 pinos de trava o4 x 20 (aco) + 2 varetas o1,5', 2 * PI * 4 * 20 * 7.85e-3 + 1.0, X_TRAVA - 2, 4.0, 0.03),
    ('Cabo do servo na coifa + conector de separacao', 4.0, X_SERVO_FUNDO, T.X_BAIA_REC + 24 - X_SERVO_FUNDO, 0.02),
    ('Mola de compressao o62 x 150 (65Mn, arame 3,5, 7 espiras)', M_MOLA, X_PISTAO_ARM, L_ARMADA, 0.032),
    ('Pistao PETG o74,5 com saia de 30 mm', M_PISTAO, X_PISTAO_ARM - T_PISTAO, T_PISTAO + L_SAIA, 0.036),
    ('Assento da mola PETG + 3 parafusos', M_ASSENTO, X_ASSENTO, T_ASSENTO, 0.036),
    ('Cabo do servo na baia de recuperacao (3 vias)', 5.0, T.X_BAIA_REC, X_TAMPA - T.X_BAIA_REC, 0.036),
]
NOVOS_BANDA = [
    ('Reserva: comando do servo (placa + regulador 5-6 V), eletronica fora do escopo', 30.0, T.X_ELET_INI, 114.0, 0.029),
]
SAEM = dict(pinos_cisalhamento=0.2, manta_nomex=18.0, protetor_nomex=10.0, pocos_bornes=12.0)
M_PARAF_ANTEPARA = 4 * 1.6 + 4 * 1.0
PACOTE = {   # (x_ini, comprimento) no .ork = posicoes do desenho (folha 1); rev. 2: + DX
    'Drogue cruciforme 0,48 m (W 160 mm)': (361.0 + DX, 14.0),
    'Principal cruciforme 2,10 m (W 700 mm)': (375.0 + DX, 135.0),
    'Cordao de choque 4,0 m (fita tubular de nailon 16 mm)': (510.0 + DX, 60.0),
    'Lacadas costuradas do cordao': (510.0 + DX, 60.0),
    '3 elos rapidos 5 mm + destorcedor': (570.0 + DX, 35.0),
}

# ---------------- rev. 2: o que muda em relacao a rev. 1 (g) ----------------
L_CORTE_ESPIGA = -DX                                   # 40 mm a menos de espiga
M_ESPIGA_CORTE = anel(T.ESPIGA_OD, T.ESPIGA_ID, L_CORTE_ESPIGA) * RHO_PETG          # 34,8 g reais
M_OMBRO_OR = anel(T.ESPIGA_OD, T.ESPIGA_OD - 6.0, L_CORTE_ESPIGA) * 0.9539e-3       # o OpenRocket tira 26,1 g do ombro da coifa
AJUSTE_ESPIGA_OR = -(M_ESPIGA_CORTE - M_OMBRO_OR)      # o resto sai do componente de massa da espiga
M_LUVA_MAIS = anel(T.LUVA_OD, T.LUVA_ID, -DX) * RHO_PETG                            # luva 40 mm mais longa
M_BARRAS_MAIS = 2 * PI / 4 * 4.5 ** 2 * (-DX) * 7.85e-3                             # 2 barras M5 40 mm mais longas
def resumo2():
    return dict(espiga=-M_ESPIGA_CORTE, luva=M_LUVA_MAIS, barras=M_BARRAS_MAIS, total=-M_ESPIGA_CORTE + M_LUVA_MAIS + M_BARRAS_MAIS)

# ---------------- rev. 3: o que muda em relacao a rev. 2 (g) ----------------
M_MOLA_REV2 = PI / 4 * 3.5 ** 2 * PI * 60.0 * 6.3 * 7.85e-3          # 89,6
M_ASSENTO_REV2 = (anel(ASSENTO_OD, 56.0, T_ASSENTO) + 3 * 300.0) * RHO_PETG + 3 * 1.5
def resumo3():
    return dict(mola=M_MOLA - M_MOLA_REV2, assento=M_ASSENTO - M_ASSENTO_REV2, total=M_MOLA - M_MOLA_REV2 + M_ASSENTO - M_ASSENTO_REV2)

def resumo():
    novo = sum(i[1] for i in NOVOS_TUBO_SUP) + sum(i[1] for i in NOVOS_BANDA)
    delta = novo + DELTA_ESPIGA + (M_PARAF_ANTEPARA - 8.0) - sum(SAEM.values())
    return novo, delta

if __name__ == '__main__':
    print(f'mola: k {K:.3f} N/mm, C {C:.1f}, Kw {KW:.3f}, F_armada {F_ARMADA:.0f} N, tau {tau(F_ARMADA):.0f} MPa ({tau(F_ARMADA)/SUT*100:.0f}% Sut {SUT:.0f}),'
          f' Ls {L_SOLIDA:.1f}, F_solida {F_SOLIDA:.0f} N tau_s {tau(F_SOLIDA):.0f} ({tau(F_SOLIDA)/SUT*100:.0f}%), E {ENERGIA_J:.2f} J, passo {PASSO:.1f},'
          f' arame {L_ARAME:.0f} mm, massa {M_MOLA:.1f} g, L0/D {ESBELTEZ:.2f}')
    for phi in (0, 20, 30, 35, 40, 45, 50):
        r = trava(phi)
        print(f'giro {phi:2d}: recuo pino 0 grau {r["recuo1"]:.2f} (ponta r {r["ponta1"]:.2f}), pino 180 {r["recuo2"]:.2f} (ponta r {r["ponta2"]:.2f}); varetas {r["L1"]:.2f} / {r["L2"]:.2f}')
    print(f'pistao {M_PISTAO:.1f} g, assento {M_ASSENTO:.1f} g, delta espiga {DELTA_ESPIGA:.1f} g, ressalto {V_RESSALTO*RHO_PETG:.1f} g')
    novo, delta = resumo()
    print(f'entra {novo:.1f} g; variacao liquida {delta:+.1f} g')
    print('rev. 3 vs rev. 2:', {k: round(v, 1) for k, v in resumo3().items()}, 'folga porcas', round(FOLGA_PORCAS, 2), 'servo FS', round(SERVO['torque_kgcm'] / (5.2 * (F_ARMADA + 10) / 170), 2))
    print('rev. 2 vs rev. 1:', {k: round(v, 1) for k, v in resumo2().items()}, 'ajuste espiga OR', round(AJUSTE_ESPIGA_OR, 2))
    json.dump(dict(delta_espiga_g=DELTA_ESPIGA + AJUSTE_ESPIGA_OR, m_barras_mais_g=M_BARRAS_MAIS, x_carga=X_CARGA, dx=DX, m_paraf_antepara_g=M_PARAF_ANTEPARA, pacote=PACOTE,
                   novos_tubo_sup=NOVOS_TUBO_SUP, novos_banda=NOVOS_BANDA), open('params_mola.json', 'w'), indent=1, ensure_ascii=False)
