"""Peças planas do Teiú rev. 1: geometria única para a folha 8 e para os DXF.

Coordenadas em mm, peça vista de TRÁS (0° em cima, ângulo no sentido horário, 90° à direita),
a mesma convenção das folhas 3 e 6. Compensado naval de virola 6 mm: corte a laser.
Alumínio 2 mm (discos quentes) e G10/FR-4 2 mm (aletas): NÃO vão no laser de CO2; os DXF deles são
gabaritos para imprimir 1:1 (discos numa chapa 30 x 30; aletas numa chapa de G10 de 235 x 235).
"""
import math
from shapely.geometry import Point, Polygon, box
from shapely import affinity
import teiu as T, mola as M, parts as P

RES = 180  # segmentos por quarto de volta nos contornos recortados (erro de corda < 0,001 mm)


def polar(r, a):
    a = math.radians(a)
    return r * math.sin(a), r * math.cos(a)


def furo(r, a, d, letra=''):
    x, y = polar(r, a)
    return dict(x=x, y=y, d=d, letra=letra)


def _rasgo(a, w, r0, r1):
    """retângulo radial (largura w tangencial, de r0 a r1) girado para o ângulo a (horário a partir do topo)."""
    rect = box(-w / 2, r0, w / 2, r1)
    return affinity.rotate(rect, -a, origin=(0, 0))


