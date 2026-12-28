# Histórico de decisões do Teiú

Resumo das conversas, em ordem de data. A coluna da direita diz o motivo, que é o que mais se perde com o tempo.

## Dezembro de 2026

| Data | Decisão | Por quê |
| --- | --- | --- |
| 13/12 | Paraquedas em cruz de 2,10 m, com cordão de náilon de 4 m | É o mais fácil de costurar (duas tiras retas), quase não balança e tem o menor tranco de abertura entre os de tecido inteiro |
| 15/12 | Levantadas as permissões para o voo de teste | Ver `07_permissoes_voo_de_teste` |
| 16/12 | Tubos só de fibra de vidro | O PVC entra apenas como molde e sai depois |
| 16/12 | Foguete em dois tubos | Fica modular: dá para trocar o motor e abrir a eletrônica sem mexer no resto |
| 16/12 | Eletrônica entre a recuperação e o motor | Deixa a coifa livre para a carga útil |
| 16/12 | Coifa impressa com 1 camada de fibra | Forma fácil de imprimir, e a fibra dá resistência. Se a fibra não assentar na ponta, a ponta é feita de durepoxi |
| 16/12 | Cauda de fibra sobre molde impresso, com forro térmico | O plástico não aguenta o calor perto da tubeira |
| 17/12 | Peças que voam em PETG-CF | Mais forte que o PETG comum (59/38 contra 34/23 MPa) e amolece mais tarde (74 °C contra 69 °C) |
| 17/12 | PLA-CF só para moldes e gabaritos | Amolece cedo demais para voar no sol |
| 17/12 | Recuperação passa a ser por mola e trava de servo | Dispensa carga de ejeção, que é produto controlado |
| 19/12 | Este Teiú é o modelo de teste; o da LASC é o do ano que vem | Dá para errar barato e deixar os localizadores para depois |
| 19/12 | Coifa sempre amarrada ao cordão | Nada cai solto |
| 19/12 | Servo na base da coifa e baia 40 mm mais à frente | Aumenta o espaço da eletrônica de 114 para cerca de 150 mm |
| 19/12 | Sai o celeron, entra compensado naval de virola de 6 mm | A equipe não tem torno, e compensado corta no laser |
| 20/12 | Mola comprada pronta, ø62 × 150 | A equipe pediu para não depender de fabricar mola |
| 20/12 | Aletas de G10/FR-4 de 2 mm | Ver a comparação de materiais em `01_estrutura` |
| 20/12 | Discos quentes do anel traseiro em alumínio de 2 mm | Aguentam o calor da tubeira e se cortam à mão com gabarito |
| 21/12 | Parafusos de cabeça abaulada mantidos | Cabeça chata rente renderia menos de 10 m de apogeu, e a parede de 0,95 mm é mais fina que a cabeça. Para a LASC, dá para somar 2 camadas de fibra nas linhas de parafuso |
| 21/12 | Um paraquedas só, no apogeu, sem drogue | Mais simples. A LASC permite evento único para alvo de até 1.500 m |
| 22/12 | Base de lançamento desenhada nas duas versões | Trilho inteiro de 4 m e emendado de 2 × 2 m, porque o transporte ainda não está definido |
| 22/12 | Voo de teste a 85° | É o único ângulo que cumpre a LASC (75° a 85°) e a AEB (até 5° da vertical) |
| 24/12 | Guia de trilho em forma de gota recusada | O ganho era de uns 8 m. O botão redondo foi mantido |
| 24/12 | Botão de trilho em uma peça só (D5) | Fica mais firme que os modelos com bucha e arruela |
| 24/12 | `.ork` refeito com hipóteses de voo real | O apogeu provável caiu de 1.090 para 1.016 m |
| 24/12 | Coifa inteira impressa em 3D, sem fibra | Casca e espiga numa peça só, de PETG-CF com 2 mm, e acabamento por fora. Menos uma laminação e uma colagem, por uns 30 g e 10 m de apogeu |
| 24/12 | Cauda continua em fibra | O isolante segura o calor do ar, mas a cauda é colada no anel de alumínio, que pode chegar a uns 100 °C depois do voo (estimativa). O PETG-CF amolece perto de 70 °C |
| 25/12 | Lagarto inteiro agarrado no foguete recusado (5 versões) | A equipe achou desproporcional e pediu cinco pinturas bem diferentes |
| 25/12 | Pintura Couro + Bote | Mistura de duas das cinco opções: a pele do teiú de uma e a cabeça e as logos da outra |
| 25/12 | Sem logo nas aletas | Pedido da equipe. O emblema ficou só na faixa branca |
| 26/12 | Passo a passo da carenagem em três partes | Tubos, aletas e cauda, do preparo do molde ao acabamento |
| 26/12 | Cura com calor na casca da cauda (recomendação) | O epóxi curado no ambiente amolece entre uns 40 e 60 °C, e a cola da cauda pode passar disso depois do voo. Deixou de valer em 27/12 |
| 26/12 | Estrutura rev. 1.4 | Entram o espaçador do motor e o anel de centragem, para receber o motor rev. 10 |
| 27/12 | Cauda impressa em PETG-CF, descartável, uma por lançamento | Ela era de fibra porque o anel de alumínio continua esquentando depois do voo: uns 35 °C no apogeu, 70 °C no pouso e pico de 100 °C uns 10 min depois (estimativa). O PETG-CF amolece perto de 70 °C. Como a peça é trocada a cada voo, pode deformar depois do pouso |
| 27/12 | Cauda colada com silicone de alta temperatura, e não com JB Weld | A casca e o silicone saem com estilete, e o anel é reaproveitado |
| 27/12 | Discos de alumínio Q1 a Q8 com 1,2 mm a menos no diâmetro | A parede da casca passou de 0,7 para 1,2 mm e a folga da cola, de 0,05 para 0,15 mm de cada lado. O perfil por fora não muda |
| 27/12 | Forro da cauda com 3 recortes | Com a parede nova, ele encostaria na cabeça dos 3 parafusos M3 |

