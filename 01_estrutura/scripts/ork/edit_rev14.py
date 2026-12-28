"""Estrutura rev. 1.3 -> rev. 1.4: motor I360-E rev. 10, espacador e anel de centragem. Edita so o XML do .ork (OpenRocket 24.12).
uso: python edit_rev14.py Teiu-estrutura-rev1.3.ork Teiu-estrutura-rev1.4.ork"""
import re, sys, zipfile, xml.dom.minidom
ent, sai = sys.argv[1:3]
z = zipfile.ZipFile(ent); t = z.read('rocket.ork').decode('utf-8')
def troca(p, r, n, rx=False):
    global t
    t, k = re.subn(p, r, t) if rx else (t.replace(p, r), t.count(p))
    assert k == n, (p, k)
def motor(m):                 # as configuracoes com motor 10% mais fraco usam a curva -90pct
    b = m.group(0); fraco = '4cd59f49-5f44-440c-9665-a617df932829' in b or '3e2b8c1d4e02' in b
    b = re.sub(r'\s*<digest>.*?</digest>', '', b)
    b = b.replace('<designation>Teiu-I420EG9</designation>', f"<designation>Teiu-I360EG10{'-90pct' if fraco else ''}</designation>")
    return b.replace('<length>0.411</length>', '<length>0.367</length>')
t, k = re.subn(r'<motor configid=.*?</motor>', motor, t, flags=re.S); assert k == 4
assert t.count('Teiu-I360EG10-90pct') == 2 and 'I420' not in t
troca('Teiu - estrutura rev. 1.3 (coifa inteira', 'Teiu - estrutura rev. 1.4 (motor I360-E rev. 10 com espacador e anel de centragem; coifa inteira', 1)
troca('recuperacao rev. 2), 24/12/2026</name>', 'recuperacao rev. 2), 26/12/2026</name>', 1)
b = re.search(r'<masscomponent>\s*<name>Anel de empuxo: 3 discos.*?</masscomponent>', t, re.S).group(0)
def peca(nome, id_, x, L, r, m):   # x, L e r em metros, x a partir da boca da frente do tubo inferior (x 710)
    e = re.sub(r'<name>.*?</name>', f'<name>{nome}</name>', b); e = re.sub(r'<id>.*?</id>', f'<id>{id_}</id>', e)
    e = re.sub(r'(<axialoffset method="top">).*?(</axialoffset>)', rf'\g<1>{x}\2', e); e = re.sub(r'(<position type="top">).*?(</position>)', rf'\g<1>{x}\2', e)
    e = re.sub(r'<packedlength>.*?</packedlength>', f'<packedlength>{L}</packedlength>', e); e = re.sub(r'<packedradius>.*?</packedradius>', f'<packedradius>{r}</packedradius>', e)
    return re.sub(r'<mass>.*?</mass>', f'<mass>{m}</mass>', e)
novo = [peca('Espacador do motor: 8 aneis de compensado naval 6 mm (E1 a E8)', '5d0c1b1e-6a0a-4c5f-9a43-0e1043260014', 0.0615, 0.049, 0.0374, 0.0322),
        peca('Anel de centragem de aluminio o55 x o50,2 x 8, sobre o cano do motor', '5d0c1b1e-6a0a-4c5f-9a43-0e1043260015', 0.417, 0.008, 0.0275, 0.0086)]
t = t.replace(b, b + ''.join('\n\n              ' + e for e in novo))
troca('<simulation status="uptodate">', '<simulation status="outdated">', 6)
troca(r'(?s)\s*<flightdata .*?</flightdata>', '', 6, True)
xml.dom.minidom.parseString(t.encode('utf-8'))
with zipfile.ZipFile(sai, 'w', zipfile.ZIP_DEFLATED) as o:
    for i in z.infolist(): o.writestr(i.filename, t.encode('utf-8') if i.filename == 'rocket.ork' else z.read(i.filename))
print('ok', sai)
