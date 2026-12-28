"""Gera Teiu-estrutura-rev1.ork a partir do Teiu-estrutura-mola.ork (recuperacao rev. 2), editando o XML.
Rev. 1 (20/12/2026): antepara da coifa 2 x 6 mm de compensado naval de virola, espiga 48, luva 156, barras M5 189 com porca
cativa, anel de empuxo 3 discos de compensado (sem parafusos), anel traseiro 2 discos de compensado + 8 de G10 + JB Weld.
Rev. 1.2 (20/12/2026): aletas de G10/FR-4 2 mm + 1 camada de ponta a ponta; discos quentes de aluminio 2 mm."""
import re, sys, os, zipfile, math
SRC = 'ork_descompactado'   # pasta com o .ork de partida descompactado (nao incluido no pacote)
x = open(f'{SRC}/rocket.ork', encoding='utf-8').read()
x = re.sub(r'<simulation status="[^"]*">', '<simulation status="notsimulated">', x)
x = re.sub(r'\s*<simulationdata>.*?</simulationdata>', '', x, flags=re.S)
x = re.sub(r'\s*<flightdata.*?</flightdata>', '', x, flags=re.S)
TAGS = ('<masscomponent>', '<parachute>', '<shockcord>', '<bulkhead>', '<tubecoupler>')
def block(name):
    i = x.index(f'<name>{name}</name>')
    s = max(x.rfind(t, 0, i) for t in TAGS)
    tag = x[s + 1:x.index('>', s)]
    e = x.index(f'</{tag}>', i) + len(f'</{tag}>')
    return s, e
def remove(name):
    global x
    s, e = block(name)
    while x[s - 1] in ' \n': s -= 1
    x = x[:s] + x[e:]
def setval(name, tag, val):
    global x
    s, e = block(name); b = x[s:e]
    b2, n = re.subn(rf'(<{tag}[^>]*>)[^<]*(</{tag}>)', rf'\g<1>{val}\g<2>', b)
    assert n >= 1, (name, tag)
    x = x[:s] + b2 + x[e:]
def setpos(name, off):
    setval(name, 'axialoffset', f'{off:.4f}'); setval(name, 'position', f'{off:.4f}')
def rename(old, new):
    global x
    assert x.count(f'<name>{old}</name>') == 1, old
    x = x.replace(f'<name>{old}</name>', f'<name>{new}</name>')
    return new
sys.path.insert(0, '../py')
import teiu as T, massas as MS
XS, XB, XI = T.X_TUBO_SUP, T.X_BANDA, T.X_TUBO_INF
m = {n: g for g, n, g_, xx, mat in [(i[0], i[1], i[2], i[3], i[4]) for i in MS.itens] for g in [g_]}
def M(prefix):
    k = [n for n in m if n.startswith(prefix)]; assert len(k) == 1, (prefix, k); return m[k[0]]

# coifa: ombro do OR = espiga dentro do tubo (250 -> 278)
assert x.count('<aftshoulderlength>0.036</aftshoulderlength>') == 1
x = x.replace('<aftshoulderlength>0.036</aftshoulderlength>', f'<aftshoulderlength>{(T.X_ESP_FIM - XS) / 1000:.3f}</aftshoulderlength>')
EN = rename('Espiga rev. 2 (curta, 56 mm): trecho colado, 4 bossas M4, nervuras do servo e bossas dos pinos (resto)',
            'Espiga rev. 1 da estrutura (48 mm): trecho colado, 4 bossas M4, nervuras do servo e bossas dos pinos (resto)')
corte = T.anel(T.ESPIGA_OD, T.ESPIGA_ID, 8.0)
ombro_or = T.anel(74.8, 74.8 - 6.0, 8.0) * 0.9539e-3
setval(EN, 'mass', f'{0.0287 - (corte * 1.27e-3 - ombro_or) / 1000:.5f}')
setval(EN, 'packedlength', f'{T.L_ESPIGA / 1000:.4f}')
AN = rename('Antepara da coifa (Al 6061-T6, 4 mm, o74.0)', 'Antepara da coifa (2 discos de compensado naval de virola 6 mm, o74.0)')
setpos(AN, (T.X_ANT_COIFA - XS) / 1000)
setval(AN, 'length', f'{T.T_ANT_COIFA / 1000:.4f}')
x = x.replace('<material type="bulk" density="2700.0" group="Custom">Aluminio 6061-T6</material>',
              '<material type="bulk" density="650.0" group="Custom">Compensado naval de virola</material>', 1)
