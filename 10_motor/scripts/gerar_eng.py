"""Gera as curvas de empuxo (.eng) da rev. 10. Uso: python gerar_eng.py pasta_de_saida
Partida e apagamento copiados da curva da rev. 9 (partida de 80 ms, apagamento gradual); o meio vem de balistica_knsb.py."""
import sys, os
import numpy as np
import geom10 as G
from balistica_knsb import sim
CS, ETA = 870.0, 0.8325          # calibrados para repetir a curva da rev. 9 (434 N de pico, 630 N.s)
VAZIO = 0.650                    # kg: soma das pecas (629 g) + 21 g, a mesma diferenca achada na rev. 9 entre conta e pacote
SUBIDA = [(0.003, .0547), (0.006, .1502), (0.009, .2292), (0.015, .3081), (0.028, .4672), (0.061, .9454), (0.066, .9821), (0.073, 1.0)]
CAUDA = [(0.0, 1.0), (0.023, .9775), (0.048, .9226), (0.069, .8312), (0.094, .6751), (0.147, .2448), (0.182, .0129), (0.186, 0.0)]


def curva(graos, dt, de, isp_alvo=None, cs=CS, eta=ETA):
    q = sim(graos, dt, de, cs=cs, eta=eta)
    t0, tf = SUBIDA[-1][0], q['tb'] - 0.078      # como na rev. 9: o apagamento comeca 78 ms antes do fim teorico
    F = lambda t: float(np.interp(t, q['t'], q['F']))
    p = [(t, f * F(t0)) for t, f in SUBIDA] + [(t, F(t)) for t in np.linspace(t0, tf, 8)[1:-1]] + [(tf + t, f * F(tf)) for t, f in CAUDA]
    a = np.array([(0, 0)] + p)
    I = np.trapezoid(a[:, 1], a[:, 0])
    alvo = (isp_alvo * 9.80665 * q['m']) if isp_alvo else q['I'] * 629.9 / 627.7   # mesma relacao da rev. 9
    a[:, 1] *= alvo / I
    return a[1:], alvo, q


def escreve(arq, nome, a, m, vazio, titulo, L=None):
    with open(arq, 'w', encoding='ascii', newline='\n') as f:
        f.write(f';{titulo}\n;Simulado, ainda sem queima estatica. Trocar pela curva medida.\n;Com partida de 80 ms, apagamento gradual e pressao de Campo Mourao (945 hPa).\n')
        f.write(f'{nome} 55.0 {L or round(G.L_MOTOR)} P {m:.4f} {m + vazio:.4f} Teiu\n')
        f.writelines(f'   {t:.3f} {e:.2f}\n' for t, e in a); f.write(';\n')


if __name__ == '__main__':
    out = sys.argv[1]; g = [(G.D_GR, G.D_NU, G.L_GR)] * G.N_GR
    a, I, q = curva(g, G.DT, G.D_SAI)
    escreve(os.path.join(out, 'Teiu-I360EG10.eng'), 'Teiu-I360EG10', a, q['m'], VAZIO, 'Motor KNSB Teiu I360-E rev. 10 (cano 50 x 3 x 320) - caso provavel - 26/12/2026')
    b = a.copy(); b[:, 1] *= 0.9
    escreve(os.path.join(out, 'Teiu-I360EG10-90pct.eng'), 'Teiu-I360EG10-90pct', b, q['m'], VAZIO, 'Motor KNSB Teiu I360-E rev. 10 - caso conservador: empuxo 10% menor - 26/12/2026')
    print(f'impulso {I:.1f} N.s | pico {a[:,1].max():.0f} N | fim {a[-1,0]:.3f} s | Isp {I/q["m"]/9.80665:.1f} s | {q["m"]*1000:.1f} g')
