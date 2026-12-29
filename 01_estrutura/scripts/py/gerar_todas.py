"""Estrutura rev. 1.6: gera as 9 folhas A3 num PDF único + PNG de cada folha, e os DXF das peças planas.
uso: python3 gerar_todas.py [pdf] [pasta_png] [pasta_dxf]"""
import sys, os
from matplotlib.backends.backend_pdf import PdfPages
from sheet1 import folha1
from sheet2 import folha2
from sheet3 import folha3
from sheet4 import folha4
from sheet5 import folha5
from sheet6 import folha6
from sheet7 import folha7
from sheet8 import folha8
from sheet9 import folha9
import laser

base = 'saida'
os.makedirs('saida/dxf/pecas', exist_ok=True)
saida = sys.argv[1] if len(sys.argv) > 1 else f'{base}/Desenho_tecnico_estrutura_Teiu_rev1.6.pdf'
pasta_png = sys.argv[2] if len(sys.argv) > 2 else f'{base}'
pasta_dxf = sys.argv[3] if len(sys.argv) > 3 else f'{base}/dxf'
with PdfPages(saida) as pdf:
    for i, f in enumerate((folha1, folha2, folha3, folha4, folha5, folha6, folha7, folha8, folha9), 1):
        f(pdf, f'{pasta_png}/folha{i}.png')
laser.exportar(pasta_dxf)
print('ok', saida)
