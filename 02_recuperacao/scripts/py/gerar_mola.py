"""Gera as 5 folhas A3 da recuperacao com mola (rev. 4). Folha 5 (paraquedas) vem de desenho_paraquedas.
uso: python3 gerar_mola.py pasta_saida   (matplotlib)"""
import sys, os
from pathlib import Path
import caminho
from matplotlib.backends.backend_pdf import PdfPages
from fm1 import folha1
from fm2 import folha2
from fm3 import folha3
from fm4 import folha4
out = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else 'saida')
os.makedirs(out, exist_ok=True)
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'desenho_paraquedas'))
import sheet4 as paraquedas
with PdfPages(f'{out}/Desenhos_recuperacao_mola_Teiu.pdf') as pdf:
    for i, f in enumerate((folha1, folha2, folha3, folha4), 1):
        f(pdf, f'{out}/desenho_mola_folha{i}.png')
    paraquedas.make(pdf, f'{out}/desenho_mola_folha5.png')
print('ok', f'{out}/Desenhos_recuperacao_mola_Teiu.pdf')
