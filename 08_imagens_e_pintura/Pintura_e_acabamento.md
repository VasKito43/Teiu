# Imagens e pintura do Teiú

A pintura atual se chama **Couro + Bote**, de 25/12/2026. O corpo é laranja, com a cabeça do teiú de boca aberta no tubo de cima, a pele preta e branca subindo da cauda e as aletas só com a pele. A ponta da coifa e a cauda são pretas.

![Teiú com a pintura atual, na base de lançamento](couro_bote_na_base.jpg)

![Frente e os dois lados](couro_bote_tres_vistas.jpg)

As imagens são de um modelo 3D feito com as medidas reais do foguete e da base. Por fora, ele é igual ao desenho rev. 1.3, já com os botões de trilho novos (D5). Desde a rev. 1.6, a coifa tem também 4 parafusos em x 240, que não aparecem nas imagens.

## O que a equipe pediu

- Foguete majoritariamente laranja, com alguma coisa do teiú. Nesta versão, o laranja cobre cerca de 56% do corpo.
- Logo da UTFPR e nome da Slipspace, a equipe.
- Sem logo nas aletas. O emblema redondo da Slipspace fica só na faixa branca, dos dois lados da logo da UTFPR.

O caminho até aqui, com as 5 opções e as versões recusadas, está em `99_versoes_antigas/pintura`.

## O que tem nesta pasta

| Item | O que é |
| --- | --- |
| `couro_bote_*.jpg` | foguete na base, de perto, e em três vistas |
| `arte_aberta/tubo_242x1178mm.png` | arte da volta inteira, da ponta à cauda, em 254 dpi |
| `arte_aberta/aleta_duas_faces.png` | arte das duas faces da aleta, em 254 dpi |
| `logos` | nome e emblema da Slipspace e logo da UTFPR |
| `scripts` | programas que geram a arte e as imagens |

**A arte aberta ainda não serve para mandar imprimir.** A borda dela passa no meio da cabeça e do nome de trás, e faltam a sobreposição, os cortes e os furos. O arquivo de impressão precisa ser feito com o diâmetro externo medido no tubo pronto.

## Como passar para o foguete de verdade

A proposta é adesivo impresso nos tubos e nas aletas, e tinta na coifa e na cauda. Os tubos são retos, então o adesivo veste sem ruga. A coifa é curva para os dois lados e enrugaria. O método ainda não foi escolhido pela equipe.

1. **Superfície.** Com as aletas coladas e os furos feitos: massa de epóxi com microesfera, lixa 220, primer e lixa 400 d'água. O passo a passo está em `01_estrutura/Carenagem_passo_a_passo.pdf`.
2. **Tinta.** Coifa laranja com a ponta preta. Cauda, filetes e bordas das aletas pretos. Na cauda, use tinta que aguente 100 °C. Imprima antes uma amostra do adesivo e peça a tinta laranja igual a ela.
3. **Espera.** Pelo menos [7 dias antes do adesivo, ou de 15 a 30 se a tinta for à base de solvente](https://ferax.com.br/blog/vinil-adesivo-jato-tinta/vinil-pode-ser-colado-em-superficies-com-pintura-recente/).
4. **Adesivo.** Vinil branco de 0,10 mm, impresso e laminado com brilho. Uma gráfica online cobra [a partir de R$ 77/m²](https://www.revendareisgrafica.com.br/categoria/adesivos/adesivos-laminados). Pelas contas, 1 m² dá um jogo completo e um reserva.
5. **Aplicação.** Limpe com álcool isopropílico, cole com espátula e deixe a emenda na lateral. Nas aletas, pare uns 3 mm antes do bordo de ataque e sele com verniz, para o vento não levantar.

## Cuidados

- **A coifa precisa abrir.** O adesivo não pode cruzar a junta em x 250 nem cobrir os pinos da trava em x 262.
- **A casca da coifa também sai**, para mexer na carga útil. Não cubra com tinta grossa, massa ou verniz os 4 parafusos em x 240. Pinte a casca separada, com os furos protegidos.
- Corte o adesivo também em x 690, 710 e 1128, para o foguete continuar desmontando.
- Deixe livres os furos de pressão e das chaves (x 700), a ventilação (x 445), os pinos de armar (x 560) e os parafusos.
- **Peso:** a pintura completa deve somar de 80 a 100 g (estimativa). A simulação mais realista tem 100 g de folga para a construção à mão, e isso gasta quase tudo. Pese antes e depois.
- **Calor:** preto esquenta mais no sol, e a coifa é de PETG-CF, que amolece perto de 74 °C. Deixe o foguete na sombra até a hora de voar.
- **Direitos:** a cabeça do teiú foi tirada de uma foto com a marca do Portal das Missões. Antes de usar no foguete ou publicar, peça autorização a eles ou redesenhe a cabeça do zero.
