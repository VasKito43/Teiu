import math, itertools, numpy as np
from garra3d import *
from shapely.geometry import MultiPoint, Polygon
# aleta: retangulo a 45 graus no plano (X, Z); eixo do foguete em Z = -(D_EIXO)
k = math.sqrt(.5); al = []
for s in (1, -1):
    r0, r1, t = B.R_TUBO, B.R_TUBO + B.ALETA_ENV, B.ALETA_T / 2
    al.append(Polygon([(s * k * (r + o), -B.D_EIXO + k * (r - o)) for r, o in ((r0, t), (r1, t), (r1, -t), (r0, -t))]))
for el in (70, 85, 90):
    P = montagem(el, Lesc=260); v = direcao(el); print(f'--- {el} graus: escora local ({v.x:.3f} {v.y:.3f} {v.z:.3f}); giro da cantoneira {math.degrees(math.atan2(v.x,-v.y)):.1f} graus; inclinacao em relacao ao trilho {math.degrees(math.acos(-v.y)):.1f}')
    d = []
    for n, s, c in P:
        if n == 'trilho': continue
        q = MultiPoint([(p.x, p.z) for p in s.val().tessellate(.3)[0]]).convex_hull
        if n.startswith('cant'):   # em L: cada aba separada
            ps = [(p.x, p.z) for p in s.val().tessellate(.3)[0]]; q = MultiPoint([p for p in ps if p[1] <= B.CH + B.CANT_E + .1]).convex_hull.union(MultiPoint([p for p in ps if p[1] >= B.CH and True]).convex_hull)
        d.append((min(q.distance(a) for a in al), n))
    print('  folga aleta:', ', '.join(f'{n} {x:.1f}' for x, n in sorted(d)[:8]))
    bb = [(n, s, s.val().BoundingBox()) for n, s, c in P]
    for (n1, s1, b1), (n2, s2, b2) in itertools.combinations(bb, 2):
        if b1.xmax < b2.xmin or b2.xmax < b1.xmin or b1.ymax < b2.ymin or b2.ymax < b1.ymin or b1.zmax < b2.zmin or b2.zmax < b1.zmin: continue
        vol = s1.intersect(s2).val().Volume() if s1.intersect(s2).vals() else 0
        if vol > 1: print(f'  INTERFERE {n1} x {n2}: {vol:.0f} mm3')
