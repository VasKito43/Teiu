"""Casca externa da coifa (29/12/2026): so a ogiva. Veste no liberador (liberador3d.py) e prende com 4 parafusos M3, sem cola:
sai com o servo montado, para por e tirar a carga util.
Por fora e a ogiva menos 0,15 de acabamento. Por dentro: parede de 2 mm e, na boca, um encaixe cilindrico o71,6 x 30 para o liberador.
4 furos o3,2 escareados a 90 graus em x 240, a 45, 135, 225 e 315 graus (M3 x 8 ISO 10642). Ficam fora do tubo, que comeca em x 250.
A primeira versao (sem furos, para colar) e a mesma peca: basta furar, com o liberador de gabarito.
Eixo do modelo: Z = 250 - x (boca na mesa, ponta para cima; imprime sem suporte).
uso: python3 coifa_casca3d.py pasta_de_saida   (precisa de cadquery; com trimesh, tambem confere o STL)"""
import sys, math
import cadquery as cq
import teiu as T

OFF, TW = T.T_ACAB_COIFA, T.T_COIFA_PETG
re_ = lambda x: T.r_ogiva(x) - OFF            # raio externo impresso
ri_ = lambda x: T.r_ogiva(x) - OFF - TW       # raio interno

def x_de_r(r):
    a, b = 0.0, T.L_COIFA
    for _ in range(80):
        m = (a + b) / 2
        a, b = (m, b) if T.r_ogiva(m) < r else (a, m)
    return (a + b) / 2

X_ENC, R_ENC = T.X_ENC, T.R_ENC   # 220 / 35,8: comeco e raio do encaixe do liberador
X_M3, ANG_M3 = T.X_M3_CASCA, (45.0, 135.0, 225.0, 315.0)   # parafusos da casca no liberador
FURO_M3, ESC_M3 = 3.2, 6.4         # passagem e escareado (90 graus)
CH = 0.5                          # chanfro na entrada do encaixe
X_TETO = 20.0                     # ponta macica
Z = lambda x: T.L_COIFA - x

def casca():
    x0 = x_de_r(T.T_ACAB_COIFA + 0.5)
    p = (cq.Workplane('XZ').moveTo(0, Z(x0)).lineTo(0.5, Z(x0))
         .threePointArc((re_(120), Z(120)), (re_(250), 0))
         .lineTo(R_ENC + CH, 0).lineTo(R_ENC, CH).lineTo(R_ENC, Z(X_ENC))
         .threePointArc((ri_(110), Z(110)), (ri_(X_TETO), Z(X_TETO)))
         .lineTo(0, Z(X_TETO)).close())
    s = p.revolve(360, (0, 0, 0), (0, 1, 0))
    rs, h = re_(X_M3), (ESC_M3 - FURO_M3) / 2
    for a in ANG_M3:
        u = cq.Vector(math.sin(math.radians(a)), math.cos(math.radians(a)), 0); z = cq.Vector(0, 0, Z(X_M3))
        s = s.cut(cq.Workplane(obj=cq.Solid.makeCylinder(FURO_M3 / 2, 12, u * 30 + z, u)))
        s = s.cut(cq.Workplane(obj=cq.Solid.makeCone(FURO_M3 / 2, ESC_M3 / 2 + 2, h + 2, u * (rs - h) + z, u)))
    return s

def confere(out, nome):
    import numpy as np, trimesh
    m = trimesh.load(f'{out}/{nome}.stl'); e = m.extents; L = []
    L.append(f'{nome}.stl: fechado {m.is_watertight}, corpos {m.body_count}, {e[0]:.2f} x {e[1]:.2f} x {e[2]:.2f} mm (K1 Max: 300 x 300 x 300), {m.volume * T.RHO["PETG"]:.1f} g macico')
    nz, zc = m.face_normals[:, 2], m.triangles_center[:, 2]
    ruim = (nz < -math.cos(math.radians(44))) & (zc > 0.05); teto = ruim & (abs(zc - Z(X_TETO)) < 0.1)
    L.append(f'   suspenso, teto da ponta x 20: {m.area_faces[teto].sum():.0f} mm2; resto: {m.area_faces[ruim & ~teto].sum():.1f} mm2')
    for x in (30, 60, 120, 200, 218, 222, 232, 249):
        r = np.hypot(*m.section([0, 0, 1], [0, 0, Z(x)]).vertices[:, :2].T)
        L.append(f'   x {x}: r externo {r.max():.2f}, interno {r.min():.2f}, parede {r.max() - r.min():.2f}')
    return L

if __name__ == '__main__':
    out = sys.argv[1]; nome = 'coifa_casca_externa_PETG-CF'; s = casca()
    cq.exporters.export(s, f'{out}/{nome}.step')
    cq.exporters.export(s, f'{out}/{nome}.stl', tolerance=0.02, angularTolerance=0.06)
    v = s.val(); L = [f'solidos {len(s.solids().vals())}, valido {v.isValid()}, {v.Volume() * T.RHO["PETG"]:.1f} g, CG x {T.L_COIFA - v.Center().z:.1f}']
    try:
        L += confere(out, nome)
    except ImportError:
        L.append('trimesh ausente: STL nao conferido')
    print('\n'.join(L))
    open(f'{out}/verificacao_casca_externa.txt', 'w', encoding='utf-8').write('Casca externa da coifa (29/12/2026): conferencia do modelo\n' + '\n'.join(L) + '\n')
