"""Botao de trilho redondo, 2 versoes que usam a mesma sela (canal 8, trilho 40 x 40), 24/12/2026. Fonte unica das medidas (mm).
z = 0 na face do trilho, z > 0 para o foguete. Sela impressa (PETG-CF) com encaixe de 0,7 para o miolo:
  versao IMPRESSA: pino impresso (aba o14 + pescoco o7,8), M4 x 20 cabeca chata
  versao METAL: bucha de latao 4 x 8 x 5 + arruela inox M4 aba larga (o12 x 1), M4 x 16 cabeca abaulada
Nada precisa de lixa: o encaixe da sela acerta o canal em 4,3 e as faces que correm no trilho saem da mesa ou do topo.
Uso: python3 botao_v2.py pasta"""
import sys, math
import cadquery as cq
R_TUBO, FURO, CAB = 38.5, 4.3, 8.6
AB, BOCA, CANAL = 3.81, 8.19, 4.3            # trilho: espessura da aba e boca; canal do botao
Z_ABA = -AB - (CANAL - AB) / 2               # face da aba de dentro
Z_SELA, Z_TUBO = Z_ABA + CANAL, 4.1          # face da sela que corre no trilho; face do tubo
MIOLO, ENC = 5.0, 0.7                        # comprimento da bucha/pescoco; encaixe na sela
D_SELA, D_ENC, D_ABA, D_PESC, T_ABA = 20.0, 8.3, 14.0, 7.8, 5.0
D_BUCHA, D_FURO_B, D_ARR, T_ARR = 8.0, 4.0, 12.0, 1.0
CAM = 0.2
cil = lambda r, z0, z1, x=0, y=0: cq.Workplane('XY', origin=(x, y, z0)).circle(r).extrude(z1 - z0)
def sela():
    t = cq.Workplane('YZ', origin=(-50, 0, Z_TUBO + R_TUBO)).circle(R_TUBO).extrude(100)
    s = cil(D_SELA / 2, Z_SELA, Z_TUBO + 3).cut(t).faces('<Z').edges('%CIRCLE').chamfer(.4)
    z = Z_SELA + ENC
    s = s.cut(cil(D_ENC / 2, Z_SELA - 1, z)).cut(cil(FURO / 2, -20, 20))
    # teto do encaixe em ponte: 1a camada com rasgo, 2a com quadrado, para imprimir sem suporte
    ras = cil(D_ENC / 2, z - .01, z + CAM).intersect(cq.Workplane('XY', origin=(0, 0, z - 1)).rect(20, FURO).extrude(3))
    return s.cut(ras).cut(cq.Workplane('XY', origin=(0, 0, z)).rect(FURO, FURO).extrude(2 * CAM))
def pino():
    c = cil(D_ABA / 2, Z_ABA - T_ABA, Z_ABA).edges().chamfer(.5).union(cil(D_PESC / 2, Z_ABA - 1, Z_ABA + MIOLO).faces('>Z').edges().chamfer(.3))
    zf = Z_ABA - T_ABA
    return c.cut(cil(FURO / 2, -20, 20)).cut(cq.Workplane('XY').add(cq.Solid.makeCone(CAB / 2, FURO / 2, (CAB - FURO) / 2, cq.Vector(0, 0, zf), cq.Vector(0, 0, 1))))
def bucha(): return cil(D_BUCHA / 2, Z_ABA, Z_ABA + MIOLO).cut(cil(D_FURO_B / 2, -20, 20)).edges().chamfer(.15)
def arruela(): return cil(D_ARR / 2, Z_ABA - T_ARR, Z_ABA).cut(cil(FURO / 2, -20, 20)).edges().chamfer(.1)
def m4_chata(L=20):
    z = Z_ABA - T_ABA + .1
    s = cil(2, z, z + L).union(cq.Workplane('XY').add(cq.Solid.makeCone(4, 2, 2, cq.Vector(0, 0, z), cq.Vector(0, 0, 1))))
    return s.cut(cq.Workplane('XY', origin=(0, 0, z - .1)).polygon(6, 2.9).extrude(1.6))
def m4_abaulada(L=16):
    z = Z_ABA - T_ARR
    cab = cil(3.8, z - 2.2, z).faces('<Z').edges().fillet(1.5)
    return cab.union(cil(2, z - .5, z + L)).cut(cq.Workplane('XY', origin=(0, 0, z - 2.3)).polygon(6, 2.9).extrude(1.4))
def trilho(L=60):
    t = cq.Workplane('XY', origin=(0, 0, -20)).rect(L, 40).extrude(20)
    return t.cut(cq.Workplane('XY', origin=(0, 0, -10)).rect(L + 9, 21).extrude(10 - AB)).cut(cq.Workplane('XY', origin=(0, 0, -4)).rect(L + 9, BOCA).extrude(5))
if __name__ == '__main__':
    import trimesh
    d = sys.argv[1]; se = sela().translate((0, 0, -Z_SELA)); pi_ = pino().translate((0, 0, -(Z_ABA - T_ABA)))
    def sai(nome, sol):
        cq.exporters.export(cq.Workplane(obj=sol) if not isinstance(sol, cq.Workplane) else sol, f'{d}/{nome}.stl', tolerance=.01, angularTolerance=.08)
        t = trimesh.load(f'{d}/{nome}.stl'); print(f'{nome:26s} fechado {t.is_watertight} corpos {t.body_count} medidas {t.extents.round(2)} zmin {t.bounds[0][2]:.3f} massa {t.volume * 1.27e-3:.2f} g')
    sai('sela', se); sai('pino_impresso', pi_)
    sai('kit_impressao', cq.Compound.makeCompound([se.translate((25 * i, 0, 0)).val() for i in range(6)] + [pi_.translate((25 * i, 24, 0)).val() for i in range(4)]))
    for nome, ps in (('botao_impresso', [('sela', sela()), ('pino', pino()), ('M4x20_chata', m4_chata())]), ('botao_metal', [('sela', sela()), ('bucha_latao', bucha()), ('arruela_inox', arruela()), ('M4x16_abaulada', m4_abaulada())])):
        a = cq.Assembly(); [a.add(p, name=n) for n, p in ps]; a.export(f'{d}/{nome}.step')
        tr = trilho(); print(nome, 'interferencia com o trilho', [round(sum(s.Volume() for s in p.intersect(tr).vals()), 4) for _, p in ps])
        print('   entre pecas', [(ps[i][0], ps[j][0], round(sum(s.Volume() for s in ps[i][1].intersect(ps[j][1]).vals()), 3)) for i in range(len(ps)) for j in range(i + 1, len(ps))])
    zc, za = Z_ABA - T_ABA + .1 + 20, Z_ABA - T_ARR + 16
    print(f'Z_ABA {Z_ABA:.3f} Z_SELA {Z_SELA:.3f}; ponta do M4 dentro do tubo: impressa {zc - Z_TUBO:.2f}, metal {za - Z_TUBO:.2f}; fundo: impressa {Z_ABA - T_ABA:.2f}, metal {Z_ABA - T_ARR - 2.2:.2f} (canal -10)')
