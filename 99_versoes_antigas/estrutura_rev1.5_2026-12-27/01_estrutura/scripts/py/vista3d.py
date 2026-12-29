"""Vista 3D em corte da coifa inteira (para a folha 3)."""
import cadquery as cq, teiu as T, mola as M, coifa3d as C, rend
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, sys
Z = C.Z
_o = rend._pd
def _fino(s, tol=.02):
    import vtk
    v, t = s.val().tessellate(tol, .05); pd = vtk.vtkPolyData(); p = vtk.vtkPoints(); [p.InsertNextPoint(a.x, a.y, a.z) for a in v]; c = vtk.vtkCellArray()
    for a in t: c.InsertNextCell(3); [c.InsertCellPoint(i) for i in a]
    pd.SetPoints(p); pd.SetPolys(c); return pd
rend._pd = _fino
def cil(r, x0, x1, X=0, Y=0): return cq.Workplane('XY', origin=(X, Y, Z(x1))).circle(r).extrude(x1 - x0)
s = C.coifa().cut(cq.Workplane('XY').box(200, 200, 700).translate((100, 0, 0)))
S = M.SERVO; cx = 0
servo = cq.Workplane('XY', origin=(0, 0, Z(M.X_SERVO_TOPO))).rect(S['L'], S['W']).extrude(S['H_CAIXA']).union(cq.Workplane('XY', origin=(0, 0, Z(M.X_ORELHA + S['T_ORELHA']))).rect(S['L_ORELHAS'], S['W'] - 1).extrude(S['T_ORELHA']))
pinos = None
for sg in (1, -1):
    q = cq.Workplane('XZ', origin=(0, sg * M.R_PINO_PONTA, Z(M.X_TRAVA))).circle(2).extrude(sg * M.PINO_L)
    pinos = q if pinos is None else pinos.union(q)
ant = cil(T.D_ANT_COIFA / 2, 278, 290).cut(cq.Workplane('XY').box(200, 200, 700).translate((100, 0, 0)))
carga = cil(T.D_CARGA_MAX / 2, M.X_CARGA, M.X_CARGA + M.L_CARGA)
im, proj = rend.render([('coifa', s, (.45, .71, .93)), ('carga', carga, (.80, .82, .86)), ('servo', servo, (.36, .39, .43)), ('pinos', pinos, (.62, .66, .72)), ('ant', ant, (.93, .80, .58))],
                       (1.0, .32, -.55), (0, 0, 134), 114, 1500, 560, cima=(0, 1, 0), lw=2.0)
plt.imsave(sys.argv[1], im)
