# Estrutura do Teiú, rev. 1.3

Texto de apoio ao `Desenho_tecnico_estrutura_Teiu_rev1.3.pdf` (8 folhas A3). Se algo aqui for diferente do desenho, vale o desenho, com uma exceção: o botão de trilho dianteiro, explicado no fim.

Estações em mm a partir da ponta da coifa. Ângulos no sentido horário, olhando o foguete por trás, com 0° na aleta 1.

## O que mudou na rev. 1.3 (24/12/2026)

A coifa deixou de levar fibra. Casca e espiga são agora uma peça só, impressa em PETG-CF com parede de 2 mm e acabamento de epóxi, primer e tinta. A cauda continua em fibra, porque o anel de alumínio onde ela é colada pode chegar a uns 100 °C (estimativa) alguns minutos depois do voo, e o PETG-CF amolece perto de 70 °C. O foguete ficou cerca de 30 g mais pesado e perde uns 10 m de apogeu.

## Arranjo geral

| Parte | Estação | Observação |
| --- | --- | --- |
| Coifa ogival | 0–250 | carga útil de 500 g em 140–207; entra por trás, até ø41 |
| Espiga da coifa | 250–278 | mesma peça da coifa; 28 mm dentro do tubo |
| Pinos da trava (servo) | 262 | 0° e 180° |
| Antepara da coifa | 278–290 | grampo U do cordão |
| Baia de recuperação | 290–594 | paraquedas, cordão, pistão e mola |
| Furo de ventilação ø2,5 | 445 | a 90° |
| Pinos de armar | 560 | saem antes do voo |
| Tampa da baia | 594–606 | grampo U do cordão |
| Tubo superior | 250–690 | 440 mm |
| Luva da baia | 600–756 | 90 mm no tubo de cima, 46 mm no de baixo |
| Quatro M4 do tubo superior | 665 | 45°, 135°, 225° e 315° |
| Anel de chaves | 690–710 | chaves e tomadas estáticas |
| Eletrônica | 606–756 | trenó nas barras M5 |
| Tubo inferior | 710–1128 | 418 mm |
| Anel de empuxo | 756–774 | o motor empurra aqui |
| Motor | 768–1178,6 | entra por trás |
| Aletas | 1004–1114 | 4, a cada 90° |
| Anel traseiro | 1116–1144 | segura o motor |
| Cauda | 1128–1178 | sai junto com o anel traseiro |

## Módulos

- **M1, coifa**: peça impressa, servo, trava e antepara.
- **M2, tubo superior**: leva o pacote da recuperação.
- **M3, tampa da baia**: assento, mola e pistão de um lado; trenó e eletrônica do outro.
- **M4, tubo inferior**: com luva, anel de chaves, anel de empuxo e aletas. É uma peça só, colada.
- **M5, motor**.
- **M6, anel traseiro e cauda**: sai para trocar o motor.

## Como cada junta se prende

| Junta | Como fixa | Desmonta |
| --- | --- | --- |
| Coifa e tubo superior | espiga entra 28 mm; 2 pinos de aço ø4 do servo em x 262 | a cada voo |
| Antepara e espiga | 4 M4×20 em insertos (r 29; 30°, 150°, 210°, 330°) | sim |
| Tubo superior e luva | desliza 90 mm; 4 M4×6 em insertos, x 665 | sim, para abrir a eletrônica |
| Luva e tubo inferior | colada 46 mm | não |
| Anel de empuxo e tubo | 3 discos colados com epóxi e sílica | não |
| Tampa da baia | 2 barras M5×189 com porca borboleta e contraporca | sim |
| Motor, na frente | flange no soquete ø55,3 do disco C | sim |
| Motor, atrás | lábio de alumínio sobre o flange da tubeira, com junta cerâmica | sim |
| Anel traseiro e tubo | 3 M4×8 em porcas cativas e o parafuso do botão, x 1122 | sim, para trocar o motor |
| Cauda e anel traseiro | colada com JB Weld | não |
| Aletas e tubo | colagem, filete R6 e 1 camada de fibra de ponta a ponta | não |
| Cordão | grampos U M5 na antepara e na tampa, com elos de 5 mm | sim |

O empuxo passa do motor para o anel de empuxo, e dele para o tubo pela cola. O colar do anel traseiro só impede o motor de escapar para trás.

## Materiais

| Peça | Material |
| --- | --- |
| Tubos | fibra de vidro 200 g/m², 4 camadas, epóxi de laminação |
| Coifa e espiga (peça única) | PETG-CF, parede de 2,0 mm na casca e 3,0 mm na espiga, sem fibra |
| Luva, anel de chaves, trenó, pistão, assento | PETG-CF |
| Antepara, tampa, anel de empuxo, discos frios do anel traseiro | compensado naval de virola 6 mm |
| Discos quentes do anel traseiro (Q1 a Q8) | alumínio de 2 mm |
| Aletas | G10/FR-4 de 2 mm |
| Cauda | fibra de vidro, 3 camadas, com papel cerâmico e fita de alumínio por dentro |

## Coifa inteira impressa

