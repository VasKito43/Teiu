"""Tabela de massas da estrutura do Teiu, rev. 1.6 (estimativa por geometria). Saida: lista de itens com massa (g) e CG (mm)."""
import math, re, teiu as T
PI = math.pi
R = T.RHO
def area_ogiva(x0, x1, n=2000):
    A = 0; xa = x0; ra = T.r_ogiva(x0)
    for i in range(1, n + 1):
        xb = x0 + (x1 - x0) * i / n; rb = T.r_ogiva(xb)
        A += PI * (ra + rb) * math.hypot(xb - xa, rb - ra); xa, ra = xb, rb
    return A
def cg_ogiva(x0, x1, n=2000):
    A = 0; M = 0; xa = x0; ra = T.r_ogiva(x0)
    for i in range(1, n + 1):
        xb = x0 + (x1 - x0) * i / n; rb = T.r_ogiva(xb)
        dA = PI * (ra + rb) * math.hypot(xb - xa, rb - ra); A += dA; M += dA * (xa + xb) / 2; xa, ra = xb, rb
    return M / A
def area_cauda(n=500):
    A = 0; M = 0; x0 = T.X_TUBO_INF_FIM
    for i in range(n):
        xa = x0 + T.L_CAUDA * i / n; xb = x0 + T.L_CAUDA * (i + 1) / n
        ra, rb = T._r_cauda(xa), T._r_cauda(xb)
        dA = PI * (ra + rb) * math.hypot(xb - xa, rb - ra); A += dA; M += dA * (xa + xb) / 2
    return A, M / A

itens = []   # (grupo, nome, massa g, cg mm, material)
def add(g, n, m, x, mat=''): itens.append((g, n, m, x, mat))

# ---------------- COIFA ----------------
import mola as MO
def ctr(x0, L): return x0 + L / 2
A_og = area_ogiva(0, T.L_COIFA); x_og = cg_ogiva(0, T.L_COIFA)
add('Coifa', 'Casca da coifa PETG-CF 2,0 mm (sai com 4 M3)', T.V_CASCA_3D * R['PETG'], T.X_CG_CASCA_3D, 'PETG-CF')
add('Coifa', 'Liberador PETG-CF (espiga, guias dos pinos, base da carga util), provisorio', T.V_LIB_3D * R['PETG'], T.X_CG_LIB_3D, 'PETG-CF')
add('Coifa', '8 insertos M3 + 4 M3x8 escareados + 4 M3x8 (casca e carga util)', 7.6, (T.X_M3_CASCA + T.X_BASE_CARGA) / 2, 'aco + latao')
add('Coifa', 'Acabamento da coifa: epoxi por fora (0,1) e por dentro (0,1) + massa', A_og * (0.10 + 0.10) * 1.2e-3 + 2.0, x_og, 'epoxi + microesfera')
add('Coifa', f'Antepara da coifa: 2 discos de compensado naval 6 mm o{T.D_ANT_COIFA:.1f} + epoxi'.replace('.', ','), T.area_disco(T.D_ANT_COIFA) * T.T_ANT_COIFA * R['COMP'] + 2.0, ctr(T.X_ANT_COIFA, T.T_ANT_COIFA), 'compensado naval de virola')
add('Coifa', '4 parafusos M4x20 ISO 7380 + 4 insertos de latao M4', 4 * 2.4 + 4 * 1.0, T.X_ANT_COIFA, 'aco + latao')
add('Coifa', 'Grampo U M5 inox + 2 porcas autotravantes + arruelas (coifa)', 22.0, T.X_BAIA_REC + 6, 'aco inox')
for n, g, x0, L, r in MO.NOVOS_TUBO_SUP[:4]:
    add('Coifa', re.sub(r'\bo(\d)', r'ø\1', n), g, ctr(x0, L), '')
add('Coifa', 'Carga util (modelo do usuario)', 500.0, ctr(MO.X_CARGA, MO.L_CARGA), '-')      # ate a rev. 1.5 a conta usava a frente da carga, nao o centro

