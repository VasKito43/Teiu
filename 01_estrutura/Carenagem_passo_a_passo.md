# Carenagem do Teiú: passo a passo de fabricação

A carenagem do Teiú sai em três partes, nesta ordem: os dois cilindros de fibra, a fixação das aletas e a cauda, que é impressa. As medidas são as do desenho da estrutura rev. 1.6. A coifa não entra aqui, porque é impressa em 3D, em 2 peças (folha 3 do desenho e `Coifa_discos_e_insertos.pdf`).

> **Situação em 27/12/2026:** a parte 3 foi reescrita, porque a cauda deixou de ser de fibra e passou a ser impressa em 3D e descartável. O texto ainda não foi testado na prática. As folhas citadas são as de `Desenho_tecnico_estrutura_Teiu_rev1.6.pdf`, e os arquivos de corte estão na pasta `dxf`. A pintura escolhida está em `08_imagens_e_pintura`.

## Antes de começar

Faça os cilindros primeiro. As outras peças dependem do diâmetro que eles derem de verdade. Depois disso, o anel e a cauda podem andar em paralelo com as aletas.

| Parte | O que sai dela | Prazo, contando as curas (estimativa) |
| --- | --- | --- |
| 1. Cilindros | tubo superior de 440 mm e tubo inferior de 418 mm | 4 a 5 dias |
| 2. Aletas | 4 aletas coladas, com filete e fibra de ponta a ponta | 8 a 9 dias |
| 3. Anel traseiro e cauda | casca impressa de 50 mm, colada com silicone no anel | 4 a 5 dias na primeira vez; uns 2 dias a cada troca |

### Materiais

| Material | Quantidade | Onde entra |
| --- | --- | --- |
| Tecido de fibra de vidro 200 g/m² | 1 peça de 1,00 × 1,30 m; uma segunda dá folga para refazer | tubos (0,94 m²) e aletas (0,14 m²) |
| Epóxi de laminação com endurecedor | kit de 1 kg | tubos, aletas e discos de compensado |
| Tubo de PVC esgoto DN75 | 1,2 m, bem reto | molde dos tubos |
| Fita larga de empacotamento (PP) e cera de carnaúba | 1 de cada | desmoldante |
| Peel ply e filme stretch | 1 m² e 1 rolo | compactar a laminação |
| Placa de G10/FR-4 de 2 mm | 235 × 235 mm | 4 aletas |
| Microfibra picada e microesfera de vidro | 1 pote de cada | cola das aletas, filetes e massa |
| JB Weld Original | 57 g | só entre os discos do anel traseiro |
| Filamento PETG-CF | 16,6 g por cauda | cauda do voo e reservas |
| Silicone de alta temperatura | 1 tubo | colar a cauda no anel e o forro na cauda |
| Papel cerâmico de 1 mm e fita de alumínio | sobra para vários voos | forro da cauda, novo a cada troca |
| Lixas 80, 120, 220 e 400 d’água | algumas folhas de cada | tudo |
| Compensado naval de 6 mm, chapa de alumínio de 2 mm e sílica coloidal | 2 discos, 8 discos e 1 pote | anel traseiro, que segura a cauda |
| Parafusos M3×35 com porca e arruela, e porcas M4 | 3 e 4 | anel traseiro |
| Peças impressas de apoio (os arquivos 3D ainda não foram feitos) | 2 anéis-guia | alinhamento das aletas |

Também separe: balança de 0,1 g, copos, palitos, trinchas, rolete, espátula, estilete, paquímetro, álcool isopropílico, luvas nitrílicas, óculos e máscara PFF2.

### Como preparar o epóxi

1. Trabalhe entre 20 e 30 °C, em lugar ventilado.
2. Pese resina e endurecedor na proporção do rótulo do seu kit. Nunca mude a proporção para acelerar a cura.
3. Misture no máximo 100 g por vez, por 2 a 3 minutos, raspando o fundo e as paredes do copo.
4. Despeje numa bandeja rasa. No copo cheio a resina esquenta sozinha e endurece antes da hora.
5. Conte com 20 a 40 minutos de uso por copo. Confirme no rótulo.
6. Guarde um resto de cada mistura num copo marcado com a hora. Ele mostra se a peça já curou: a unha não pode deixar marca.

