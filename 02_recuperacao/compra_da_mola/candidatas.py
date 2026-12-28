import math
PI=math.pi; MU=0.73  # kg, massa reduzida coifa+pacote x corpo
def kw(D,d):
    C=D/d; return (4*C-1)/(4*C-4)+0.615/C
cands=[
 # nome, d, De, L0, k N/mm, Ls(min), G(MPa) p/ conferencia, nota
 ('Projeto rev.2 (A228)',3.5,63.5,140,1.60,22.1),
 ('Gutekunst D-313B',3.6,60,122,2.725,25.7),
 ('Gutekunst VD-313B inox',3.6,60,122,2.341,25.7),
 ('Gutekunst D-289',3.2,55,117,2.196,23.12),
 ('Lee LP 148ZG 06S316',3.76,60.33,127,1.489,35.31),
 ('Lee LP 135ZG 06S316',3.43,60.33,127,1.126,30.0),
]
for n,d,De,L0,k,Ls in cands:
    D=De-d; Di=De-2*d
    for La in (40,45,50):
        if La<=Ls+3: continue
        s=L0-La; F=k*s; E=0.5*k*s*s/1000; v=math.sqrt(2*E/MU)
        tau=kw(D,d)*8*F*D/(PI*d**3)
        print(f'{n:26s} Di {Di:5.1f} L0 {L0:5.0f} armada {La:3.0f}: curso {s:5.1f} F {F:5.0f} N  E {E:4.1f} J  v {v:3.1f} m/s  tau {tau:4.0f} MPa')
# AliExpress 3,5 x 60 x 150: passo desconhecido
d,De=3.5,60; D=De-d
for p in (12,15,20,25):
    for L0 in (150,200):
        na=(L0-2*d)/p; k=79300*d**4/(8*D**3*na); Ls=(na+2)*d
        La=max(45,Ls+5); s=L0-La; F=k*s; E=0.5*k*s*s/1000
        print(f'Ali 3,5x60x{L0} passo {p:2d}: n {na:4.1f} k {k:4.2f} Ls {Ls:4.0f} armada {La:3.0f} F {F:4.0f} N E {E:4.1f} J')
