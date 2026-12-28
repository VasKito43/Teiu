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

Margens calculadas com PETG comum, que é mais fraco que o PETG-CF usado. São da espiga antiga, colada na coifa com fibra. As contas da coifa inteira estão em `Estrutura_rev1.4.md`:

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

O flange da tubeira fica entre 180 e 190 °C depois da queima, pela simulação térmica. Por isso os discos perto dele são de alumínio, colados com JB Weld, que aguenta uns 260 °C. O motor só encosta no anel pela junta cerâmica. Mesmo assim, o anel continua esquentando depois que o motor apaga. Numa conta simples, a cola da cauda passa por uns 35 °C no apogeu, 70 °C no pouso e 100 °C uns 10 minutos depois (entre 65 e 130 °C). É preciso medir na queima estática.

## Dá para fazer a cauda em PETG com isolante por dentro?

Não é recomendado. O isolante resolve o calor que vem pelo ar, mas a cauda é colada no anel de alumínio, e o calor chega por ele. O PETG-CF amolece perto de 74 °C e chegaria mole ao pouso. A decisão foi manter a fibra. A alternativa sem fibra seria imprimir em náilon com carbono (PA-CF), com os discos de alumínio um pouco menores.

## Por que a coifa não leva mais fibra?

Na velocidade em que o Teiú voa, a fibra ajuda pouco na coifa. Com parede de 2 mm em PETG-CF, some uma laminação e uma colagem, por uns 30 g e 10 m de apogeu. O risco que sobra é rachar entre camadas ao cair em chão duro.

## Por que não parafuso de cabeça chata rente ao tubo?

O ganho é menor que 10 m de apogeu. A parede do tubo tem 0,95 mm, menos que a altura da cabeça, então o escareado cortaria a parede toda. Para a versão da LASC, dá para somar 2 camadas de fibra só nas linhas de parafuso.

## A guia em gota não seria melhor?

No cálculo, sem vento e com trilho de 4 m: sem guia, 1.105 m; com botões redondos, 1.090 m; com gotas, 1.098 m. A equipe preferiu manter o botão redondo.

## Quais parafusos vão em cada lugar?

| Onde | Parafuso | Qtd |
| --- | --- | --- |
| Antepara da coifa | M4×20 abaulado | 4 |
| Tubo superior na luva, x 665 | M4×6 abaulado | 4 (3 se o botão D5 ocupar um) |
| Anel traseiro no tubo, x 1122 | M4×8 abaulado, porca cativa | 3 |
| Pilha de discos quentes | M3×35, r 32, a 0°, 120° e 240° | 3 |
| Botões de trilho D5 | M4×20 cabeça chata | 2 |
| Assento da mola | 3,5 × 10 para madeira | 3 |
| Barras da baia | rosca M5 × 189 | 2 |
| Grampos U | M5 com porca autotravante | 2 |

No anel traseiro, M4×10 encosta no furo do motor. No assento da mola, parafuso de 16 mm atravessa e sai pela borda.