| Uso | O que misturar no epóxi | Ponto certo |
| --- | --- | --- |
| Laminar | nada | líquido |
| Colar as aletas | microfibra picada | creme de amendoim, não escorre |
| Filetes | microesfera | massa que fica parada na espátula |
| Massa de acabamento | microesfera | massa corrida mole |

### Segurança

- Use luva nitrílica e óculos sempre que mexer com resina.
- Use máscara PFF2 para cortar ou lixar fibra, G10 e papel cerâmico. Lixe e corte molhado.
- G10 e PVC não vão na cortadora a laser: soltam fumaça tóxica.

## Parte 1: os cilindros

Os dois tubos saem juntos, de uma laminação só: 4 voltas de tecido sobre um cano de PVC, que depois é retirado. A meta é 75,1 mm por dentro, 77 mm por fora e parede de 0,95 mm.

### 1.1 Preparar o molde

1. Corte 1,2 m de cano DN75. Role numa mesa plana: se balançar ou mostrar luz por baixo, troque o cano.
2. Meça o diâmetro externo em 5 pontos, em duas direções, e anote. O projeto conta com 75,0 mm.
3. Some 0,13 mm ao valor medido: esse será o diâmetro interno do tubo. Se passar de 75,1 ± 0,15 mm, corrija as peças que encaixam nele antes de imprimir ou cortar.
4. Tire só as rebarbas com lixa 400. Limpe com álcool e deixe secar.
5. Feche as pontas com dois tampões e atravesse um cabo de vassoura. Apoie o cabo em dois cavaletes, para o molde girar livre.
6. Com caneta permanente, marque dois anéis a 950 mm um do outro, com sobra igual nas pontas. Risque também uma linha reta de ponta a ponta, usando uma cantoneira.
7. Cubra tudo com a fita larga em espiral, com 10 mm de sobreposição. Não pode ficar ruga nem bolha, porque elas marcam o tubo por dentro.
8. Passe 3 demãos finas de cera sobre a fita. Entre uma e outra, espere secar e dê brilho com pano limpo.

O filme stretch de palete pode substituir a fita. Nesse caso, passe cera no PVC, enrole com metade de sobreposição e depois passe a cera por cima.

### 1.2 Cortar o tecido e montar a bancada

1. Corte uma peça de 950 × 990 mm. O lado de 950 mm fica no comprimento do tubo, e o de 990 mm dá as 4 voltas com uns 35 mm de sobra.
2. Confira se os fios estão retos e em esquadro com a borda. Fio torto vira ruga na segunda volta.
3. Enrole o tecido num tubo de papelão, para ele desenrolar reto na hora.
4. Corte o peel ply para cobrir o tubo inteiro e deixe o filme stretch em tiras de uns 10 cm de largura.
5. Deixe tudo ao alcance da mão antes de misturar a resina. São necessárias duas pessoas: uma gira e a outra molha.

### 1.3 Laminar

![Camadas da laminação sobre o molde: PVC, fita com cera, 4 camadas de tecido, peel ply e filme](figuras_carenagem/1_camadas_da_laminacao.png)

