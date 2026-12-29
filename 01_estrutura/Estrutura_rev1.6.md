# Estrutura do Teiú, rev. 1.6

Texto de apoio ao `Desenho_tecnico_estrutura_Teiu_rev1.6.pdf` (9 folhas A3). Se algo aqui for diferente do desenho, vale o desenho, com uma exceção: o botão de trilho dianteiro, explicado no fim.

Estações em mm a partir da ponta da coifa. Ângulos no sentido horário, olhando o foguete por trás, com 0° na aleta 1.

## O que mudou na rev. 1.6 (29/12/2026)

A coifa passou a ter **2 peças**, para dar para pôr e tirar a carga útil com o servo já montado. A trava também é nova (rev. 4).

- **Casca:** a parte de fora, de x 0 a 250. Sai com 4 parafusos M3 escareados, em x 240, a 45°, 135°, 225° e 315°. Pesa 102 g. O modelo está pronto para imprimir.
- **Liberador:** a parte de dentro, de x 211 a 278. Traz a espiga, as guias dos pinos, o apoio do servo e, na frente, a base da carga útil, com 4 insertos M3. Pesa 81 g. **O modelo é provisório:** meça o servo, o tubo e a casca prontos antes de imprimir a peça definitiva.
- **Carga útil:** apoia em x 211 e vai para a frente. Cabe até ø56 × 70 mm, ou ø41 × 115 mm.
- **Trava:** servo DS3235 no lugar do MG996R, disco com 2 bielas no lugar das varetas e guias mais longas. O desenho está na folha 2 da recuperação.
- **Não mudaram:** tubos, aletas, cauda, luva, antepara, discos e os arquivos de corte. Os furos dos pinos continuam em x 262.
- **Resultado:** 59 g a mais no nariz. O apogeu cai uns 20 m e a estabilidade sobe um pouco.

A rev. 1.5 está guardada em `99_versoes_antigas/estrutura_rev1.5_2026-12-27`.

## O que mudou na rev. 1.5 (27/12/2026)

A cauda deixou de ser de fibra. Agora é impressa em 3D, em PETG-CF, e **descartável: uma nova a cada lançamento**.

> **Não corte os discos de alumínio pela medida antiga.** Os discos Q1 a Q8 têm 1,2 mm a menos no diâmetro externo. Se vocês já cortaram, lixem 0,6 mm em toda a volta.

- **Casca:** x 1128 a 1178, parede de 1,2 mm, 16,6 g. Por fora, o perfil é o mesmo. Os arquivos estão em `cauda_impressa_3D`.
- **Discos de alumínio:** Q1 74,1; Q2 73,9; Q3 73,6; Q4 73,2; Q5 72,8; Q6 72,3; Q7 71,9; Q8 71,3 mm. Sobra 0,15 mm de cada lado para a cola. Furos, espessura e posições não mudaram.
- **Colagem:** silicone de alta temperatura entre a casca e os discos. O JB Weld fica só entre os discos e no P2. Assim a casca sai com estilete e o anel é reaproveitado.
- **Forro:** o mesmo papel cerâmico com fita de alumínio, agora com 3 recortes de 10 × 5 mm para a cabeça dos parafusos M3.
- **Arquivos de corte:** só mudou o gabarito do alumínio de 2 mm. Os outros DXF são os mesmos.
- **Resultado:** o foguete fica 6 g mais leve, quase tudo no alumínio do anel, e sobe uns 3 m a mais no cálculo.

**Por que descartável:** o anel de alumínio continua esquentando depois do voo. A estimativa, sem medição, é de uns 35 °C no apogeu, 70 °C no pouso e um pico de 100 °C uns 10 minutos depois. O PETG-CF amolece perto de 70 °C, então a cauda pode deformar depois do pouso. Levem ao menos uma reserva por lançamento, deixem o foguete na sombra até a hora de lançar e façam a queima estática com uma cauda montada, para medir a temperatura.

A rev. 1.4 está guardada em `99_versoes_antigas/estrutura_rev1.4_2026-12-26`.

## O que mudou na rev. 1.4 (26/12/2026)

