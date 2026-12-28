"""Gera o STL do botao de trilho canal 8 (item 14) com as medidas de comum.BOT. Uso: python3 botao_stl.py saida.stl"""
import sys, numpy as np, manifold3d as m, trimesh
from comum import BOT as b
cil = lambda r0, r1, z0, z1: m.Manifold.cylinder(z1 - z0, r0, r1, 256).translate([0, 0, z0])
z3, topo = b['z3'], b['z1'] + 2
corpo = cil(b['D2'] / 2, b['D2'] / 2, z3, b['z2']) + cil(b['Dp'] / 2, b['Dp'] / 2, z3, topo) + cil(b['D1'] / 2, b['D1'] / 2, b['z0'], topo)
tubo = m.Manifold.cylinder(60, 38.5, 38.5, 1440, True).rotate([90, 0, 0]).translate([0, 0, b['z1'] + 38.5])
rc = b['cab'] / 2; rf = b['furo'] / 2
corpo = corpo - tubo - cil(rf, rf, z3 - 1, topo + 1) - cil(rc + 1, rf, z3 - 1, z3 + rc - rf)
g = corpo.translate([0, 0, -z3]).to_mesh()
t = trimesh.Trimesh(np.array(g.vert_properties)[:, :3], np.array(g.tri_verts)); t.export(sys.argv[1])
t = trimesh.load(sys.argv[1]); print('fechado', t.is_watertight, 'corpos', len(t.split()), 'medidas', t.extents.round(2), 'volume mm3', round(t.volume, 1), 'massa g', round(t.volume * 1.25e-3, 2))
for z in (1, 6, 11): s = t.section([0, 0, 1], [0, 0, z]); print(z, s.extents.round(2))
