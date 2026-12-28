"""Balistica interna do Teiu (KNSB fino 65/35, graos BATES), regime permanente, metodo de Nakka (design1, bntest).
Pressao: Kn = P / (rho * r(P) * c*), invertida por tabela. Empuxo: F = Cf * P * At."""
import numpy as np
from math import sqrt, pi
G0 = 9.80665
RHO_ID = 1841.0                 # kg/m3, densidade ideal do KNSB
# Nakka, tabela KNSB: (Pmin, Pmax em MPa, a em mm/s, n)
BR = [(0.103, 0.807, 10.708, 0.625), (0.807, 1.50, 8.763, -0.314), (1.50, 3.79, 7.852, -0.013),
      (3.79, 7.03, 3.907, 0.535), (7.03, 10.67, 9.653, 0.064)]
_P = np.linspace(0.104, 10.6, 12000)
_R = np.select([_P <= b[1] for b in BR], [b[2] * _P ** b[3] for b in BR])


def tab_kn(rho, cs):
    kn = _P * 1e6 / (rho * _R * 1e-3 * cs)
    return np.maximum.accumulate(kn)


def areas(graos, dx=0.02):
    """graos = [(D, d, L), ...] em mm; queimam furo e duas faces. Devolve x e Ab(x)."""
    web = max((D - d) / 2 for D, d, L in graos)
    x = np.arange(0, web + dx, dx)
    A = np.zeros_like(x)
    for D, d, L in graos:
        di, Li = d + 2 * x, L - 2 * x
        A += np.where((di < D) & (Li > 0), pi * di * Li + pi / 2 * (D * D - di * di), 0)
    return x, A


def massa(graos, dens=0.95):
    return sum(pi / 4 * (D * D - d * d) * L for D, d, L in graos) * 1e-9 * RHO_ID * dens


_pr = np.linspace(1e-4, 0.55, 40000)


def cf(P, Pa, eps, k, eta):
    e = 1 / (((k + 1) / 2) ** (1 / (k - 1)) * _pr ** (1 / k) * np.sqrt((k + 1) / (k - 1) * (1 - _pr ** ((k - 1) / k))))
    pe = np.interp(-eps, -e, _pr)
    c = sqrt(2 * k * k / (k - 1) * (2 / (k + 1)) ** ((k + 1) / (k - 1)) * (1 - pe ** ((k - 1) / k)))
    return eta * c + (pe - Pa / P) * eps


def sim(graos, Dt, De, dens=0.95, cs=885.0, Pa=0.0945, eta=0.80, k=1.1361):
    At, eps, rho = pi / 4 * Dt ** 2, (De / Dt) ** 2, RHO_ID * dens
    x, A = areas(graos)
    ok = A > 0
    x, A = x[ok], A[ok]
    Kn = A / At
    P = np.interp(Kn, tab_kn(rho, cs), _P)
    r = np.interp(P, _P, _R)
    t = np.concatenate([[0], np.cumsum(np.diff(x) / ((r[1:] + r[:-1]) / 2))])
    c = cf(P, Pa, eps, k, eta) if np.isscalar(P) else np.array([cf(p, Pa, eps, k, eta) for p in P[::10]])
    c = np.interp(x, x[::10], c)
    F = c * P * At
    I, m = np.trapezoid(F, t), massa(graos, dens)
    return dict(t=t, P=P, F=F, Kn=Kn, I=I, m=m, Isp=I / m / G0, Pmax=P.max(), Pmed=np.trapezoid(P, t) / t[-1],
                Fmax=F.max(), tb=t[-1], porto=(graos[-1][1] / Dt) ** 2, G=P.max() * 1e6 * At / cs / (pi / 4 * graos[-1][1] ** 2))


def linha(n, r):
    print(f"{n:36s} m {r['m']*1000:6.1f}  Kn {r['Kn'][0]:4.0f}/{r['Kn'].max():4.0f}/{r['Kn'][-1]:4.0f}  "
          f"P {r['P'][0]:.2f}/{r['Pmax']:.2f}/{r['P'][-1]:.2f} med {r['Pmed']:.2f}  F {r['Fmax']:4.0f}  tb {r['tb']:.2f}  "
          f"I {r['I']:6.1f}  Isp {r['Isp']:5.1f}  Ap/At {r['porto']:.2f}  G {r['G']:.0f}")


if __name__ == '__main__':
    r9 = [(42.15, 19, 73)] * 4
    for eta in (0.75, 0.80, 0.85, 0.90):
        linha(f'rev. 9, eta bocal {eta}', sim(r9, 10.7, 31, eta=eta))