O desenho agora traz o motor rev. 10, com cano ø50 de 320 mm. Ele é 43 mm mais curto que o anterior e reto, sem o ressalto ø55. O flange da tubeira fica no mesmo lugar (x 1135), então por fora o foguete não muda. Entram duas peças, desenhadas na folha 9:

- **Espaçador do motor:** 8 anéis de compensado naval de 6 mm, colados entre si. Fica entre o anel de empuxo e a tampa do motor e pesa 32 g.
- **Anel de centragem:** alumínio torneado, ø55 × ø50,2 × 8 mm, vestido no cano junto da tubeira. Faz o papel do ressalto antigo e pesa 9 g.

As peças que já existiam continuaram com as mesmas medidas nessa revisão. Os discos de alumínio mudaram depois, na rev. 1.5.

## O que mudou na rev. 1.3 (24/12/2026)

A coifa deixou de levar fibra. Casca e espiga são agora uma peça só, impressa em PETG-CF com parede de 2 mm e acabamento de epóxi, primer e tinta. A coifa de peça única valeu até a rev. 1.5. A cauda ainda ficou em fibra nessa revisão e só mudou na 1.5. O foguete ficou cerca de 30 g mais pesado e perde uns 10 m de apogeu.

## Arranjo geral

| Parte | Estação | Observação |
| --- | --- | --- |
| Casca da coifa | 0–250 | sai com 4 M3, em x 240 |
| Carga útil de 500 g | 144–211 | presa na base do liberador; até ø56 × 70 ou ø41 × 115 |
| Liberador da coifa | 211–278 | entra na casca de 211 a 250; a espiga, de 250 a 278, entra no tubo |
| Servo da trava | 219,5–258 | orelhas apoiadas em x 248 |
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
| Espaçador do motor | 768–817 | solto; entra e sai junto com o motor |
| Motor | 811–1178,4 | entra por trás |
| Anel de centragem | 1127–1135 | sobre o cano do motor |
| Aletas | 1004–1114 | 4, a cada 90° |
| Anel traseiro | 1116–1144 | segura o motor |
| Cauda | 1128–1178 | impressa, trocada a cada voo; sai junto com o anel traseiro |

## Módulos

- **M1, coifa**: casca, carga útil, liberador, servo, trava e antepara.
- **M2, tubo superior**: leva o pacote da recuperação.
- **M3, tampa da baia**: assento, mola e pistão de um lado; trenó e eletrônica do outro.
- **M4, tubo inferior**: com luva, anel de chaves, anel de empuxo e aletas. É uma peça só, colada.
- **M5, motor**: com o espaçador na frente e o anel de centragem atrás.
- **M6, anel traseiro e cauda**: sai para trocar o motor.

## Como cada junta se prende

| Junta | Como fixa | Desmonta |
| --- | --- | --- |
| Coifa e tubo superior | espiga entra 28 mm; 2 pinos de aço ø4 do servo em x 262 | a cada voo |
| Casca e liberador | encaixe ø71,6 × 30; 4 M3×8 escareados em insertos, x 240 | sim, para mexer na carga útil |
| Carga útil e liberador | 4 M3×8 em insertos, em círculo de ø50 | sim |
| Antepara e liberador | 4 M4×20 em insertos (r 29; 30°, 150°, 210°, 330°) | sim |
| Tubo superior e luva | desliza 90 mm; 4 M4×6 em insertos, x 665 | sim, para abrir a eletrônica |
| Luva e tubo inferior | colada 46 mm | não |
| Anel de empuxo e tubo | 3 discos colados com epóxi e sílica | não |
| Tampa da baia | 2 barras M5×189 com porca borboleta e contraporca | sim |
| Motor, na frente | tampa no soquete do espaçador, e ele no soquete ø55,3 do disco C | sim |
| Motor, atrás | lábio de alumínio sobre o flange da tubeira, com junta cerâmica | sim |
| Anel traseiro e tubo | 3 M4×8 em porcas cativas e o parafuso do botão, x 1122 | sim, para trocar o motor |
| Discos do anel traseiro | JB Weld entre os de alumínio e no P2, com 3 M3×35 | não |
| Cauda e anel traseiro | colada com silicone de alta temperatura | a cada voo, cortando a casca |
| Aletas e tubo | colagem, filete R6 e 1 camada de fibra de ponta a ponta | não |
| Cordão | grampos U M5 na antepara e na tampa, com elos de 5 mm | sim |