1. Prepare o primeiro copo de resina, de 100 g. No total vão de 250 a 300 g, em 3 copos.
2. Passe uma camada fina de resina no molde, entre os dois anéis marcados.
3. Encoste a borda do tecido na linha reta e pressione com o rolete. Confira o alinhamento nas duas pontas antes de girar.
4. Gire devagar, molhando e alisando. A primeira volta decide o tubo: se aparecer ruga, volte e refaça.
5. Em cada volta, passe o rolete do meio para as pontas, para tirar o ar. O tecido certo fica transparente. Mancha branca é falta de resina, e poça brilhante é excesso.
6. Prepare o copo seguinte antes de o anterior acabar. Se um copo esquentar ou engrossar, jogue fora.
7. Termine as 4 voltas e alise bem a emenda final.
8. Cubra com o peel ply, sem ruga, e passe o rolete até ele ficar molhado por igual.
9. Enrole o filme stretch em espiral, bem esticado, com metade de sobreposição. Fure o filme com um alfinete a cada 3 cm, para sair o ar e a resina que sobra, e limpe o excesso.
10. Gire o molde um quarto de volta a cada 5 a 10 minutos, até a resina parar de escorrer.

### 1.4 Curar e desmoldar

1. Deixe 24 horas a 25 °C, com o molde na horizontal e apoiado só pelo cabo. Abaixo de 20 °C, espere 48 horas.
2. Não aqueça acima de 50 °C com o PVC dentro, porque ele amolece e deforma o tubo.
3. Teste o resto do copo com a unha. Se marcar, espere mais.
4. Tire o filme e o peel ply.
5. Risque a linha de 0° no comprimento todo, com a cantoneira. Ela será a referência das aletas e dos furos nos dois tubos.
6. Encha o PVC com água e gelo por uns 30 minutos. O PVC encolhe mais que a fibra e solta cerca de 0,1 mm.
7. Segure a fibra com pano ou luva de borracha e empurre o PVC girando.
8. Se não sair, corte fibra e PVC juntos na divisão entre os dois tubos e repita. Cada metade sai com menos força.
9. Em último caso, serre o PVC por dentro, no comprimento, sem tocar na fibra, e dobre-o para dentro.
10. Tire a fita de dentro. Lave com água e detergente e depois passe álcool. Cera esquecida ali impede a colagem da luva e do anel de empuxo.

### 1.5 Cortar no tamanho

1. Apare as duas bordas irregulares. Dos 950 mm, você usa 858 mm. Guarde as sobras para testar cola, broca e tinta.
2. Marque 442 mm para o tubo superior e 420 mm para o inferior. Enrole uma tira de papel reta em volta do tubo para riscar o corte em esquadro.
3. Corte com disco diamantado ou serra de dente fino, molhando, com máscara PFF2.
4. Lixe as pontas numa lixa 120 apoiada em mesa plana até chegar a 440 e 418 mm.
5. Quebre a quina de dentro (0,3 mm a 45°) e sele as bordas cortadas com um pouco de epóxi.

### 1.6 Conferir o tubo

| Item | Aceitar | Como medir |
| --- | --- | --- |
| Diâmetro interno | 75,1 ± 0,15 mm | 3 pontos, em 2 direções |
| Diâmetro externo | 77,0 ± 0,3 mm | depois de lixar |
| Parede | 0,9 a 1,1 mm | nas pontas cortadas |
| Retidão | menos de 1 mm | rolar na mesa plana |
| Esquadro das pontas | menos de 0,5 mm | esquadro contra a luz |
| Massa do tubo superior | 168 ± 15 g | balança |
| Laminado | sem bolha | bater com uma moeda: som oco é defeito |

### 1.7 Marcar os furos

Marque agora e fure só quando a peça de dentro estiver encaixada, para os dois furos saírem alinhados. Meça o arco com uma tira de papel, a partir da linha de 0°, no sentido horário olhando de trás.

| Tubo | Distância da boca da frente | Arco a partir do 0° | Broca | Para |
| --- | --- | --- | --- | --- |
| Superior | 12 mm | 0 e 121,0 mm | 4,2 mm | pinos da trava da coifa |
| Superior | 195 mm | 60,5 mm | 2,5 mm | respiro do paraquedas |
| Superior | 310 mm | 0 e 121,0 mm | 4,2 mm | pinos de armar a mola |
| Superior | 415 mm | 30,2, 90,7, 151,2 e 211,7 mm | 4,3 mm | parafusos M4 da luva |
| Inferior | 412 mm | 30,2, 90,7, 151,2 e 211,7 mm | 4,3 mm | botão de trilho traseiro e parafusos M4 do anel traseiro |

