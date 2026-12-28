"""Coifa inteira do Teiu (rev. 1.3, 24/12/2026): casca de 2 mm + espiga numa peca so, PETG-CF, sem fibra.
Medidas em teiu.py e mola.py. Eixo do modelo: Z = 278 - x (base na mesa, ponta para cima); 0 grau = +Y; 90 graus = +X olhando de tras.
uso: python3 coifa3d.py pasta_de_saida"""
import sys, math, json
import cadquery as cq
import teiu as T, mola as M

XB = T.X_ESP_FIM                                   # 278: base, na mesa
Z = lambda x: XB - x
OFF = T.T_ACAB_COIFA
TW = T.T_COIFA_PETG
R_ESP, R_ESPI = T.ESPIGA_OD / 2, T.ESPIGA_ID / 2   # 37,4 / 34,4
X_PONTA = 20.0
re_ = lambda x: T.r_ogiva(x) - OFF
ri_ = lambda x: T.r_ogiva(x) - OFF - TW

def x_de_r(r):
    a, b = 0.0, T.L_COIFA
    for _ in range(80):
        m = (a + b) / 2
        a, b = (m, b) if T.r_ogiva(m) < r else (a, m)
    return (a + b) / 2

def corpo():
    x0 = x_de_r(OFF + 0.5)                         # ponta impressa com o1,0 na extremidade, ~2 mm mais curta (o acabamento completa)
    p = (cq.Workplane('XZ').moveTo(0, Z(x0)).lineTo(0.5, Z(x0))
         .threePointArc((re_(120), Z(120)), (re_(250), Z(250)))
         .lineTo(R_ESP, Z(250)).lineTo(R_ESP, 0.6).lineTo(R_ESP - 0.6, 0).lineTo(R_ESPI, 0)
         .lineTo(R_ESPI, Z(T.X_ESPIGA)).lineTo(ri_(T.X_REFORCO), Z(T.X_REFORCO))
         .threePointArc((ri_(110), Z(110)), (ri_(X_PONTA), Z(X_PONTA)))
         .lineTo(0, Z(X_PONTA)).close())
    return p.revolve(360, (0, 0, 0), (0, 1, 0))

def pos(r, ang):
    a = math.radians(ang)
    return r * math.sin(a), r * math.cos(a)

def coifa():
    s = corpo()
    dentro = cq.Workplane('XY').circle(R_ESPI + 1.0).extrude(Z(200))      # limita as pecas de dentro a parede
    # nervuras do servo (90 e 270 graus), x 236-246
    zn = Z(M.X_ORELHA)
    for sg in (1, -1):
        n = cq.Workplane('XY', origin=(sg * 29.0, 0, zn)).rect(16.0, 22.0).extrude(M.L_NERVURA).intersect(dentro)
        s = s.union(n)
    # bossas dos pinos (0 e 180 graus): 12 x 10 x 3, com rampa de 45 graus embaixo (imprime sem suporte)
    a, t, h = M.BOSSA_PINO
    xa, xb = M.X_TRAVA - a / 2, M.X_TRAVA + a / 2
    for sg in (1, -1):
        b = (cq.Workplane('YZ', origin=(-t / 2, 0, 0)).moveTo(sg * (R_ESPI + 0.5), Z(xa)).lineTo(sg * (R_ESPI - h), Z(xa))
             .lineTo(sg * (R_ESPI - h), Z(xb)).lineTo(sg * (R_ESPI + 0.5), Z(xb + h + 0.5)).close().extrude(t))
        s = s.union(b.intersect(dentro))
    # 4 bossas dos insertos M4 na base (r 29), ligadas a parede
    for ang in M.ANG_PARAF_ANTEPARA:
        x, y = pos(M.R_PARAF_ANTEPARA, ang)
        b = cq.Workplane('XY', origin=(x, y, 0)).circle(5.0).extrude(8.0)
        xm, ym = pos(M.R_PARAF_ANTEPARA + 3.0, ang)
        w = cq.Workplane('XY', origin=(xm, ym, 0)).transformed(rotate=(0, 0, -ang)).rect(10.0, 6.0).extrude(8.0)
        s = s.union(b.union(w).intersect(dentro))
    # furos
    for ang in M.ANG_PARAF_ANTEPARA:
        x, y = pos(M.R_PARAF_ANTEPARA, ang)
        s = s.cut(cq.Workplane('XY', origin=(x, y, -1)).circle(T.FURO_INSERTO_M4 / 2).extrude(10.0))
    s = s.cut(cq.Workplane('XZ', origin=(0, 45, Z(M.X_TRAVA))).circle(2.05).extrude(90.0))
    for sx in (1, -1):
        for sy in (1, -1):
            s = s.cut(cq.Workplane('XY', origin=(sx * M.SERVO['FURO_ORELHA'][0] / 2, sy * M.SERVO['FURO_ORELHA'][1] / 2, zn - 1)).circle(1.1).extrude(M.L_NERVURA + 2))
    return s

def prova(s, x=232.0):
    """so a base (x 232 a 278): confere encaixe no tubo, servo, pinos e antepara antes de imprimir a coifa toda"""
    return s.intersect(cq.Workplane('XY').circle(60).extrude(Z(x)))

if __name__ == '__main__':
    out = sys.argv[1]
    s = coifa(); p = prova(s)
    for nome, q in (('coifa_inteira_PETG-CF', s), ('coifa_prova_de_encaixe_base_46mm', p)):
        cq.exporters.export(q, f'{out}/{nome}.step')
        cq.exporters.export(q, f'{out}/{nome}.stl', tolerance=0.02, angularTolerance=0.06)
        v = q.val(); c = v.Center()
        print(nome, 'solidos', len(q.solids().vals()), 'valido', v.isValid(), f'V {v.Volume():.0f} mm3, {v.Volume() * T.RHO["PETG"]:.1f} g, CG x {XB - c.z:.1f}', 'caixa', [round(b, 2) for b in (v.BoundingBox().xlen, v.BoundingBox().ylen, v.BoundingBox().zlen)])
