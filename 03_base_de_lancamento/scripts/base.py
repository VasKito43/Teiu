"""Base de lancamento do Teiu, rev. 1 (24/12/2026: garra em 3D e ajuste do angulo; medidas iguais as da rev. 0). Fonte unica das medidas (mm), massas (kg) e verificacoes.
Eixos: x > 0 para tras (lado das escoras), x < 0 para a frente (lado do foguete e do jato); y lateral; z altura.
No trilho: s = distancia a partir da ponta de baixo; d = profundidade a partir da face de tras (d = 40 na face do foguete)."""
import math, os
g = 9.81
EMENDA = os.environ.get('VERSAO', 'A') == 'B'      # A = barra unica de 4 m; B = 2 barras de 2 m emendadas
REV = ('com emenda (2 x 2 m)' if EMENDA else 'sem emenda (4 m)') + ' - rev. 1 - 24/12/2026'
# ---------------- foguete (estrutura rev. 1.4, motor rev. 10) ----------------
X_SAIDA, X_BT, X_BF, CG, M_FOG = 1178.4, 1122.0, 665.0, 686.0, 3.620
R_TUBO = 38.5; ALETA_X0, ALETA_X1, ALETA_ENV, ALETA_T = 1004.1, 1113.0, 93.86, 2.5
F_PICO = 379.0
# ---------------- trilho ----------------
RAIL = 40.0; L_RAIL = 4000.0; BOCA, ABA, FUNDO = 8.19, 3.81, 10.0
KG_RAIL, I_RAIL, E_AL = 1.493, 9.12e-8, 69e9
FOLGA_TUBO = 4.0                       # entre a face do trilho e o tubo do foguete (altura da aba do botao)
D_EIXO = RAIL + FOLGA_TUBO + R_TUBO    # eixo do foguete medido da face de tras do trilho
# ---------------- tubos ----------------
TQ, TQ_E = 40.0, 2.0                   # metalon 40 x 40 x 2: pes e mastro
TE, TE_E = 30.0, 1.5                   # metalon 30 x 30 x 1,5: escoras
CH = 6.0                               # chapa de aco 6 mm: chapa central, orelhas, garra
CANT, CANT_E = 50.8, 4.76              # cantoneira 2" x 3/16"
st = 7.85e-6
kgm = lambda b, e: (b * b - (b - 2 * e) ** 2) * st * 1000   # kg/m
# ---------------- emenda (so na versao B): 2 barras chatas 1.1/4" x 1/4" nas laterais ----------------
S_EM = 2000.0; EM_L, EM_H, EM_E = 300.0, 31.75, 6.35; EM_F = (30.0, 120.0)   # furos M8 a 30 e 120 da junta, dos dois lados
N_PT = 16 if EMENDA else 8             # porcas T
# ---------------- alturas ----------------
Z_PE = 40.0; Z_PE_T = Z_PE + TQ; Z_CH = Z_PE_T + CH
Z_PIV = 950.0; TOPO_MASTRO = 25.0
L_MASTRO = Z_PIV + TOPO_MASTRO - Z_CH  # 889
# ---------------- pe ----------------
R0 = 30.0; R_PE = dict(P1=95.0, P2=150.0, P3=900.0, P4=960.0, P5=1015.0); R1 = 1045.0
L_PE = R1 - R0
# ---------------- dobradica ----------------
S_PIV = 400.0; E_PIV = 35.0
OR_S, OR_D0, OR_D1 = 120.0, 35.0, -60.0    # orelha: 120 ao longo do trilho, de d = 35 a d = -60
OR_FS = 35.0                               # furos M8 a +-35 do pivo
ARR = 1.6
# ---------------- garra e escoras ----------------
GA_L, GA_S = 120.0, 80.0; GA_FS = 25.0; GA_FL = 40.0
H_FURO_L = 36.0                            # furo da escora a 36 da base da cantoneira (folga para as aletas)
M_ESC = 15.0                               # do pino ate a ponta da escora
XB = R_PE['P3'] / math.sqrt(2); Z_BAIXO = Z_PE_T + H_FURO_L
D_ALTO = -(CH + H_FURO_L)
L_ESC = 1970.0                             # entre pinos
L_ESC_T = L_ESC + 2 * M_ESC
# ---------------- defletor ----------------
DEF_L = 400.0; DEF_ANG = 30.0; DEF_X0, DEF_Z0 = -TQ / 2, 310.0; DEF_COMP = 560.0; DEF_E = 3.0
DEF_X1 = DEF_X0 - DEF_COMP * math.cos(math.radians(DEF_ANG)); DEF_Z1 = DEF_Z0 - DEF_COMP * math.sin(math.radians(DEF_ANG))
DEF_ABA = 60.0; DEF_LABIO = DEF_Z1
DEF_FUROS = (15.0, 42.0)                   # na aba, acima da dobra

