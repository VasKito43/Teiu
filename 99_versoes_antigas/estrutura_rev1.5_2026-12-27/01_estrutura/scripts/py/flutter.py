import math
# NACA TN 4197 (Martin 1958) na forma do Apogee Peak of Flight 291
pts=[(0,0),(65.30,90.07),(109.66,93.86),(108.87,0)]
A=0
for i in range(4):
    x1,y1=pts[i];x2,y2=pts[(i+1)%4];A+=x1*y2-x2*y1
S=abs(A)/2; span=93.86; cr=108.87; ct=109.66-65.30
AR=span**2/S; lam=ct/cr
print(f"area {S:.0f} mm2, AR {AR:.3f}, lambda {lam:.3f}")
def vf(G,t,alt=0):
    T=288.15-0.0065*alt; P=101325*(T/288.15)**5.2559; a=math.sqrt(1.4*287.05*T)
    X=1.337*AR**3*P*(lam+1)/(2*(AR+2)*(t/cr)**3)
    return a*math.sqrt(G/X)
for G,nome in ((4.0e9,'G10/FR4 industrial (G ~4 GPa)'),(2.7e9,'laminado manual de tecido 200 g/m2 (G ~2,7 GPa)')):
    for t in (2.0,2.4,2.8,3.0,3.5):
        print(f"{nome:48s} t {t:.1f} mm: Vf nivel do mar {vf(G,t):6.0f} m/s; a 300 m {vf(G,t,300):6.0f}")