## Revisões da estrutura

| Rev. | Data | O que mudou | Massa sem motor | Apogeu nominal |
| --- | --- | --- | --- | --- |
| 0 | 16/12 | Primeira versão, com celeron e recuperação antiga | 2,15 kg | 1.178 m |
| 1 | 20/12 | Compensado no laser, mola, 8 discos quentes de G10 | 2,33 kg | 1.103 m |
| 1.1 | 20/12 | Aletas de placa pronta de fibra com poliéster | 2,38 kg | 1.081 m |
| 1.2 | 20/12 | Aletas de G10/FR-4 e discos quentes de alumínio | 2,36 kg | 1.090 m |
| 1.3 | 24/12 | Coifa inteira impressa em PETG-CF, sem fibra | 2,39 kg | 1.078 m |
| 1.4 | 26/12 | Espaçador e anel de centragem, para o motor rev. 10 | 2,43 kg | 1.045 m |
| 1.5 | 27/12 | Cauda impressa em PETG-CF, descartável, e discos quentes 1,2 mm menores | 2,43 kg | 1.048 m |

As rev. 1.4 e 1.5 foram simuladas no OpenRocket 23.09 com a curva do motor rev. 10. As anteriores usavam a curva antiga, então não dá para comparar direto. A rev. 1.5 é 6 g mais leve que a 1.4.

## Revisões da recuperação

| Rev. | Data | O que mudou |
| --- | --- | --- |
| 0 | 13/12 | Carga de ejeção e pinos que cisalham. Fora deste pacote |
| 1 | 17/12 | Mola armada e trava por servo |
| 2 | 19/12 | Servo na base da coifa, baia 40 mm à frente, coifa amarrada |
| 3 | 20/12 | Mola comprada ø62 × 150 e geometria da estrutura nova |

## Botão de trilho

| Detalhe | Ideia | Resultado |
| --- | --- | --- |
| D1 | Parafusos de cabeça chata rentes ao tubo | Descartado: pouco ganho e parede fina |
| D2 | Guia em gota | Recusada em 24/12 |
| D3 | Botão redondo em 2 peças | Justo demais no canal |
| D4 | Impresso e metal, com várias peças | Trocado por uma peça só |
| D5 | Uma peça só, em PETG-CF ou metal torneado | **Proposta atual** |

## Pintura

| Versão | Ideia | Resultado |
| --- | --- | --- |
| v1 | Todo laranja, com um teiú branco visto de cima | Trocada: cauda e aletas pretas e teiú de boca aberta |
| v2 | Teiú de corpo inteiro, de perfil | Trocada: rabo enrolado e corpo maior |
| v3 | Rabo em espiral, dando mais de duas voltas | Recusada: parecia uma cobra |
| v4 | Agarrado com as quatro patas, uma volta de rabo | Recusada: desproporcional |
| v5 | Mesma pose, com a cabeça menor | Recusada |
| v6 | Cinco opções: Couro, Fera, Garras, Missão e Bote | Escolhida a mistura de Couro com Bote |
| v7 | Couro + Bote, com emblema nas aletas | Trocada: tirar a logo das aletas |
| v8 | Couro + Bote, aletas só com a pele | **Atual** |