def pecas():
    """lista de peças: nome, arquivo, qtd, material, contorno externo (D ou polígono), furo central, furos, texto."""
    L = []
    # 1. antepara da coifa: 2 discos iguais
    L.append(dict(id='antepara', nome='ANTEPARA DA COIFA', arq='antepara_coifa', qtd=2, mat='comp',
                  D=T.D_ANT_COIFA,
                  furos=[furo(M.R_PARAF_ANTEPARA, a, 4.5, 'E') for a in M.ANG_PARAF_ANTEPARA]
                  + [furo(15.5, a, 5.3, 'F') for a in (0, 180)]
                  + [furo(M.R_FURO_CABO_ANT, M.ANG_FURO_CABO_ANT, 8.0, 'G')],
                  txt=[f'ø{T.D_ANT_COIFA:.1f}'.replace('.', ','), 'E 4x ø4,5 r 29 (M4)', 'F 2x ø5,3 grampo U', 'G ø8 r 22 a 300° (cabo)']))
    # 2. tampa da baia, disco de cima (lado da recuperação): furos C do assento só neste
    fA = [furo(T.R_HASTE, a, 5.5, 'A') for a in (90, 270)]
    fB = [furo(15.5, a, 5.3, 'B') for a in (0, 180)]
    L.append(dict(id='tampa_cima', nome='TAMPA - DISCO DE CIMA', arq='tampa_disco_cima', qtd=1, mat='comp',
                  D=T.D_TAMPA_FLANGE,
                  furos=fA + fB + [furo(M.R_PARAF_ASSENTO, a, 2.5, 'C') for a in M.ANG_PARAF_ASSENTO]
                  + [furo(M.R_PASSAGEM_CABO, M.ANG_CABO, 6.0, 'D')],
                  txt=[f'ø{T.D_TAMPA_FLANGE:.1f}'.replace('.', ','), 'A 2x ø5,5 barras M5', 'B 2x ø5,3 grampo U',
                       'C 3x ø2,5 r 34,5 (assento)', 'D ø6 r 33 a 315° (cabo)']))
    # 3. tampa, disco de baixo (entra na luva): o furo D vira entalhe na borda; sem furos C
    Rb = T.D_TAMPA_ENC / 2
    cx, cy = polar(M.R_PASSAGEM_CABO, M.ANG_CABO)
    contorno = Point(0, 0).buffer(Rb, RES).difference(Point(cx, cy).buffer(3.0, RES))
    L.append(dict(id='tampa_baixo', nome='TAMPA - DISCO DE BAIXO', arq='tampa_disco_baixo', qtd=1, mat='comp',
                  D=T.D_TAMPA_ENC, contorno=contorno, entalhe=(cx, cy, 'D'),
                  furos=fA + fB,
                  txt=[f'ø{T.D_TAMPA_ENC:.1f}'.replace('.', ','), 'A 2x ø5,5; B 2x ø5,3', 'D entalhe R3 (cabo)']))
    # 4-6. anel de empuxo
    L.append(dict(id='empuxo_A', nome='ANEL DE EMPUXO - A', arq='empuxo_A', qtd=1, mat='comp', D=T.D_EMPUXO,
                  furos=[furo(T.R_HASTE, a, T.EMP_FURO_BARRA, 'A') for a in (90, 270)],
                  txt=[f'ø{T.D_EMPUXO:.1f}'.replace('.', ',') + ' (frente)', 'A 2x ø5,5 r 22 (barras)']))
    L.append(dict(id='empuxo_B', nome='ANEL DE EMPUXO - B', arq='empuxo_B', qtd=1, mat='comp', D=T.D_EMPUXO,
                  furos=[furo(T.R_HASTE, a, T.EMP_REBAIXO, 'B') for a in (90, 270)],
                  txt=[f'ø{T.D_EMPUXO:.1f}'.replace('.', ','), 'B 2x ø21 r 22 (porca M5', '+ arruela 5x20 cativas)']))
    L.append(dict(id='empuxo_C', nome='ANEL DE EMPUXO - C', arq='empuxo_C', qtd=1, mat='comp', D=T.D_EMPUXO, Di=T.D_EMPUXO_SOQ,
                  furos=[], txt=[f'ø{T.D_EMPUXO:.1f} / ø{T.D_EMPUXO_SOQ:.1f}'.replace('.', ',') + ' (trás)', 'soquete do espaçador do motor']))
    # 7. anel traseiro P1 e P2: furo ø57 com 4 rasgos da porca M4 e 3 furos dos M3
    ri = T.ANEL_ALIVIO / 2
    miolo = Point(0, 0).buffer(ri, RES)
    for a in (45, 135, 225, 315):
        miolo = miolo.union(_rasgo(a, T.RASGO_PORCA_M4[0], ri - 1.0, T.R_PORCA_M4))
    contorno = Point(0, 0).buffer(T.ANEL_OD / 2, RES).difference(miolo)
    m3 = [furo(T.R_M3_ANEL, a, 3.4, 'M') for a in T.ANG_M3_ANEL]
    L.append(dict(id='anel_P', nome='ANEL TRASEIRO - P1 e P2', arq='anel_traseiro_P1_P2', qtd=2, mat='comp',
                  D=T.ANEL_OD, contorno=contorno, furos=m3,
                  txt=[f'ø{T.ANEL_OD:.1f} / ø{T.ANEL_ALIVIO:.0f}'.replace('.', ','), 'R 4 rasgos 8,2 até r 34,4', '(45°, 135°, 225°, 315°)', 'M 3x ø3,4 r 32 (0°, 120°, 240°)']))
    # 8. disco de teste (antes de cortar o resto)
    L.append(dict(id='teste', nome='DISCO DE TESTE', arq='disco_teste', qtd=1, mat='comp', D=T.D_DESLIZ, Di=50.0,
                  furos=[furo(31.0, a, d, '') for a, d in ((0, 3.4), (60, 4.5), (120, 5.3), (180, 5.5), (240, 2.5), (300, 6.0))],
                  txt=[f'ø{T.D_DESLIZ:.1f} / ø50'.replace('.', ','), 'tem que deslizar no tubo;', 'furos ø3,4 4,5 5,3 5,5 2,5 6', 'para testar parafusos']))
    # 9-10. discos quentes de alumínio Q1-Q8 (gabarito, não vai no laser)
    for k in range(T.N_Q_FURO + T.N_Q_LABIO):
        di = T.ANEL_FURO if k < T.N_Q_FURO else T.ANEL_LABIO_ID
        L.append(dict(id=f'Q{k + 1}', nome=f'Q{k + 1}', arq=f'Q{k + 1}', qtd=1, mat='al', D=round(2 * P.r_disco_q(k), 2), Di=di,
                      furos=[furo(T.R_M3_ANEL, a, 3.4, 'M') for a in T.ANG_M3_ANEL], txt=[]))
    return L


