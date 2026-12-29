"""Foguete Teiu - estrutura completa, REV. 1 (20/12/2026). Fonte unica de geometria e massas.
Rev. 1: (a) recuperacao com mola rev. 2 (19/12/2026: servo e trava na base da coifa, baia de recuperacao 40 mm mais para a frente,
luva 160, tampa em x 594); (b) pecas de celeron e antepara de aluminio trocadas por discos de compensado naval de virola 6 mm
cortados a laser (anel de empuxo 3 discos, antepara da coifa 2, parte fria do anel traseiro 2) e parte quente do anel traseiro
em 8 discos de aluminio 2 mm (mesma chapa das aletas), sem torno. Rev. 1.1 (20/12): discos quentes de aluminio 2 mm. Rev. 1.2 (20/12): aletas de G10/FR-4 2 mm (chapa 235 x 235) + 1 camada de ponta a ponta.
Rev. 1.3 (24/12): coifa e espiga numa peca so, impressa em PETG-CF 2,0 mm, sem fibra.
Rev. 1.4 (26/12): motor I360-E rev. 10 (cano o50 x 320). O flange da tubeira nao muda de lugar; entram o espacador da frente (43 mm) e o anel de centragem de tras.
Rev. 1.5 (27/12): cauda impressa em PETG-CF, parede 1,2, descartavel (uma nova por lancamento), colada com silicone. Os discos Q1-Q8 perdem 1,2 no diametro externo.
Rev. 1.6 (29/12): coifa em 2 pecas, casca que sai com 4 M3 + liberador (espiga, trava rev. 4 e base da carga util); da para por e tirar a carga com o servo montado.
Estacoes x em mm a partir da ponta da coifa. Angulos a partir da aleta 1 (0 graus), sentido horario visto de tras."""
import math
PI = math.pi
REV, DATA = 'rev. 1.6', '29/12/2026'
RODAPE = 'Foguete Teiú (modelo de teste, 1 km) - estrutura completa - rev. 1.6 - 29/12/2026'
T_COMP = 6.0                 # compensado naval de virola 6 mm (cortado a laser ou na tico-tico)
T_DISCO_Q = 2.0            # discos de aluminio 2 mm da parte quente do anel traseiro (mesma chapa das aletas)
def area_disco(d): return PI / 4 * d * d
def anel(D, d, L): return PI / 4 * (D * D - d * d) * L      # mm3

# ---------------- materiais (g/mm3) ----------------
T_COIFA_PETG = 2.0            # parede da casca: PETG-CF, 5 perimetros de 0,4, sem fibra
T_ACAB_COIFA = 0.15           # acabamento por fora (demao de epoxi + primer + tinta): a peca sai da impressora 0,15 menor no raio
V_CASCA_3D, X_CG_CASCA_3D = 80079.0, 159.4    # volume (mm3) e CG do modelo coifa_casca3d.py
V_LIB_3D, X_CG_LIB_3D = 63780.0, 243.4        # idem, liberador3d.py (provisorio ate medir servo, tubo e casca)
X_ENC, R_ENC = 220.0, 35.8    # encaixe do liberador dentro da casca: comeco e raio (o71,6 x 30)
X_BASE_CARGA, R_VESTE = 211.0, 35.65          # liberador: face da base da carga util e raio da parte que entra na casca (o71,3)
X_M3_CASCA = 240.0            # 4 parafusos M3 da casca (45, 135, 225, 315 graus)
FURO_INSERTO_M4 = 4.4         # inserto comprado M4 x 6, OD 5 (lista de compras)
CARGA_MAX = ((56.0, 70.0), (41.0, 115.0))     # carga util que cabe na casca, apoiada na base: (diametro, comprimento)
VARIANTE = __import__('os').environ.get('TEIU_VAR', 'projeto')   # projeto | alivio | fibra
RHO = dict(FVP=1.60e-3, PVC=1.40e-3, FV=1.60e-3, PETG=1.27e-3, AL=2.70e-3, CEL=1.35e-3, COMP=0.65e-3, G10=1.85e-3, ACO=7.85e-3)
FV_CAMADA_KG_M2 = 0.40      # tecido 200 g/m2 + epoxi (50% em massa), ~0,25 mm curado

