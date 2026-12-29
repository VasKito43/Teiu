"""Trava da coifa rev. 4 e coifa em 2 pecas (estrutura rev. 1.6, recuperacao rev. 4, 29/12/2026): medidas, contas e desenho.
Fonte unica para as folhas das pastas 01 e 02. Casca: coifa_casca3d.py. Liberador: liberador3d.py (provisorio ate medir servo, tubo e casca).
Estacoes x em mm da ponta da coifa. Angulos a partir da aleta 1 (0 grau), sentido horario visto de tras."""
import math
import teiu as T

# ---------------- servo e estacoes ----------------
SERVO = dict(nome='DS3235 (29 kg.cm a 5 V; ha versao de 23)', L=40.0, W=20.0, H_CAIXA=38.5, H_TOTAL=43.0, L_ORELHAS=54.5, T_ORELHA=2.5,
             ORELHA_ABAIXO_TOPO=10.0, EIXO_OFF=10.2, FURO_ORELHA=(49.5, 10.0), massa=65.0, torque_kgcm=23.0)      # medir caixa e orelhas do servo comprado
X_TRAVA = T.X_PINO                    # 262: plano dos pinos
X_ORELHA = 248.0                      # face de tras das nervuras, onde a orelha encosta
X_TOPO = X_ORELHA + SERVO['ORELHA_ABAIXO_TOPO']      # 258
X_FUNDO = X_TOPO - SERVO['H_CAIXA']   # 219,5
# ---------------- pinos, disco e bielas ----------------
EX = SERVO['EIXO_OFF']                # 10,2: eixo do servo, para o lado de 90 graus
PINO_D, PINO_L, CHANFRO = 4.0, 20.0, 0.2
RP = T.R_EXT - 0.2                    # 38,3: ponta do pino travado
RG = RP - PINO_L + 2.3                # 20,6: furo do pino (raio, travado)
R_GUIA = 24.0                         # guia longa: do raio 24,0 ate 37,4
R_DISCO, D_DISCO, E_DISCO, D_CUBO = 8.0, 20.0, 2.5, 9.0
GIRO = 35.0                           # graus, horario visto de tras
X_DISCO = X_TRAVA + 2.0               # 264: face de tras do disco, rente ao pino
E_BIELA, W_BIELA = 2.0, 5.0
D0 = math.hypot(EX, RG); L_BIELA = D0 - R_DISCO; A0 = math.atan2(RG, -EX)
KG = 98.0665

def pos(phi):
    """[pino 0 grau, pino 180 graus]: furo do disco t, furo do pino y, recuo, angulo da biela com o pino, braco"""
    out = []
    for s in (1, -1):
        a = s * A0 - math.radians(phi); t = (EX + R_DISCO * math.cos(a), R_DISCO * math.sin(a))
        y = t[1] + s * math.sqrt(L_BIELA ** 2 - t[0] ** 2)
        ux, uy = -t[0] / L_BIELA, (y - t[1]) / L_BIELA
        out.append(dict(s=s, t=t, y=y, rec=RG - s * y, th=math.atan2(abs(t[0]), abs(y - t[1])), b=abs((t[0] - EX) * uy - t[1] * ux)))
    return out

def forca(F, th, rec, mu):
    """tracao na biela para o pino deslizar (pino rigido, reacoes nas bordas da guia); None = emperra"""
    rb = min(T.ESPIGA_OD / 2, RP - rec); L = rb - R_GUIA; a = R_GUIA - (RG - rec); rt = 37.7
    if mu * math.tan(th) * (1 + 2 * a / L) >= 1: return None
    f = lambda p: mu * (F + math.hypot(F * (1 + (rt - rb) / L), p * math.sin(th) * a / L) + math.hypot(F * (rt - rb) / L, p * math.sin(th) * (1 + a / L)))
    lo, hi = 0.0, 1e5
    for _ in range(80):
        m = (lo + hi) / 2
        if m * math.cos(th) < f(m): lo = m
        else: hi = m
    return hi

def torque(F, mu):
    """(torque maximo kg.cm, tracao maxima na biela N) para a forca F da mola; (None, None) = emperra"""
    tm = pm = 0.0
    for k in range(0, 71):
        tq = 0.0
        for q in pos(k * 0.5):
            if q['rec'] < RP - T.R_INT:
                p = forca(F / 2, q['th'], q['rec'], mu)
                if p is None: return None, None
                tq += p * q['b']; pm = max(pm, p)
        tm = max(tm, tq / KG)
    return tm, pm

def giro_saida(i):
    ph = 0.0
    while pos(ph)[i]['rec'] < RP - T.R_INT: ph += 0.05
    return ph

def giro_emperra(mu):
    ph = 0.0
    while ph < 60 and forca(0.0, pos(ph)[0]['th'], pos(ph)[0]['rec'], mu) is not None: ph += 0.1
    return ph

