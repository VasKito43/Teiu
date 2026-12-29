"""Liberador da coifa (29/12/2026): uma peca so com a espiga, as guias longas dos pinos, o suporte do servo e a base da carga util.
A casca (coifa_casca3d.py) veste por cima e prende com 4 M3: da para por e tirar a carga util com o servo montado.
PROVISORIO: servo, tubo e casca prontos ainda nao foram medidos (XR, OD_ESPIGA e R_VESTE saem dessas medidas).
Eixo do modelo: Z = x - 211 (base da carga util na mesa, espiga para cima; suporte so por fora, no degrau x 250).
uso: python3 liberador3d.py pasta_de_saida   (precisa de cadquery; com trimesh, tambem confere o STL)"""
import sys, math
import cadquery as cq
import teiu as T, mola as M
from coifa_casca3d import X_M3, ANG_M3, casca, Z as ZC

XF, E_BASE = T.X_BASE_CARGA, 3.0            # face da frente e espessura da base da carga util
R_VESTE, R_VI = T.R_VESTE, T.R_VESTE - 2.0       # parte que entra na casca (o71,3 x o67,3; a casca tem o71,6)
RO, RI = T.ESPIGA_OD / 2, T.ESPIGA_ID / 2     # espiga 37,4 / 34,4
XE = T.X_ESP_FIM                   # 278
XR = M.X_ORELHA                         # face de tras das nervuras, onde a orelha do servo encosta (topo do servo em x 258)
R_GUIA = M.TV.R_GUIA                      # guia longa dos pinos (trava rev. 4)
PCD_CARGA, FURO_M3I = 50.0, 4.0    # 4 insertos M3 x 4 na base, a 45 graus; furo para inserto o4,6
Z = lambda x: x - XF

def _rad(perfil, larg, ang):
    """prisma: perfil em (raio, x), largura tangencial larg, girado para o angulo ang (0 = +Y, 90 = +X)"""
    w = cq.Workplane('YZ', origin=(-larg / 2, 0, 0)).moveTo(perfil[0][0], Z(perfil[0][1]))
    for r, x in perfil[1:]: w = w.lineTo(r, Z(x))
    return w.close().extrude(larg).rotate((0, 0, 0), (0, 0, 1), -ang)

def _cil(r, u, z, l, ang=None):
    """cilindro radial (ang) de raio r, do raio u ate u + l, na altura z"""
    d = cq.Vector(math.sin(math.radians(ang)), math.cos(math.radians(ang)), 0)
    return cq.Workplane(obj=cq.Solid.makeCylinder(r, l, d * u + cq.Vector(0, 0, z), d))

def corpo():
    pts = [(0, XF), (34.6, XF), (35.0, XF + 0.4), (35.35, 220.0), (R_VESTE, 221.0), (R_VESTE, 250.0), (RO, 250.0), (RO, XE - 0.6), (RO - 0.6, XE), (RI, XE),
           (RI, 257.0), (R_VI, 256.25), (R_VI, XF + E_BASE + 2), (R_VI - 2, XF + E_BASE), (0, XF + E_BASE)]
    w = cq.Workplane('XZ').moveTo(pts[0][0], Z(pts[0][1]))
    for r, x in pts[1:]: w = w.lineTo(r, Z(x))
    return w.close().revolve(360, (0, 0, 0), (0, 1, 0))

def liberador():
    s = corpo()
    lim = cq.Workplane('XY', origin=(0, 0, Z(XF + 1))).circle(R_VI + 0.6).extrude(XE - XF - 1)
    lim = lim.union(cq.Workplane('XY', origin=(0, 0, Z(251))).circle(RI + 0.6).extrude(XE - 251))
    pecas = []
    for a in (90, 270):                                     # nervuras do servo
        pecas.append(_rad([(21, XR), (36, XR), (36, XR - 25), (21, XR - 10)], 22, a))
    for a in (0, 180):                                      # guias dos pinos
        pecas.append(_rad([(R_GUIA, 268), (36, 268), (36, 244), (R_GUIA, 256)], 10, a))
    for a in ANG_M3:                                        # bossas dos M3 que prendem a casca
        pecas.append(_rad([(30.65, X_M3 + 4.5), (36, X_M3 + 4.5), (36, X_M3 - 9.85), (30.65, X_M3 - 4.5)], 9, a))
    for a in M.ANG_PARAF_ANTEPARA:                          # bossas dos M4 da antepara
        x, y = 29 * math.sin(math.radians(a)), 29 * math.cos(math.radians(a))
        b = cq.Workplane('XY', origin=(x, y, Z(250))).circle(5).extrude(28).union(_rad([(29, XE), (36, XE), (36, 250), (29, 250)], 10, a))
        pecas.append(b.intersect(_rad([(R_GUIA, XE), (36, XE), (36, 258), (R_GUIA, 270)], 12, a)))
    for p in pecas: s = s.union(p.intersect(lim))
    for a in (45, 135, 225, 315):                           # insertos da carga util
        x, y = PCD_CARGA / 2 * math.sin(math.radians(a)), PCD_CARGA / 2 * math.cos(math.radians(a))
        s = s.union(cq.Workplane('XY', origin=(x, y, Z(XF + 1))).circle(4).extrude(5))
        s = s.cut(cq.Workplane('XY', origin=(x, y, -1)).circle(FURO_M3I / 2).extrude(6))
    s = s.cut(cq.Workplane('XY', origin=(0, 0, -1)).circle(5).extrude(10))                    # passagem de fio
    for a in (0, 180): s = s.cut(_cil(2.05, 20, Z(M.X_TRAVA), 25, a))                         # pinos
    for a in ANG_M3: s = s.cut(_cil(FURO_M3I / 2, 28, Z(X_M3), 12, a))
    for a in M.ANG_PARAF_ANTEPARA:
        x, y = 29 * math.sin(math.radians(a)), 29 * math.cos(math.radians(a))
        s = s.cut(cq.Workplane('XY', origin=(x, y, Z(XE - 9))).circle(T.FURO_INSERTO_M4 / 2).extrude(12))
    for sx in (1, -1):
        for sy in (1, -1):
            s = s.cut(cq.Workplane('XY', origin=(sx * 24.75, sy * 5.0, Z(XR - 12))).circle(1.1).extrude(14))
    return s

