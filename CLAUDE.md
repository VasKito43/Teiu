# Contexto para o Claude: foguete Teiú

Leia este arquivo inteiro antes de responder. Ele resume o estado do projeto em 27/12/2026. Os textos completos estão em cada pasta, em `.md`, e reunidos em `TODOS_OS_TEXTOS.md`.

> **Sobre este texto:** ele veio do pacote de 26/12, montado antes do motor rev. 10, e não estava mais nesta pasta. Em 27/12 voltou, atualizado só no que a cauda impressa muda e nos nomes dos arquivos. Sobre o motor e o propelente, vale o que está em `10_motor` e `09_propelente`.

## O projeto em um parágrafo

Minifoguete de cerca de 1 km de apogeu, ø77 × 1.178 mm, com motor sólido classe I (versão atual em `10_motor`). É um **modelo de teste** feito por uma equipe de estudantes, com professor responsável. A versão para a LASC vem no ano seguinte. Tubos de fibra de vidro, coifa inteira impressa, cauda impressa e descartável (uma por lançamento), discos de compensado naval e alumínio, peças impressas em PETG-CF. A recuperação é por mola e servo, com um paraquedas em cruz no apogeu. Nada foi fabricado, pesado ou testado ainda: os números são de projeto e simulação.

## Fonte da verdade

| Assunto | Arquivo |
| --- | --- |
| Medidas da estrutura | `01_estrutura/Desenho_tecnico_estrutura_Teiu_rev1.5.pdf` e `01_estrutura/scripts/py/teiu.py` |
| Texto da estrutura | `01_estrutura/Estrutura_rev1.5.md` |
| Fabricar tubos, aletas e cauda | `01_estrutura/Carenagem_passo_a_passo.md` |
| Coifa, discos, insertos e impressão | `01_estrutura/Coifa_discos_e_insertos.md` |
| Coifa em 3D | `01_estrutura/coifa_impressa_3D/` (modelo em `scripts/py/coifa3d.py`) |
| Cauda em 3D | `01_estrutura/cauda_impressa_3D/` (modelo em `scripts/py/cauda3d.py`) |
| Botão de trilho | `01_estrutura/botao_de_trilho_D5/` (medidas em `scripts/py/botao1p.py`) |
| Recuperação | `02_recuperacao/calculos_mola.txt`, os desenhos e `Recuperacao_rev3.md` |
| Base | `03_base_de_lancamento/Plano_da_base.md` e `scripts/base.py` |
| Voo previsto | `04_simulacao/openrocket/Teiu_atualizado_2026-12-27_cauda_impressa.ork` e `Simulacao.md` |
| Pintura e imagens | `08_imagens_e_pintura/Pintura_e_acabamento.md` |
| Preços e quantidades | `05_compras/Lista_de_compras_Teiu.xlsx` |
| O que falta decidir ou fazer | `00_geral/Pendencias.md` |
| Por que cada coisa é assim | `00_geral/Historico_de_decisoes.md` |

`99_versoes_antigas/` é só histórico. Não tire medidas de lá.

## Convenções

- Estações `x` em mm a partir da ponta da coifa.
- Ângulos no sentido horário, olhando o foguete por trás, com 0° na aleta 1.
- Peça que desliza no tubo: diâmetro interno medido menos 0,3 mm. Peça colada: menos 0,2 mm. O projeto supõe diâmetro interno de 75,1 mm.
- Caso nominal, ou "A nominal": motor 100% e vento de 2 m/s. Conservador: motor a 90% e vento forte.

## Estações principais

Coifa 0-250 e espiga 250-278, numa peça só. Pinos da trava 262. Antepara da coifa 278-290. Baia de recuperação 290-594. Furo de ventilação 445. Pinos de armar 560. Tampa da baia 594-606. Luva 600-756. Eletrônica 606-756. Quatro M4 em 665. Anel de chaves 690-710. Tubo superior 250-690. Tubo inferior 710-1128. Anel de empuxo 756-774. Espaçador 768-817. Motor 811-1178,4. Anel de centragem 1127-1135. Aletas 1004-1114. Anel traseiro 1116-1144. Cauda 1128-1178.