# ---------------- perfis (x, r) no plano 0-180 graus ----------------
def _og(x): return T.r_ogiva(x) - T.T_ACAB_COIFA
def perfil_casca(n=120):
    """casca: parede 2,0, ponta macica ate x 20, encaixe o71,6 de x 220 a 250 (igual a coifa_casca3d.py)"""
    xs = [2.0 + 248.0 * k / n for k in range(n + 1)]
    out = [(1.99, 0.0), (1.99, 0.5)] + [(x, max(_og(x), 0.5)) for x in xs] + [(250.0, T.R_ENC + 0.5), (249.5, T.R_ENC), (T.X_ENC, T.R_ENC)]
    return out + [(x, _og(x) - T.T_COIFA_PETG) for x in [T.X_ENC - (T.X_ENC - 20.0) * k / n for k in range(1, n + 1)]] + [(20.0, 0.0)]
def perfil_acab(n=120):
    """acabamento de epoxi, primer e tinta, 0,15"""
    xs = [T.L_COIFA * k / n for k in range(n + 1)]
    return [(x, T.r_ogiva(x)) for x in xs] + [(x, max(_og(x), 0.0)) for x in reversed(xs)]
def perfil_liberador():
    """liberador sem as guias (igual a liberador3d.corpo)"""
    xf, ro, ri, xe = T.X_BASE_CARGA, T.ESPIGA_OD / 2, T.ESPIGA_ID / 2, T.X_ESP_FIM; rv, rvi = T.R_VESTE, T.R_VESTE - 2.0
    return [(xf, 5.0), (xf, 34.6), (xf + 0.4, 35.0), (220.0, 35.35), (221.0, rv), (250.0, rv), (250.0, ro), (xe - 0.6, ro), (xe, ro - 0.6), (xe, ri), (257.0, ri), (256.25, rvi),
            (xf + 5, rvi), (xf + 3, rvi - 2), (xf + 3, 5.0)]
def perfil_guia():
    """guia longa do pino (0 e 180 graus), 10 mm de largura; rampa de 45 graus para a frente (imprime sem suporte)"""
    ri, rvi = T.ESPIGA_ID / 2, T.R_VESTE - 2.0
    return [(256.0, R_GUIA), (268.0, R_GUIA), (268.0, ri), (257.0, ri), (256.25, rvi), (256.0 - (rvi - R_GUIA), rvi)]
def pino_pts(ponta, s, x=X_TRAVA):
    r, c = PINO_D / 2, CHANFRO; b = ponta - PINO_L
    return [(x - r, s * b), (x + r, s * b), (x + r, s * (ponta - c)), (x + r - c, s * ponta), (x - r + c, s * ponta), (x - r, s * (ponta - c))]

# ---------------- desenho ----------------
COR = dict(servo='#5b5f66', orelha='#7d828a', disco='#e3e8ee', disco_ec='#3a4a60', biela='#f2b84b', biela_ec='#6b4300', paraf='#444a54')

def desenha_trava(V, dx=0.0, phi=0.0, lw=0.35):
    """servo, disco, bielas e pinos no plano 0-180 graus"""
    from drawlib import MAT
    A = MAT['aco']; R = lambda a, b, c, d, **k: V.rect(a + dx, b, c + dx, d, **k); w = SERVO['W'] / 2
    R(X_FUNDO, -w, X_TOPO, w, fc=COR['servo'], ec='#202226', lw=lw, z=4)
    R(X_ORELHA, -w + 1, X_ORELHA + SERVO['T_ORELHA'], w - 1, fc=COR['orelha'], ec='#202226', lw=lw * 0.7, z=5)
    R(X_TOPO, -3, X_DISCO - 4.5, 3, fc='#8b9098', ec='#202226', lw=lw * 0.6, z=4)
    R(X_DISCO - 4.5, -D_CUBO / 2, X_DISCO - E_DISCO, D_CUBO / 2, fc=COR['disco'], ec=COR['disco_ec'], lw=lw * 0.7, z=5)
    R(X_DISCO - E_DISCO, -D_DISCO / 2, X_DISCO, D_DISCO / 2, fc=COR['disco'], ec=COR['disco_ec'], lw=lw * 0.9, z=5)
    R(X_DISCO, -2.8, X_DISCO + 1.8, 2.8, fc=A['fc'], ec=A['ec'], lw=lw * 0.6, z=6)
    for q in pos(phi):
        V.poly([(x + dx, y) for x, y in pino_pts(RP - q['rec'], q['s'])], fc=A['fc'], ec=A['ec'], lw=lw, z=7)
        y1, y2 = q['t'][1], q['y']
        R(X_DISCO, min(y1, y2) - 2.3, X_DISCO + E_BIELA, max(y1, y2) + 2.3, fc=COR['biela'], ec=COR['biela_ec'], lw=lw * 0.9, z=8)
        for y in (y1, y2): R(X_DISCO + E_BIELA, y - 1.9, X_DISCO + E_BIELA + 1.6, y + 1.9, fc=COR['paraf'], ec='k', lw=lw * 0.5, z=9)
        R(X_TRAVA - 4.8, y2 - 2, X_TRAVA - 2, y2 + 2, fc=COR['paraf'], ec='k', lw=lw * 0.5, z=9)

