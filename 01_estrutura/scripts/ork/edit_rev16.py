"""Estrutura rev. 1.6 (29/12/2026): coifa em 2 pecas (casca que sai + liberador com a base da carga util) e trava rev. 4 (servo DS3235, disco e 2 bielas).
Serve para os dois .ork atuais (o da estrutura e o de 04_simulacao). Edita so o XML. Massas e CG: coifa_impressa_3D/verificacao_*.txt e scripts/py/massas.py.
uso: python edit_rev16.py entrada.ork saida.ork"""
import re, sys, uuid, zipfile, xml.dom.minidom
X0 = 0.250                                  # boca do tubo superior: as pecas da coifa sao filhas dele, com posicao negativa
M_CASCA, X_CASCA = 0.1135, 0.1590           # casca 101,7 g + acabamento 11,8 g; CG a partir da ponta
#        nome antigo (None = peca nova)                      nome novo                                                        massa kg  x inicial   comprimento  raio
PECAS = [('Carga util 0,5 kg (modelo do usuario, dentro da coifa)', 'Carga util 0,5 kg (modelo), 4 M3 na base do liberador, x 144-211', 0.500, 0.144, 0.067, 0.023),
         ('Servo da trava (MG996R ou equivalente)', 'Servo da trava DS3235', 0.065, 0.2195, 0.0385, 0.020),
         ('Chifre duplo + 4 parafusos M2,5 das orelhas', 'Disco 25T o20 + 2 bielas + parafusos M2 e M2,5 da trava', 0.010, 0.258, 0.0095, 0.012),
         ('2 pinos de trava o4 x 20 (aco) + 2 varetas o1,5', '2 pinos de trava o4 x 20 (aco)', 0.00395, 0.260, 0.004, 0.030),
         ('Cabo do servo na coifa + conector de separacao', 'Cabo do servo na coifa + conector de separacao', 0.004, 0.2195, 0.0945, 0.020),
         (None, 'Liberador da coifa PETG-CF (espiga, guias dos pinos, base da carga util)', 0.0810, 0.2104, 0.066, 0.034),
         (None, '8 insertos M3 + 4 M3x8 escareados + 4 M3x8 (casca e carga util)', 0.0076, 0.209, 0.033, 0.030)]
ent, sai = sys.argv[1:3]
z = zipfile.ZipFile(ent); t = z.read('rocket.ork').decode('utf-8')
def troca(p, r):
    global t
    assert t.count(p) == 1, (p, t.count(p)); t = t.replace(p, r)
n = lambda v: repr(round(v, 6))
troca('Coifa inteira impressa em PETG-CF (casca 2,0 mm + espiga, peca unica) + acabamento de epoxi', 'Casca da coifa em PETG-CF 2,0 mm (sai com 4 M3) + acabamento de epoxi')
troca('<overridemass>0.15780000000000002</overridemass>', f'<overridemass>{M_CASCA}</overridemass>')
troca('<overridecg>0.1861</overridecg>', f'<overridecg>{X_CASCA}</overridecg>')
blocos = lambda: re.findall(r'[ \t]*<masscomponent>(?:(?!</masscomponent>).)*</masscomponent>\n', t, re.S)
def novo(b, nome, m, x, L, r, ident=None):
    for tag, v in (('name', nome), ('mass', n(m)), ('packedlength', n(L)), ('packedradius', n(r))):
        b, k = re.subn(rf'<{tag}>[^<]*</{tag}>', f'<{tag}>{v}</{tag}>', b); assert k == 1, tag
    b, k = re.subn(r'(<(?:axialoffset method|position type)="top">)[^<]*<', lambda q: q.group(1) + n(x - X0) + '<', b); assert k == 2
    return re.sub(r'<id>[^<]*</id>', f'<id>{ident}</id>', b) if ident else b
for ant, nome, m, x, L, r in PECAS:
    if ant is None:
        servo = [b for b in blocos() if 'Servo da trava DS3235' in b]; assert len(servo) == 1
        troca(servo[0], servo[0] + novo(servo[0], nome, m, x, L, r, uuid.uuid5(uuid.NAMESPACE_URL, 'teiu-rev1.6/' + nome)))
    else:
        b = [b for b in blocos() if f'<name>{ant}</name>' in b]; assert len(b) == 1, ant
        troca(b[0], novo(b[0], nome, m, x, L, r))
if 'Teiu - estrutura rev. 1.5 (' in t:
    troca('Teiu - estrutura rev. 1.5 (cauda impressa em PETG-CF;', 'Teiu - estrutura rev. 1.6 (coifa em 2 pecas: casca + liberador; trava rev. 4; cauda impressa em PETG-CF;')
    troca('coifa inteira impressa em PETG-CF; ', ''); troca('recuperacao rev. 2), 27/12/2026</name>', 'recuperacao rev. 4), 29/12/2026</name>')
else:
    troca('conjunto atualizado em 27/12/2026 (coifa e cauda impressas)', 'conjunto atualizado em 29/12/2026 (coifa em 2 pecas, trava rev. 4)')
    troca('Ajustes para o voo real:', 'Coifa da estrutura rev. 1.6: casca que sai com 4 M3 e liberador com a espiga, a trava rev. 4 (servo DS3235) e a base da carga útil. O peso do liberador ainda é provisório.\nAjustes para o voo real:')
    troca('<revision>27/12/2026, cauda impressa em PETG-CF</revision>', '<revision>29/12/2026, coifa em 2 peças e trava rev. 4</revision>')
assert '<flightdata' not in t and 'status="uptodate"' not in t      # rodar as simulacoes de novo ao abrir
xml.dom.minidom.parseString(t.encode('utf-8'))
with zipfile.ZipFile(sai, 'w', zipfile.ZIP_DEFLATED) as o:
    for i in z.infolist(): o.writestr(i.filename, t.encode('utf-8') if i.filename == 'rocket.ork' else z.read(i.filename))
print('ok', sai)