def espacador():
    """espacador do motor rev. 10 (folha 9): aneis E1 a E8. Ficam fora da chapa principal, que nao mudou na rev. 1.4"""
    v = lambda d: f'{d:.1f}'.replace('.', ',').replace(',0', '')
    b = dict(mat='comp', furos=[])
    return [dict(b, id='E1-E6', nome='ESPAÇADOR - E1 a E6', arq='espacador_E1_a_E6', qtd=7, D=T.ESPAC_OD, Di=T.ESPAC_ID, txt=[f'ø{v(T.ESPAC_OD)} / ø{v(T.ESPAC_ID)}', '6 peças + 1 reserva']),
            dict(b, id='E7', nome='ESPAÇADOR - E7', arq='espacador_E7', qtd=1, D=T.ESPAC_GUIA_OD, Di=T.ESPAC_ID, txt=[f'ø{v(T.ESPAC_GUIA_OD)} / ø{v(T.ESPAC_ID)}', 'guia: desliza no tubo inferior']),
            dict(b, id='E8', nome='ESPAÇADOR - E8', arq='espacador_E8', qtd=1, D=T.ESPAC_SOQ_OD, Di=T.ESPAC_SOQ_ID, txt=[f'ø{v(T.ESPAC_SOQ_OD)} / ø{v(T.ESPAC_SOQ_ID)}', 'soquete do flange da tampa'])]


def compensado():
    return [p for p in pecas() if p['mat'] == 'comp']


def quentes():
    return [p for p in pecas() if p['mat'] == 'al']


# ---------------------------------------------------------------- DXF
def _dxf_peca(msp, p, ox=0.0, oy=0.0, gravar=True, rotulo=None):
    def pl(coords, layer):
        msp.add_lwpolyline([(x + ox, y + oy) for x, y in coords], close=True, dxfattribs={'layer': layer})
    if 'contorno' in p:
        g = p['contorno']
        pl(list(g.exterior.coords)[:-1], 'CORTE_EXTERNO')
        for it in g.interiors:
            pl(list(it.coords)[:-1], 'CORTE_INTERNO')
    else:
        msp.add_circle((ox, oy), p['D'] / 2, dxfattribs={'layer': 'CORTE_EXTERNO'})
        if p.get('Di'):
            msp.add_circle((ox, oy), p['Di'] / 2, dxfattribs={'layer': 'CORTE_INTERNO'})
    for f in p['furos']:
        msp.add_circle((f['x'] + ox, f['y'] + oy), f['d'] / 2, dxfattribs={'layer': 'CORTE_INTERNO'})
    if gravar:
        R = p['D'] / 2
        # marca de 0° (em cima) e nome, só gravados (não cortam)
        msp.add_line((ox, oy + R - 3.5), (ox, oy + R - 1.0), dxfattribs={'layer': 'GRAVAR'})
        t = rotulo or p['id']
        yt = oy - 4.0 if not p.get('Di') else oy - (p['Di'] / 2 + (R - p['Di'] / 2) / 2) - 1.0
        h = 2.5 if not p.get('Di') else 1.8
        msp.add_text(t + ' TRAS', height=h, dxfattribs={'layer': 'GRAVAR'}).set_placement((ox, yt), align=_ALIGN_C)


_ALIGN_C = None


def _doc():
    import ezdxf
    from ezdxf.enums import TextEntityAlignment
    global _ALIGN_C
    _ALIGN_C = TextEntityAlignment.MIDDLE_CENTER
    doc = ezdxf.new('R2000', setup=True)
    doc.units = ezdxf.units.MM
    doc.header['$INSUNITS'] = 4
    doc.layers.add('CORTE_INTERNO', color=1)   # vermelho: cortar primeiro
    doc.layers.add('CORTE_EXTERNO', color=5)   # azul: cortar por último
    doc.layers.add('GRAVAR', color=3)          # verde: só marcar (opcional)
    doc.layers.add('REFERENCIA', color=8)      # cinza: não cortar
    return doc


