# Recuperação do Teiú, rev. 3

Texto de apoio aos `Desenhos_recuperacao_mola_Teiu.pdf` (5 folhas A3) e ao `calculos_mola.txt`.

A primeira versão, de 13/12, usava carga de ejeção. Ela foi trocada por mola e servo em 17/12, e nada sobre a carga está neste pacote.

## Como funciona

1. No trilho, a mola está armada com 162 N e a coifa fica presa por 2 pinos de aço.
2. Um segundo depois do apogeu, o servo gira 30° e recolhe os pinos.
3. A mola empurra o pistão, o pacote e a coifa a uns 4 m/s.
4. O cordão estica, o paraquedas abre e tudo desce junto. A coifa nunca se solta: fica amarrada no cordão.

**Um paraquedas só.** Em 21/12 a equipe decidiu abrir o principal no apogeu, sem drogue. Os desenhos ainda mostram a configuração B, com drogue. Ignore essa parte.

## Mola

| Item | Valor |
| --- | --- |
| Material | aço mola 65Mn, fio de 3,5 mm |
| Diâmetro externo e interno | 62 e 55 mm |
| Comprimento livre | 150 mm |
| Espiras | 7 no total, 5 ativas, pontas fechadas e retificadas |
| Rigidez | 1,47 N/mm |
| Armada | 40 mm de altura, 162 N, 8,9 J |
| Tensão armada | 610 MPa, 39% do limite estimado |
| Massa | cerca de 97 g |

**Aceite a mola se:** o comprimento livre for 150 ±3 mm, o diâmetro externo até 63, o interno a partir de 54, e a força a 40 mm ficar entre 130 e 195 N. Menos que isso não separa bem. Mais que isso pesa no servo.

O ø62 foi escolhido porque as porcas borboleta ficam dentro da mola. Com ø60 elas encostariam.

A mola de estoque dos anúncios, ø60 × 150 com 13 espiras, **não serve**: dá só 66 N. Outras opções comparadas estão em `compra_da_mola/`.

## Trava

- A coifa mudou em 24/12: agora é inteira impressa, com a espiga na mesma peça. Pinos, servo e antepara ficam no mesmo lugar, mas as folhas da recuperação ainda mostram a coifa antiga. Vale a folha 3 da estrutura rev. 1.3.
- Servo MG996R na base da coifa, com chifre duplo e 2 varetas de aço de ø1,5.
- Dois pinos de aço ø4 × 20 atravessam o tubo em x 262, a 0° e 180°.
- Com 30° de giro, os pinos recuam 3,8 e 5,1 mm.
- O esforço pede 5,3 kg·cm. O servo dá 9,4 a 4,8 V, então a folga é de 1,8 vez.

## Comando do servo

Ainda **não está projetado**. O altímetro RRC3 não gera sinal de servo. A ideia é uma placa própria com ESP32-C3, sensor BMP280, UBEC de 5 V e LiPo 2S, e uma reserva de 30 g na massa.

## Cordão

Fita tubular de náilon de 16 mm, com 15 kN de ruptura e 4,0 m de comprimento, com laçadas costuradas em vez de nós:

- da coifa ao paraquedas, 1,3 m
- do paraquedas ao corpo, 2,7 m, passando pelo furo ø24 do pistão

As duas partes pendem em alturas diferentes e não batem uma na outra.

**Por que náilon e não Kevlar?** O náilon estica uns 25% e amortece o tranco. O Kevlar estica só 2%, e o mesmo tranco vira quase o triplo de força.

## Paraquedas

Cruz de 2,10 × 0,70 m, feita com duas tiras cruzadas. Área de tecido de 2,45 m² e massa de uns 220 g. Desce a 5,3 m/s com o Cd de 0,75, que é estimado.

