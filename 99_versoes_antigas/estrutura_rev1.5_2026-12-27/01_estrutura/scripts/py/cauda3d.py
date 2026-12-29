"""Cauda do Teiu (rev. 1.5, 27/12/2026): casca de 1,2 mm numa peca so, PETG-CF, descartavel (uma nova por lancamento).
Medidas em teiu.py. Eixo do modelo: Z = x - 1128 (boca larga na mesa, ponta para cima, sem suporte).
uso: python3 cauda3d.py pasta_de_saida"""
import os, sys
import cadquery as cq
import teiu as T

X0, X1 = T.X_TUBO_INF_FIM, T.X_FIM                 # 1128 a 1178
Z = lambda x: x - X0
N = 50                                             # um ponto por mm; entre eles, curva suave (spline)

def perfil(rec, xa=X0, xb=X1, n=N):
    """pontos (r, z) da superficie externa da cauda recuada de rec no raio"""
    return [(T._r_cauda(xa + (xb - xa) * k / n) - rec, Z(xa + (xb - xa) * k / n)) for k in range(n + 1)]

def anel_entre(rec_fora, rec_dentro, xa=X0, xb=X1, n=N):
    """solido de revolucao entre dois recuos do perfil externo (serve para a casca e para o forro)"""
    fora, dentro = perfil(rec_fora, xa, xb, n), perfil(rec_dentro, xa, xb, n)
    p = (cq.Workplane('XZ').moveTo(*fora[0]).spline(fora[1:], includeCurrent=True)
         .lineTo(*dentro[-1]).spline(dentro[::-1][1:], includeCurrent=True).close())
    return p.revolve(360, (0, 0, 0), (0, 1, 0))

def cauda():
    return anel_entre(0.0, T.T_CAUDA)

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    s = cauda(); nome = 'cauda_PETG-CF'
    cq.exporters.export(s, f'{out}/{nome}.step')
    cq.exporters.export(s, f'{out}/{nome}.stl', tolerance=0.004, angularTolerance=0.02)      # malha fina: com 0,01 e 0,05 a parede errava ate 0,3 mm entre os vertices
    v = s.val(); c = v.Center(); b = v.BoundingBox()
    print(nome, 'solidos', len(s.solids().vals()), 'valido', v.isValid(), f'V {v.Volume():.0f} mm3, {v.Volume() * T.RHO["PETG"]:.1f} g, CG x {X0 + c.z:.1f}', 'caixa', [round(q, 2) for q in (b.xlen, b.ylen, b.zlen)])