def exportar(pasta):
    import os
    os.makedirs(pasta, exist_ok=True)
    os.makedirs(os.path.join(pasta, 'pecas'), exist_ok=True)
    arquivos = []
    # uma peça por arquivo (compensado)
    for p in compensado():
        doc = _doc(); msp = doc.modelspace()
        _dxf_peca(msp, p)
        fn = os.path.join(pasta, 'pecas', p['arq'] + '.dxf'); doc.saveas(fn); arquivos.append(fn)
    # chapa inteira de compensado: todas as peças nas quantidades, passo 82 mm
    doc = _doc(); msp = doc.modelspace()
    lista = []
    for p in compensado():
        for k in range(p['qtd']):
            lista.append((p, p['id'] + (f'{k + 1}' if p['qtd'] > 1 else '')))
    ncol, passo = 4, 82.0
    for i, (p, rot) in enumerate(lista):
        c, r = i % ncol, i // ncol
        _dxf_peca(msp, p, ox=passo / 2 + c * passo, oy=-(passo / 2 + r * passo), rotulo=rot)
    nrow = (len(lista) + ncol - 1) // ncol
    msp.add_lwpolyline([(0, 0), (ncol * passo, 0), (ncol * passo, -nrow * passo), (0, -nrow * passo)], close=True, dxfattribs={'layer': 'REFERENCIA'})
    fn = os.path.join(pasta, 'compensado_6mm_todas_as_pecas.dxf'); doc.saveas(fn); arquivos.append(fn)
    # espacador do motor: uma peca por arquivo e uma chapa propria de 295 x 140
    e1, e7, e8 = espacador()
    for p in (e1, e7, e8):
        doc = _doc(); msp = doc.modelspace(); _dxf_peca(msp, p, rotulo=p['id'][:2])
        fn = os.path.join(pasta, 'pecas', p['arq'] + '.dxf'); doc.saveas(fn); arquivos.append(fn)
    doc = _doc(); msp = doc.modelspace()
    pos = [(e7, 'E7', 40, -40), (e8, 'E8', 113, -40)] + [(e1, f'E{k + 1}' if k < 6 else 'ER', x, y) for k, (x, y) in enumerate(((175, -40), (234, -40), (31, -109), (90, -109), (149, -109), (208, -109), (264, -100)))]
    for p, rot, x, y in pos:
        _dxf_peca(msp, p, ox=x, oy=y, rotulo=rot)
    msp.add_lwpolyline([(0, 0), (295, 0), (295, -140), (0, -140)], close=True, dxfattribs={'layer': 'REFERENCIA'})
    fn = os.path.join(pasta, 'compensado_6mm_espacador_do_motor.dxf'); doc.saveas(fn); arquivos.append(fn)
    # chapa de alumínio 2 mm, 300 x 300: 8 discos quentes (gabarito para imprimir 1:1; NÃO é laser)
    doc = _doc(); msp = doc.modelspace()
    msp.add_lwpolyline([(0, 0), (300, 0), (300, 300), (0, 300)], close=True, dxfattribs={'layer': 'REFERENCIA'})
    centros = [(50, 250), (150, 250), (250, 250), (50, 150), (150, 150), (250, 150), (50, 50), (150, 50)]
    for p, (cx, cy) in zip(quentes(), centros):
        _dxf_peca(msp, p, ox=cx, oy=cy, rotulo=p['id'])
    fn = os.path.join(pasta, 'gabarito_aluminio_2mm_chapa_30x30_NAO_E_LASER.dxf'); doc.saveas(fn); arquivos.append(fn)
    # aletas: G10/FR-4 2 mm, chapa de 235 x 235, 4 aletas em 2 x 2 (gabarito para imprimir 1:1; NÃO é laser)
    doc = _doc(); msp = doc.modelspace()
    msp.add_lwpolyline([(0, 0), (235, 0), (235, 235), (0, 235)], close=True, dxfattribs={'layer': 'REFERENCIA'})
    for k, (ox, oy) in enumerate(((4, 6), (121, 6), (4, 123), (121, 123))):
        msp.add_lwpolyline([(ox + x, oy + y) for x, y in T.FIN_PTS], close=True, dxfattribs={'layer': 'CORTE_EXTERNO'})
        msp.add_text(f'ALETA {k + 1} (raiz embaixo)', height=3.0, dxfattribs={'layer': 'GRAVAR'}).set_placement((ox + 70, oy + 25), align=_ALIGN_C)
    fn = os.path.join(pasta, 'gabarito_aletas_G10_2mm_chapa_235x235_NAO_E_LASER.dxf'); doc.saveas(fn); arquivos.append(fn)
    return arquivos, len(lista), ncol * passo, nrow * passo


if __name__ == '__main__':
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else 'saida/dxf'
    arqs, n, w, h = exportar(out)
    print(n, 'peças de compensado na chapa', w, 'x', h)
    for a in arqs:
        print(a)
