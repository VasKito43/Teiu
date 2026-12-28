"""Perfis (meia secao x, r) de cada peca do Teiu, em coordenadas do foguete (mm da ponta da coifa)."""
import math
import teiu as T
import geom_motor as G

N = 120
def _ogiva(x0, x1, off=0.0, n=N):
    return [(x0 + (x1 - x0) * i / n, T.r_ogiva(x0 + (x1 - x0) * i / n) - off) for i in range(n + 1)]

R_TUBO_EXT = T.R_EXT             # 38,5
R_TUBO_INT = T.R_INT             # 37,55
X_PONTA = 20.0                    # ponta macica impressa
T_FVC = T.T_ACAB_COIFA            # rev. 1.3: acabamento da coifa (epoxi + primer + tinta), no lugar da fibra

def coifa_fibra():
    """rev. 1.3: camada de acabamento (a coifa nao leva mais fibra)"""
    o = _ogiva(0.0, T.L_COIFA)
    i = _ogiva(0.0, T.L_COIFA, T_FVC)
    return o + [(x, max(r, 0.0)) for x, r in reversed(i)]

def coifa_petg():
    """rev. 1.3: coifa inteira impressa (casca + espiga numa peca so): ponta macica ate X_PONTA, parede 2,0, reforco de 222 a 230, espiga ate 278"""
    t = T.T_COIFA_PETG
    out = [(0.5, 0.0)] + [(x, max(r, 0.0)) for x, r in _ogiva(0.5, T.L_COIFA, T_FVC)]
    ro, ri = T.ESPIGA_OD / 2, T.ESPIGA_ID / 2
    out += [(T.L_COIFA, ro), (T.X_ESP_FIM - 0.6, ro), (T.X_ESP_FIM, ro - 0.6), (T.X_ESP_FIM, ri), (T.X_ESPIGA, ri)]
    xs = [T.X_REFORCO - (T.X_REFORCO - X_PONTA) * k / N for k in range(N + 1)]
    return out + [(x, T.r_ogiva(x) - T_FVC - t) for x in xs] + [(X_PONTA, 0.0)]

def espiga():
    """espiga PETG rev. 2/rev. 1: so a parede (o ressalto o50 com 6 M3 saiu; a antepara prende em 4 bossas M4)"""
    xo, xf = T.X_ESPIGA, T.X_ESP_FIM
    ro, ri = T.ESPIGA_OD / 2, T.ESPIGA_ID / 2
    return [(xo, ro), (xf, ro), (xf, ri), (xo, ri)]

def bossa_pino():
    """bossa do pino de trava o4 (12 axial x 3 para dentro), em 0 e 180 graus"""
    return [(T.X_PINO - 6, T.ESPIGA_ID / 2), (T.X_PINO + 6, T.ESPIGA_ID / 2), (T.X_PINO + 6, T.ESPIGA_ID / 2 - 3), (T.X_PINO - 6, T.ESPIGA_ID / 2 - 3)]

def antepara_coifa():
    """2 discos de compensado naval de virola 6 mm (lista de poligonos)"""
    R = T.D_ANT_COIFA / 2
    return [[(T.X_ANT_COIFA + k * T.T_COMP, R), (T.X_ANT_COIFA + (k + 1) * T.T_COMP, R), (T.X_ANT_COIFA + (k + 1) * T.T_COMP, 0), (T.X_ANT_COIFA + k * T.T_COMP, 0)]
            for k in range(2)]

def tubo(x0, x1):
    """tubo so de fibra (4 camadas)"""
    return [(x0, R_TUBO_INT), (x1, R_TUBO_INT), (x1, R_TUBO_EXT), (x0, R_TUBO_EXT)]

def luva():
    return [(T.X_LUVA, T.LUVA_ID / 2), (T.X_LUVA_FIM, T.LUVA_ID / 2), (T.X_LUVA_FIM, T.LUVA_OD / 2), (T.X_LUVA, T.LUVA_OD / 2)]

