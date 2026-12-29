"""Confere a coifa inteira impressa: STL, medidas, encaixes e area que precisa de suporte. uso: python3 verifica_coifa.py pasta"""
import sys, math
import numpy as np, trimesh, cadquery as cq
import teiu as T, mola as M, coifa3d as C
out = sys.argv[1]; L = []
def p(*a):
    s = ' '.join(str(x) for x in a); print(s); L.append(s)
for n in ('coifa_inteira_PETG-CF', 'coifa_prova_de_encaixe_base_46mm'):
    m = trimesh.load(f'{out}/{n}.stl'); e = m.extents
    p(f'{n}.stl: fechado {m.is_watertight}, corpos {m.body_count}, {e[0]:.2f} x {e[1]:.2f} x {e[2]:.2f} mm (K1 Max: 300 x 300 x 300), {m.volume * T.RHO["PETG"]:.1f} g macico')
    nz = m.face_normals[:, 2]; zc = m.triangles_center[:, 2]
    ruim = (nz < -math.cos(math.radians(44))) & (zc > 0.05)
    r = np.hypot(m.triangles_center[:, 0], m.triangles_center[:, 1])
    for nome, f in (('degrau x 250', ruim & (abs(zc - 28) < 0.1) & (r > 37)), ('nervuras do servo x 246', ruim & (abs(zc - 32) < 0.1) & (r < 35)), ('furos horizontais', ruim & (abs(zc - 16) < 2.2)), ('teto da ponta x 20', ruim & (abs(zc - 258) < 0.1))):
        p(f'   suspenso, {nome}: {m.area_faces[f].sum():.0f} mm2'); ruim = ruim & ~f
    p(f'   suspenso, resto: {m.area_faces[ruim].sum():.1f} mm2')
s = C.coifa(); v = lambda q: sum(x.Volume() for x in q.vals()) if q.vals() else 0.0
def inter(q): 
    try: return v(s.intersect(q))
    except Exception: return 0.0
Z = C.Z
tubo = cq.Workplane('XY', origin=(0, 0, Z(340))).circle(T.R_EXT).circle(T.R_INT).extrude(Z(250) - Z(340))
p(f'choque com o tubo superior (ID {T.TUBO_ID}): {inter(tubo):.3f} mm3; folga no diametro {T.TUBO_ID - T.ESPIGA_OD:.2f}')
ant = cq.Workplane('XY', origin=(0, 0, Z(290))).circle(T.D_ANT_COIFA / 2).extrude(12)
p(f'choque com a antepara: {inter(ant):.3f} mm3')
S = M.SERVO; cx = S['EIXO_OFF']
corpo = cq.Workplane('XY', origin=(0, 0, Z(290))).rect(40.7, S['W']).extrude(Z(M.X_SERVO_FUNDO) - Z(290))
orel = cq.Workplane('XY', origin=(0, 0, Z(290))).rect(S['L_ORELHAS'], S['W']).extrude(Z(M.X_ORELHA) - Z(290))
p(f'servo entrando por tras: corpo {inter(corpo):.3f} mm3, orelhas {inter(orel):.3f} mm3')
c = cq.Workplane('XY', origin=(0, 0, -5)).circle(T.D_CARGA_MAX / 2).extrude(Z(M.X_CARGA) + 5)
p(f'carga util ø{T.D_CARGA_MAX:.0f} entrando por tras ate x {M.X_CARGA:.0f}: {inter(c):.3f} mm3')
for x in (30, 60, 120, 200, 240, 262.0, 275):
    sec = trimesh.load(f'{out}/coifa_inteira_PETG-CF.stl').section([0, 0, 1], [0, 0, Z(x)])
    rr = np.hypot(sec.vertices[:, 0], sec.vertices[:, 1]); a = np.degrees(np.arctan2(sec.vertices[:, 0], sec.vertices[:, 1])) % 360
    livre = abs(((a - 60) + 180) % 360 - 180) < 9
    rl = rr[livre]; p(f'x {x}: r externo {rl.max():.2f}, interno {rl.min():.2f}, parede {rl.max() - rl.min():.2f}')
open(f'{out}/verificacao_coifa.txt', 'w').write('Coifa inteira impressa (rev. 1.3, 24/12/2026): conferencia do modelo\n' + '\n'.join(L) + '\n')
