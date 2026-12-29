# Estrutura: comparações e perguntas que já foram respondidas

## Qual material usar nas aletas?

O risco das aletas é o flutter, a vibração que as arranca em alta velocidade. A margem é a velocidade de flutter dividida pela velocidade máxima do foguete, de 163 m/s.

| Material | Margem | Observação |
| --- | --- | --- |
| G10/FR-4 de 2 mm com 1 camada de ponta a ponta | 1,8 | **Escolhido** |
| Alumínio 5052 | 3,4 a 3,7 | 77 g a mais, bem na traseira |
| Carbono de 2 mm, fios a 45° | 3,1 | caro |
| Carbono de 2 mm, fios a 0° | 1,8 | igual ao G10 e mais caro |
| Carbono de 1,5 mm | 2,0 | só se for a 45° |
| Carbono de 1 mm | não passa | - |
| Policarbonato de 3 mm | 1,15 | pouca margem |

São estimativas pela fórmula do NACA TN 4197.

## Vale fazer o tubo de carbono?

Não para este foguete. Custa uns R$ 325 a mais e bloqueia rádio, o que atrapalha qualquer transmissor dentro dele. A fibra de vidro deixa o sinal passar.

## A impressão aguenta?

Margens calculadas com PETG comum, que é mais fraco que o PETG-CF usado. São da espiga antiga, colada na coifa com fibra. As contas da coifa em 2 peças estão em `Estrutura_rev1.6.md`:

| Ponto | Margem |
| --- | --- |
| Insertos da espiga | 4,4 vezes |
| Parede da espiga | 14 vezes |
| Flange | 11 vezes |
| Luva da baia | 6 vezes ou mais |

O cuidado maior é o calor. O PETG-CF amolece perto de 74 °C. Não deixe o foguete no sol nem fechado no carro, ainda mais com a ponta preta da pintura atual.

## Quem segura o motor?

Na subida, o motor empurra o anel de empuxo, que está colado no tubo. O colar de trás só trabalha quando o motor tende a escapar para trás.

## O calor do motor chega na estrutura?

O flange da tubeira fica entre 180 e 190 °C depois da queima, pela simulação térmica. Por isso os discos perto dele são de alumínio, colados com JB Weld, que aguenta uns 260 °C. O motor só encosta no anel pela junta cerâmica. Mesmo assim, o anel continua esquentando depois que o motor apaga. Numa conta simples, a colagem da cauda passa por uns 35 °C no apogeu, 70 °C no pouso e 100 °C uns 10 minutos depois (entre 65 e 130 °C). Ninguém mediu ainda: façam a queima estática com uma cauda montada.

## Dá para fazer a cauda em PETG com isolante por dentro?

Dá, desde que ela seja trocada a cada voo. É o que a rev. 1.5 faz, desde 27/12/2026.

O isolante resolve o calor que vem pelo ar, mas a cauda é colada no anel de alumínio, e o calor também chega por ele. O PETG-CF amolece perto de 70 °C, e a estimativa é de uns 70 °C no pouso. Ou seja, ela voa firme e pode deformar depois, já no chão. Para uma peça que voa muitas vezes, isso não serviria. Para uma descartável de 16,6 g, serve.

Para a troca ser fácil, a casca vai colada com silicone de alta temperatura, e não com JB Weld. O anel de alumínio é reaproveitado, com os discos 1,2 mm menores no diâmetro. **Não cortem os discos pela medida antiga.**

## Quantas caudas levar para o lançamento?

Uma montada e ao menos uma reserva. O silicone e o forro pedem 24 horas cada um, então a reserva solta só serve para o dia seguinte. Para trocar no mesmo dia, levem um segundo anel já montado, com cauda e forro.

## Por que a coifa não leva mais fibra?

Na velocidade em que o Teiú voa, a fibra ajuda pouco na coifa. Com parede de 2 mm em PETG-CF, some uma laminação e uma colagem, por uns 30 g e 10 m de apogeu. O risco que sobra é rachar entre camadas ao cair em chão duro.

## Por que a coifa tem 2 peças?

Para pôr e tirar a carga útil com o servo montado. Na peça única, a carga entrava por trás, antes do servo, e para mexer nela era preciso desmontar a trava. Agora a casca sai com 4 parafusos M3, e a carga fica presa no liberador. Somando as duas peças, os parafusos e a trava nova, são 59 g a mais e uns 20 m a menos de apogeu.

## Por que não parafuso de cabeça chata rente ao tubo?

O ganho é menor que 10 m de apogeu. A parede do tubo tem 0,95 mm, menos que a altura da cabeça, então o escareado cortaria a parede toda. Para a versão da LASC, dá para somar 2 camadas de fibra só nas linhas de parafuso.

## A guia em gota não seria melhor?

No cálculo, sem vento e com trilho de 4 m: sem guia, 1.105 m; com botões redondos, 1.090 m; com gotas, 1.098 m. A equipe preferiu manter o botão redondo.

## Quais parafusos vão em cada lugar?

| Onde | Parafuso | Qtd |
| --- | --- | --- |
| Casca no liberador, x 240 | M3×8 escareado, em inserto M3 | 4 |
| Carga útil no liberador | M3×8, em inserto M3 | 4 |
| Antepara no liberador | M4×20 abaulado | 4 |
| Orelhas do servo | M2,5×10 | 4 |
| Bielas no disco do servo | M2×5, aço 12.9 | 2 |
| Bielas nos pinos | M2×10, aço 12.9, com porca autotravante | 2 |
| Tubo superior na luva, x 665 | M4×6 abaulado | 4 (3 se o botão D5 ocupar um) |
| Anel traseiro no tubo, x 1122 | M4×8 abaulado, porca cativa | 3 |
| Pilha de discos quentes | M3×35, r 32, a 0°, 120° e 240°; o forro da cauda tem recorte em cada cabeça | 3 |
| Botões de trilho D5 | M4×20 cabeça chata | 2 |
| Assento da mola | 3,5 × 10 para madeira | 3 |
| Barras da baia | rosca M5 × 189 | 2 |
| Grampos U | M5 com porca autotravante | 2 |

No anel traseiro, M4×10 encosta no furo do motor. No assento da mola, parafuso de 16 mm atravessa e sai pela borda.
