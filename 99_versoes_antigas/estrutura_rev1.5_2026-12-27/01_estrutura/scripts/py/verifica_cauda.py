"""Confere a cauda impressa: STL, medidas da tabela, suporte e choque com as pecas vizinhas. uso: python3 verifica_cauda.py pasta"""
import sys, math
import numpy as np, trimesh, cadquery as cq
import teiu as T, parts as P, cauda3d as C
out = sys.argv[1]; L = []
def p(*a):
    s = ' '.join(str(x) for x in a); print(s); L.append(s)
Z = C.Z
# ---------------- STL
m = trimesh.load(f'{out}/cauda_PETG-CF.stl'); e = m.extents
p(f'cauda_PETG-CF.stl: fechado {m.is_watertight}, corpos {m.body_count}, {e[0]:.2f} x {e[1]:.2f} x {e[2]:.2f} mm (K1 Max: 300 x 300 x 300), {m.volume:.0f} mm3, {m.volume * T.RHO["PETG"]:.1f} g')
st = cq.importers.importStep(f'{out}/cauda_PETG-CF.step')
p(f'cauda_PETG-CF.step: solidos {len(st.solids().vals())}, valido {st.val().isValid()}, {st.val().Volume():.0f} mm3')
nz = m.face_normals[:, 2]; zc = m.triangles_center[:, 2]
ruim = (nz < -math.cos(math.radians(45))) & (zc > 0.05)
p(f'suspenso a mais de 45 graus: {m.area_faces[ruim].sum():.1f} mm2; maior inclinacao da parede: {np.degrees(np.arcsin(np.abs(nz[(zc > 0.05) & (zc < 49.95)]).max())):.1f} graus da vertical')
TAB = {0: (77.00, 74.60), 10: (75.55, 73.15), 20: (72.93, 70.53), 30: (69.56, 67.16), 40: (65.56, 63.16), 50: (61.00, 58.60)}
p('distancia da frente: externo / interno medidos no STL (tabela do pedido)')
pior = 0.0
for d, (de, di) in TAB.items():
    z = min(max(d, 0.005), 49.995); sec = m.section([0, 0, 1], [0, 0, z]); r = np.hypot(sec.vertices[:, 0], sec.vertices[:, 1])
    a, b = 2 * r.max(), 2 * r[r < (r.max() + r.min()) / 2].max(); pior = max(pior, abs(a - de), abs(b - di))
    p(f'   {d:2d}: {a:.2f} / {b:.2f} ({de:.2f} / {di:.2f})')
p(f'   maior diferenca {pior:.3f} mm')
zt = np.linspace(0, T.L_CAUDA, 501); rt = np.array([T._r_cauda(T.X_TUBO_INF_FIM + q) for q in zt])
c = m.triangles_center; lat = (c[:, 2] > 1e-3) & (c[:, 2] < T.L_CAUDA - 1e-3)
rec = np.interp(c[lat, 2], zt, rt) - np.hypot(c[lat, 0], c[lat, 1])       # recuo do centro de cada triangulo: 0 por fora, T_CAUDA por dentro
p(f'   maior desvio da malha no meio dos triangulos: por fora {np.abs(rec[rec < T.T_CAUDA / 2]).max():.3f}, por dentro {np.abs(rec[rec > T.T_CAUDA / 2] - T.T_CAUDA).max():.3f} mm')
# ---------------- choques (volume em comum, mm3)
s = C.cauda()
def vol(q): return sum(x.Volume() for x in q.solids().vals()) if q.solids().vals() else 0.0
def choque(a, b): return vol(a.intersect(b))
def cil(d, x0, x1, X=0.0, Y=0.0, di=None):
    w = cq.Workplane('XY', origin=(X, Y, Z(x0))).circle(d / 2)
    return (w.circle(di / 2) if di else w).extrude(x1 - x0)
def pos(r, ang): a = math.radians(ang); return r * math.sin(a), r * math.cos(a)
p('choque da casca, volume em comum (mm3):')
for k in range(T.N_Q_FURO + T.N_Q_LABIO):
    x0 = T.X_ANEL_FURO + k * T.T_DISCO_Q; r = P.r_disco_q(k); di = T.ANEL_FURO if k < T.N_Q_FURO else T.ANEL_LABIO_ID
    p(f'   Q{k + 1} (ø{2 * r:.1f}): {choque(s, cil(2 * r, x0, x0 + T.T_DISCO_Q, di=di)):.3f}; menor folga radial {T._r_cauda(x0 + T.T_DISCO_Q) - T.T_CAUDA - r:.2f}')
p(f'   P2 (ø{T.ANEL_OD:.1f}): {choque(s, cil(T.ANEL_OD, T.X_ANEL, T.X_TUBO_INF_FIM, di=T.ANEL_ALIVIO)):.3f} (so encosta, em x 1128)')
p(f'   tubo inferior: {choque(s, cil(T.D_EXT, T.X_TUBO_INF, T.X_TUBO_INF_FIM, di=T.TUBO_ID)):.3f} (so encosta, em x 1128)')
pts = [(r, Z(x)) for x, r in P.motor_tubeira()]
tub = cq.Workplane('XZ').polyline(pts).close().revolve(360, (0, 0, 0), (0, 1, 0))
p(f'   tubeira (contorno externo): {choque(s, tub):.3f}')
def forro():
    f = C.anel_entre(T.T_CAUDA, T.T_CAUDA + T.T_FORRO, T.X_ANEL_FIM, T.X_FIM - 1.0, 33)
    larg, comp = T.RECORTE_FORRO
    cheio = f
    for a in T.ANG_M3_ANEL:
        f = f.cut(cq.Workplane('XY', origin=(0, 0, Z(T.X_ANEL_FIM) - 1)).transformed(rotate=(0, 0, -a)).center(0, 35).rect(larg, 20).extrude(comp + 1))
    return cheio, f
cheio, rec = forro()
for nome, dk, k in (('ISO 7380 (ø5,7 x 1,65)', 5.7, 1.65), ('DIN 912 (ø5,5 x 3,0)', 5.5, 3.0)):
    cab = [cil(dk, T.X_ANEL_FIM, T.X_ANEL_FIM + k, *pos(T.R_M3_ANEL, a)) for a in T.ANG_M3_ANEL]
    ra = T.R_M3_ANEL + dk / 2; xk = T.X_ANEL_FIM + k
    p(f'   cabeca dos 3 M3, {nome}: casca {sum(choque(s, c) for c in cab):.3f} (folga radial {T._r_cauda(xk) - T.T_CAUDA - ra:.2f}); forro sem recorte {sum(choque(cheio, c) for c in cab):.3f}; forro com os 3 recortes {sum(choque(rec, c) for c in cab):.3f}')
p(f'   forro com a tubeira: {choque(rec, tub):.3f}; menor distancia radial {min(T._r_cauda(x) - T.T_CAUDA - T.T_FORRO - 18.0 for x in range(int(T.X_ANEL_FIM), int(T.X_FIM))):.1f}')
open(f'{out}/verificacao_cauda.txt', 'w', encoding='utf-8').write('Cauda impressa (rev. 1.5, 27/12/2026): conferencia do modelo\n' + '\n'.join(L) + '\n')
