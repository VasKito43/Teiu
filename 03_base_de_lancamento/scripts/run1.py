import sys, importlib
from matplotlib.backends.backend_pdf import PdfPages
n = sys.argv[1]
V = 'B' if __import__('base').EMENDA else 'A'
with PdfPages(f'out/{V}_t{n}.pdf') as pdf: (getattr(importlib.import_module('f' + n), 'folha' + n))(pdf, f'out/{V}_folha{n}.png')