| Formato | Tranco de abertura | Balanço | Costura |
| --- | --- | --- | --- |
| **Cruz (escolhido)** | 1,1 a 1,2 | até 3° | fácil, 2 tiras retas |
| Circular plano | 1,7 | 10 a 40° | muito fácil |
| Hemisférico | 1,6 | 10 a 15° | média, 12 gomos curvos |
| Toroidal | - | baixo | difícil, melhor comprar |

**Confecção**

1. Ripstop de náilon de 40 a 45 g/m², cortado com faca quente para não desfiar.
2. Bainha dupla de 10 mm em todas as bordas antes de juntar as tiras. Linha de poliéster, ponto zigue-zague.
3. Costurar o contorno do quadrado central e as duas diagonais.
4. Fita de náilon de 12 mm nas bordas compridas, de ponta a ponta, com laçada de 25 mm em cada ponta. Reforço triangular em cada canto.
5. Oito linhas de 2,10 m, de náilon trançado de 2 mm e 100 kgf, com diferença máxima de 10 mm entre elas.
6. As linhas se juntam num elo de 4 mm, ligado a um destorcedor.
7. Prova: 50 kg pendurados por 10 segundos.

**Dobra:** junte os 4 braços um sobre o outro, dobre no comprimento até uns 60 mm de largura, deite as linhas esticadas por cima e dobre em Z.

**Força de abertura:** no pior caso calculado, com vento de 8 m/s, chega a 1,5 kN. Todas as ferragens foram verificadas para isso. O esperado é de 0,3 a 0,5 kN.

## Se a carga útil aumentar, a mola precisa ser mais forte?

Não. O que muda é a velocidade de separação e o apogeu:

| Carga útil | Velocidade de separação | Apogeu nominal e conservador |
| --- | --- | --- |
| 0,8 kg | 4,6 m/s | 967 e 787 m |
| 1,0 kg | 4,4 m/s | 897 e 726 m |

As velocidades são sem perdas.

## Montar e armar

1. Na bancada, conferir mola, garras, elos e costuras. Travar e destravar o servo 3 vezes.
2. Eletrônica fechada e tubo superior preso com os 4 M4. Pistão, mola e assento na tampa, com 3 parafusos. Elo 3 no grampo U da tampa, passando pelo furo do pistão.
3. Passar o cabo do servo pela tampa, a 315°, e prender na parede até x 300, com 30 mm de folga.
4. Armar: empurrar o pistão com um tubo de PVC DN50 de 400 mm até x 550 e pôr os 2 pinos de armar em x 560. **Ninguém na frente do tubo.**
5. Empacotar pela boca: cordão em Z, paraquedas dobrado e o trecho da coifa.
6. Elo 1 no grampo U da coifa. Ligar o conector do servo.
7. Servo em "destravado", encaixar a coifa na marca de 0°, servo em "travado". Ver os 2 pinos nos furos.
8. Tirar os 2 pinos de armar, que levam fita vermelha.
9. Só ligar a eletrônica com o foguete em pé no trilho.
10. Depois do voo, conferir pinos, varetas e garras.

## Testes em solo

1. Medir a mola e comprimir até o fim 3 vezes. Ela não pode encurtar mais de 2 mm.
2. Vinte ciclos da trava com a mola armada. A coifa tem de sair sozinha em todos.
3. Ejeção completa, sem motor, com o foguete na horizontal sobre roletes. A coifa deve ir a 2 m ou mais.
4. Bater a base de 10 cm de altura num tapete, 10 vezes. A trava não pode soltar.
5. Repetir a trava depois de 1 hora no sol.
6. Pendurar 30 kg no cordão preso à coifa montada.

## Fontes

- [Manual de paraquedas de Knacke, NWC TP 6575](https://apps.dtic.mil/sti/pdfs/ADA247666.pdf)
- [Desempenho de paraquedas, aerodecelerator.org](https://mediawiki.aerodecelerator.org/index.php/Parachute_Performance)
- [Recuperação por mola, UFU, 2021](https://repositorio.ufu.br/bitstream/123456789/32169/1/DesenvolvimentoSistemaRecupera%c3%a7%c3%a3o.pdf)