![Tubo superior aberto no plano, com a posição dos furos](figuras_carenagem/2_furos_do_tubo_superior.png)

Não faça o furo B1, que a folha 6 mostra a 30 mm da frente do tubo inferior. Ele é do botão de trilho antigo.

### 1.8 Acabamento dos cilindros

1. Lixe por fora com 120, de leve e molhado, só para tirar as marcas do filme e do peel ply. Pare se aparecer fio de fibra.
2. Lave com água, seque e passe álcool.
3. No tubo superior, espalhe uma camada fina de massa (epóxi com microesfera) com espátula larga e espere 24 horas.
4. Lixe com 220 num taco, até a superfície ficar toda fosca e lisa. Confira o diâmetro externo.
5. No tubo inferior, pare no passo 2. A massa dele só entra depois das aletas, porque elas são coladas direto na fibra.
6. O primer e a tinta ficam para o fim, na seção de pintura.

## Parte 2: fixação das aletas

Cada aleta é presa em três camadas: cola na raiz, filete nos cantos e uma camada de fibra que vai da ponta de uma aleta até a ponta da vizinha. A fibra de ponta a ponta é o que mais segura, então não pule essa etapa.

![Corte da raiz da aleta: placa de G10, filete de 6 mm e fibra de ponta a ponta](figuras_carenagem/3_raiz_da_aleta.png)

### 2.1 Cortar as aletas

Cada aleta tem raiz de 108,9 mm e ponta de 44,4 mm. A ponta começa 65,3 mm atrás do início da raiz. A altura é de 90,1 mm na frente da ponta e 93,9 mm atrás.

1. Confira a placa de G10: 2,0 mm de espessura e cerca de 200 g. A ponta do ferro de solda não pode derreter o material.
2. Imprima o gabarito do G10 (arquivo `dxf/gabarito_aletas_G10_2mm_chapa_235x235_NAO_E_LASER.dxf`) em tamanho real, confira com régua e cole na placa. As 4 aletas cabem em 2 × 2.
3. Corte com 1 mm de sobra, com tico-tico de lâmina para metal ou disco diamantado. Molhe sempre e use máscara PFF2.
4. Junte as 4 com fita dupla-face, prenda na morsa e lixe todas juntas até a linha. Assim elas ficam iguais.
5. Arredonde o bordo de ataque, o bordo de fuga e a ponta com raio de 1 mm. Deixe a raiz reta e em esquadro, porque ela é a face de cola.
6. Separe, numere de 1 a 4 e lixe as duas faces com 80, até perder o brilho.
7. Limpe com álcool e não toque mais com a mão nas áreas de cola.

### 2.2 Riscar e preparar o tubo inferior

1. Decida qual é a boca da frente (lado da luva) e a de trás (lado do motor) e escreva no tubo.
2. A partir da linha de 0°, marque as outras três com a tira de papel: 60,5, 121,0 e 181,4 mm de arco. Risque as quatro com a cantoneira.
3. Em cada linha, marque o início da raiz a 294,1 mm da boca da frente e o fim a 403,0 mm. Sobram 15 mm até a boca de trás.
4. Lixe com 80 uma faixa de 25 mm para cada lado de cada linha, até a fibra ficar fosca. Limpe com álcool e risque a linha de novo se ela sumir.
5. Encaixe os 2 anéis-guia impressos no tubo, um na frente e outro atrás das aletas. Eles têm 4 rasgos de 2,4 mm a 90°. Cubra os rasgos com fita e cera, para a cola não pegar.
6. Monte as 4 aletas a seco. Confira com esquadro se estão a 90° e se a raiz encosta no tubo inteira, sem luz por baixo.

![Tubo inferior aberto no plano, com as linhas das aletas em verde e o furo B1 cancelado](figuras_carenagem/4_linhas_das_aletas_e_furos.png)