def P(el, s, d):
    a = math.radians(el); u = (math.cos(a), math.sin(a)); n = (-math.sin(a), math.cos(a))
    t = s - S_PIV; w = E_PIV + d
    return (t * u[0] + w * n[0], Z_PIV + t * u[1] + w * n[1])
def fog(el, x, r): return P(el, X_SAIDA - x, D_EIXO + r)

def garra(el):
    """posicao s da garra que da o angulo el"""
    lo, hi = 900.0, 2400.0
    for _ in range(70):
        m = (lo + hi) / 2; x, z = P(el, m, D_ALTO)
        f = math.sqrt((x - XB) ** 2 + (XB - GA_FL) ** 2 + (z - Z_BAIXO) ** 2) - L_ESC
        if f > 0: hi = m
        else: lo = m
    return m

def jato(el):
    a = math.radians(el); k = math.tan(math.radians(DEF_ANG)); x, z = fog(el, X_SAIDA, 0)
    t = (z - DEF_Z0 - k * (x - DEF_X0)) / (math.sin(a) - k * math.cos(a))
    return t, x - t * math.cos(a), z - t * math.sin(a)

def massas():
    m = {}
    m['Trilho'] = L_RAIL / 1000 * KG_RAIL
    m['4 pés'] = 4 * L_PE / 1000 * kgm(TQ, TQ_E)
    m['Mastro'] = L_MASTRO / 1000 * kgm(TQ, TQ_E)
    m['2 escoras'] = 2 * L_ESC_T / 1000 * kgm(TE, TE_E)
    m['Chapa central'] = 250 * 250 * CH * st
    m['2 orelhas'] = 2 * OR_S * (OR_D0 - OR_D1) * CH * st
    m['Garra'] = GA_L * GA_S * CH * st
    m['Cantoneiras'] = 0.4 * 3.63
    m['Defletor'] = (DEF_L * (DEF_COMP + DEF_LABIO) + DEF_ABA ** 2) * DEF_E * st
    m['Parafusos e porcas'] = 1.6 + (.25 if EMENDA else 0)
    if EMENDA: m['2 chapas da emenda'] = 2 * EM_L * EM_H * EM_E * st
    return m

