"""Gera as 5 folhas A3 da recuperacao com mola (rev. 3). Folha 5 (paraquedas) vem do script da rev. 0, so com o carimbo novo.
uso: python3 gerar_mola.py pasta_saida"""
import sys, subprocess, os
from matplotlib.backends.backend_pdf import PdfPages
from fm1 import folha1
from fm2 import folha2
from fm3 import folha3
from fm4 import folha4
out = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'saida')
os.makedirs(out, exist_ok=True)
with PdfPages(f'{out}/f1-4.pdf') as pdf:
    for i, f in enumerate((folha1, folha2, folha3, folha4), 1):
        f(pdf, f'{out}/folha{i}.png')
here = os.path.dirname(os.path.abspath(__file__))
old = os.path.join(here, '..', 'desenho_paraquedas')
subprocess.run([sys.executable, '-c', f"from matplotlib.backends.backend_pdf import PdfPages\nimport sheet4\nwith PdfPages('{out}/f5.pdf') as pdf:\n    sheet4.make(pdf, '{out}/folha5.png')"], cwd=old, check=True)
subprocess.run(['pdfunite', f'{out}/f1-4.pdf', f'{out}/f5.pdf', f'{out}/Desenhos_recuperacao_mola_Teiu.pdf'], check=True)
os.remove(f'{out}/f1-4.pdf'); os.remove(f'{out}/f5.pdf')
print('ok', f'{out}/Desenhos_recuperacao_mola_Teiu.pdf')