Sem os anéis-guia, cole uma aleta por vez, com o tubo travado e dois esquadros. Só passe para a próxima quando a anterior estiver dura.

### 2.3 Colar

1. Misture cerca de 15 g de epóxi com microfibra, até o ponto de creme de amendoim.
2. Passe uma película de epóxi puro na raiz e na linha do tubo, para molhar a fibra.
3. Ponha um cordão da cola na raiz e pressione a aleta no lugar, até sair cola dos dois lados.
4. Tire o excesso com um palito arredondado, deixando só um cantinho liso.
5. Confira a posição e o esquadro de novo. A aleta escorrega nos primeiros minutos.
6. Deixe 24 horas sem mexer. Depois retire os anéis-guia.

### 2.4 Fazer os filetes

O filete é o canto arredondado entre a aleta e o tubo, com raio de 6 mm. São 8, dois em cada vão entre aletas vizinhas.

1. Lixe com 80 a cola que sobrou e os cantos. Lave com água, seque e passe álcool.
2. Cole fita crepe a 7 mm do canto, na aleta e no tubo, para a borda sair reta.
3. Vire o tubo com um vão para cima, de modo que as duas aletas formem um V.
4. Misture epóxi com microesfera até a massa ficar parada na espátula. Para os 8 filetes bastam uns 10 g.
5. Ponha a massa nos dois cantos do vão e puxe de uma vez com um tubo de 12 mm de diâmetro.
6. Tire a fita antes de a massa endurecer.
7. Espere a massa firmar, umas 4 a 6 horas, sem virar o tubo. Aí entra a fibra desse vão (item 2.5).

### 2.5 Laminar de ponta a ponta

O melhor momento é quando o filete já está firme, mas ainda gruda no dedo: as duas resinas se unem sem precisar lixar. Por isso, faça o filete e a fibra de um vão antes de virar para o próximo. Se ele já endureceu, espere 24 horas, lixe com 80, lave e passe álcool.

1. Faça um molde de papel do vão: ponta de uma aleta, filete, tubo, filete e ponta da outra. São cerca de 250 mm de largura.
2. Corte 4 peças de tecido de uns 270 × 130 mm, com os fios a 45° da raiz. Assim o tecido acompanha melhor a curva do filete.
3. Vire um vão para cima. Passe uma película de epóxi no tubo, nos filetes e nas duas faces.
4. Assente o tecido primeiro no tubo, depois nos filetes, e suba até as pontas. Trabalhe sempre do centro para fora.
5. Molhe até ficar transparente e tire o excesso com a espátula. Não pode sobrar bolha no filete, que é onde o tecido tende a levantar.
6. Na frente, deixe o tecido passar uns 10 mm da raiz. Atrás, pare rente ao bordo de fuga, porque ali vão o botão de trilho e os parafusos.
7. Cubra com peel ply e alise. Use uns 10 g de resina por vão.
8. Espere pelo menos 12 horas e vire para o próximo vão. São 4 no total, e cada face de aleta fica com uma camada.
9. Depois do último vão, espere 24 horas, tire o peel ply e apare as sobras rente às aletas. Refaça o raio de 1 mm nas bordas.

A aleta pronta deve ter 2,5 mm de espessura.

### 2.6 Conferir e dar acabamento

1. Olhe o tubo por trás: as aletas devem formar uma cruz exata. Meça a distância entre pontas vizinhas; as quatro devem dar a mesma medida, com até 1 mm de diferença.
2. Force cada aleta de lado com a mão. Se ela estalar ou aparecer mancha branca na raiz, lixe até a fibra e refaça a camada.
3. Sele as bordas das aletas com uma demão fina de epóxi.
4. Lixe com 120 as marcas do peel ply, sem comer a fibra, e lave.
5. Passe a massa de epóxi com microesfera no tubo inferior todo e nas aletas, numa camada bem fina. Espere 24 horas.
6. Lixe com 220 em taco nas partes planas e com a lixa enrolada num tubo de 12 mm nos filetes.

