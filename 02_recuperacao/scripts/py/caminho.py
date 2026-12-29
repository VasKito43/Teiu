"""Poe 01_estrutura/scripts/py no fim do caminho do Python: teiu, parts, trava, secao, drawlib e fix vem de la (fonte unica, estrutura rev. 1.6).
mola.py e pecas_mola.py desta pasta ganham dos de la, porque a pasta do script vem antes."""
import sys
from pathlib import Path
_p = str(Path(__file__).resolve().parents[3] / '01_estrutura/scripts/py')
if _p not in sys.path: sys.path.append(_p)