def em_x(q, z): return q.rotate((0, 0, 0), (1, 0, 0), 180).translate((0, 0, 250)) if z == 'casca' else q.translate((0, 0, XF))

def confere(s, out, nome):
    L = []; vol = lambda q: sum(x.Volume() for x in q.vals()) if q.vals() else 0.0
    ch = lambda a, b: f'{vol(a.intersect(b)):.3f} mm3'
    c, l = em_x(casca(), 'casca'), em_x(s, 'lib')
    cil = lambda r, x0, x1: cq.Workplane('XY', origin=(0, 0, x0)).circle(r).extrude(x1 - x0)
    L.append(f'casca vestida: choque {ch(c, l)}; vestindo pela frente (2, 10, 20, 35 mm antes): ' + ', '.join(ch(c.translate((0, 0, -d)), l) for d in (2, 10, 20, 35)))
    L.append(f'tubo superior: choque com a espiga {ch(cil(T.R_EXT, 250, 340).cut(cil(T.R_INT, 250, 340)), l)}')
    sv = cq.Workplane('XY', origin=(0, 0, 217.5)).rect(40.7, 20).extrude(40.5).union(cq.Workplane('XY', origin=(0, 0, XR)).rect(54.5, 20).extrude(2.5))
    L.append(f'servo 40,7 x 20 x 40,5: montado {ch(sv, l)}; entrando por tras {ch(sv.translate((0, 0, 30)), l)}, {ch(sv.translate((0, 0, 12)), l)}')
    for r, h in ((28.0, 70.0), (20.5, 115.0)):
        L.append(f'carga util o{2 * r:.0f} x {h:.0f} sobre a base: choque com a casca {ch(cil(r, XF - h, XF), c)}')
    try:
        import numpy as np, trimesh
        m = trimesh.load(f'{out}/{nome}.stl'); e = m.extents; nz, zc = m.face_normals[:, 2], m.triangles_center[:, 2]; ar = m.area_faces
        L.insert(0, f'{nome}.stl: fechado {m.is_watertight}, corpos {m.body_count}, {e[0]:.2f} x {e[1]:.2f} x {e[2]:.2f} mm')
        ruim = (nz < -math.cos(math.radians(44))) & (zc > 0.05); deg = ruim & (abs(zc - Z(250)) < 0.1); fu = ruim & ~deg & ((abs(zc - Z(262)) < 2.2) | (abs(zc - Z(X_M3)) < 2.2))
        L.insert(1, f'   suspenso: degrau x 250 {ar[deg].sum():.0f} mm2 (com suporte); furos deitados {ar[fu].sum():.0f} mm2; resto {ar[ruim & ~deg & ~fu].sum():.1f} mm2')
    except ImportError:
        L.append('trimesh ausente: STL nao conferido')
    return L

if __name__ == '__main__':
    out = sys.argv[1]; nome = 'liberador_PROVISORIO_PETG-CF'; s = liberador(); v = s.val()
    cq.exporters.export(s, f'{out}/{nome}.step'); cq.exporters.export(s, f'{out}/{nome}.stl', tolerance=0.02, angularTolerance=0.06)
    L = [f'solidos {len(s.solids().vals())}, valido {v.isValid()}, {v.Volume() * T.RHO["PETG"]:.1f} g, CG x {v.Center().z + XF:.1f}'] + confere(s, out, nome)
    print('\n'.join(L))
    open(f'{out}/verificacao_liberador.txt', 'w', encoding='utf-8').write('Liberador da coifa (29/12/2026, provisorio): conferencia do modelo\n' + '\n'.join(L) + '\n')