# ---------------- TUBO SUPERIOR ----------------
m_fv_m = PI * (T.TUBO_ID + T.T_TUBO) * 1e-6 * T.N_CAMADAS_TUBO * T.FV_CAMADA_KG_M2 * 1000   # g/mm
m_pvc_m = 0.0
xs = T.X_TUBO_SUP + T.L_TUBO_SUP / 2
add('Tubo superior', f'Tubo de fibra de vidro {T.L_TUBO_SUP:.0f} mm, {T.N_CAMADAS_TUBO} camadas 200 g/m2 (molde PVC DN75)', m_fv_m * T.L_TUBO_SUP, xs, 'fibra de vidro + epoxi')
# recuperacao rev. 2 (mola)
P = MO.PACOTE
add('Recuperacao', 'Drogue cruciforme 0,48 m (so config. B)', 27.0, ctr(*P['Drogue cruciforme 0,48 m (W 160 mm)']), 'nailon')
add('Recuperacao', 'Principal cruciforme 2,10 m', 221.3, ctr(*P['Principal cruciforme 2,10 m (W 700 mm)']), 'nailon ripstop')
add('Recuperacao', 'Cordao de choque 4,0 m (fita tubular 16 mm) + lacadas', 74.0, ctr(*P['Cordao de choque 4,0 m (fita tubular de nailon 16 mm)']), 'nailon')
add('Recuperacao', '3 elos rapidos 5 mm + destorcedor', 38.0, ctr(*P['3 elos rapidos 5 mm + destorcedor']), 'aco')
for n, g, x0, L, r in MO.NOVOS_TUBO_SUP[4:]:
    add('Recuperacao', re.sub(r'\bo(\d)', r'ø\1', n), g, ctr(x0, L), '')

# ---------------- BAIA DE ELETRONICA ----------------
L_LUVA = T.X_LUVA_FIM - T.X_LUVA
xl = (T.X_LUVA + T.X_LUVA_FIM) / 2
add('Baia de eletronica', f'Luva PETG {L_LUVA:.0f} mm, o{T.LUVA_OD:.1f} x o{T.LUVA_ID:.1f}, com 5 bossas'.replace('.', ','), T.anel(T.LUVA_OD, T.LUVA_ID, L_LUVA) * R['PETG'] + 5 * 0.6, xl, 'PETG-CF')
add('Baia de eletronica', f'Anel de chaves PETG 20 mm o{T.D_EXT:.0f} x o{T.BANDA_ID:.1f}'.replace('.', ','), T.anel(T.D_EXT, T.BANDA_ID, 20) * R['PETG'], T.X_FUROS_BANDA, 'PETG-CF')
add('Baia de eletronica', 'Tampa da baia: 2 discos de compensado naval 6 mm', (T.area_disco(T.D_TAMPA_FLANGE) + T.area_disco(T.D_TAMPA_ENC)) * 6 * R['COMP'], T.X_LUVA, 'compensado naval de virola')
add('Baia de eletronica', 'Grampo U M5 inox + 2 porcas autotravantes + arruelas (baia)', 22.0, T.X_TAMPA - 5, 'aco inox')
L_BARRA = round(T.X_EMPUXO + T.T_COMP + 5.2 - (T.X_TAMPA - 16))
add('Baia de eletronica', f'2 barras roscadas M5x{L_BARRA} + 2 porcas borboleta + 2 contraporcas + 2 arruelas', 2 * L_BARRA * 0.123 + 2 * 3.5 + 2 * 1.2 + 2 * 0.5, (T.X_TAMPA - 16 + T.X_EMPUXO + T.T_COMP + 5) / 2, 'aco zincado')
L_TRENO = T.X_ELET_FIM - T.X_ELET_INI - 8
add('Baia de eletronica', f'Treno (sled) PETG {L_TRENO:.0f} x 58 x 2,5 com 2 luvas para as barras', L_TRENO * 58 * 2.5 * R['PETG'] + 5.0, (T.X_ELET_INI + T.X_ELET_FIM) / 2, 'PETG-CF')
add('Baia de eletronica', 'Eletronica (estimativa): altimetro, baterias, chaves, fios', 150.0, (T.X_ELET_INI + T.X_ELET_FIM) / 2 + 12, '-')
n, g, x0, L, r = MO.NOVOS_BANDA[0]
add('Baia de eletronica', 'Reserva: comando do servo (placa + regulador 5-6 V)', g, ctr(x0, L), '-')
add('Baia de eletronica', '4 parafusos M4x6 ISO 7380 + 4 insertos M4 (tubo superior)', 4 * 1.3 + 4 * 1.0, T.X_PARAF_LUVA, 'aco + latao')