O conjunto de aletas, filetes e fibra de ponta a ponta deve somar uns 141 g, e o tubo inferior sem elas, uns 160 g. A luva e o anel de empuxo podem ser colados antes ou depois das aletas. Só respeite a mesma linha de 0° (folha 6).

## Parte 3: cauda

A cauda é uma casca de 50 mm, impressa em PETG-CF com parede de 1,2 mm. Ela é **descartável: cada lançamento usa uma nova**. Vai colada com silicone no anel traseiro e sai junto com ele na troca do motor. Por isso, nunca cole nem emasse a cauda no tubo.

> **Não corte os discos de alumínio pela medida antiga.** Na rev. 1.5, os discos Q1 a Q8 têm 1,2 mm a menos no diâmetro externo. Com a medida antiga, a casca não entra. Se vocês já cortaram, lixem 0,6 mm em toda a volta, até a medida do item 3.3.

**Por que ela é trocada a cada voo:** o anel de alumínio continua esquentando depois que o motor apaga. A estimativa, sem medição, é de uns 35 °C no apogeu, 70 °C no pouso e um pico de 100 °C uns 10 minutos depois. O PETG-CF amolece perto de 70 °C. Pela conta, a cauda voa firme, mas pode deformar depois do pouso.

![Corte da ponta de trás montada: tubo, anel traseiro, cauda e forro](figuras_carenagem/5_ponta_de_tras_montada.png)

### 3.1 Imprimir

Imprima pelo menos duas: a do voo e a reserva.

1. Abra `cauda_impressa_3D/cauda_PETG-CF.stl` no fatiador da Creality K1 Max. O `.step` da mesma pasta serve para mudar o modelo.
2. Ponha a boca larga (ø77) na mesa. Não precisa de suporte. Use aba, para a peça não soltar.
3. Use 3 perímetros de 0,4 mm e camada de 0,2 mm. Na prévia do fatiador, confira se a parede tem 3 linhas cheias, sem vão entre elas.
4. Use PETG-CF seco e bico endurecido, como na coifa (`Coifa_discos_e_insertos.pdf`).
5. Tire a aba, quebre a rebarba com lixa 220 e pese. A casca deve ter uns 16,6 g.

![Cauda impressa em corte, com as medidas](figuras_carenagem/6_cauda_impressa.png)

### 3.2 Conferir as medidas

Espere a peça esfriar e meça com paquímetro, em duas direções. A altura é 50 mm e a parede, 1,2 mm.

| Distância da frente da cauda (mm) | ø externo (mm) | ø interno (mm) |
| --- | --- | --- |
| 0 | 77,00 | 74,60 |
| 10 | 75,55 | 73,15 |
| 20 | 72,93 | 70,53 |
| 30 | 69,56 | 67,16 |
| 40 | 65,56 | 63,16 |
| 50 | 61,00 | 58,60 |

A folga para os discos é de 0,15 mm de cada lado. Se o diâmetro interno sair mais de 0,3 mm menor que o da tabela, a casca encosta neles. Nesse caso, corrija a escala em X e Y no fatiador e imprima outra.

### 3.3 Montar o anel traseiro

O anel tem 10 discos: P1 e P2 de compensado de 6 mm, e Q1 a Q8 de alumínio de 2 mm. O corte está na folha 8 e a montagem na folha 7. O anel é reaproveitado de um voo para o outro.

| Disco de alumínio | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | Q8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ø externo (mm) | 74,1 | 73,9 | 73,6 | 73,2 | 72,8 | 72,3 | 71,9 | 71,3 |

O furo central, os 3 furos M3, a espessura e a posição dos discos não mudaram. P1 e P2 também continuam iguais.

