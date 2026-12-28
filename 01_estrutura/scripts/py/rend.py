"""Render das montagens (VTK, sem tela): solidos coloridos com as arestas em preto. Devolve imagem RGB e a funcao que projeta um ponto 3D em pixel."""
import numpy as np, vtk, math
from vtk.util.numpy_support import vtk_to_numpy, numpy_to_vtk
def _pd(s, tol=.05):
    v, t = s.val().tessellate(tol, .15); pd = vtk.vtkPolyData(); p = vtk.vtkPoints(); [p.InsertNextPoint(a.x, a.y, a.z) for a in v]
    c = vtk.vtkCellArray()
    for a in t:
        c.InsertNextCell(3); [c.InsertCellPoint(i) for i in a]
    pd.SetPoints(p); pd.SetPolys(c); return pd
def _arestas(s):
    ap = vtk.vtkAppendPolyData(); n = 0
    for w in s.val().Edges():
        if w.geomType() == 'LINE': pts = [w.startPoint(), w.endPoint()]
        else: pts = w.positions(np.linspace(0, 1, 33))
        p = vtk.vtkPoints(); [p.InsertNextPoint(a.x, a.y, a.z) for a in pts]; l = vtk.vtkCellArray(); l.InsertNextCell(len(pts)); [l.InsertCellPoint(i) for i in range(len(pts))]
        q = vtk.vtkPolyData(); q.SetPoints(p); q.SetLines(l); ap.AddInputData(q); n += 1
    ap.Update(); return ap.GetOutput()
def render(partes, olho, foco, alt, W, H, cima=(0, 1, 0), lw=2.0, transl=None, ss=2):
    """partes: (nome, solido, cor). olho: direcao da camera; alt: altura da vista em mm (projecao paralela)"""
    R = vtk.vtkRenderer(); R.SetBackground(1, 1, 1); transl = transl or {}
    if transl: R.SetUseDepthPeeling(1); R.SetMaximumNumberOfPeels(12)
    cam = R.GetActiveCamera(); cam.ParallelProjectionOn(); cam.SetFocalPoint(*foco); d = np.array(olho, float); d /= np.linalg.norm(d)
    cam.SetPosition(*(np.array(foco) + 3000 * d)); cam.SetViewUp(*cima); cam.SetParallelScale(alt / 2)
    for nome, s, cor in partes:
        pd = _pd(s); m = vtk.vtkPolyDataMapper(); m.SetInputData(pd); m.ScalarVisibilityOff(); m.SetResolveCoincidentTopologyToPolygonOffset(); m.SetRelativeCoincidentTopologyPolygonOffsetParameters(1.5, 1.5)
        a = vtk.vtkActor(); a.SetMapper(m); pr = a.GetProperty(); pr.SetColor(*cor); pr.SetInterpolationToFlat(); pr.SetAmbient(.42); pr.SetDiffuse(.62); pr.SetSpecular(0)
        op = next((v for k, v in transl.items() if nome.startswith(k)), 1.0); pr.SetOpacity(op); R.AddActor(a)
        for src in ('e', 's'):
            if src == 'e': dado = _arestas(s)
            else:
                cl = vtk.vtkCleanPolyData(); cl.SetInputData(pd); sl = vtk.vtkPolyDataSilhouette(); sl.SetInputConnection(cl.GetOutputPort()); sl.SetCamera(cam); sl.SetEnableFeatureAngle(0); sl.Update(); dado = sl.GetOutput()
            em = vtk.vtkPolyDataMapper(); em.SetInputData(dado); em.ScalarVisibilityOff(); e = vtk.vtkActor(); e.SetMapper(em); e.GetProperty().SetColor(.08, .10, .13); e.GetProperty().SetLineWidth(lw * ss * (1 if src == 'e' else 1.1)); e.GetProperty().SetLighting(False); e.GetProperty().SetOpacity(min(1, op + .15) if op < 1 else 1); R.AddActor(e)
    R.RemoveAllLights(); R.AutomaticLightCreationOff()
    for pos, i in (((-.5, .9, 1), .85), ((1, .3, .6), .35)):
        L = vtk.vtkLight(); L.SetLightTypeToCameraLight(); L.SetPosition(*pos); L.SetFocalPoint(0, 0, 0); L.SetIntensity(i); R.AddLight(L)
    w = vtk.vtkRenderWindow(); w.SetOffScreenRendering(1); w.SetAlphaBitPlanes(1); w.SetMultiSamples(0); w.SetSize(W * ss, H * ss); w.AddRenderer(R); R.ResetCameraClippingRange(); w.Render()
    f = vtk.vtkWindowToImageFilter(); f.SetInput(w); f.SetInputBufferTypeToRGB(); f.ReadFrontBufferOff(); f.Update(); im = f.GetOutput(); X, Y, _ = im.GetDimensions()
    a = vtk_to_numpy(im.GetPointData().GetScalars()).reshape(Y, X, 3)[::-1]
    a = a.reshape(H, ss, W, ss, 3).mean((1, 3)).astype(np.uint8)
    up = np.array(cima, float); ex = np.cross(up, d); ex /= np.linalg.norm(ex); ey = np.cross(d, ex); k = H / alt
    def proj(p): q = np.array(p, float) - np.array(foco); return W / 2 + k * q.dot(ex), H / 2 - k * q.dot(ey)
    return a, proj