# ---------------- TUBO INFERIOR ----------------
xi = T.X_TUBO_INF + T.L_TUBO_INF / 2
add('Tubo inferior', f'Tubo de fibra de vidro {T.L_TUBO_INF:.0f} mm, {T.N_CAMADAS_TUBO} camadas 200 g/m2 (molde PVC DN75)', m_fv_m * T.L_TUBO_INF, xi, 'fibra de vidro + epoxi')
Ad = T.area_disco(T.D_EMPUXO)
V_EMP_A = (Ad - 2 * T.area_disco(T.EMP_FURO_BARRA)) * T.T_COMP
V_EMP_B = (Ad - 2 * T.area_disco(T.EMP_REBAIXO)) * T.T_COMP
V_EMP_C = (Ad - T.area_disco(T.D_EMPUXO_SOQ)) * T.T_COMP
add('Tubo inferior', 'Anel de empuxo: 3 discos de compensado naval 6 mm (A, B, C) + epoxi', (V_EMP_A + V_EMP_B + V_EMP_C) * R['COMP'] + 4.0, T.X_EMPUXO + 8.5, 'compensado naval de virola')
add('Tubo inferior', '2 porcas M5 + 2 arruelas 5x20 cativas no disco B', 2 * 1.2 + 2 * 2.75, T.X_EMPUXO + 9, 'aco zincado')
pts = T.FIN_PTS; A = 0; cx = 0
for i in range(4):
    x1, y1 = pts[i]; x2, y2 = pts[(i + 1) % 4]; c = x1 * y2 - x2 * y1; A += c; cx += (x1 + x2) * c
A /= 2; cx /= (6 * A); A = abs(A)
x_fin_cg = T.X_ALETA + cx
add('Tubo inferior', '4 aletas de G10/FR-4 2,0 mm', 4 * A * T.T_CHAPA * R['G10'], x_fin_cg, 'G10')
a_pap = 4 * 2 * A + PI * T.D_EXT * T.FIN_CR
add('Tubo inferior', f'Laminacao de ponta a ponta, {T.N_CAMADAS_P2P} camada(s) de cada lado', a_pap * 1e-6 * T.N_CAMADAS_P2P * T.FV_CAMADA_KG_M2 * 1000, x_fin_cg, 'fibra de vidro + epoxi')
add('Tubo inferior', '8 filetes R6 de epoxi + microesfera', 8 * T.FIN_CR * T.R_FILETE ** 2 * (1 - PI / 4) * 0.7e-3, T.X_ALETA + T.FIN_CR / 2, 'epoxi + microesfera')
add('Tubo inferior', '2 botoes de trilho 1010 + parafusos M4 + porca', 2 * 3.0 + 2 * 2.0 + 1.0, (T.X_BOTAO_FRENTE + T.X_PARAF_ANEL) / 2, 'POM + aco')

# ---------------- CAUDA (anel traseiro + cauda saem juntos) ----------------
import parts as PP
V_COMP_AT = T.anel(T.ANEL_OD, T.ANEL_ALIVIO, 2 * T.T_COMP)
V_G10_AT = 0.0; M_G10_X = 0.0
for k in range(T.N_Q_FURO + T.N_Q_LABIO):
    d = 2 * PP.r_disco_q(k); di = T.ANEL_FURO if k < T.N_Q_FURO else T.ANEL_LABIO_ID
    v = T.anel(d, di, T.T_DISCO_Q); V_G10_AT += v; M_G10_X += v * (T.X_ANEL_FURO + (k + 0.5) * T.T_DISCO_Q)
m_at = V_COMP_AT * R['COMP'] + V_G10_AT * R['AL'] + 5.0
x_at = (V_COMP_AT * R['COMP'] * (T.X_ANEL + T.T_COMP) + M_G10_X * R['AL'] + 5.0 * T.X_ANEL_FURO) / m_at
add('Cauda', 'Anel traseiro: 2 discos de compensado 6 mm + 8 discos de aluminio 2 mm + JB Weld', m_at, x_at, 'compensado naval + aluminio')
add('Cauda', '3 parafusos M4x8 ISO 7380 + 3 porcas M4 cativas', 3 * 1.3 + 3 * 0.8, T.X_PARAF_ANEL, 'aco')
add('Cauda', '3 parafusos M3x35 ISO 7380 passantes + porcas + arruelas', 3 * (2.1 + 0.4 + 0.3), T.X_ANEL + 14, 'aco')
add('Cauda', 'Junta de papel ceramico 1 mm (o56/o42)', 0.5, T.X_LABIO - 0.5, 'papel ceramico')
Ac, xc = area_cauda()
def vol_casca(n=500):
    """volume e CG da casca impressa: coroa de parede T_CAUDA no raio, integrada em x"""
    V = 0; M = 0; h = T.L_CAUDA / n
    for i in range(n):
        x = T.X_TUBO_INF_FIM + (i + 0.5) * h; r = T._r_cauda(x); v = PI * (r * r - (r - T.T_CAUDA) ** 2) * h; V += v; M += v * x
    return V, M / V
