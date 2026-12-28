"""Folha 8 (rev. 1): peças planas. Compensado naval 6 mm para o laser (com DXF) e gabaritos 1:1 dos discos de aluminio 2 mm."""
import math
import teiu as T, laser as LZ
from drawlib import Sheet, MAT, notes

f_ = lambda v, d=1: f'{v:.{d}f}'.replace('.', ',')
CL = (0, (8, 2, 1.5, 2))


def desenha(S, p, cx, cy, extra_od=(), titulo=None, txt=None):
    m = MAT[p['mat']]
    R = p['D'] / 2
    if 'contorno' in p:
        g = p['contorno']
        S.poly([(cx + x, cy + y) for x, y in g.exterior.coords], fc=m['fc'], ec=m['ec'], hatch=m['hatch'], lw=0.4, z=2)
        for it in g.interiors:
            S.poly([(cx + x, cy + y) for x, y in it.coords], fc='white', ec='k', lw=0.35, z=3)
    else:
        S.circle(cx, cy, R, fc=m['fc'], ec=m['ec'], hatch=m['hatch'], lw=0.4, z=2)
        if p.get('Di'):
            S.circle(cx, cy, p['Di'] / 2, fc='white', ec='k', lw=0.35, z=3)
    for d, lab in extra_od:   # outros diâmetros externos (gabarito do alumínio)
        S.circle(cx, cy, d / 2, fc='none', ec='k', lw=0.2, z=4)
    for f in p['furos']:
        S.circle(cx + f['x'], cy + f['y'], f['d'] / 2, fc='white', ec='k', lw=0.35, z=5)
    # letras (uma por grupo), puxadas para o centro
    vistas = set()
    for f in p['furos']:
        if not f['letra'] or f['letra'] in vistas:
            continue
        vistas.add(f['letra'])
        r = math.hypot(f['x'], f['y']); ux, uy = f['x'] / r, f['y'] / r
        k = r - f['d'] / 2 - 2.4
        S.text(cx + ux * k, cy + uy * k, f['letra'], 1.9, ha='center', va='center', weight='bold', zorder=7)
    if 'entalhe' in p:
        x, y, L = p['entalhe']
        r = math.hypot(x, y); k = r - 5.6
        S.text(cx + x / r * k, cy + y / r * k, L, 1.9, ha='center', va='center', weight='bold', zorder=7)
    if p['id'] == 'anel_P':
        for a in (45,):
            x, y = LZ.polar(T.R_PORCA_M4 + 1.8, a)
            S.text(cx + x, cy + y, 'R', 1.9, ha='center', va='center', weight='bold', zorder=7)
    S.line([cx - R - 2.5, cx + R + 2.5], [cy, cy], lw=0.2, c='0.35', ls=CL, zorder=6)
    S.line([cx, cx], [cy - R - 2.5, cy + R + 2.5], lw=0.2, c='0.35', ls=CL, zorder=6)
    S.line([cx, cx], [cy + R - 3.5, cy + R - 1.0], lw=0.6, c='#1a7f1a', zorder=7)
    S.text(cx, cy + R + 1.0, '0°', 1.6, ha='center', va='bottom')
    S.text(cx + R + 1.0, cy + 0.6, '90°', 1.4, ha='left', va='bottom')
    t = titulo or p['nome'] + (f" ({p['qtd']}x)" if p['qtd'] > 1 else '')
    S.text(cx, cy - R - 3.0, t, 1.9, ha='center', va='top', weight='bold')
    S.text(cx, cy - R - 6.2, '\n'.join(txt if txt is not None else p['txt']), 1.55, ha='center', va='top', linespacing=1.3)