# ---------------- tubo ----------------
# DECISAO 16/12/2026: tubos SO DE FIBRA, laminados por fora de um tubo de PVC esgoto DN75 que serve de molde (sai depois).
MOLDE_OD = 75.0             # PVC DN75 (medir o tubo real)
T_DESMOLD = 0.05            # fita/filme desmoldante (por lado)
T_CAMADA = 0.25             # 1 camada de tecido 200 g/m2 + epoxi, curada
N_CAMADAS_TUBO = 4          # ~1,0 mm de parede
TUBO_ID = MOLDE_OD + 2 * T_DESMOLD          # 75,1
T_TUBO = 0.95                               # parede pronta (lixada)
D_EXT = TUBO_ID + 2 * T_TUBO                # 77,0
R_EXT, R_INT = D_EXT / 2, TUBO_ID / 2       # 38,5 / 37,55
N_CAMADAS_COIFA = 0     # rev. 1.3: sem fibra na coifa
N_CAMADAS_P2P = 1      # laminacao de ponta a ponta das aletas, de cada lado
FOLGA_DESLIZ = 0.3          # pecas que entram e saem (espiga, luva, anel traseiro): D = ID medido - 0,3
FOLGA_COLA = 0.2            # pecas coladas (anel de empuxo, anel de chaves na luva): D = ID medido - 0,2
D_DESLIZ = TUBO_ID - FOLGA_DESLIZ           # 74,8
D_COLA = TUBO_ID - FOLGA_COLA               # 74,9

# ---------------- estacoes ----------------
L_COIFA = 250.0
X_TUBO_SUP = 250.0; L_TUBO_SUP = 440.0
X_BANDA = X_TUBO_SUP + L_TUBO_SUP          # 690
L_BANDA = 20.0
X_TUBO_INF = X_BANDA + L_BANDA              # 710
L_TUBO_INF = 418.0
X_TUBO_INF_FIM = X_TUBO_INF + L_TUBO_INF    # 1128
L_CAUDA = 50.0
X_FIM = X_TUBO_INF_FIM + L_CAUDA            # 1178
R_CAUDA_FIM = 30.5                          # o61 na saida (do modelo do usuario)

# espiga (parte do liberador desde a rev. 1.6) e antepara da coifa
# recuperacao rev. 2 (19/12/2026): servo na base da coifa, baia de recuperacao 40 mm mais para a frente (comeca em x 290)
# estrutura rev. 1 (20/12/2026): antepara de compensado naval de virola 2 x 6 mm (era Al 4 mm); a espiga encurta 8 mm (56 -> 48)
DESLOC_REC = -40.0
X_BAIA_REC = 330.0 + DESLOC_REC             # 290 (nao muda: o pacote, o pistao e a mola ficam onde a recuperacao rev. 2 pos)
T_ANT_COIFA = 2 * T_COMP                    # 12: 2 discos colados
X_ANT_COIFA = X_BAIA_REC - T_ANT_COIFA      # 278
D_ANT_COIFA = TUBO_ID - 1.1                 # 74,0
X_ESPIGA = 250.0; ESPIGA_OD = D_DESLIZ; ESPIGA_ID = D_DESLIZ - 6.0   # 74,8 / 68,8
X_ESP_FIM = X_ANT_COIFA                     # 278
L_ESPIGA = X_ESP_FIM - X_ESPIGA             # 28 dentro do tubo (a antepara, 12, tambem fica dentro)
X_PINO = 262.0                              # pinos de trava o4 (servo), 12 mm da boca do tubo

# baia de eletronica (luva) entre os tubos
L_LUVA_FRENTE = 50.0 - DESLOC_REC; L_LUVA_TRAS = 46.0   # rec. rev. 2: 40 mm para a frente; est. rev. 1: 46 no tubo inferior (anel de empuxo de 18)
X_LUVA = X_BANDA - L_LUVA_FRENTE            # 600
X_LUVA_FIM = X_TUBO_INF + L_LUVA_TRAS       # 756
LUVA_OD, LUVA_ID = D_DESLIZ, D_DESLIZ - 4.0          # 74,8 / 70,8
BANDA_ID = LUVA_OD + 0.1                    # anel de chaves colado sobre a luva
T_TAMPA_FLANGE, T_TAMPA_ENC = 6.0, 6.0      # tampa da baia: 2 discos de compensado naval 6 mm
X_TAMPA = X_LUVA - T_TAMPA_FLANGE           # 594 (face de cima, piso da baia de recuperacao)
D_TAMPA_FLANGE, D_TAMPA_ENC = D_DESLIZ, LUVA_ID - 0.2   # 74,8 / 70,6
L_BAIA_REC = X_TAMPA - X_BAIA_REC           # 304
X_ELET_INI = X_LUVA + T_TAMPA_ENC           # 606
R_HASTE = 22.0                              # 2 barras roscadas M5 a 0 e 180 graus
X_PARAF_LUVA = X_BANDA - 25.0               # 665: 4 parafusos M4 do tubo superior (45, 135, 225, 315)
X_BOTAO_FRENTE = X_TUBO_INF + 30.0          # 740: botao de trilho dianteiro (45 graus)
X_FUROS_BANDA = X_BANDA + L_BANDA / 2       # 710: chaves (90, 270) e tomadas estaticas (0, 120, 240)