## Regras e preferências da equipe

- Responder em português do Brasil, direto, com o resultado primeiro e palavras simples.
- Não há torno. Há cortadora a laser de CO2 e impressora 3D Creality K1 Max com bico endurecido. Peça de torno vai para fora, de preferência com pedido pela internet.
- Preferir peça comprada pronta a fabricar. Preços do Mercado Livre e do AliExpress, com link.
- Desenhos técnicos em folha A3, coloridos por material, com cotas em mm. Peças pequenas também em STL e STEP.
- Sem localizadores caros e sem Jolly Logic no modelo de teste.
- Coifa sem fibra: uma peça só, impressa em PETG-CF, com acabamento por fora.
- Cauda impressa em PETG-CF, parede de 1,2 mm, trocada a cada lançamento. Colada com silicone nos discos de alumínio, para o anel ser reaproveitado (decisão de 27/12).
- Um paraquedas só, aberto no apogeu, sem drogue.
- Pintura majoritariamente laranja, com alguma coisa do teiú, a logo da UTFPR e o nome da Slipspace (a equipe). Sem logo nas aletas. O lagarto inteiro agarrado no foguete foi recusado.
- Botão de trilho: redondo, em uma peça só. Cada um tem de aguentar sozinho o peso do foguete. As camadas da impressão não podem raspar no trilho. O foguete não pode balançar, mas folga apertada demais trava. Não depender de lixar peça pequena. Oferecer uma versão impressa e uma de metal.
- Fazer a base nas duas versões, trilho inteiro e emendado.

## Armadilhas: onde os arquivos ainda discordam

1. **Botão dianteiro.** As folhas 1, 2, 5 e 6 da estrutura mostram o botão 1010 em x 740. A proposta atual (D5) usa x 665 e x 1122. **Não mandar furar x 740**, que é o furo B1 da folha 6.
2. **Parafuso do botão.** O D5 pede M4×20 de cabeça chata. O desenho cita M4×14 e a lista cita M4×16. Nenhum dos dois serve no D5.
3. **Mola.** A atual é ø62 × 150, fio 3,5, 7 espiras no total (5 ativas), sob medida. A lista de compras ainda fala em ø60 × 150. A folha 1 da estrutura cita "recuperação rev. 2"; a atual é a rev. 3.
4. **Drogue.** As folhas da recuperação ainda mostram o drogue na configuração B. Ele saiu em 21/12.
5. **Discos quentes** do anel traseiro são de **alumínio** 2 mm. A lista de compras ainda fala em G10 em duas linhas. **As medidas mudaram na rev. 1.5:** Q1 74,1; Q2 73,9; Q3 73,6; Q4 73,2; Q5 72,8; Q6 72,3; Q7 71,9; Q8 71,3. Não cortar pela medida antiga, que é 1,2 mm maior.
6. **Motor nos `.ork` antigos.** Os da pasta `02_recuperacao` usam o motor `Teiu-I420EG9`, que não veio no pacote, e ainda têm a cauda de fibra. Para simular com eles, troque o motor como explica o `Simulacao.md`.
7. **RocketPy.** O notebook usa a estrutura rev. 1.2 ideal. O `.ork` atualizado tem hipóteses mais realistas, a coifa e a cauda novas. Os números dos dois estão em `Simulacao.md`.
8. **Dimensões do desenho** saem dos scripts. Se mudar `teiu.py`, os `.ork` e os textos não mudam sozinhos.
9. **Coifa nas folhas da recuperação.** Elas ainda mostram a coifa com fibra e a espiga colada. Vale a folha 3 da estrutura rev. 1.5.
10. **Inserto da luva.** A folha 5 mostra furo de ø5,6. O inserto comprado pede ø4,4. Na coifa isso já está certo.
11. **Temperatura da cauda.** O anel pode chegar a uns 70 °C no pouso e 100 °C minutos depois (estimativa, sem medição). O PETG-CF amolece perto de 70 °C, e por isso a cauda é descartável. A folha 7 da rev. 1.5 traz isso. As folhas antigas falam em 30 a 40 °C acima do ambiente, que só vale até o pouso.
12. **Passo a passo da carenagem.** Foi escrito em 26/12, com a parte 3 (cauda) refeita em 27/12, e ninguém testou. Traz escolhas que o desenho não tem: tecido das aletas a 45°, um vão por vez logo depois do filete, e o forro da cauda em 6 gomos.
13. **Arte da pintura.** O arquivo aberto não está pronto para impressão: a borda corta a cabeça e o nome, e falta o diâmetro medido do tubo.
14. **Arquivos 3D que não existem:** anéis-guia das aletas, luva, anel de chaves, trenó, pistão e assento. Não diga que estão no pacote.
15. Os textos antigos falam em impressora H2D. As peças do foguete são feitas na K1 Max.
16. **Forro da cauda.** Com a parede de 1,2 mm, ele encosta na cabeça dos 3 parafusos M3 se não tiver os recortes de 10 × 5 mm a 0°, 120° e 240°.
17. **Pintura da cauda.** O texto da pasta `08_imagens_e_pintura` é de quando ela era de fibra.

