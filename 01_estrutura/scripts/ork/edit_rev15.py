"""Estrutura rev. 1.5: cauda impressa em PETG-CF (parede 1,2) no lugar da casca de fibra, e anel traseiro com os discos Q1-Q8 menores.
Serve para os dois .ork atuais (o da estrutura e o de 04_simulacao). Edita so o XML (OpenRocket 24.12). Massas de scripts/py/massas.py.
uso: python edit_rev15.py entrada.ork saida.ork"""
import re, sys, zipfile, xml.dom.minidom
M_CASCA, X_CG = 0.01661, 0.0240        # kg; CG a 24,0 mm da frente da cauda
M_ANEL_ANTES, M_ANEL = '0.11087', '0.10489'
ent, sai = sys.argv[1:3]
z = zipfile.ZipFile(ent); t = z.read('rocket.ork').decode('utf-8')
def troca(p, r, n=1):
    global t
    k = t.count(p); assert k == n, (p, k); t = t.replace(p, r)
a = t.index('<transition>'); b = t.index('</transition>'); assert t.count('<transition>') == 1
c = t[a:b]
for p, r in (('Cauda (casca de fibra de vidro 3 camadas, sem o molde)', 'Cauda impressa em PETG-CF (3 perimetros, 1,2 mm), descartavel, colada com silicone'),
             ('<material type="bulk" density="2144.9" group="Custom">Fibra de vidro + epoxi</material>', '<material type="bulk" density="1270.0" group="Custom">PETG-CF</material>'),
             ('<thickness>7.0E-4</thickness>', '<thickness>0.0012</thickness>'),
             ('            <finish>', f'            <overridemass>{M_CASCA}</overridemass>\n            <overridesubcomponentsmass>false</overridesubcomponentsmass>\n'
                                      f'            <overridecg>{X_CG}</overridecg>\n            <overridesubcomponentscg>false</overridesubcomponentscg>\n            <finish>')):
    assert c.count(p) == 1, p; c = c.replace(p, r)
t = t[:a] + c + t[b:]
m = re.search(r'<masscomponent>\s*<name>Anel traseiro: 2 discos de compensado(?:(?!</masscomponent>).)*</masscomponent>', t, re.S).group(0)
assert m.count(f'<mass>{M_ANEL_ANTES}</mass>') == 1; troca(m, m.replace(M_ANEL_ANTES, M_ANEL))
if 'Teiu - estrutura rev. 1.4 (' in t:
    troca('Teiu - estrutura rev. 1.4 (motor I360-E', 'Teiu - estrutura rev. 1.5 (cauda impressa em PETG-CF; motor I360-E'); troca('recuperacao rev. 2), 26/12/2026</name>', 'recuperacao rev. 2), 27/12/2026</name>')
else:
    troca('conjunto atualizado em 24/12/2026 (coifa inteira impressa)', 'conjunto atualizado em 27/12/2026 (coifa e cauda impressas)')
    troca('<name>Tei\ufffd\ufffd - conjunto', '<name>Teiú - conjunto')      # o acento do nome tinha se perdido
    troca('Ajustes para o voo real:', 'Cauda da estrutura rev. 1.5: impressa em PETG-CF, 1,2 mm, uma por lançamento, com os discos de alumínio menores.\nAjustes para o voo real:')
    troca('<revision>26/12/2026, motor rev. 10</revision>', '<revision>27/12/2026, cauda impressa em PETG-CF</revision>')
assert '<flightdata' not in t and 'status="uptodate"' not in t      # as simulacoes ja estavam marcadas para rodar de novo
xml.dom.minidom.parseString(t.encode('utf-8'))
with zipfile.ZipFile(sai, 'w', zipfile.ZIP_DEFLATED) as o:
    for i in z.infolist(): o.writestr(i.filename, t.encode('utf-8') if i.filename == 'rocket.ork' else z.read(i.filename))
print('ok', sai)