# anel de empuxo / fundo da baia: 3 discos de compensado naval de virola 6 mm, colados no tubo inferior (so epoxi)
# disco A (frente, cheio, 2 furos o5,5 das barras M5) | disco B (cheio, 2 rebaixos o21 para porca M5 + arruela 5x20 cativas)
# disco C (soquete o55,3 que centra o flange da tampa do motor). O motor encosta na face de tras do disco B.
X_EMPUXO = X_LUVA_FIM                       # 756
T_EMPUXO_ALMA = 2 * T_COMP; T_EMPUXO_SOQ = T_COMP   # 12 + 6
D_EMPUXO = D_COLA; D_EMPUXO_SOQ = 55.3
EMP_FURO_BARRA = 5.5; EMP_REBAIXO = 21.0
X_ELET_FIM = X_EMPUXO

# motor Teiu I360-E rev. 10 (contorno em geom_motor.py). O flange da tubeira fica onde estava com a rev. 9 (x 1135)
MOTOR_L = 367.4; MOTOR_D = 55.0; L_CAIXA = 320.0; CAIXA_OD = 50.0
X_FLANGE_TUB = 1135.0                       # flange da tubeira 1135-1139
X_CAIXA_FIM = X_FLANGE_TUB
X_CAIXA = X_CAIXA_FIM - L_CAIXA             # 815
X_MOTOR = X_CAIXA - 4.0                     # 811: face do flange da tampa
X_SAIDA = X_MOTOR + MOTOR_L                 # 1178,4
MOTOR_M_CHEIO, MOTOR_M_VAZIO = 1185.0, 650.0

# espacador do motor (rev. 1.4): 8 aneis de compensado naval 6 mm colados entre si, soltos no foguete (entram junto com o motor)
# E1-E6 o55 x o47 (E1 entra no soquete do disco C) | E7 o74,8 (guia no tubo) x o47 | E8 o63 x o55,3 (soquete do flange da tampa)
X_ESPAC = X_EMPUXO + T_EMPUXO_ALMA          # 768: face de tras do disco B
L_ESPAC = X_MOTOR - X_ESPAC                 # 43: 7 aneis de 6 + 6 camadas de cola (acertar lixando ou com calco)
N_ESPAC = 7                                 # E1 a E7
ESPAC_OD, ESPAC_ID = 55.0, 47.0
ESPAC_GUIA_OD = D_DESLIZ                    # 74,8
ESPAC_SOQ_OD, ESPAC_SOQ_ID = 63.0, 55.3
# anel de centragem de tras (rev. 1.4): torneado em aluminio, sobre o cano, encostado no flange da tubeira; faz o papel do ressalto o55 da rev. 9
CENTR_OD, CENTR_ID, CENTR_L = 55.0, 50.2, 8.0
X_CENTR = X_FLANGE_TUB - CENTR_L            # 1127

