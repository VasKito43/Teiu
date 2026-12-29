# Recuperação do Teiú, rev. 4

Texto de apoio aos `Desenhos_recuperacao_mola_Teiu.pdf` (5 folhas A3), ao `calculos_mola.txt` e ao `Calculo_forca_do_pino_rev4.pdf`.

**O que mudou na rev. 4 (29/12/2026):** a trava da coifa. Entram um servo mais forte, um disco com 2 bielas e guias mais longas para os pinos. A trava antiga podia emperrar. A coifa agora tem 2 peças, e a carga útil sai sem mexer no servo. A mola, o pistão, o cordão e o paraquedas não mudaram.

A primeira versão, de 13/12, usava carga de ejeção. Ela foi trocada por mola e servo em 17/12, e nada sobre a carga está neste pacote.

## Como funciona

1. No trilho, a mola está armada com 162 N e a coifa fica presa por 2 pinos de aço.
2. Um segundo depois do apogeu, o servo gira 35° e recolhe os pinos.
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

**Aceite a mola se:** o comprimento livre for 150 ±3 mm, o diâmetro externo até 63, o interno a partir de 54, e a força a 40 mm ficar entre 130 e 195 N. Menos que isso não separa bem. A trava foi calculada até 195 N.

O ø62 foi escolhido porque as porcas borboleta ficam dentro da mola. Com ø60 elas encostariam.

A mola de estoque dos anúncios, ø60 × 150 com 13 espiras, **não serve**: dá só 66 N. Outras opções comparadas estão em `compra_da_mola/`.

## Trava

O desenho está na folha 2. A coifa inteira está na folha 3 da estrutura rev. 1.6.

- Servo DS3235 no liberador da coifa, com um disco de ø20 e 2 bielas de alumínio, de 15,0 mm entre furos.
- Dois pinos de aço ø4 × 20 atravessam o tubo em x 262, a 0° e 180°. Cada um corre numa guia de 13,4 mm.
- Destravar é girar **35°** no sentido horário, olhando por trás. Os pinos recuam 3,0 e 2,1 mm. Eles saem do tubo com 0,75 mm.
- **Não passe de 35°.** Com atrito 0,3, o pino de 0° emperra a partir de 40°.
- O esforço pede de 6,0 a 7,1 kg·cm. O servo dá 29 a 5 V, e a versão mais fraca dá 23. A folga é de pelo menos 3,2 vezes.
- Travado, a força dos pinos passa pelo eixo do servo e não faz ele girar.

O atrito é suposto. O texto do cálculo mostra como medir o valor de verdade.

**Por que trocar:** na trava antiga, com MG996R e varetas, a guia era curta e a vareta puxava torta. Com atrito a partir de 0,22, o pino emperraria, com qualquer servo.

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

| Carga útil | Velocidade de separação | Apogeu provável e conservador |
| --- | --- | --- |
| 0,5 kg (projeto) | 4,8 m/s | 965 e 780 m |
| 0,8 kg | 4,5 m/s | 861 e 687 m |
| 1,0 kg | 4,4 m/s | 797 e 631 m |

As velocidades são sem perdas. Os apogeus são do modelo mais realista de `04_simulacao`, pelo RocketPy, em 29/12/2026.

## Montar e armar

1. Na bancada, conferir mola, garras, elos e costuras. Travar e destravar o servo 3 vezes.
2. Eletrônica fechada e tubo superior preso com os 4 M4. Pistão, mola e assento na tampa, com 3 parafusos. Elo 3 no grampo U da tampa, passando pelo furo do pistão.
3. Passar o cabo do servo pela tampa, a 315°, e prender na parede até x 300, com 30 mm de folga.
4. Armar: empurrar o pistão com um tubo de PVC DN50 de 400 mm até x 550 e pôr os 2 pinos de armar em x 560. **Ninguém na frente do tubo.**
5. Empacotar pela boca: cordão em Z, paraquedas dobrado e o trecho da coifa.
6. Elo 1 no grampo U da coifa. Ligar o conector do servo.
7. Servo em "destravado", encaixar a coifa na marca de 0°, servo em "travado". Ver os 2 pinos nos furos.
8. Carga útil na base do liberador, com 4 M3, e a casca por cima, com 4 M3.
9. Com o foguete em pé no trilho, ligar a eletrônica e confirmar que o servo está em "travado".
10. Só então tirar os 2 pinos de armar, que levam fita vermelha.
11. Depois do voo, conferir pinos, bielas e garras.

**A ordem dos passos 9 e 10 mudou.** Sem os pinos de armar, só a trava segura a mola. Um servo pode se mexer na hora em que é ligado, então os pinos de armar ficam no lugar até ele estar ligado e travado.

**Para trocar a carga útil** com o foguete montado: eletrônica desligada, pinos de armar no lugar e ninguém na frente. Tire os 4 M3 da casca, troque a carga e feche. O servo não se mexe.

## Testes em solo

1. Medir a mola e comprimir até o fim 3 vezes. Ela não pode encurtar mais de 2 mm.
2. Vinte ciclos da trava com a mola armada, medindo a corrente do servo. A coifa tem de sair sozinha em todos.
3. Ejeção completa, sem motor, com o foguete na horizontal sobre roletes. A coifa deve ir a 2 m ou mais.
4. Bater a base de 10 cm de altura num tapete, 10 vezes. A trava não pode soltar.
5. Repetir a trava depois de 1 hora no sol.
6. Pendurar 30 kg no cordão preso à coifa montada, com a base da carga útil presa.
7. Medir a força para puxar um pino, como explica o texto do cálculo. Acima de 8,2 kgf, com 10 kgf de carga de lado, melhorar a lubrificação antes de voar.

## Fontes

- [Manual de paraquedas de Knacke, NWC TP 6575](https://apps.dtic.mil/sti/pdfs/ADA247666.pdf)
- [Desempenho de paraquedas, aerodecelerator.org](https://mediawiki.aerodecelerator.org/index.php/Parachute_Performance)
- [Recuperação por mola, UFU, 2021](https://repositorio.ufu.br/bitstream/123456789/32169/1/DesenvolvimentoSistemaRecupera%c3%a7%c3%a3o.pdf)