def desenha_antepara(V, dx=0.0, lw=0.35):
    import parts as P
    from drawlib import MAT, mpoly
    A = MAT['aco']; xa = T.X_ANT_COIFA; r = T.D_ANT_COIFA / 2
    for k in range(2): mpoly(V, [(xa + 6 * k + dx, r), (xa + 6 * k + 6 + dx, r), (xa + 6 * k + 6 + dx, -r), (xa + 6 * k + dx, -r)], 'comp', lw=lw)
    for pg in P.grampo_u(T.X_BAIA_REC, +1): mpoly(V, [(x + dx, y) for x, y in pg], 'aco', lw=lw * 0.7, z=4)
    for k in (1, -1):
        V.rect(xa - 6 + dx, k * 15.5 - 4.5, xa + dx, k * 15.5 + 4.5, fc=A['fc'], ec=A['ec'], lw=lw * 0.6, z=4)
        V.rect(xa - 9 + dx, k * 15.5 - 2.5, xa - 6 + dx, k * 15.5 + 2.5, fc=A['fc'], ec=A['ec'], lw=lw * 0.6, z=4)

def desenha_coifa_trava(V, lw=0.35, carga=True, rebatidos=True, cabo=True, destravado=False, cor_cabo='#6b5200'):
    """coifa em 2 pecas no plano 0-180 graus: casca, liberador, trava rev. 4, antepara, grampo U e carga util (tracejada)"""
    from drawlib import MAT, mpoly
    mpoly(V, perfil_liberador(), 'petg', mirror=True, lw=lw)
    mpoly(V, perfil_guia(), 'petg', mirror=True, lw=lw)
    mpoly(V, perfil_casca(), 'casca', mirror=True, lw=lw)
    mpoly(V, perfil_acab(), 'epoxi', mirror=True, lw=lw * 0.3)
    desenha_antepara(V, lw=lw); desenha_trava(V, phi=GIRO if destravado else 0.0, lw=lw)
    A, B = MAT['aco'], MAT['latao']; TR = dict(lw=lw * 0.7, ls=(0, (2, 1)))
    if rebatidos:                              # M4 da antepara (r 29) e M3 da casca (x 240, 45 graus), rebatidos
        xe, r4 = T.X_ESP_FIM, 29.0
        for s in (1, -1):
            V.rect(xe - 6, s * r4 - 2.5, xe, s * r4 + 2.5, fc=B['fc'], ec=B['ec'], lw=lw * 0.5, z=4)
            V.rect(xe - 9, s * r4 - 1.7, T.X_BAIA_REC, s * r4 + 1.7, fc=A['fc'], ec=A['ec'], lw=lw * 0.5, z=5)
            V.rect(T.X_BAIA_REC, s * r4 - 3.5, T.X_BAIA_REC + 2.2, s * r4 + 3.5, fc=A['fc'], ec=A['ec'], lw=lw * 0.5, z=5)
            V.poly([(270.0, s * 24.0), (xe, s * 24.0), (xe, s * 34.4), (259.6, s * 34.4)], fc='none', ec='0.35', z=5, **TR)
            xm, rt = T.X_M3_CASCA, _og(T.X_M3_CASCA) - 0.35
            V.rect(xm - 2.3, s * 31.65, xm + 2.3, s * T.R_VESTE, fc=B['fc'], ec=B['ec'], lw=lw * 0.5, z=5)
            V.poly([(xm - 1.5, s * (rt - 8)), (xm + 1.5, s * (rt - 8)), (xm + 1.5, s * (rt - 1.5)), (xm + 2.9, s * rt), (xm - 2.9, s * rt), (xm - 1.5, s * (rt - 1.5))], fc=A['fc'], ec=A['ec'], lw=lw * 0.6, z=6)
    V.rect(X_ORELHA - 10, -11, X_ORELHA, 11, fc='none', ec='0.25', z=5, **TR)      # nervuras do servo, atras do plano
    if carga:
        V.rect(T.X_BASE_CARGA - 67, -23, T.X_BASE_CARGA, 23, fc='none', ec='0.3', lw=lw * 0.7, ls=(0, (3, 2)), z=3)
    if cabo:                                    # cabo do servo ate o conector da antepara (300 graus, rebatido)
        xc = T.X_BAIA_REC
        V.line([X_FUNDO + 4, X_FUNDO + 4, xc], [SERVO['W'] / 2, 26.5, 26.5], lw=0.9, c=cor_cabo, zorder=1.5)
        V.rect(xc, 23, xc + 10, 30, fc='#222222', ec='k', lw=lw * 0.6, z=6); V.rect(xc + 10, 23, xc + 20, 30, fc='#555555', ec='k', lw=lw * 0.6, z=6)