def folha8(pdf, png):
    S = Sheet('Peças planas', 'Compensado 6 mm (laser, DXF) e gabaritos do alumínio', 8, 9, '1:1')
    S.text(15, 287, 'FOGUETE TEIÚ - PEÇAS PLANAS: CORTE A LASER E GABARITOS', 4.0, weight='bold', va='top')
    P = {p['id']: p for p in LZ.pecas()}
    S.text(15, 276.5, 'COMPENSADO NAVAL DE VIROLA 6 mm: CORTE A LASER (1:1, peças vistas de trás; 0° em cima, 90° à direita)', 2.4, weight='bold')
    xs = (52, 130, 208, 286, 364)
    y1, y2 = 231, 126
    for cx, k in zip(xs, ('antepara', 'tampa_cima', 'tampa_baixo', 'empuxo_A', 'empuxo_B')):
        desenha(S, P[k], cx, y1)
    S.text(15, 170.5, 'COMPENSADO (continuação; o espaçador do motor está na folha 9)', 2.4, weight='bold')
    for cx, k in zip(xs[:3], ('empuxo_C', 'anel_P', 'teste')):
        desenha(S, P[k], cx, y2)
    # alumínio: gabaritos
    S.text(246, 170.5, 'ALUMÍNIO 2 mm: GABARITO 1:1 (NÃO VAI NO LASER)', 2.4, weight='bold')
    g = LZ.quentes()
    desenha(S, g[0], xs[3], y2, extra_od=[(q['D'], q['id']) for q in g[1:6]], titulo='Q1 a Q6 (furo ø56)',
            txt=['ø ext.: ' + ', '.join(f"{q['id']} {f_(q['D'], 2)}" for q in g[:3]),
                 ', '.join(f"{q['id']} {f_(q['D'], 2)}" for q in g[3:6]) + ' (linhas finas)',
                 'M 3x ø3,4 r 32 (0°, 120°, 240°)'])
    desenha(S, g[6], xs[4], y2, extra_od=[(g[7]['D'], g[7]['id'])], titulo='Q7 e Q8 (lábio, furo ø42)',
            txt=[f"ø ext.: Q7 {f_(g[6]['D'], 2)}, Q8 {f_(g[7]['D'], 2)}", 'M 3x ø3,4 r 32', 'cortar na linha do seu ø'])
    # ---------------- notas ----------------
    notes(S, 15, 70, 'Corte a laser (compensado)', [
        'DXF em estrutura/rev1/dxf/: um arquivo por peça (pecas/) e a chapa toda\n(compensado_6mm_todas_as_pecas.dxf: as 10 peças em 328 x 246 mm).\nCamadas: CORTE_INTERNO (vermelho, primeiro), CORTE_EXTERNO (azul, por último),\nGRAVAR (verde, opcional: marca de 0° e nome na face de trás).',
        'Cortar primeiro o DISCO DE TESTE: tem que deslizar no tubo sem folga. Se apertar ou\nsobrar, corrigir o diâmetro de todos os discos na mesma medida (offset no software).',
        'Desenho no tamanho final: compensar o kerf (~0,1 mm por lado) no software do laser.',
        'Cola fenólica do naval: em 6 mm pode precisar de 2 passes. Se não cortar, imprimir esta\nfolha a 100% e usar como gabarito na tico-tico + furadeira. Lixar o carvão das bordas\nque vão ser coladas; selar furos e bordas com epóxi.',
        'Antepara (G a 300°) e tampa (D a 315°) têm lado certo: face gravada "TRAS" para trás.',
    ], h=1.6, lh=2.65)
    notes(S, 15, 33.0, 'Alumínio (anel traseiro)', [], h=1.6)
    S.text(15, 28.5, 'O laser de CO2 não corta alumínio. Imprimir esta folha a 100% (conferir a barra de 100 mm), colar o gabarito na chapa\n'
                     'de 30 x 30 cm, furar os 3 ø3,4 e o centro; furo grande com serra-copo menor + lima/lixa ou tico-tico com lâmina\n'
                     'de metal; ø ext. com 0,5 de sobra e lixar até a linha. Rebarbar as bordas. Óculos e luvas.', 1.55, va='top', linespacing=1.3)
    S.text(345, 69.5, 'ATENÇÃO: Q1 a Q8 MUDARAM NA REV. 1.5\n'
                      'O ø externo tem 1,2 mm a menos que antes.\n'
                      'NÃO CORTAR PELA MEDIDA ANTIGA.\n\n'
                      'Disco já cortado pela rev. 1.4: lixar\n'
                      '0,6 mm no raio, até a linha nova.', 1.75, va='top', linespacing=1.4, color='#b00000', weight='bold')
    # tabela de arquivos
    curto = dict(antepara='Antepara da coifa', tampa_cima='Tampa: disco de cima', tampa_baixo='Tampa: disco de baixo', empuxo_A='Anel de empuxo: A',
                 empuxo_B='Anel de empuxo: B', empuxo_C='Anel de empuxo: C', anel_P='Anel traseiro: P1 e P2', teste='Disco de teste (cortar antes)')
    rows = [(curto[p['id']], p['arq'] + '.dxf', str(p['qtd'])) for p in LZ.compensado()]
    S.text(232, 70.5, 'ARQUIVOS DXF (pasta dxf/pecas/)', 2.0, weight='bold')
    S.table(232, 68.5, [('peça', 56), ('arquivo', 44), ('qtd', 9)], rows, h=1.45, row_h=2.55)
    # barra de escala (100 mm) para conferir a impressão
    x0, yb = 305, 280.5
    for k in range(10):
        S.rect(x0 + 10 * k, yb, x0 + 10 * (k + 1), yb + 1.4, fc='k' if k % 2 == 0 else 'white', ec='k', lw=0.3)
    for k in (0, 50, 100):
        S.text(x0 + k, yb - 0.8, f'{k}', 1.4, ha='center', va='top')
    S.text(x0 + 50, yb + 2.2, 'conferir a impressão: 100 mm', 1.5, ha='center', va='bottom')
    S.save(pdf, png)


if __name__ == '__main__':
    from matplotlib.backends.backend_pdf import PdfPages
    with PdfPages('saida/f8.pdf') as pdf:
        folha8(pdf, 'saida/f8.png')
    print('ok')