def verifica():
    out = []; p = out.append
    M = massas(); MT = sum(M.values()); W = MT * g
    p(f'BASE DE LANCAMENTO DO TEIU - {REV} - verificacoes')
    p('MASSAS (kg): ' + ', '.join(f'{k} {v:.2f}' for k, v in M.items())); p(f'  total {MT:.1f} kg')
    p('GEOMETRIA'); p(f'  mastro {L_MASTRO:.0f}; pe {L_PE:.0f}; escora {L_ESC_T:.0f} (pinos {L_ESC:.0f}); barra 40x40x2 usada {4*L_PE+L_MASTRO:.0f}')
    for el in (70, 75, 80, 85, 90):
        t, x, z = jato(el); p(f'  {el} graus: garra em s {garra(el):.0f}; bocal ao defletor {t:.0f} mm ({t/25.5:.1f} D), bate em x {x:.0f} (chapa de {DEF_X0:.0f} a {DEF_X1:.0f})')
    p(f'  topo do trilho a 85: z {P(85, 4000, 40)[1]:.0f}; chaves da eletronica (x 700): z {fog(85, 700, 0)[1]:.0f}')
    # folga das aletas: plano da aleta a 45 graus (lateral = profundidade a partir do eixo do foguete)
    def folga(lat, d): return ((D_EIXO - d) - lat) / math.sqrt(2) - ALETA_T / 2
    p('  folga das aletas ao passar (mm): ' + ', '.join(f'{n} {folga(l, d):.1f}' for n, l, d in (
        ('trilho', 20, 40), ('orelha', 20 + ARR + CH, OR_D0), ('cabeca M8 da orelha', 20 + ARR + CH + ARR + 4.4, 20 + 7), ('garra', GA_L / 2, 0), ('porca da garra', 50, 10))))
    if EMENDA: p(f'  folga das aletas na emenda: chapa {folga(20 + EM_E, 20 + EM_H / 2):.1f}, cabeca M8 {folga(20 + EM_E + ARR + 5.3, 27.5):.1f}; garra vai no maximo ate s {garra(70)+GA_S/2:.0f}, chapa comeca em {S_EM-EM_L/2:.0f}')
    for el in (70, 85, 90):
        x, z = P(el, garra(el), D_ALTO); a = math.radians(el); v = (XB - x, XB - GA_FL, Z_BAIXO - z); cn = (v[0] * math.sin(a) - v[2] * math.cos(a)) / L_ESC
        dmin = CH + H_FURO_L - M_ESC * cn - TE / 2 * math.sqrt(1 - cn ** 2); ponta = (R_TUBO + ALETA_ENV) / math.sqrt(2) - D_EIXO
        p(f'  escora a {el}: ponta de cima fica {dmin:.1f} atras do trilho; a ponta da aleta passa {ponta:.1f} atras (folga {dmin-ponta-ALETA_T/2:.1f})')
    c = max(TOPO_MASTRO * math.cos(math.radians(a)) + TQ / 2 * math.sin(math.radians(a)) for a in range(0, 91))
    p(f'  giro da dobradica: canto do mastro chega a {c:.1f} da linha do pivo; trilho a {E_PIV:.0f} (folga {E_PIV-c:.1f})')
    # vento
    A = R_PE['P4'] / math.sqrt(2) / 1000; B = R_PE['P5'] / math.sqrt(2) / 1000
    h_t = P(85, 2000, 20)[1] / 1000; h_f = P(85, X_SAIDA / 2, D_EIXO)[1] / 1000
    p('VENTO, sem estaca (trilho a 70 graus, sem foguete ajudando)')
    for V in (8.33, 10, 15):
        q = .5 * 1.15 * V * V; Mv = q * .04 * 4 * 2 * h_t + q * (.077 * 1.18 * 1.2 + .015 * 1.2) * h_f
        Mr = W * A - M['Trilho'] * 1.6 * math.cos(math.radians(70)) * g
        p(f'  {V:.1f} m/s: tombamento {Mv:.0f} N.m, estabilizante {Mr:.0f} N.m, folga {Mr/Mv:.1f}')
    p('FOGUETE PRESO NO TRILHO (2 x empuxo de pico)')
    for el in (70, 85):
        a = math.radians(el); T = 2 * F_PICO; x0, z0 = [v / 1000 for v in fog(el, X_SAIDA, 0)]
        Mo = T * math.sin(a) * (A - x0) + T * math.cos(a) * z0; Mr = W * A + M_FOG * g * (A - x0)
        p(f'  {el} graus: estaca da frente {(Mo-Mr)/(A+B)/2:.0f} N cada; arrancamento total {T*math.sin(a)-W-M_FOG*g:.0f} N')
    # flexao do trilho
    EI = E_AL * I_RAIL
    for el in (70, 85):
        Lb = (L_RAIL - garra(el)) / 1000; c = math.cos(math.radians(el))
        p(f'FLEXAO da ponta a {el}: peso {KG_RAIL*g*c*Lb**4/8/EI*1e3:.1f} + foguete {M_FOG*g*c*Lb**3/3/EI*1e3:.1f} + vento 10 m/s {57.5*.08*Lb**4/8/EI*1e3:.1f} mm (balanco {Lb:.2f} m)')
    if EMENDA:
        w = KG_RAIL * g; a, b, Lv = (S_EM - S_PIV) / 1000, (L_RAIL - S_EM) / 1000, (L_RAIL - S_PIV) / 1000
        M1 = w * a * b / 2 + M_FOG * g * a * b / Lv; M2 = 57.5 * .08 * b * b / 2 + (KG_RAIL * b * g * b / 2 + M_FOG * g * b) * math.cos(math.radians(70))
        F1 = 12 / (.2 * .008); W1 = 2 * EM_E * (EM_H ** 3 - 8.5 ** 3) / 12 / (EM_H / 2)
        p(f'EMENDA: momento segurando so pela ponta com o foguete no meio {M1:.0f} N.m; em pe a 70 graus com vento de 10 m/s e foguete na ponta {M2:.0f} N.m')
        for n, M_ in (('1x', max(M1, M2)), ('2x (tranco)', 2 * max(M1, M2))):
            Fp = M_ / 2 / ((EM_F[1] - EM_F[0]) / 1000); p(f'  {n}: {M_:.0f} N.m; {Fp:.0f} N por parafuso; aperto de 12 N.m segura {.15*F1:.0f} N por atrito (folga {.15*F1/Fp:.1f}); chapas {M_*1000/W1:.0f} MPa')
        I2 = 2 * EM_E * EM_H ** 3 / 12; p(f'  rigidez das 2 chapas {I2*200e3/1e9:.1f} contra {I_RAIL*1e12*E_AL/1e6/1e9:.1f} kN.m2 do trilho; se escorregar 0,2 mm na boca do canal, a ponta anda {.2/(EM_F[1]-EM_F[0])*(L_RAIL-S_EM):.0f} mm')
    # levantar
    Ml = (M['Trilho'] * (2 - .4) + M_FOG * ((X_SAIDA - CG) / 1000 - .4) + M['Garra'] * 1.2) 
    p(f'LEVANTAR: {Ml:.1f} kgf.m; {Ml/1.6:.1f} kgf com as maos a 1,6 m do pivo')
    # tensoes
    Wm = (40 ** 4 - 36 ** 4) / 12 / 20
    Mv15 = .5 * 1.15 * 225 * .04 * 4 * 2 * 1.6; Fn = Mv15 / ((garra(85) - S_PIV) / 1000)
    x, z = P(85, garra(85), D_ALTO); v = (XB - x, XB - GA_FL, Z_BAIXO - z); n = (math.sin(math.radians(85)), 0, -math.cos(math.radians(85)))
    cn = sum(a * b for a, b in zip(v, n)) / L_ESC; Fe = Fn / 2 / cn; Ie = (30 ** 4 - 27 ** 4) / 12
    p(f'ESCORAS com 15 m/s: {Fe:.0f} N cada; flambagem {math.pi**2*200e3*Ie/L_ESC**2:.0f} N; escorregamento na garra {2*Fe*math.sqrt(1-cn**2):.0f} N')
    Mpe = 260 * (R_PE['P5'] - R_PE['P2']); p(f'PE com 260 N na estaca: {Mpe/Wm:.0f} MPa'); 
    Mm = 100 * (Z_PIV - Z_CH); p(f'MASTRO com 100 N de lado na dobradica: {Mm/Wm:.0f} MPa')
    Fd = F_PICO * math.cos(math.radians(DEF_ANG)); p(f'DEFLETOR: {Fd:.0f} N normal, flexao {Fd*DEF_COMP/4/(DEF_L*DEF_E**2/6):.0f} MPa; empurra o mastro com {Fd*math.sin(math.radians(DEF_ANG)):.0f} N')
    return out
if __name__ == '__main__': print('\n'.join(verifica()))
