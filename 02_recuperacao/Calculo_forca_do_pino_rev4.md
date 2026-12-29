# Força para puxar o pino da trava, rev. 4

Texto de apoio à folha 2 dos `Desenhos_recuperacao_mola_Teiu.pdf`. Os números saem dos scripts `mola.py`, desta pasta, e `01_estrutura/scripts/py/trava.py`.

## Resultado

| Por pino, com atrito 0,3 | Mola do projeto (162 N) | Mola mais forte aceita (195 N) |
| --- | --- | --- |
| Carga de lado no pino | 86 N (8,8 kgf) | 102 N (10,5 kgf) |
| **Força para puxar o pino reto** | **53 N (5,4 kgf)** | **63 N (6,4 kgf)** |
| Força na biela, no pior ponto do giro | 94 N (9,6 kgf) | 112 N (11,4 kgf) |
| Torque do servo, para os dois pinos | 6,0 kg·cm | 7,1 kg·cm |

O atrito de 0,3 é suposto. A seção 8 mostra como medir o valor real.

## 1. Carga de lado no pino

A mola empurra a coifa para a frente, e os 2 pinos seguram. Não é pressão: é uma força de lado, que tenta cortar o pino.

```
força da mola  = rigidez × curso = 1,471 N/mm × 110 mm = 162 N
com a inércia  = 162 + 10 = 172 N
em cada pino   = 172 / 2 = 86 N
```

## 2. Onde o pino raspa

O pino é apertado em três lugares: na parede do tubo e nas duas bordas da guia da coifa. A guia tem 13,4 mm (do raio 24,0 ao 37,4), e o tubo encosta 0,3 mm depois dela.

```
tubo                   F                  = 85,9 N
borda de fora da guia  F × (1 + 0,3/13,4) = 87,8 N
borda de dentro        F × 0,3/13,4       =  1,9 N
soma                   2,045 × F          = 175,7 N
```

## 3. Força para puxar o pino reto

```
força = atrito × soma = 0,3 × 175,7 = 52,7 N = 5,4 kgf
```

A conta da rev. 3 tinha só um contato por pino: 0,3 × 86 = 26 N. Por isso dava metade.

## 4. Força quando quem puxa é a biela

Travada, a biela faz 26,3° com o pino. Parte da força puxa o pino para dentro, e parte empurra o pino de lado, o que aumenta o atrito na guia.

```
P × cos(ang) = atrito × (F + Re + Ri)

Re = raiz( [F × (1 + 0,3/L)]² + [P × sen(ang) × a/L]² )          borda de fora
Ri = raiz( [F × 0,3/L]² + [P × sen(ang) × (1 + a/L)]² )          borda de dentro

L = 13,4 mm   comprimento da guia
a = 3,4 mm    do furo do pino até a guia (cresce com o recuo)
```

O P aparece dos dois lados, então o script acha o valor por tentativa. Conferência com o disco parado, para P = 71,6 N:

```
de lado   = 71,6 × sen 26,3° = 31,8 N
Re = 88,2 N    Ri = 39,9 N    soma = 85,9 + 88,2 + 39,9 = 214,0 N
atrito    = 0,3 × 214,0 = 64,2 N
puxando   = 71,6 × cos 26,3° = 64,2 N     confere
```

## 5. Torque do servo

O torque é a força da biela vezes o braço, somado nos dois pinos. O braço é a distância do eixo do servo até a linha da biela.

| Giro | Recuo do pino de 0° | Pino de 0°: força e braço | Pino de 180°: força e braço | Torque |
| --- | --- | --- | --- | --- |
| 0° | 0 mm | 72 N × 0 mm | 72 N × 0 mm | 0 |
| 5° | 0,05 mm | 76 N × 1,1 mm | 68 N × 1,1 mm | 1,6 kg·cm |
| 10° | 0,22 mm | 81 N × 2,2 mm | 66 N × 2,1 mm | 3,2 kg·cm |
| 15° | 0,50 mm | 88 N × 3,2 mm | 64 N × 3,0 mm | 4,9 kg·cm |
| **18°** | 0,73 mm | 94 N × 3,8 mm | 63 N × 3,6 mm | **6,0 kg·cm** |

Tabela para a carga de 172 N. Um pino sai do tubo com 0,75 mm de recuo: o de 0° aos 18° e o de 180° aos 20°.

Nesse intervalo, o pino de 180° pode segurar a carga toda sozinho. A força na biela dele sobe para uns 125 N, mas o torque fica em 4,9 kg·cm, abaixo do máximo.

## 6. Se o atrito for outro

| Atrito | Puxar reto | Biela, no pior ponto | Torque (172 a 205 N) | Folga do servo |
| --- | --- | --- | --- | --- |
| 0,10 | 1,8 kgf | 24 N | 1,6 a 2,0 kg·cm | 11,7 vezes |
| 0,15 | 2,7 kgf | 38 N | 2,6 a 3,1 kg·cm | 7,5 vezes |
| 0,20 | 3,6 kgf | 55 N | 3,6 a 4,3 kg·cm | 5,4 vezes |
| **0,30** | **5,4 kgf** | **94 N** | **6,0 a 7,1 kg·cm** | **3,2 vezes** |
| 0,40 | 7,2 kgf | 148 N | 9,0 a 10,7 kg·cm | 2,1 vezes |
| 0,50 | 9,0 kgf | 227 N | 13,1 a 15,7 kg·cm | 1,5 vez |

As colunas do meio são para 172 N. A folga usa o pior caso: carga de 205 N e a versão mais fraca do DS3235, de 23 kg·cm a 5 V.

## 7. Por que a trava antiga emperrava

Quando a biela ou a vareta puxa muito torta e a guia é curta, o atrito cresce junto com a força. A partir de um ponto, nenhum servo solta o pino. Isso acontece quando:

```
atrito × tan(ang) × (1 + 2a/L) ≥ 1
```

| Trava | Ângulo | a | L | Emperra com atrito a partir de |
| --- | --- | --- | --- | --- |
| Rev. 3, pino de 0° | 44,4° | 10,8 mm | 6,0 mm | 0,22 |
| Rev. 4, travada | 26,3° | 3,4 mm | 13,4 mm | 1,34 |

Na rev. 4 o ângulo do pino de 0° aumenta com o giro. Com atrito 0,3 ele emperraria a partir de 40°, por isso o giro para em 35°.

## 8. Como medir o atrito de verdade

1. Monte um pino, lubrificado com PTFE seco, na guia longa impressa e num pedaço do tubo com o furo ø4,2.
2. Prenda a guia e pendure 10 kgf no pedaço de tubo, puxando de lado, como a mola faz.
3. Puxe o pino reto, devagar, com uma balança de mala. Anote o valor na hora em que ele começa a andar.
4. Repita 5 vezes, e de novo depois de 1 hora no sol com a carga pendurada.

```
atrito = leitura / (2,045 × carga de lado)

exemplo: 6,1 kgf com 10 kgf de lado = 0,30
```

**Se a leitura passar de 8,2 kgf**, o atrito está acima de 0,40 e a folga do servo cai para menos de 2,1 vezes. Melhore a lubrificação ou o acabamento do pino e meça de novo antes de voar.

## O que esta conta não inclui

- O atrito é suposto, e a carga foi dividida por igual entre os 2 pinos.
- O pino foi tratado como rígido, encostando só nas bordas da guia.
- Ficaram de fora o atrito nos parafusos das bielas, sujeira no furo e o amassado que o pino pode marcar na fibra.

O ensaio que confirma tudo é o dos 20 ciclos com a mola armada.