def banda():
    return [(T.X_BANDA, T.BANDA_ID / 2), (T.X_BANDA + T.L_BANDA, T.BANDA_ID / 2), (T.X_BANDA + T.L_BANDA, R_TUBO_EXT), (T.X_BANDA, R_TUBO_EXT)]

def tampa():
    """(disco de cima o71,3 x 6, disco de baixo o67,1 x 6)"""
    x = T.X_TAMPA
    return ([(x, 0), (x + 6, 0), (x + 6, T.D_TAMPA_FLANGE / 2), (x, T.D_TAMPA_FLANGE / 2)],
            [(x + 6, 0), (x + 12, 0), (x + 12, T.D_TAMPA_ENC / 2), (x + 6, T.D_TAMPA_ENC / 2)])

def empuxo():
    """anel de empuxo: 3 discos de compensado 6 mm (A cheio, B cheio, C soquete o55,3), no plano 0-180 graus"""
    x = T.X_EMPUXO; t = T.T_COMP
    R = T.D_EMPUXO / 2; rs = T.D_EMPUXO_SOQ / 2
    A = [(x, 0), (x, R), (x + t, R), (x + t, 0)]
    B = [(x + t, 0), (x + t, R), (x + 2 * t, R), (x + 2 * t, 0)]
    C = [(x + 2 * t, rs), (x + 2 * t, R), (x + 3 * t, R), (x + 3 * t, rs)]
    return [A, B, C]

def anel_traseiro():
    """anel traseiro rev. 1: lista de (poligono, material). 2 discos de compensado (dentro do tubo) + 8 de aluminio 2 mm (sob a cauda)"""
    out = []
    ro = T.ANEL_OD / 2; ra = T.ANEL_ALIVIO / 2
    for k in range(2):
        x0 = T.X_ANEL + k * T.T_COMP
        out.append(([(x0, ra), (x0, ro), (x0 + T.T_COMP, ro), (x0 + T.T_COMP, ra)], 'comp'))
    n = T.N_Q_FURO + T.N_Q_LABIO
    for k in range(n):
        x0 = T.X_ANEL_FURO + k * T.T_DISCO_Q; x1 = x0 + T.T_DISCO_Q
        rext = r_disco_q(k)
        ri = T.ANEL_FURO / 2 if k < T.N_Q_FURO else T.ANEL_LABIO_ID / 2
        out.append(([(x0, ri), (x0, rext), (x1, rext), (x1, ri)], 'al'))
    return out

def r_disco_q(k):
    """raio externo do disco quente k (aluminio) (k = 0 na frente): cabe dentro da casca da cauda na face de tras do disco, com a folga do silicone (degrau de ~0,2 mm)"""
    x1 = T.X_ANEL_FURO + (k + 1) * T.T_DISCO_Q
    return math.floor((T._r_cauda(x1) - T.T_CAUDA - T.FOLGA_CAUDA) * 20) / 20

def junta():
    x = T.X_FLANGE_TUB + 4.0
    return [(x, T.ANEL_LABIO_ID / 2 + 0.5), (x + T.T_JUNTA, T.ANEL_LABIO_ID / 2 + 0.5), (x + T.T_JUNTA, T.ANEL_FURO / 2 - 0.3), (x, T.ANEL_FURO / 2 - 0.3)]

def cauda_casca():
    """casca impressa em PETG-CF (rev. 1.5), parede T_CAUDA medida no raio"""
    x0, x1 = T.X_TUBO_INF_FIM, T.X_FIM
    n = 40
    o = [(x0 + (x1 - x0) * k / n, T._r_cauda(x0 + (x1 - x0) * k / n)) for k in range(n + 1)]
    i = [(x, r - T.T_CAUDA) for x, r in o]
    return o + list(reversed(i))