V_CASCA, X_CASCA = vol_casca()
add('Cauda', f'Casca da cauda impressa em PETG-CF, {T.N_PERIM_CAUDA} perimetros ({T.T_CAUDA:.1f} mm), descartavel'.replace('.', ','), V_CASCA * R['PETG'], X_CASCA, 'PETG-CF')
add('Cauda', 'Forro: papel ceramico 1 mm + fita de aluminio', Ac * (T.X_FIM - T.X_ANEL_FIM) / T.L_CAUDA * (1.0 * 0.2e-3 + 0.05 * 2.7e-3 + 0.03e-3), (T.X_ANEL_FIM + T.X_FIM) / 2, 'papel ceramico + Al')

# ---------------- ADAPTACAO AO MOTOR REV. 10 ----------------
M_ESPAC = (T.anel(T.ESPAC_OD, T.ESPAC_ID, (T.N_ESPAC - 1) * T.T_COMP) + T.anel(T.ESPAC_GUIA_OD, T.ESPAC_ID, T.T_COMP) + T.anel(T.ESPAC_SOQ_OD, T.ESPAC_SOQ_ID, T.T_COMP)) * R['COMP'] + 4.0
M_CENTR = T.anel(T.CENTR_OD, T.CENTR_ID, T.CENTR_L) * R['AL']
add('Adaptacao ao motor', 'Espacador do motor: 8 aneis de compensado naval 6 mm (E1 a E8) + epoxi', M_ESPAC, T.X_ESPAC + 29.0, 'compensado naval de virola')
add('Adaptacao ao motor', f'Anel de centragem de aluminio o{T.CENTR_OD:.0f} x o{T.CENTR_ID:.1f} x {T.CENTR_L:.0f}'.replace('.', ','), M_CENTR, T.X_CENTR + T.CENTR_L / 2, 'aluminio')

# ---------------- ACABAMENTO ----------------
add('Acabamento', 'Primer + tinta (~25 g/m2 seco)', 0.0, 0, '')
itens.pop()
A_total = A_og + PI * T.D_EXT * (T.L_TUBO_SUP + T.L_TUBO_INF + T.L_BANDA) + 4 * 2 * A + Ac
add('Acabamento', 'Primer + tinta (~25 g/m2 seco)', A_total * 1e-6 * 25, 0.0, 'tinta')
# cg da tinta ponderado por area
itens[-1] = (itens[-1][0], itens[-1][1], itens[-1][2], (A_og * x_og + PI * T.D_EXT * ((T.L_TUBO_SUP) * xs + T.L_BANDA * T.X_FUROS_BANDA + T.L_TUBO_INF * xi) + 8 * A * x_fin_cg + Ac * xc) / A_total, 'tinta')

def resumo(pr=True):
    M = sum(i[2] for i in itens); X = sum(i[2] * i[3] for i in itens) / M
    if pr:
        g0 = None
        for g, n, m, x, mat in itens:
            if g != g0: print(f'--- {g}'); g0 = g
            print(f'   {n:78s} {m:7.1f} g  x {x:6.0f}')
        grupos = {}
        for g, n, m, x, mat in itens: grupos[g] = grupos.get(g, 0) + m
        for g, m in grupos.items(): print(f'{g:22s} {m:7.1f} g')
        print(f'TOTAL sem motor {M:.1f} g, CG {X:.1f} mm')
    return M, X

if __name__ == '__main__':
    print(f'PVC {m_pvc_m:.3f} g/mm, fibra {m_fv_m:.3f} g/mm; ogiva area {A_og:.0f} mm2; cauda area {Ac:.0f} mm2; aleta area {A:.0f}')
    resumo()

def alvo():
    """massas-alvo para calibrar o .ork"""
    d = {}
    for g, n, mm, x, mat in itens: d[n] = mm
    return d