PA = rename('4 parafusos M4x12 + 4 insertos de latao M4 (antepara da coifa)', '4 parafusos M4x20 + 4 insertos de latao M4 + cola (antepara da coifa)')
setval(PA, 'mass', f"{(M('4 parafusos M4x20') + 2.0) / 1000:.5f}")
setpos(PA, (T.X_ANT_COIFA - 6 - XS) / 1000); setval(PA, 'packedlength', '0.0180')
setpos('Grampo U M5 inox + 2 porcas autotravantes + arruelas (coifa)', (T.X_ANT_COIFA + 6 - XS) / 1000)
setval('Grampo U M5 inox + 2 porcas autotravantes + arruelas (coifa)', 'packedlength', '0.0240')
# baia de eletronica
LU = rename('Luva da baia de eletronica (PETG, o74.8 x o70.8 x 160, rec. rev. 2)', 'Luva da baia de eletronica (PETG, o74.8 x o70.8 x 156)')
setval(LU, 'length', f'{(T.X_LUVA_FIM - T.X_LUVA) / 1000:.3f}')
BA = rename('2 barras roscadas M5 + porcas borboleta + contraporcas + arruelas', '2 barras roscadas M5 x 189 + porcas borboleta + contraporcas + arruelas')
setval(BA, 'mass', f"{M('2 barras roscadas') / 1000:.5f}")
setpos(BA, (T.X_TAMPA - 16 - XB) / 1000); setval(BA, 'packedlength', '0.1890')
TR = rename('Treno (sled) PETG 105 x 58 x 2,5 + luvas', 'Treno (sled) PETG 142 x 58 x 2,5 + luvas')
setval(TR, 'mass', f"{M('Treno') / 1000:.5f}")
setpos(TR, (T.X_ELET_INI + 4 - XB) / 1000); setval(TR, 'packedlength', '0.1420')
# tubo inferior
EM = rename('Anel de empuxo / fundo da baia (celeron, 12 mm)', 'Anel de empuxo: 3 discos de compensado naval 6 mm + porcas M5 e arruelas 5x20 cativas')
setval(EM, 'mass', f"{(M('Anel de empuxo') + M('2 porcas M5')) / 1000:.5f}")
setpos(EM, (T.X_EMPUXO - XI) / 1000); setval(EM, 'packedlength', '0.0180')
remove('6 parafusos M3x8 ISO 7380 (anel de empuxo)')
AT = rename('Anel traseiro / retentor do motor (celeron)', 'Anel traseiro: 2 discos de compensado 6 mm + 8 discos de aluminio 2 mm + JB Weld')
setval(AT, 'mass', f"{M('Anel traseiro') / 1000:.5f}")
setpos(AT, (T.X_ANEL - XI) / 1000); setval(AT, 'packedlength', f'{(T.X_ANEL_FIM - T.X_ANEL) / 1000:.4f}')
PT = rename('3 parafusos M4x8 ISO 7380 (anel traseiro) + junta de papel ceramico', 'Anel traseiro: 3 M4x8 + porcas cativas, 3 M3x35 passantes + porcas, junta de papel ceramico')
setval(PT, 'mass', f"{(M('3 parafusos M4x8') + M('3 parafusos M3x35') + M('Junta')) / 1000:.5f}")
setpos(PT, (T.X_ANEL - XI) / 1000); setval(PT, 'packedlength', f'{(T.X_ANEL_FIM - T.X_ANEL) / 1000:.4f}')
x = x.replace('<name>Teiu - estrutura rev. 0 com ejecao por mola (recuperacao rev. 2, 19/12/2026)</name>',
              '<name>Teiu - estrutura rev. 1.2 (compensado naval + aletas de G10 + discos de aluminio, recuperacao rev. 2), 20/12/2026</name>')
# aletas: G10/FR-4 2 mm + 1 camada de ponta a ponta (como no .ork de origem)
x = x.replace('trilho 4 m (LASC)', 'trilho 4 m')
rename('Eletronica (estimativa): 2 altimetros, 2 baterias 9 V, 2 chaves, fios', 'Eletronica (estimativa): altimetro, baterias, chaves, fios')
rename('Reserva: comando do servo (placa + regulador 5-6 V), eletronica fora do escopo', 'Reserva: comando do servo (placa + regulador 5-6 V)')
out = sys.argv[1]
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    z.writestr('rocket.ork', x)
    for f in os.listdir(f'{SRC}/decals'):
        z.write(os.path.join(f'{SRC}/decals', f), 'decals/' + f)
print('ok', out, len(x))