- Arquivos em `coifa_impressa_3D`: a coifa (STL e STEP) e a prova de encaixe, que é só a base com 46 mm.
- Mede ø76,7 × 276 mm e pesa cerca de 146 g. O acabamento completa os ø77.
- O degrau em x 250 encosta na boca do tubo. A espiga tem ø74,8, que é o diâmetro interno do tubo menos 0,3 mm. **Se o tubo pronto não der 75,1 mm por dentro, corrija o modelo antes de imprimir.**
- A base já traz as nervuras do servo, as bossas dos pinos e as 4 bossas dos insertos M4 (furo ø4,4).
- A carga útil entra por trás, antes do servo, e só passa até ø41. Falta definir como prendê-la.
- Contas de mão: no tranco do paraquedas a parede trabalha a uns 3 MPa, contra 38 MPa da ficha do filamento entre camadas. O ponto fraco é rachar entre camadas ao cair em chão duro, então leve uma reserva.
- Antes do voo, puxe a coifa pelo grampo U com 30 kg.

## Furação

Marque todos os furos radiais com a peça montada e fure tudo junto. A folha 4 (tubo superior) e a folha 6 (tubo inferior) têm a superfície planificada. Imprima em 1:1 e use como gabarito enrolado no tubo. Só não faça o furo B1 da folha 6. A tabela com todas as posições está em `Carenagem_passo_a_passo.pdf`, item 1.7.

## Montagem para o voo

1. Eletrônica no trenó, com o cabo do servo pela passagem a 315° da tampa.
2. Trenó nas barras, tampa por cima, borboletas e contraporcas.
3. Assento, mola e pistão na tampa, com 3 parafusos. Elo 3 no grampo U da tampa.
4. Vestir o tubo superior sobre a luva e pôr os 4 M4. Armar a mola e pôr os 2 pinos de armar.
5. Dobrar o paraquedas pela boca do tubo. Elo 1 no grampo U da coifa. Ligar o conector do servo.
6. Encaixar a coifa, servo em "travado", tirar os pinos de armar.
7. Motor por trás, junta cerâmica nova no flange, anel traseiro com 3 M4 e o botão.
8. Ligar a eletrônica só no trilho, com o foguete em pé.

## Troca do motor

1. Tirar o botão de trilho traseiro e os 3 M4×8. As porcas ficam presas no anel. Puxar anel e cauda para trás.
2. Pôr o motor novo até o flange encostar no anel de empuxo.
3. Junta cerâmica nova, recolocar anel e cauda, 3 M4×8 e o botão.

Isso não mexe na eletrônica nem na recuperação.

## Massas e desempenho

| Item | Valor |
| --- | --- |
| Sem motor | 2,394 kg (OpenRocket); 2,41 kg na lista de peças com tinta |
| Lançamento | 3,789 kg |
| CG no lançamento e no fim da queima | 693 e 643 mm |
| CP | 900 mm |
| Estabilidade | 2,69 e 3,33 calibres; mínima de 1,93 em voo |
| Apogeu nominal e conservador, trilho de 4 m | 1.081 e 895 m |
| Velocidade máxima | 162 m/s |
| Saída do trilho de 4 m | 28,4 m/s |

Esses são os números do projeto ideal. A simulação mais realista está em `04_simulacao`.

## Botão de trilho (muda o desenho)

**Não faça o furo B1 da folha 6**, a 30 mm da frente do tubo inferior. Ele é do botão antigo. O desenho mostra botões do padrão 1010 em x 740 e x 1122. Eles não servem no trilho da LASC, de canal 8, e o de x 740 fica atrás do CG. A proposta atual é o detalhe D5, na pasta `botao_de_trilho_D5`:

- Uma peça só, com um parafuso M4×20 de cabeça chata, nas posições x 665 (no lugar de um dos 4 M4) e x 1122.
- Aba ø14 × 5, canal de 4,3 e altura total de 13,15 mm.
- **Impressa**: PETG-CF, em pé, sem suporte, pescoço ø7,8. Pesa 1,6 g. Boa para provar o encaixe.
- **Metal**: latão ou inox 304, pescoço ø7,90 ±0,05, 12,8 g em latão. É a recomendada para voar. Alumínio não, porque agarra no trilho.
- Folga de 0,3 a 0,4 mm para cada lado.
- Cada botão aguenta sozinho o peso do foguete. Se ninguém amparar o foguete, o parafuso da versão impressa fica no limite (439 de 450 MPa), e o da metálica folgado (36 MPa).
- Na versão de metal, encha o vão com o tubo com epóxi e microfibra, com cera no botão para ele soltar.
- Lubrificante: spray seco de PTFE no canal, repetido no dia. Nada de óleo.
- Cole a luva no tubo inferior com os 2 botões encaixados num pedaço reto de trilho. Assim eles saem alinhados.

As contas são de mão. Falta o teste com 12 kg.

**Onde mandar tornear** (ninguém foi contatado e nenhum preço está confirmado): WRUSINAGEM, no Mercado Livre (anúncio MLBU4827642567); [Metalúrgica Ferri](https://metalferri.com.br/usinagem); [Sittech](https://sittech.com.br/orcamento); JLCCNC, na China, que dá preço ao subir o STEP. O texto do pedido está em `pedido_torneiro.txt`.

## Pesos que pedem conferência

A eletrônica, o servo e a carga útil são reservas de espaço e massa. Pese as peças prontas e corrija o `.ork` antes do voo.