def cauda_forro(recorte=False):
    """forro termico, de tras do Q8 ate 1 mm antes da ponta. recorte=True: secao num dos 3 recortes da cabeca dos M3 (0, 120 e 240 graus)"""
    x0, x1 = T.X_ANEL_FIM + (T.RECORTE_FORRO[1] if recorte else 0.0), T.X_FIM - 1.0
    n = 30
    o = [(x0 + (x1 - x0) * k / n, T._r_cauda(x0 + (x1 - x0) * k / n) - T.T_CAUDA) for k in range(n + 1)]
    i = [(x, r - T.T_FORRO) for x, r in o]
    return o + list(reversed(i))

# ---------- adaptacao ao motor rev. 10 ----------
def espacador(dx=0.0):
    """espacador do motor: E1 a E8 (lista de poligonos)"""
    p = T.L_ESPAC / T.N_ESPAC; out = []
    for k in range(T.N_ESPAC):
        x0 = T.X_ESPAC + dx + k * p; x1 = x0 + p; ro = (T.ESPAC_GUIA_OD if k == T.N_ESPAC - 1 else T.ESPAC_OD) / 2; ri = T.ESPAC_ID / 2
        out.append([(x0 + 1, ro), (x1, ro), (x1, ri), (x0, ri), (x0, ro - 1)] if k == 0 else [(x0, ro), (x1, ro), (x1, ri), (x0, ri)])
    x0 = T.X_MOTOR + dx; x1 = x0 + T.T_COMP
    out.append([(x0, T.ESPAC_SOQ_OD / 2), (x1, T.ESPAC_SOQ_OD / 2), (x1, T.ESPAC_SOQ_ID / 2), (x0, T.ESPAC_SOQ_ID / 2)])
    return out

def anel_centragem():
    x0, x1 = T.X_CENTR, T.X_FLANGE_TUB; ro, ri = T.CENTR_OD / 2, T.CENTR_ID / 2
    return [(x0, ri), (x0, ro - 1), (x0 + 1, ro), (x1, ro), (x1, ri)]

# ---------- motor (geom_motor) ----------
def motor_caixa():
    return [(T.X_CAIXA + u, r) for u, r in G.case_region(teeth=False)]
def motor_tampa():
    return [(T.X_MOTOR + x, r) for x, r in G.bulk_region(teeth=False)]
def motor_tubeira():
    return [(T.X_CAIXA + G.U_NOZ + x, r) for x, r in G.noz_region(teeth=False)]
def motor_inserto():
    return [(T.X_CAIXA + G.U_NOZ + x, r) for x, r in G.ins_region()]

# ---------- aletas (no plano do corte: 0 e 180 graus) ----------
def aleta():
    return [(T.X_ALETA + x, R_TUBO_EXT + y) for x, y in T.FIN_PTS]

def grampo_u(x_face, sentido, r_perna=15.5, alt=30.0, d=5.0, n=24):
    """grampo U M5: pernas em +-r_perna; x_face = face da placa onde o U fica; sentido +1 (U para tras) ou -1.
    devolve (contorno do U como lista de poligonos)."""
    polys = []
    h = d / 2
    for s in (1, -1):
        polys.append([(x_face, s * r_perna - h), (x_face + sentido * (alt - r_perna), s * r_perna - h),
                      (x_face + sentido * (alt - r_perna), s * r_perna + h), (x_face, s * r_perna + h)])
    # arco
    cx = x_face + sentido * (alt - r_perna)
    arc_o = [(cx + sentido * (r_perna + h) * math.sin(math.pi * k / n), (r_perna + h) * math.cos(math.pi * k / n)) for k in range(n + 1)]
    arc_i = [(cx + sentido * (r_perna - h) * math.sin(math.pi * k / n), (r_perna - h) * math.cos(math.pi * k / n)) for k in range(n + 1)]
    polys.append(arc_o + list(reversed(arc_i)))
    return polys