# anel traseiro / retentor do motor + cauda (sai junto para trocar o motor)
# parte fria: 2 discos de compensado naval de virola 6 mm dentro do tubo (o74,8 desliza; furo o57: 1 mm de folga radial para o motor; a parede ate o furo do M3 (r 32) fica com 1,8)
# parte quente: 8 discos de aluminio 2 mm sob a cauda: 6 com furo o56 (centram o anel de centragem e o flange da tubeira)
#               + 2 com furo o42 (labio que segura o flange). Colados com JB Weld e presos por 3 parafusos M3 passantes.
L_ANEL_ESPIGA = 2 * T_COMP                  # 12
X_ANEL = X_TUBO_INF_FIM - L_ANEL_ESPIGA     # 1116
ANEL_OD = D_DESLIZ; ANEL_ALIVIO = 57.0; ANEL_FURO = 56.0; ANEL_LABIO_ID = 42.0
X_ANEL_FURO = X_TUBO_INF_FIM                # 1128: daqui ate o labio, discos de aluminio com furo o56
T_JUNTA = 1.0                               # papel ceramico 1 mm entre o flange da tubeira e o labio
X_LABIO = X_FLANGE_TUB + 4.0 + T_JUNTA      # 1140
T_LABIO = 2 * T_DISCO_Q                   # 4
X_ANEL_FIM = X_LABIO + T_LABIO              # 1144
N_Q_FURO = round((X_LABIO - X_ANEL_FURO) / T_DISCO_Q)   # 6
N_Q_LABIO = round(T_LABIO / T_DISCO_Q)                   # 2
X_PARAF_ANEL = X_ANEL + T_COMP              # 1122 (junta dos 2 discos): 3 M4 (135, 225, 315) + botao de trilho traseiro (45)
R_PORCA_M4 = 34.4                           # face de fora do rasgo: a porca M4 (3,2) fica em r 31,2-34,4 (M4x8 do tubo pega a porca toda)
RASGO_PORCA_M4 = (8.2, R_PORCA_M4 - ANEL_ALIVIO / 2)   # rasgo da porca M4 cativa (tangencial x radial), aberto para o furo o57, nos 2 discos de compensado
R_M3_ANEL = 32.0; ANG_M3_ANEL = (0.0, 120.0, 240.0)   # 3 parafusos M3x35 passantes (labio -> disco 1), porca na face da frente; r 32: a cabeca nao toca o forro
# cauda (rev. 1.5): casca impressa em PETG-CF, peca unica, boca larga na mesa, sem suporte. Descartavel: colada na borda dos discos Q com silicone de alta temperatura
N_PERIM_CAUDA = 3; L_PERIM = 0.4
T_CAUDA = round(N_PERIM_CAUDA * L_PERIM, 2)  # 1,2, medida no raio
MAT_CAUDA = 'petg'                          # chave do material no drawlib
FOLGA_CAUDA = 0.15                          # folga radial entre o disco Q e a casca (silicone)
T_FORRO = 1.0                               # papel ceramico 1 mm + fita de aluminio
RECORTE_FORRO = (10.0, 5.0)                 # largura x comprimento (a partir da face de tras do Q8): 3 recortes no forro para a cabeca dos M3, em ANG_M3_ANEL

# aletas (do modelo do usuario)
FIN_PTS = [(0.0, 0.0), (65.30277819685205, 90.0727975128994), (109.6593673488844, 93.85830577123536), (108.87028756568695, 0.0)]
FIN_CR = 108.87028756568695
X_ALETA = X_TUBO_INF_FIM - 15.0 - FIN_CR    # bordo de ataque na raiz
T_CHAPA = 2.0; T_PONTA_A_PONTA = 2 * N_CAMADAS_P2P * T_CAMADA   # N camadas de cada lado
T_ALETA = T_CHAPA + T_PONTA_A_PONTA
R_FILETE = 6.0

def r_cauda(x):
    """raio externo da cauda (Haack LD, C = 0, recortada, como no OpenRocket)."""
    # OpenRocket Transition com shapeclipped: forma de nariz completo de raio R1 e comprimento L/(1-r2/r1)... aproximacao pela formula do OR
    return _r_cauda(x)

def _haack(x, R, L, C=0.0):
    if x <= 0: return 0.0
    if x >= L: return R
    th = math.acos(1 - 2 * x / L)
    return R * math.sqrt((th - math.sin(2 * th) / 2 + C * math.sin(th) ** 3) / PI)

def _r_cauda(x):
    """Transicao do OpenRocket (clipped=True) de r1 = 38 para r2 = 30,5 em L = 50, decrescente.
    O OR usa o perfil de um nariz de raio r1 e comprimento L1 = L * r1/(r1 - r2)... resolvido numericamente abaixo."""
    r1, r2, L = D_EXT / 2, R_CAUDA_FIM, L_CAUDA
    # nariz completo de raio r1 e comprimento Lf, recortado onde o raio vale r2
    lo, hi = L, 50 * L
    for _ in range(100):
        Lf = (lo + hi) / 2
        # posicao onde o nariz tem raio r2
        a, b = 0.0, Lf
        for _ in range(80):
            m = (a + b) / 2
            if _haack(m, r1, Lf) < r2: a = m
            else: b = m
        if Lf - a > L: hi = Lf
        else: lo = Lf
    x0 = a
    u = x - X_TUBO_INF_FIM
    return _haack(Lf - u, r1, Lf) if 0 <= u <= L else (r1 if u < 0 else r2)

def r_ogiva(x, L=L_COIFA, R=D_EXT / 2):
    rho = (R * R + L * L) / (2 * R)
    if x <= 0: return 0.0
    return math.sqrt(rho * rho - (L - x) ** 2) + R - rho