## O que não está no pacote

Propelente, fabricação do motor e carga pirotécnica de recuperação ficaram de fora de propósito. Não invente esses dados, não tente deduzi-los da curva de empuxo e não os trate como falha do pacote. Se alguém perguntar, diga que não estão aqui e que o caminho é o responsável da equipe e o professor.

## Como trabalhar com os scripts

- Estrutura: `cd 01_estrutura/scripts/py && python3 gerar_todas.py` cria a pasta `saida/` com as 9 folhas e os DXF. Precisa de `matplotlib` e `ezdxf`.
- Recuperação: `cd 02_recuperacao/scripts/py && python3 gerar_mola.py` cria `saida/` com as 5 folhas. Precisa de `matplotlib` e do programa `pdfunite`.
- `geom_motor.py` traz só o contorno externo do motor. Os desenhos deste pacote foram gerados com ele.
- Coifa: `python3 coifa3d.py pasta` gera STL e STEP, e `python3 verifica_coifa.py pasta` confere encaixes. Precisa de `cadquery` e `trimesh`.
- Cauda: `python3 cauda3d.py pasta` gera STL e STEP, e `python3 verifica_cauda.py pasta` confere medidas e encaixes.
- Botão, garra e vista em corte da coifa precisam de `cadquery` e `vtk`.
- Pintura: `08_imagens_e_pintura/scripts/artes6.py` gera a arte e `estudio6.py` e `cena6.py` geram as imagens. Ver o `LEIA.txt` de lá.
- Os `.java` rodam com o `.jar` do OpenRocket 24.12 no classpath.
- `edit_rev1.py`, `edit_rev14.py`, `edit_rev15.py` (cauda impressa), `edit_rev3.py`, `Build.java` e `CoifaInteira.java` mostram como cada `.ork` foi montado. Alguns partem de um arquivo anterior que não veio.

## Antes de afirmar

- Diga quando um número é estimado. São estimados: carga útil de 500 g, eletrônica de 150 g mais 30 g do comando do servo, Cd do paraquedas de 0,75, toda a curva de empuxo, as massas das peças e as temperaturas do anel traseiro e da cauda.
- Regras e preços mudam. Confira de novo o manual da LASC (o de 2027 ainda não tinha saído), a ICA do DECEA e os links de compra.
- Em voo, o que decide é teste em solo. Não trate simulação como aprovação para voar.
