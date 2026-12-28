"""Botao de trilho redondo em UMA peca (canal 8, trilho 40 x 40), versao impressa e versao de torno, 24/12/2026. Fonte unica das medidas (mm).
z = 0 na face do trilho, z > 0 para o foguete. As duas usam 1 parafuso M4 x 20 cabeca chata e tem a mesma altura.
  impressa: PETG-CF, em pe com a aba na mesa; o lado do foguete abre em cone de 45 graus (sem suporte) e termina na sela R38,5
  metal: torneada em latao (ou inox 304), ombro reto, base plana o16; o vao ate o tubo se enche com epoxi
Uso: python3 botao1p.py pasta"""
import sys, math
import cadquery as cq
from botao_v2 import cil, trilho, AB, BOCA, R_TUBO, Z_TUBO
FURO, CAB = 4.3, 8.6
CANAL = 4.3; Z_ABA = -AB - (CANAL - AB) / 2; Z_OMB = Z_ABA + CANAL      # faces do canal; na impressa Z_OMB e onde o cone toca a quina da boca
T_ABA, D_ABA, D_BASE = 5.0, 14.0, 16.0; Z_F = Z_ABA - T_ABA
DP_I, DP_M = 7.8, 7.9
Z_CONE = Z_OMB - (BOCA - DP_I) / 2                                       # comeco do cone
def fura(c): return c.cut(cil(FURO / 2, -20, 20)).cut(cq.Workplane('XY').add(cq.Solid.makeCone(CAB / 2, FURO / 2, (CAB - FURO) / 2, cq.Vector(0, 0, Z_F), cq.Vector(0, 0, 1))))
def impresso():
    r, R = DP_I / 2, D_BASE / 2; zt = Z_CONE + R - r
    p = cq.Workplane('XZ').polyline([(0, Z_F), (D_ABA / 2 - .5, Z_F), (D_ABA / 2, Z_F + .5), (D_ABA / 2, Z_ABA - .5), (D_ABA / 2 - .5, Z_ABA), (r, Z_ABA), (r, Z_CONE), (R, zt), (R, 8), (0, 8)]).close().revolve(360, (0, 0, 0), (0, 1, 0))
    return fura(p.cut(cq.Workplane('YZ', origin=(-50, 0, Z_TUBO + R_TUBO)).circle(R_TUBO).extrude(100)))
def metal():
    r, R, c = DP_M / 2, D_BASE / 2, .5
    p = cq.Workplane('XZ').polyline([(0, Z_F), (D_ABA / 2 - c, Z_F), (D_ABA / 2, Z_F + c), (D_ABA / 2, Z_ABA - c), (D_ABA / 2 - c, Z_ABA), (r, Z_ABA), (r, Z_OMB), (R - c, Z_OMB), (R, Z_OMB + c), (R, Z_TUBO), (0, Z_TUBO)]).close().revolve(360, (0, 0, 0), (0, 1, 0))
    return fura(p)
def m4(L=20):
    z = Z_F + .1
    s = cil(2, z, z + L).union(cq.Workplane('XY').add(cq.Solid.makeCone(4, 2, 2, cq.Vector(0, 0, z), cq.Vector(0, 0, 1))))
    return s.cut(cq.Workplane('XY', origin=(0, 0, z - .1)).polygon(6, 2.9).extrude(1.6))
if __name__ == '__main__':
    import trimesh
    d = sys.argv[1]; im, me = impresso(), metal(); ip = im.translate((0, 0, -Z_F))
    def sai(nome, sol):
        cq.exporters.export(cq.Workplane(obj=sol) if not isinstance(sol, cq.Workplane) else sol, f'{d}/{nome}.stl', tolerance=.01, angularTolerance=.08)
        t = trimesh.load(f'{d}/{nome}.stl'); n = t.face_normals; ar = t.area_faces; z = t.triangles_center[:, 2]
        ov = [(round(math.degrees(math.asin(min(1, -k))), 0)) for k, a, h in zip(n[:, 2], ar, z) if k < -.02 and h > .05 and a > 1e-3]
        print(f'{nome:26s} fechado {t.is_watertight} corpos {t.body_count} medidas {t.extents.round(2)} zmin {t.bounds[0][2]:.3f} vol {t.volume:.0f} mm3, PETG-CF {t.volume * 1.27e-3:.2f} g; balanco maximo {max(ov) if ov else 0} graus')
    sai('botao_1_peca_impresso', ip); sai('botao_1_peca_impresso_x4', cq.Compound.makeCompound([ip.translate((22 * i, 0, 0)).val() for i in range(4)]))
    cq.exporters.export(im, f'{d}/botao_1_peca_impresso.step'); cq.exporters.export(me, f'{d}/botao_1_peca_metal_torno.step')
    v = me.val().Volume(); print(f'metal: volume {v:.0f} mm3; latao {v * 8.5e-3:.1f} g, inox {v * 7.9e-3:.1f} g, aluminio {v * 2.7e-3:.1f} g')
    tr = trilho(); inter = lambda p, dx=0, dy=0, dz=0: round(sum(s.Volume() for s in p.translate((dx, dy, dz)).intersect(tr).vals()), 4)
    print('interferencia no trilho, centrado:', inter(im), inter(me), '| M4', inter(m4()), '| M4 com a peca', round(sum(s.Volume() for s in m4().intersect(im).vals()), 4))
    def folga(p, e):    # quanto anda ate tocar, para cada lado
        o = 0
        for s in (1, -1):
            a, b = 0, 2.
            for _ in range(12):
                m = (a + b) / 2; a, b = (a, m) if inter(p, *[s * m * k for k in e]) > 1e-4 else (m, b)
            o += a
        return o
    for n, p in (('impressa', im), ('metal', me)): print(n, 'folga medida no modelo: lado', round(folga(p, (0, 1, 0)), 2), 'frente-tras', round(folga(p, (0, 0, 1)), 2))
    print(f'ponta do M4 dentro do tubo {Z_F + .1 + 20 - Z_TUBO:.2f}; fundo {Z_F:.2f} (canal -10); cone comeca em {Z_CONE:.3f}')