O empuxo passa do motor para o espaçador, dele para o anel de empuxo, e daí para o tubo pela cola. O colar do anel traseiro só impede o motor de escapar para trás.

## Materiais

| Peça | Material |
| --- | --- |
| Tubos | fibra de vidro 200 g/m², 4 camadas, epóxi de laminação |
| Casca da coifa | PETG-CF, parede de 2,0 mm, sem fibra |
| Liberador | PETG-CF, parede de 2,0 mm na frente e 3,0 mm na espiga |
| Luva, anel de chaves, trenó, pistão, assento | PETG-CF |
| Antepara, tampa, anel de empuxo, espaçador do motor, discos frios do anel traseiro | compensado naval de virola 6 mm |
| Discos quentes do anel traseiro (Q1 a Q8) | alumínio de 2 mm |
| Anel de centragem | alumínio torneado |
| Aletas | G10/FR-4 de 2 mm |
| Cauda | PETG-CF, parede de 1,2 mm (3 perímetros), com papel cerâmico e fita de alumínio por dentro |

## Coifa em 2 peças

Arquivos em `coifa_impressa_3D`, em STL e STEP, com a conferência de cada modelo. As medidas estão na folha 3.

- **Casca:** ø76,7 × 248 mm, impressa com a boca na mesa, sem suporte. O acabamento completa os ø77. **Pode ser impressa agora.** Se a de vocês já saiu sem os 4 furos, ela serve: fure com o liberador de gabarito.
- **Liberador:** ø74,8 × 67 mm, impresso com a base da carga útil na mesa, com suporte só no degrau de x 250.
- O degrau em x 250 encosta na boca do tubo. A espiga tem ø74,8, que é o diâmetro interno do tubo menos 0,3 mm. **Se o tubo pronto não der 75,1 mm por dentro, corrija o liberador antes de imprimir.**
- No modelo 3D, nenhuma peça encosta na outra: casca, liberador, servo e tubo têm folga, e a casca entra pela frente com tudo montado.
- **Carga útil:** a base dela precisa de 4 furos ø3,4 num círculo de ø50. Falta definir o peso, o tamanho e o que vai dentro.
- **Forças:** a base recebe a força da carga útil. No pior caso de abertura do paraquedas, uma carga de 0,5 kg puxa com uns 25 kgf, e uma de 0,8 kg, com uns 40 kgf. Os 4 M3 da casca só seguram a própria casca, com uns 5 kgf. São contas de mão.
- **Ensaio:** antes do voo, prenda a base da carga útil e puxe pelo grampo U com 30 kg.
- O ponto fraco é rachar entre camadas ao cair em chão duro. Leve uma casca e um liberador de reserva.

## Cauda impressa

- Arquivos em `cauda_impressa_3D`: STL, STEP e a conferência do modelo (`verificacao_cauda.txt`).
- Mede ø77 × 50 mm. Imprima com a boca larga na mesa, sem suporte, na K1 Max.
- No modelo 3D, a casca não encosta nos discos, no tubo, na tubeira nem na cabeça dos M3. A menor folga para os discos é de 0,15 mm.
- **Sem os recortes, o forro encosta na cabeça dos M3.** Ela chega a 34,85 mm do centro, e o forro fica a uns 34,6 mm.
- O passo a passo, da impressão à troca, está na parte 3 de `Carenagem_passo_a_passo.pdf`.

## Espaçador e anel de centragem

Medidas, ordem de colagem e montagem estão na folha 9. O que não pode errar:

- O espaçador precisa ter **43,0 ± 0,2 mm** da face da frente ao fundo do soquete. Meça depois de colar, lixe se passar e calce com cartão se faltar. Se ele ficar comprido, o anel traseiro não fecha. Se ficar curto, o motor bate.
- Não cole o espaçador no foguete. O anel E7 desliza no tubo e mantém tudo alinhado.
- O furo do anel de centragem segue o cano de verdade: diâmetro medido mais 0,1 a 0,2 mm. Vista o anel **antes** de rosquear a tubeira.
- Com o motor no lugar, a face de trás do flange da tubeira fica 11,0 ± 0,3 mm para fora do tubo. Essa medida confere o conjunto todo.