1. Cole P1 e P2 com epóxi e sílica, alinhados pelos furos. Espere 24 horas. Eles devem deslizar no tubo.
2. Lixe os discos de alumínio com 80 e limpe com álcool logo antes de colar.
3. Misture JB Weld em partes iguais. Sobre o P2, empilhe do Q1 ao Q8, do maior para o menor, com uma camada fina em cada face.
4. Alinhe com 3 parafusos M3×35 encerados e com um tubo de 56 mm no furo central. Aperte de leve.
5. Limpe o excesso, principalmente dentro do furo e na borda de fora, e espere 24 horas. Cola na borda come a folga da casca.
6. Encaixe o anel no tubo inferior com o 0° alinhado, faça os 4 furos de 4,3 mm marcados no item 1.7 e cole uma porca M4 em cada rasgo, com uma gota de epóxi.

O JB Weld aguenta até 550 °F (cerca de 288 °C) depois de curado, segundo o [fabricante](https://www.jbweld.com/product/j-b-weld-twin-tube). Ele fica só entre os discos e no P2.

### 3.4 Colar a cauda no anel, com silicone

Aqui não entra JB Weld. O silicone de alta temperatura sai com estilete, e assim o anel serve para o voo seguinte.

1. Prove a seco. A casca entra por trás, e a borda da frente deve ficar rente à face da frente do Q1, onde encosta a boca do tubo.
2. Lixe com 120 os primeiros 16 mm de dentro da casca. Limpe com álcool a casca e a borda dos discos.
3. Forre a boca do tubo inferior com filme plástico e encaixe o anel nela. Assim a cauda cura alinhada com o tubo, sem colar nele.
4. Passe silicone nos degraus dos discos e uma faixa fina dentro da casca. Encaixe girando um pouco, para espalhar.
5. Confira se a casca está no mesmo nível do tubo em toda a volta e se a fresta é igual. Prenda com fita crepe.
6. Limpe logo o silicone que sair para fora e o que sobrar atrás do Q8, onde entra o forro.
7. Espere 24 horas, ou o tempo do rótulo, se for maior.

### 3.5 Colocar o forro térmico, com 3 recortes

O forro é de papel cerâmico de 1 mm. Ele começa em x 1144, logo atrás do Q8, e para 1 mm antes da ponta. Com a parede nova, ele encostaria na cabeça dos 3 parafusos M3. Por isso leva **3 recortes, a 0°, 120° e 240°, de 10 mm de largura por 5 mm de comprimento** a partir do Q8.

![Forro visto de trás e um recorte aberto, com as medidas](figuras_carenagem/7_recortes_do_forro.png)

1. Corte 6 gomos de papel cerâmico. Cada um tem 34 mm de altura, 37,5 mm de largura na frente e 31 mm atrás. Use PFF2, luva e óculos: a poeira é suspeita de causar câncer quando respirada ([ficha de segurança](https://www.alkegen.com/wp-content/uploads/2024/09/m0055a-fiberfrax-high-purity-papers-550-970-sds.pdf)).
2. Em 3 deles, recorte 10 × 5 mm no meio da borda larga.
3. Prove dentro da cauda, um gomo recortado em cada cabeça de M3 e os inteiros entre eles.
4. Passe uma camada fina de silicone de alta temperatura na casca e pressione os gomos, com as emendas encostadas, sem sobrepor.
5. Espere 24 horas.
6. Cubra com fita de alumínio, alisando bem. Dobre a fita na borda dos recortes, sem tampar a cabeça do parafuso. Não pode sobrar papel solto ou à mostra.
7. Encaixe a cauda com o motor, ou com um cilindro da medida dele, e confira se nada encosta na tubeira nem nos parafusos.

### 3.6 Acabamento

1. Encaixe a cauda no tubo e passe a unha na emenda.
2. Lixe a casca de leve com 220, só para tirar o brilho e as marcas das camadas. A parede tem 1,2 mm: não insista.
3. Não passe massa. A peça já sai da impressora no diâmetro final.
4. Limpe com álcool. A tinta não pega onde ficou silicone.
5. Solte a cauda. Ela tem de sair e entrar no tubo com a mão, junto com o anel.

### 3.7 Trocar depois do voo

1. Espere tudo esfriar. Tire o botão traseiro e os 3 M4 e puxe o anel com a cauda para trás.
2. Corte a casca no comprimento com estilete, em 3 ou 4 tiras, usando luva. Puxe as tiras e corte o silicone por baixo, sem riscar os discos. Descarte a casca e o forro.
3. Raspe o silicone que sobrou e limpe os discos com álcool. Silicone novo não pega bem sobre o velho.
4. Confira os 3 parafusos M3 e a cola entre os discos. Se algum disco soltou ou a cola trincou, não use o anel.
5. Cole uma cauda nova, desde o item 3.4.

A troca leva uns 2 dias, por causa das duas curas de 24 horas.

### 3.8 Antes de lançar

- **Queima estática com uma cauda montada.** Meça a temperatura do anel e da casca durante a queima e por uns 20 minutos depois. Anote como a cauda saiu: se amoleceu, deformou ou soltou. Os números de temperatura deste texto são só estimativa.
- **Cauda reserva.** Leve ao menos uma por lançamento, já impressa e conferida. Para trocar no mesmo dia, só com um segundo anel pronto, de cauda colada e forro curado.
- **Sombra.** Deixe o foguete na sombra até a hora de lançar. No sol, a cauda já começa o voo quente.

## Pintura e conferência final

As três partes recebem primer e tinta juntas, para a cor sair igual. Espere pelo menos 5 a 7 dias depois da última resina, que é o tempo que o epóxi leva para ganhar a resistência total.

1. Monte os tubos e a cauda e passe a mão nas emendas. Corrija agora os degraus que sentir. Pinte junto as caudas reservas.
2. Lave tudo com água e esponja áspera. O epóxi pode soltar uma película cerosa que faz a tinta falhar ou não secar ([Epoxyworks](https://www.epoxyworks.com/amine-blush/)). Seque e passe álcool.
3. Desmonte. Tampe as bocas dos tubos, os furos e as áreas que ainda vão receber cola.
4. Dê 2 demãos finas de primer. Ele mostra os furinhos que faltou tapar: corrija com massa rápida automotiva e lixe.
5. Lixe com 400 d’água até ficar liso e lave de novo.
6. Pinte em demãos finas. Prefira cor clara nos tubos, porque a escura esquenta mais no sol. Na cauda, use tinta que aguente 100 °C.
7. Se for usar adesivo, espere a tinta curar 7 dias, ou de 15 a 30 se ela tiver solvente. Corte o adesivo em cada emenda, para o foguete continuar desmontando.

| Peça | Massa prevista, sem tinta |
| --- | --- |
| Tubo superior | 168 g |
| Tubo inferior | 160 g |
| Aletas, filetes e fibra de ponta a ponta | 141 g |
| Casca da cauda, em PETG-CF | 16,6 g |
| Forro da cauda | 3 g |

Pese cada peça pronta e anote. Os valores da tabela são de cálculo, e a simulação precisa ser corrigida com os pesos reais antes do voo.

## Fontes

- Medidas, furos e tolerâncias: desenho técnico da estrutura do Teiú, rev. 1.6, de 29/12/2026, folhas 4, 6, 7 e 8.
- Colagem sobre epóxi ainda pegajoso, limpeza e lixa 80: [manual da West System](https://aircraftspruce.com/catalog/pdf/WestSystemManual.pdf).
- Tempo de cura do epóxi: [ficha West System 105/206](https://www.westsystem.com/app/uploads/2026/08/WEST-SYSTEM-105-Epoxy-Resin-with-206-Slow-Hardener-Rev-2.pdf) e [folheto Araldite LY 1564](https://www.maxepoxi.com.br/pdf/araldite_ly1564_2954_2963.pdf). São resinas parecidas com a do kit, não a mesma. Vale sempre o rótulo do kit.
- Tubos de fibra sobre molde: [artigo da NAR](https://thisistheoldsite.nar.org/?p=817).
