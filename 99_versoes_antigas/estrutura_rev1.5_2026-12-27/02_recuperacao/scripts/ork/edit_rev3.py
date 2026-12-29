"""Recuperacao rev. 3 (20/12/2026): parte do Teiu-estrutura-rev1.1.ork (thread da estrutura) e troca so a mola e o assento."""
import sys, zipfile, re, json
sys.path.insert(0, '../py')
import mola as M
src, out = sys.argv[1], sys.argv[2]
zin = zipfile.ZipFile(src)
x = zin.read('rocket.ork').decode()
def setmass(name_old, g, name_new=None):
    global x
    pat = re.compile(r'(<masscomponent>\s*<name>)' + re.escape(name_old) + r'(</name>.*?<mass>)([0-9.eE-]+)(</mass>)', re.S)
    assert len(pat.findall(x)) == 1, name_old
    x = pat.sub(lambda m: m.group(1) + (name_new or name_old) + m.group(2) + f'{g / 1000:.5f}' + m.group(4), x)
setmass('Mola de compressao o63,5 x 140 (arame 3,5)', M.M_MOLA, 'Mola de compressao o62 x 150 (65Mn, arame 3,5, 7 espiras; comprada, rec. rev. 3)')
setmass('Assento da mola PETG + 3 parafusos', M.M_ASSENTO, 'Assento da mola PETG + 3 parafusos 3,5 x 10')
m = re.search(r'<rocket>\s*<name>(.*?)</name>', x); print('nome:', m.group(1))
x = x.replace('<name>' + m.group(1) + '</name>', '<name>' + m.group(1) + ' + recuperacao rev. 3 (mola comprada o62 x 150, 20/12/2026)</name>', 1)
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    for n in zin.namelist():
        z.writestr(n, x if n == 'rocket.ork' else zin.read(n))
print('ok', out, round(M.M_MOLA, 1), round(M.M_ASSENTO, 1))