No empuxo máximo de 379 N, a madeira trabalha a 0,8 MPa onde aperta mais. Com a garganta opcional de ø9,50 (459 N), a 1,0 MPa. O compensado aguenta uns 5 MPa nesse sentido. É conta de mão, com valor estimado para a madeira.

## Furação

Marque todos os furos radiais com a peça montada e fure tudo junto. A folha 4 (tubo superior) e a folha 6 (tubo inferior) têm a superfície planificada. Imprima em 1:1 e use como gabarito enrolado no tubo. Só não faça o furo B1 da folha 6. A tabela com todas as posições está em `Carenagem_passo_a_passo.pdf`, item 1.7.

## Montagem para o voo

1. Eletrônica no trenó, com o cabo do servo pela passagem a 315° da tampa.
2. Trenó nas barras, tampa por cima, borboletas e contraporcas.
3. Assento, mola e pistão na tampa, com 3 parafusos. Elo 3 no grampo U da tampa.
4. Vestir o tubo superior sobre a luva e pôr os 4 M4. Armar a mola e pôr os 2 pinos de armar.
5. Dobrar o paraquedas pela boca do tubo. Elo 1 no grampo U da coifa. Ligar o conector do servo.
6. Carga útil no liberador e casca, com 4 M3 cada. Encaixar a coifa, com o servo em "travado". Os pinos de armar **ficam** no lugar.
7. Motor com o espaçador, por trás. Junta cerâmica nova no flange, anel traseiro com 3 M4 e o botão.
8. Só no trilho, com o foguete em pé: ligar a eletrônica, confirmar "travado" e então tirar os 2 pinos de armar.

## Trocar a carga útil com o foguete montado

1. Eletrônica desligada e os 2 pinos de armar no lugar. Ninguém na frente do foguete.
2. Tirar os 4 M3 da casca e puxar a casca para a frente.
3. Soltar ou prender a carga na base, com 4 M3.
4. Pôr a casca de volta, com os 4 M3. O servo e os pinos não se mexem.

## Troca do motor

1. Tirar o botão de trilho traseiro e os 3 M4×8. As porcas ficam presas no anel. Puxar anel e cauda para trás.
2. Tirar o motor com o espaçador e conferir se o espaçador não queimou nem amassou. Encaixar o espaçador na tampa do motor novo e entrar com os dois até encostar no anel de empuxo.
3. Colar uma cauda nova no anel, com silicone e forro novo. São duas curas de 24 horas, então faça isso antes do dia do voo ou leve um segundo anel pronto.
4. Junta cerâmica nova, recolocar anel e cauda, 3 M4×8 e o botão.

Isso não mexe na eletrônica nem na recuperação.

## Massas e desempenho

| Item | Valor |
| --- | --- |
| Sem motor | 2,488 kg (OpenRocket); 2,51 kg na lista de peças com tinta |
| Lançamento | 3,673 kg |
| CG no lançamento e no fim da queima | 678 e 624 mm |
| CP | 900 mm |
| Estabilidade | 2,88 e 3,58 calibres; mínima de 1,95 em voo |
| Apogeu nominal e conservador, trilho de 4 m | 1.027 e 843 m |
| Velocidade máxima | 154,6 m/s |
| Saída do trilho de 4 m | 26,9 m/s |

Esses são os números do projeto ideal, simulados no OpenRocket 23.09 em 29/12 (média de 3 rodadas). Simulada no mesmo dia, a rev. 1.5 deu 1.052 e 862 m. A rajada de vento é sorteada, e o caso conservador varia uns 15 m de uma rodada para outra.

A simulação mais realista está em `04_simulacao`: 965 m no voo provável, pelo RocketPy. Ela conta 30 g para o espaçador. As duas peças prontas pesam 41 g, e isso tira mais uns 3 m.

Para rodar o `Teiu-estrutura-rev1.6.ork`, copie antes os dois `.eng` de `04_simulacao/openrocket` para a pasta de motores do OpenRocket. Sem eles, o arquivo abre sem motor.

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
