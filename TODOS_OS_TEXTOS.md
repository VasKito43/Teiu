<!-- Cópia reunida dos textos do pacote do foguete Teiú, 26/12/2026, atualizada em 27/12/2026 com a cauda impressa. Os originais estão nas pastas. -->


---

<!-- arquivo: CLAUDE.md -->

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


---

<!-- arquivo: LEIA-ME.md -->

# Foguete Teiú: leia primeiro

Pacote de 26/12/2026, atualizado em 27/12, com tudo que foi definido até aqui sobre o Teiú: desenhos, arquivos 3D, arquivos de corte, passo a passo de fabricação, simulações, imagens, lista de compras e as decisões e explicações das conversas.

**Novo em 27/12:** a cauda deixou de ser de fibra. É impressa em PETG-CF, descartável, uma por lançamento (estrutura rev. 1.5). **Os discos de alumínio Q1 a Q8 mudaram de medida: não cortem pela antiga.**

**Novo em 26/12:** passo a passo da carenagem, imagens e pintura do foguete, e a estrutura com a coifa inteira impressa em 3D. Use este pacote e descarte os anteriores.

> **Sobre este texto:** ele veio do pacote de 26/12, montado antes do motor rev. 10, e não estava mais nesta pasta. Em 27/12 voltou, atualizado só no que a cauda impressa muda e nos nomes dos arquivos. Sobre o motor e o propelente, vale o que está em `10_motor` e `09_propelente`.

## O que não está aqui

Este pacote **não está completo** nestes pontos, e isso é de propósito:

- **Propelente**: nada sobre preparo, materiais ou compra.
- **Fabricação do motor**: desenhos, medidas internas e cálculos do motor. Aqui só há o contorno externo dele nos desenhos e os dados que as simulações usam, como a curva de empuxo e as massas. Nas folhas antigas, o motor foi apagado dos cortes.
- **Carga pirotécnica de recuperação**: a primeira versão da recuperação (13/12) usava carga de ejeção e foi trocada por mola e servo. O preparo e a dosagem dessa carga não entraram, nem os desenhos antigos que tratam disso.

Quem precisar desses assuntos deve falar com o responsável da equipe e com o professor.

## A ideia do projeto

![Teiú com a pintura atual, na base de lançamento](08_imagens_e_pintura/couro_bote_na_base.jpg)

O Teiú é um minifoguete de cerca de 1 km de apogeu, pensado a partir das regras da LASC (Latin American Space Challenge). O que está sendo construído agora é o **modelo de teste**. A versão da competição fica para o ano seguinte, com o que for aprendido neste voo. Por isso ele ainda não leva itens caros, como localizadores.

O foguete desmonta em módulos: coifa, tubo da recuperação, tubo do motor com a eletrônica, e cauda. O motor entra por trás. No apogeu, um servo solta a coifa, uma mola empurra o paraquedas para fora e tudo desce preso no mesmo cordão.

![Conjunto geral do Teiú, folha 1 do desenho técnico](01_estrutura/previas_png/folha1.png)

## Números principais

| Item | Valor |
| --- | --- |
| Comprimento e diâmetro | 1.178 mm, ø77 mm |
| Massa sem motor | 2,43 kg no projeto; 2,52 kg na simulação mais realista |
| Massa no lançamento | 3,61 kg no projeto; 3,70 kg na mais realista |
| Carga útil prevista | 500 g, dentro da coifa |
| Coifa | uma peça só, impressa em PETG-CF com parede de 2 mm, sem fibra |
| Tubos | fibra de vidro, 4 camadas de 200 g/m², parede de 0,95 mm |
| Cauda | impressa em PETG-CF com parede de 1,2 mm, 16,6 g, trocada a cada lançamento |
| Aletas | 4, de G10/FR-4 de 2 mm com 1 camada de fibra de ponta a ponta |
| Recuperação | 1 paraquedas em cruz de 2,10 m, aberto no apogeu, descida a 5,3 m/s |
| Motor | ver `10_motor`; ainda sem queima estática |
| Apogeu provável | 985 m, com pouso a uns 610 m |
| Apogeu conservador | 797 m (motor 10% mais fraco e vento de 6 m/s), com pouso a uns 1,3 km |
| Estabilidade no lançamento | 2,76 calibres |
| Trilho | 4 m, perfil 40×40, a 85° do chão |
| Pintura | Couro + Bote: laranja, com a cabeça e a pele do teiú, UTFPR e Slipspace |

Todos os números vêm de cálculo e simulação. Nenhuma peça foi pesada nem testada ainda.

## Como as pastas estão organizadas

| Pasta | O que tem | Comece por |
| --- | --- | --- |
| `00_geral` | Histórico de decisões e lista do que falta | `Pendencias.pdf` |
| `01_estrutura` | Desenho técnico, passo a passo da carenagem, DXF para o laser, coifa, cauda e botão de trilho (STL e STEP) | `Desenho_tecnico_estrutura_Teiu_rev1.5.pdf` e `Carenagem_passo_a_passo.pdf` |
| `02_recuperacao` | Desenhos da mola, trava por servo e paraquedas, cálculos e simulações | `Desenhos_recuperacao_mola_Teiu.pdf` |
| `03_base_de_lancamento` | Duas versões da base, garra e régua do ângulo | `Plano_da_base.pdf` |
| `04_simulacao` | OpenRocket (.ork e .eng) e RocketPy (notebook) | `Simulacao.pdf` |
| `05_compras` | Lista de compras com preços e avisos do que mudou | `Lista_de_compras_Teiu.xlsx` |
| `06_competicoes_e_regras` | LASC, BAR e outras | `Competicoes_e_regras.pdf` |
| `07_permissoes_voo_de_teste` | Aeronáutica, Exército, local e AEB. Não está nesta pasta: ficou só no `.zip` de 26/12 | `Permissoes_voo_de_teste.pdf` |
| `08_imagens_e_pintura` | Imagens do foguete, arte da pintura, logos e como pintar | `Pintura_e_acabamento.pdf` |
| `99_versoes_antigas` | Revisões anteriores, só para consulta. As mais antigas ficaram no `.zip` de 26/12 | `LEIA.txt` |

Os textos existem em PDF, para ler, e em `.md`, que é o mesmo texto num formato que o Claude lê melhor.

## Qual arquivo vale hoje

| Assunto | Versão atual |
| --- | --- |
| Estrutura | rev. 1.5 (27/12/2026), com a coifa inteira impressa e a cauda impressa, descartável |
| Fabricação da carenagem | `01_estrutura/Carenagem_passo_a_passo.pdf` (27/12/2026) |
| Pintura | Couro + Bote, sem logo nas aletas (25/12/2026) |
| Recuperação | rev. 3 (20/12/2026), com um paraquedas só (decisão de 21/12) |
| Base de lançamento | rev. 1 (24/12/2026), nas duas versões |
| Botão de trilho | detalhe D5 (24/12/2026), proposta ainda não passada para as folhas da estrutura |
| OpenRocket | `04_simulacao/openrocket/Teiu_atualizado_2026-12-27_cauda_impressa.ork` |

**Não fabrique nada a partir de `99_versoes_antigas`.**

## Cuidados antes de fabricar

1. **Não faça o furo B1** (x 740, a 30 mm da frente do tubo inferior). A folha 6 da estrutura ainda mostra ali o botão dianteiro antigo. O novo vai em x 665, num parafuso que já existe.
2. **Meça o tubo pronto antes de imprimir** as peças que encaixam nele. Peça que desliza é o diâmetro interno menos 0,3 mm, e peça colada é menos 0,2 mm. Na coifa, imprima e teste antes a prova de 46 mm (`01_estrutura/coifa_impressa_3D`).
3. **G10, PVC, policarbonato e alumínio não vão no laser.** Só o compensado naval vai. **Os discos de alumínio têm medida nova na rev. 1.5**, 1,2 mm menor no diâmetro: não corte pela antiga.
4. **A mola armada guarda 9 J.** Ninguém fica na frente do tubo com ela armada.
5. **A cauda é descartável.** O PETG-CF amolece perto de 70 °C, e o anel de alumínio pode passar disso depois do pouso (estimativa). Use uma cauda nova por lançamento, leve ao menos uma reserva e deixe o foguete na sombra até a hora de lançar. A queima estática do motor deve ser feita com uma cauda montada, para medir a temperatura.
6. Leia `00_geral/Pendencias.pdf` antes de comprar ou cortar. Ainda faltam arquivos 3D de algumas peças, como os anéis que alinham as aletas.

## Como abrir cada tipo de arquivo

- `.ork`: OpenRocket 24.12. Copie os dois `.eng` de `04_simulacao/openrocket` para `%APPDATA%\OpenRocket\ThrustCurves` antes de simular.
- `.ipynb`: Google Colab ou Jupyter.
- `.stl`: fatiador da impressora. `.step`: qualquer programa de CAD e o torneiro.
- `.dxf`: programa da cortadora a laser.
- `scripts/`: programas em Python e Java que geraram os desenhos. Só interessa a quem for mudar medidas.

## Para usar este pacote no Claude

Abra uma conversa nova, anexe o `.zip` (ou a pasta) e peça: "Leia o `CLAUDE.md` e o `LEIA-ME.md` antes de responder." O `CLAUDE.md` resume o estado do projeto, as regras da equipe e os erros mais fáceis de cometer.

Se ele não aceitar o `.zip`, anexe só o `TODOS_OS_TEXTOS.md`. Ele junta num arquivo o contexto, todos os textos das pastas e os cálculos da mola. Depois anexe os desenhos do assunto que for tratar. Cada conversa aceita até 20 arquivos.


---

<!-- arquivo: 00_geral/Historico_de_decisoes.md -->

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


---

<!-- arquivo: 00_geral/Pendencias.md -->

# O que falta no Teiú

Situação em 27/12/2026.

> **Sobre este texto:** ele veio do pacote de 26/12, montado antes do motor rev. 10, e não estava mais nesta pasta. Em 27/12 voltou, atualizado só no que a cauda impressa muda e nos nomes dos arquivos. Sobre o motor e o propelente, vale o que está em `10_motor` e `09_propelente`.

## Decisões da equipe

- [ ] **Aprovar o botão de trilho D5.** Se aprovado, ele entra nas folhas da estrutura e na lista de compras, com a frente em x 665 e o de trás em x 1122. Até lá, não furar x 740.
- [ ] **Escolher a versão da base.** Se há como levar uma barra de 4 m, a sem emenda é a melhor.
- [ ] **Dizer como é o chão do local.** O plano usa estacas em terra firme. Em piso duro, entram 30 kg de areia em cada pé.
- [ ] **Escolher onde lançar.** Ver `06_competicoes_e_regras` e `07_permissoes_voo_de_teste`.
- [ ] **Revisar o passo a passo da carenagem** (`01_estrutura/Carenagem_passo_a_passo.pdf`). A parte 3, da cauda, foi refeita em 27/12.
- [ ] **Decidir se vale montar um segundo anel traseiro.** O silicone e o forro pedem 24 horas cada um. Sem um segundo anel pronto, não dá para trocar a cauda e voar de novo no mesmo dia.
- [ ] **Escolher como pintar.** A arte está pronta, mas não se decidiu entre adesivo impresso e tinta. Ver `08_imagens_e_pintura`.
- [ ] **Confirmar a carga útil.** O projeto usa 500 g. Um resumo das regras da LASC fala em 800 g. Para o voo de teste, 500 g basta.

## Projeto

- [ ] Definir o circuito que comanda o servo. A lista prevê ESP32-C3, BMP280, UBEC de 5 V e LiPo 2S. O altímetro RRC3 não aciona servo.
- [ ] Desenhar em 3D as peças impressas que ainda só existem no desenho em PDF:
  - 2 anéis-guia das aletas (o passo a passo da carenagem depende deles)
  - anel-gabarito de furação
  - luva da baia (furo do inserto de ø4,4 para o inserto comprado, e não ø5,6)
  - anel de chaves e trenó
  - pistão e assento da mola
  - suporte do conector do servo
- [ ] Definir como prender a carga útil dentro da coifa. Ela entra por trás e só passa até ø41.
- [ ] Atualizar a coifa nas folhas da recuperação, que ainda mostram a espiga colada.
- [ ] Passar a mola da recuperação rev. 3 e o botão D5 para as folhas da estrutura.
- [ ] Tirar o drogue das folhas da recuperação.
- [ ] Tirar o furo B1 da folha 6.
- [ ] Fazer o arquivo de impressão do adesivo, com o diâmetro externo medido, a emenda na lateral, os cortes nas juntas e os furos.
- [ ] Pedir autorização ao Portal das Missões para usar a cabeça do teiú, ou redesenhá-la.
- [ ] Medir placas, bateria e chaves reais antes de imprimir o trenó.

## Compras

- [ ] Corrigir a lista antes de fechar o pedido: ver a coluna "Atenção" em `05_compras/Lista_de_compras_Teiu.xlsx`.
- [ ] Confirmar com o vendedor da mola: ø62 externo, 150 mm livre, 7 espiras no total, fio 3,5, pontas fechadas e retificadas. O prazo é de cerca de 30 dias.
- [ ] Cotar o botão torneado. O desenho e os textos prontos estão em `01_estrutura/botao_de_trilho_D5/`. Nada foi enviado ainda.
- [ ] Comprar o material da pintura escolhida, que ainda não está na lista. Ver `05_compras/Compras.pdf`.
- [ ] Conferir a placa de G10 na chegada: cerca de 200 g, e a ponta do ferro de solda não pode derreter o material.

## Fabricação, na ordem

1. Laminar os dois tubos e medir o diâmetro interno e o externo.
2. Imprimir a prova de encaixe da coifa, testar no tubo e só depois imprimir a coifa e as outras peças com as medidas corrigidas.
3. Cortar o disco de teste e depois os discos de compensado e de alumínio. **Os de alumínio têm medida nova na rev. 1.5: não cortar pela antiga.**
4. Montar o tubo inferior: luva, anel de empuxo, aletas.
5. Imprimir as caudas (a do voo e ao menos uma reserva), medir, pesar e colar uma no anel traseiro com silicone. Depois, o forro com os 3 recortes.
6. Esperar de 5 a 7 dias, pintar e aplicar o adesivo.
7. Pesar tudo, medir o CG e corrigir o `.ork`.

## Testes em solo antes do primeiro voo

- [ ] Botão de trilho com 12 kg pendurados.
- [ ] Mola: comprimento e força a 40 mm, e três compressões até o fim.
- [ ] Trava: 20 ciclos com a mola armada, também depois de 1 h no sol.
- [ ] Ejeção completa com o foguete na horizontal, filmada.
- [ ] Batida de 10 cm de altura, 10 vezes, sem a trava soltar.
- [ ] Coifa amarrada aguentando 30 kg no cordão.
- [ ] Paraquedas aguentando 50 kg por 10 s.
- [ ] Encaixe do foguete correndo por todo o trilho.
- [ ] Queima estática do motor, com o professor. O empuxo usado aqui é previsto, e a temperatura da cauda precisa ser medida nesse teste. **Fazer com uma cauda montada**, para ver também como ela sai.

## Papelada

- [ ] Autorização por escrito do dono do terreno.
- [ ] Pedido ao DECEA, com 30 dias de antecedência.
- [ ] Consulta ao Exército pelo professor.
- [ ] Registro na AEB.
- [ ] Conferir o manual da LASC de 2027 quando sair.


---

<!-- arquivo: 01_estrutura/Carenagem_passo_a_passo.md -->

# Carenagem do Teiú: passo a passo de fabricação

A carenagem do Teiú sai em três partes, nesta ordem: os dois cilindros de fibra, a fixação das aletas e a cauda, que é impressa. As medidas são as do desenho da estrutura rev. 1.5. A coifa não entra aqui, porque é inteira impressa em 3D (folha 3 do desenho e `Coifa_discos_e_insertos.pdf`).

> **Situação em 27/12/2026:** a parte 3 foi reescrita, porque a cauda deixou de ser de fibra e passou a ser impressa em 3D e descartável. O texto ainda não foi testado na prática. As folhas citadas são as de `Desenho_tecnico_estrutura_Teiu_rev1.5.pdf`, e os arquivos de corte estão na pasta `dxf`. A pintura escolhida está em `08_imagens_e_pintura`.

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

- Medidas, furos e tolerâncias: desenho técnico da estrutura do Teiú, rev. 1.5, de 27/12/2026, folhas 4, 6, 7 e 8.
- Colagem sobre epóxi ainda pegajoso, limpeza e lixa 80: [manual da West System](https://aircraftspruce.com/catalog/pdf/WestSystemManual.pdf).
- Tempo de cura do epóxi: [ficha West System 105/206](https://www.westsystem.com/app/uploads/2026/08/WEST-SYSTEM-105-Epoxy-Resin-with-206-Slow-Hardener-Rev-2.pdf) e [folheto Araldite LY 1564](https://www.maxepoxi.com.br/pdf/araldite_ly1564_2954_2963.pdf). São resinas parecidas com a do kit, não a mesma. Vale sempre o rótulo do kit.
- Tubos de fibra sobre molde: [artigo da NAR](https://thisistheoldsite.nar.org/?p=817).


---

<!-- arquivo: 01_estrutura/Coifa_discos_e_insertos.md -->

# Coifa, discos, insertos e impressão

Aqui está o que não é laminação. Os tubos, as aletas e a cauda impressa têm um texto próprio: `Carenagem_passo_a_passo.pdf`.

## Antes de começar

- Faça os tubos primeiro. Todas as peças que encaixam dependem do diâmetro que sair.
- Treine a laminação antes, num pedaço de 15 cm de PVC.
- Luva nitrílica e óculos sempre. Máscara PFF2 para lixar ou cortar fibra, G10 e PETG-CF.

## Coifa (inteira impressa, sem fibra)

1. Meça o diâmetro interno do tubo pronto. A espiga é esse valor menos 0,3 mm. O arquivo está para 75,1 mm.
2. Imprima antes a prova de encaixe, de 46 mm, e teste no tubo com servo, pinos e antepara.
3. Imprima a coifa em PETG-CF, com a base na mesa e a ponta para cima: 5 perímetros de 0,4 mm, 100% de preenchimento, camada de 0,2 mm e aba. Suporte só no degrau e debaixo das 2 nervuras do servo.
4. Proteja com fita a espiga, o degrau e os furos.
5. Lixe com 120, usando máscara PFF2, porque o pó tem fibra de carbono.
6. Passe 1 demão fina de epóxi por fora e 1 por dentro.
7. Preencha os sulcos com epóxi e microesfera e lixe com 220.
8. Primer, lixa d'água 400 e tinta. Prefira cor clara: a escura, no sol, chega perto da temperatura em que o PETG-CF amolece. A pintura escolhida é laranja com a ponta preta, então deixe o foguete na sombra até a hora de voar.

Acetona não alisa PETG. Imprima uma coifa reserva.

## Discos de compensado no laser

- Corte primeiro o **disco de teste**. Ele deve deslizar no tubo sem folga. Se não, corrija todos os discos na mesma medida.
- Compense no programa cerca de 0,1 mm por lado do corte do laser.
- A cola do compensado naval pode pedir 2 passadas. Se não cortar, use a folha 8 impressa em 1:1 como gabarito, com tico-tico e furadeira.
- Lixe o carvão das bordas que vão receber cola.
- **Só compensado vai no laser.** G10 solta fumaça tóxica, PVC solta gás corrosivo, policarbonato queima, e alumínio o laser de CO2 não corta.

Por que virola naval: o pinus tem resina e veios, a bétula é cara, e o compensado comum descola com umidade.

## Colar os discos

1. Lixe com 120 e limpe com álcool isopropílico.
2. Passe resina pura nas duas faces e espere 10 minutos para o compensado beber.
3. Misture resina com sílica até virar uma pasta parecida com maionese e espalhe.
4. Alinhe pelos furos, com parafusos encerados, e aperte de leve. Aperto forte expulsa a cola.
5. Espere 24 horas e lixe a pilha até o diâmetro certo.

Use epóxi. Cola branca e cola de poliuretano não servem: a primeira amolece com umidade e calor, e a segunda faz espuma e abre a junta.

**Não corte os discos de alumínio pela medida antiga.** Os Q1 a Q8 ficaram 1,2 mm menores no diâmetro na rev. 1.5 (27/12/2026). Vale a folha 8 dessa revisão.

Nos discos de alumínio, lixe com 80 e use JB Weld, com os 3 parafusos M3 e um tubo de ø56 para alinhar.

**Ordem que não pode errar:** ponha as barras M5 e as porcas no disco B antes de fechar o anel de empuxo. Depois de colado, não dá mais.

## Insertos de latão

Entram a quente, com o ferro de solda entre 230 e 250 °C, antes de colar a luva. O inserto comprado tem ø5 por fora, então o furo impresso é de cerca de ø4,4. A folha 5 (luva) ainda mostra ø5,6, que é de outro inserto. Na coifa o furo já está com ø4,4. Teste numa peça de sobra.

## Impressão

- **PETG-CF**: bico endurecido, secar a 65 °C, mesa de 70 a 80 °C. Chapa texturizada, ou cola na chapa lisa. A marca importa pouco. O que importa é o diâmetro de 1,75 ±0,03 mm e o filamento seco.
- **PLA-CF que não gruda**: secar de 50 a 55 °C por 6 a 8 horas, lavar a chapa com detergente e testar antes com PLA comum.


---

<!-- arquivo: 01_estrutura/Estrutura_rev1.5.md -->

# Estrutura do Teiú, rev. 1.5

Texto de apoio ao `Desenho_tecnico_estrutura_Teiu_rev1.5.pdf` (9 folhas A3). Se algo aqui for diferente do desenho, vale o desenho, com uma exceção: o botão de trilho dianteiro, explicado no fim.

Estações em mm a partir da ponta da coifa. Ângulos no sentido horário, olhando o foguete por trás, com 0° na aleta 1.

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

A coifa deixou de levar fibra. Casca e espiga são agora uma peça só, impressa em PETG-CF com parede de 2 mm e acabamento de epóxi, primer e tinta. A cauda ainda ficou em fibra nessa revisão e só mudou na 1.5. O foguete ficou cerca de 30 g mais pesado e perde uns 10 m de apogeu.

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
| Espaçador do motor | 768–817 | solto; entra e sai junto com o motor |
| Motor | 811–1178,4 | entra por trás |
| Anel de centragem | 1127–1135 | sobre o cano do motor |
| Aletas | 1004–1114 | 4, a cada 90° |
| Anel traseiro | 1116–1144 | segura o motor |
| Cauda | 1128–1178 | impressa, trocada a cada voo; sai junto com o anel traseiro |

## Módulos

- **M1, coifa**: peça impressa, servo, trava e antepara.
- **M2, tubo superior**: leva o pacote da recuperação.
- **M3, tampa da baia**: assento, mola e pistão de um lado; trenó e eletrônica do outro.
- **M4, tubo inferior**: com luva, anel de chaves, anel de empuxo e aletas. É uma peça só, colada.
- **M5, motor**: com o espaçador na frente e o anel de centragem atrás.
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
| Coifa e espiga (peça única) | PETG-CF, parede de 2,0 mm na casca e 3,0 mm na espiga, sem fibra |
| Luva, anel de chaves, trenó, pistão, assento | PETG-CF |
| Antepara, tampa, anel de empuxo, espaçador do motor, discos frios do anel traseiro | compensado naval de virola 6 mm |
| Discos quentes do anel traseiro (Q1 a Q8) | alumínio de 2 mm |
| Anel de centragem | alumínio torneado |
| Aletas | G10/FR-4 de 2 mm |
| Cauda | PETG-CF, parede de 1,2 mm (3 perímetros), com papel cerâmico e fita de alumínio por dentro |

## Coifa inteira impressa

- Arquivos em `coifa_impressa_3D`: a coifa (STL e STEP) e a prova de encaixe, que é só a base com 46 mm.
- Mede ø76,7 × 276 mm e pesa cerca de 146 g. O acabamento completa os ø77.
- O degrau em x 250 encosta na boca do tubo. A espiga tem ø74,8, que é o diâmetro interno do tubo menos 0,3 mm. **Se o tubo pronto não der 75,1 mm por dentro, corrija o modelo antes de imprimir.**
- A base já traz as nervuras do servo, as bossas dos pinos e as 4 bossas dos insertos M4 (furo ø4,4).
- A carga útil entra por trás, antes do servo, e só passa até ø41. Falta definir como prendê-la.
- Contas de mão: no tranco do paraquedas a parede trabalha a uns 3 MPa, contra 38 MPa da ficha do filamento entre camadas. O ponto fraco é rachar entre camadas ao cair em chão duro, então leve uma reserva.
- Antes do voo, puxe a coifa pelo grampo U com 30 kg.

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
6. Encaixar a coifa, servo em "travado", tirar os pinos de armar.
7. Motor com o espaçador, por trás. Junta cerâmica nova no flange, anel traseiro com 3 M4 e o botão.
8. Ligar a eletrônica só no trilho, com o foguete em pé.

## Troca do motor

1. Tirar o botão de trilho traseiro e os 3 M4×8. As porcas ficam presas no anel. Puxar anel e cauda para trás.
2. Tirar o motor com o espaçador e conferir se o espaçador não queimou nem amassou. Encaixar o espaçador na tampa do motor novo e entrar com os dois até encostar no anel de empuxo.
3. Colar uma cauda nova no anel, com silicone e forro novo. São duas curas de 24 horas, então faça isso antes do dia do voo ou leve um segundo anel pronto.
4. Junta cerâmica nova, recolocar anel e cauda, 3 M4×8 e o botão.

Isso não mexe na eletrônica nem na recuperação.

## Massas e desempenho

| Item | Valor |
| --- | --- |
| Sem motor | 2,428 kg (OpenRocket); 2,45 kg na lista de peças com tinta |
| Lançamento | 3,614 kg |
| CG no lançamento e no fim da queima | 685 e 631 mm |
| CP | 900 mm |
| Estabilidade | 2,79 e 3,49 calibres; mínima de 2,1 em voo |
| Apogeu nominal e conservador, trilho de 4 m | 1.051 e 863 m |
| Velocidade máxima | 157,5 m/s |
| Saída do trilho de 4 m | 27,0 m/s |

Esses são os números do projeto ideal, simulados no OpenRocket 23.09 em 27/12 (média de 3 rodadas). Simulada do mesmo jeito, a rev. 1.4 deu 1.048 e 857 m. A rajada de vento é sorteada, e o caso conservador varia uns 10 m de uma rodada para outra.

Os da rev. 1.3 eram do 24.12, com a curva antiga do motor. Refeita no 23.09 com a curva realista do motor rev. 9, a rev. 1.3 dá 1.073 m, então a troca do motor custa uns 25 m.

A simulação mais realista está em `04_simulacao`: 982 m no voo provável, pelo OpenRocket. Ela conta 30 g para o espaçador. As duas peças prontas pesam 41 g, e isso tira mais uns 3 m.

Para rodar o `Teiu-estrutura-rev1.5.ork`, copie antes os dois `.eng` de `04_simulacao/openrocket` para a pasta de motores do OpenRocket. Sem eles, o arquivo abre sem motor.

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


---

<!-- arquivo: 01_estrutura/Materiais_e_perguntas.md -->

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

Margens calculadas com PETG comum, que é mais fraco que o PETG-CF usado. São da espiga antiga, colada na coifa com fibra. As contas da coifa inteira estão em `Estrutura_rev1.5.md`:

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
| Pilha de discos quentes | M3×35, r 32, a 0°, 120° e 240°; o forro da cauda tem recorte em cada cabeça | 3 |
| Botões de trilho D5 | M4×20 cabeça chata | 2 |
| Assento da mola | 3,5 × 10 para madeira | 3 |
| Barras da baia | rosca M5 × 189 | 2 |
| Grampos U | M5 com porca autotravante | 2 |

No anel traseiro, M4×10 encosta no furo do motor. No assento da mola, parafuso de 16 mm atravessa e sai pela borda.


---

<!-- arquivo: 02_recuperacao/Recuperacao_rev3.md -->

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

- A coifa mudou em 24/12: agora é inteira impressa, com a espiga na mesma peça. Pinos, servo e antepara ficam no mesmo lugar, mas as folhas da recuperação ainda mostram a coifa antiga. Vale a folha 3 da estrutura rev. 1.5.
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


---

<!-- arquivo: 03_base_de_lancamento/Plano_da_base.md -->

# Plano da base de lançamento do Teiú

Versão de 24/12/2026, rev. 1 dos desenhos.

> **Atualização de 26/12:** contas refeitas com o motor rev. 10 e a estrutura rev. 1.4. A saída do trilho caiu de 26,4 para 25,1 m/s, e o esforço nas estacas também caiu. Nenhuma peça da base muda.
>
> **Atualização de 24/12:** o botão de trilho agora é o D5, em uma peça só. A proposta anterior, `botao_trilho_canal8.stl`, foi para `99_versoes_antigas`.

A base proposta copia a que a LASC fornece para foguetes de até 1.500 m: trilho de alumínio 40×40 de 4 m, carregado deitado e depois levantado. Há duas versões desenhadas: trilho inteiro de 4 m e trilho emendado de 2 × 2 m. A base serve para os voos de teste. Na LASC, foguete de motor sólido usa a base e o disparo da organização.

## O que a LASC pede e como a base atende

Os itens vêm do manual de foguetes da LASC de 2026 (RCSM, Ed. 7, Rev. 1). As regras de disparo e de transporte são as que ela impõe a equipes que levam base própria, e servem de referência aqui.

| Tema | Regra da LASC | Na nossa base |
| --- | --- | --- |
| Trilho | 4 m, alumínio 40×40 mm, para apogeu até 1.500 m (FLT 4.4.1) | Mesmo perfil, canal 8, 4 m |
| Carregamento | Foguete deitado sobre o trilho, que depois é levantado (seção 4.4) | Dobradiça a 0,95 m do chão |
| Apoio do foguete | Batente dentro do canal, com posição ajustável (seção 4.4) | Batente preso com porca T |
| Ângulo | 80° ± 5°, podendo baixar até 70° (FLT 4.3.1) | Regula de 70° a 90°; voo de teste a 85° |
| Saída do trilho | 30 m/s, ou acima de 15 m/s com análise (FLT 4.3.4) | 25,1 m/s, com simulação |
| Vento | Não lança acima de 10 m/s (FLT 4.3.3) | Limite de 30 km/h (8,3 m/s), da AEB |
| Disparo | Alcance de 200 m, botão de pulso e chave removível em série (FLT 4.5.2 a 4.5.4) | Mesmos requisitos na caixa de disparo |
| Pessoas | Todos a 150 m antes de armar (PRS 5.5.3) | Mesma distância |
| Transporte | Carregável à mão por 100 m (FLT 4.5.1) | Desmonta em peças de até 2 m (o trilho inteiro tem 4 m); de 36 a 38 kg no total |

O ângulo de 85° é o único que cumpre as duas normas: a LASC aceita de 75° a 85°, e o manual da AEB pede no máximo 5° fora da vertical.

## Conceito da base

Um X de quatro pés com um mastro no centro segura o trilho por uma dobradiça. Duas escoras vão do trilho aos pés de trás e travam o ângulo. A frente fica livre para o jato e para as aletas, que passam a cerca de 10 mm do ponto mais apertado, a ponta de cima das escoras.

O mastro é baixo de propósito: com o trilho deitado, o foguete fica a 1 m do chão, altura de bancada. Com ele em pé, as chaves da eletrônica também ficam a 1 m, sem escada.

## As duas versões do trilho

Só o trilho muda. Base em X, mastro, dobradiça, garra, escoras e defletor são os mesmos, então dá para começar pela base e decidir o trilho depois.

|  | Sem emenda | Com emenda |
| --- | --- | --- |
| Trilho | 1 barra de 4 m | 2 barras de 2 m |
| Peça mais comprida | 4 m | 2 m |
| Peso da base | 36,3 kg | 37,5 kg |
| Peças a mais | Nenhuma | 2 chapas de aço, 8 parafusos M8×16 e 8 porcas T |
| Velocidade de saída | 25,1 m/s | 25,1 m/s, com a junta alinhada |
| Compra do perfil | Sob consulta: a loja só corta até 3 m pelo site | Direto pelo site |
| Cuidado principal | Transportar 4 m sem empenar | Junta sem degrau, reapertada antes de cada voo |

Se vocês têm como levar uma barra de 4 m, a versão sem emenda é a melhor, porque não há junta para conferir. Se não têm, a emendada faz o mesmo voo.

A emenda usa duas chapas de 300 mm nas laterais do trilho, e o canal da frente fica livre para os botões. O maior esforço calculado nela é de 55 N·m, com alguém segurando o trilho só pela ponta e o foguete no meio. O aperto dos parafusos segura 3,7 vezes isso. O degrau na junta deve ficar abaixo de 0,2 mm, e o botão reserva precisa passar à mão sem prender.

Os desenhos técnicos estão nesta pasta, na rev. 1: `Base_Teiu_sem_emenda_4m_rev1.pdf`, com 6 folhas A3, e `Base_Teiu_com_emenda_2x2m_rev1.pdf`, com 7. As medidas são as mesmas da rev. 0. Entraram a folha da garra em 3D e a do ajuste do ângulo.

## A garra e o ajuste do ângulo

A garra é a chapa que prende as duas escoras atrás do trilho. As escoras têm tamanho fixo e o pé delas não sai do lugar. Por isso, a posição da garra no trilho define a inclinação:

- Garra mais perto da dobradiça: trilho mais em pé.
- Garra mais longe da dobradiça: trilho mais deitado.

Perto de 85°, cada 7 mm de garra mudam 1°.

![Garra em 3D, montada e explodida](garra_3d.png)

Para mudar o ângulo, sem o foguete no trilho:

1. Uma pessoa segura o trilho e a outra tira os 2 M8×50 com borboleta. As escoras soltam da garra.
2. Deitar o trilho no cavalete. A garra fica por baixo, a cerca de 1 m do chão.
3. Afrouxar meia volta os 2 M8×16 que prendem a garra.
4. Correr a garra até o ângulo desejado na régua colada no trilho e apertar com 12 N·m.
5. Levantar o trilho e prender as escoras de novo.
6. Conferir com o nível digital. Se faltar 1°, repetir correndo a garra uns 7 mm.

Para só carregar o foguete, basta tirar os M8×50. A garra fica no lugar e o ângulo volta igual. Não afrouxe os M8×16 com o trilho em pé: perto de 85° ele fica quase equilibrado e pode cair para qualquer lado.

![Posição da garra a 90°, 85° e 75°](ajuste_angulo.png)

A régua está em `regua_angulo_garra.pdf`, para imprimir em tamanho real. Ela é colada uma vez, com o trilho a 85° pelo nível.

## Mudança no foguete: os botões de trilho

O desenho atual da estrutura (rev. 1.4) ainda usa botões do padrão 1010, feitos para um canal de cerca de 6,5 mm. O canal da LASC tem 8,19 mm, então eles ficariam frouxos. São duas mudanças:

- **Botão novo**, para o canal 8, preso com parafuso M4×20 de cabeça chata. A versão atual é o detalhe D5, em `01_estrutura/botao_de_trilho_D5`, impresso em PETG-CF ou torneado em metal. A LASC aceita botão impresso com fixação metálica (STR 6.4.3 e 6.4.6).
- **Botão da frente em x 665, e não em x 740.** Ali já existe um inserto M4 no mesmo ângulo de 45°, usado por um dos parafusos do tubo superior.

Em x 740, os dois botões ficam atrás do centro de gravidade, que no lançamento está em x 686. O foguete tomba para a frente quando é erguido pelos botões, e esse é um teste da inspeção da LASC (STR 6.4.9). Em x 665, os dois botões dividem o peso. O custo é de 0,3 m/s na saída do trilho.

**Não fure o tubo inferior em x 740 antes de decidir isso.**

## Números do projeto

Com 4 m de trilho, o Teiú sai a 25,1 m/s. Fica abaixo dos 30 m/s que dispensam análise, mas a simulação no OpenRocket mostra estabilidade mínima de 2,0 calibres, acima do 1,5 exigido.

| Trilho | Saída (botão da frente) | Ângulo de ataque com vento de 30 km/h |
| --- | --- | --- |
| 2 m | 16,2 m/s | 27° |
| 3 m | 21,1 m/s | 22° |
| 4 m | 25,1 m/s | 18° |
| 6 m | 31,7 m/s | 15° |

O cálculo usa a curva de empuxo do motor rev. 10, 3,62 kg e trilho a 85°. Na mesma distância, ele dá 27,0 m/s e o OpenRocket dá 27,1 m/s.

- **Vento:** sem estaca, a base aguenta uma rajada de 15 m/s com folga de 1,7 vez.
- **Foguete preso no trilho:** é o caso que define a ancoragem. O empuxo de pico é de 379 N, quase igual ao peso da base com o foguete. Cada estaca precisa segurar 30 kgf. A conta dá 20 kgf, já com fator 2 no empuxo, e 26 kgf com a garganta opcional de ø9,50.
- **Flexão:** a 85° e com vento de 10 m/s, a ponta do trilho cede menos de 1 cm.
- **Jato:** o bocal fica a 35 cm do defletor, cerca de 14 diâmetros da saída. A chapa deve chegar a algo entre 200 e 400 °C no ponto de impacto. É uma estimativa grosseira, a conferir no teste estático.

## Lista de compra

Tudo é montado com parafuso, sem solda. Fora frete, parafusos sem preço e tinta, a versão sem emenda fica em cerca de R$ 870 e a com emenda em cerca de R$ 910. Os preços da Forseti são de 22/12/2026. Os marcados com ~ são estimativas.

| Item | Especificação | Sem emenda | Com emenda | Preço |
| --- | --- | --- | --- | --- |
| Trilho | Perfil de alumínio 40×40, canal 8, básico | 1 × 4 m | 2 × 2 m | R$ 506 nas duas (R$ 455 no Pix), [Forseti](https://loja.forsetisolucoes.com.br/produto/perfil-estrutural-em-aluminio-40x40-basico-canal-8/) |
| Porca T | M8, canal 8, base 40, entra pela ponta do canal | 8 | 16 | R$ 22,22 o pacote de 10, [Forseti](https://loja.forsetisolucoes.com.br/produto/porca-t-reforcada-canal-8-base-30-e-40/) |
| Parafuso M8×16 | Sextavado, com arruela | 6 | 14 | R$ 1,20 cada, [Forseti](https://loja.forsetisolucoes.com.br/produto/parafuso-cabeca-sextavada-m8/) |
| Pés e mastro | Metalon 40×40×2 mm, barra de 6 m | 1 | 1 | ~R$ 125 |
| Escoras | Metalon 30×30×1,5 mm, barra de 6 m (usa 4 m) | 1 | 1 | ~R$ 71 |
| Chapa central, orelhas e garra | Chapa de aço 6 mm, 250 × 440 mm | 1 | 1 | ~R$ 45 |
| Defletor | Chapa de aço 3 mm, 400 × 650 mm, com 2 dobras | 1 | 1 | ~R$ 54, fora a dobra |
| Cantoneiras | Aço 2" × 3/16" | 0,5 m | 0,5 m | ~R$ 15 |
| Estacas | Vergalhão 12,5 mm, 4 × 780 mm | 3,2 m | 3,2 m | ~R$ 21 |
| Chapas da emenda | Barra chata 1.1/4” × 1/4" | Não usa | 0,65 m | ~R$ 9 |
| Parafusos M8 | 10 M8×60, 4 M8×50, 2 M8×12 sem cabeça | 1 jogo | 1 jogo | Cotar |
| Parafusos M10 e M12 | 6 M10×30, 4 M10×70, 1 M12×80, 4 M12×120 rosca total | 1 jogo | 1 jogo | Cotar |
| Porcas | Autotravantes: 12 M8, 10 M10, 1 M12. Comuns: 8 M12. Borboleta: 2 M8 | 1 jogo | 1 jogo | Cotar |
| Arruelas | 20 M10, 2 M12 e as M8 | 38 M8 | 46 M8 | Cotar |
| Botões do foguete | Detalhe D5, com M4×20 cabeça chata | 2 e reservas | 2 e reservas | Cotar o M4 |
| Cavalete | Altura de 985 mm | 1 | 1 | Fazer com sobra de madeira |

As estimativas do aço são o peso vezes o preço médio nacional do SINAPI: [chapa a R$ 8,77/kg](https://orcamentor.com/insumo/40425/) e [vergalhão a R$ 6,66/kg](https://orcamentor.com/insumo/43058/), de outubro de 2026, e [cantoneira a R$ 8,02/kg](https://orcamentor.com/composicao/100767/), de agosto de 2024. Não achei referência para metalon e barra chata, então usei a da chapa. Em pedaço pequeno a loja costuma cobrar mais, além do corte.

## Uso no campo

1. Limpar um raio de 5 m de mato seco e objetos soltos (AEB) e deixar extintor e água à mão.
2. Montar, nivelar e cravar as quatro estacas. Na versão com emenda, unir as duas barras antes, deitadas e com uma régua reta.
3. Com o trilho deitado no cavalete, passar o foguete por todo o trilho até o batente. Isso já confere o encaixe e, se houver, a emenda.
4. Levantar com duas pessoas (cerca de 7 kgf nas mãos), prender as escoras e conferir os 85° com o nível do celular.
5. Ligar a eletrônica com o foguete já em pé.
6. Instalar o ignitor por último, pelo procedimento da equipe com o professor, com a chave de segurança fora da caixa de disparo.
7. Afastar todos a pelo menos 150 m, colocar a chave e disparar.
8. Se falhar, tirar a chave e esperar 5 minutos. Depois, só uma pessoa se aproxima (AEB).

## O que falta decidir

- [ ] **Qual das duas versões construir?** Depende de vocês conseguirem levar uma barra de 4 m até o local. A base é a mesma nas duas.
- [ ] **Botões novos no foguete?** O plano conta com a troca. Ela pede uma revisão das folhas da estrutura.
- [ ] **Como é o chão do local?** O plano conta com terra firme. Em piso duro, as estacas viram 30 kg de areia em cada pé.

## Fontes

- [LASC, Rocket Challenge Standards Manual, Ed. 7, Rev. 1, março de 2026](https://drive.google.com/file/d/1DaXG9qtbM-zhMkzatPvX9gXicT2ZWJ1p/view): seções 4.3 a 4.6, 5.5 e 6.4
- [LASC, página de documentos](https://www.lasc.space/documentation)
- [AEB, manual de segurança para foguetes amadores, 26/06/2023](https://www.gov.br/aeb/pt-br/servicos/manuais_da_aeb/manuais/arquivos/manual_de_seguranca_e_boas_praticas_foguetemodelismo_26_06_2023.pdf)
- [Forseti, catálogo de perfis de alumínio](https://www.forsetisolucoes.com.br/catalogo_forsetiA4.pdf): peso e rigidez do perfil 40×40 básico
- Estrutura do Teiú rev. 1.4 e motor rev. 10, do próprio projeto


---

<!-- arquivo: 04_simulacao/Simulacao.md -->

# Simulação do Teiú

## Qual número usar

| Caso | Apogeu | Pouso | Para que serve |
| --- | --- | --- | --- |
| **Provável** | 985 m | uns 610 m a favor do vento | expectativa para o voo de teste |
| Conservador | 797 m | uns 1,3 km | tamanho do campo e busca |
| Balístico (paraquedas não abre) | 985 m | uns 470 m contra o vento | segurança |
| Ideal, estrutura rev. 1.3 e motor rev. 9 | 1.081 m | - | comparação com projetos antigos |

O provável usa vento de 2,5 m/s. O conservador usa motor 10% mais fraco e vento de 6 m/s. O campo ideal é grande e com vento fraco.

Os números são do RocketPy com o motor rev. 10 (cano de 320 mm), de 26/12/2026. O OpenRocket 23.09, já com a cauda impressa e com vento constante, dá 982, 785 e 983 m (média de 3 rodadas, em 27/12/2026).

**Cauda impressa (estrutura rev. 1.5):** o foguete fica 6 g mais leve, e o OpenRocket dá uns 2 a 3 m a mais de apogeu. O RocketPy não foi rodado de novo. Com uma diferença desse tamanho, a tabela continua valendo.

## A meta de 1 km

Com o motor rev. 10, o provável fica uns 15 m abaixo de 1 km. No mesmo cálculo, o motor rev. 9 dava 1.007 m. O que muda esse número:

| Caso | Apogeu provável |
| --- | --- |
| Motor rev. 10, garganta ø10,00 | 985 m |
| 100 g a menos no foguete | 1.022 m |
| Garganta ø9,50 (exige cano 6061-T6 ou 6351-T6) | 1.031 m |
| Cano de 340 mm | 1.083 m |
| Motor rendendo como o Impulser de Nakka (129 s) | 1.183 m |
| Cano de aço em vez de alumínio | 756 m |
| Só cortar o cano, sem refazer grãos e tubeira | 800 m |

No caso conservador nenhuma versão chega a 1 km: a rev. 9 dava 820 m, a rev. 10 dá 797 m e a garganta ø9,50 dá 845 m. A queima estática é que vai dizer em qual caso o motor está.

## O que tem na pasta

- `openrocket/Teiu_atualizado_2026-12-27_cauda_impressa.ork`: o modelo mais atual, para o OpenRocket 24.12.
- `openrocket/Teiu-I360EG10.eng`: curva de empuxo provável.
- `openrocket/Teiu-I360EG10-90pct.eng`: a mesma com 10% a menos.
- `rocketpy/Teiu_primeiro_voo_RocketPy.ipynb`: notebook didático em português, já com o motor rev. 10.

Os arquivos do motor rev. 9 estão em `99_versoes_antigas`.

## Abrir no OpenRocket

1. Copie os dois `.eng` para `%APPDATA%\OpenRocket\ThrustCurves`.
2. Abra ou reinicie o OpenRocket e carregue o `.ork`.
3. Na aba de simulações, rode de novo. O `.ork` novo vem sem resultados salvos: sem os `.eng` na pasta, ele abre sem motor.

O `.ork` da pasta `01_estrutura` já usa esses mesmos `.eng`. Os da pasta `02_recuperacao` usam uma curva antiga, `Teiu-I420EG9`, que não veio no pacote. Para simular com eles, troque o motor por `Teiu-I360EG10`.

## O que o modelo atualizado considera

- Estrutura rev. 1.3 (coifa inteira impressa) com a cauda da rev. 1.5, recuperação rev. 3, um paraquedas no apogeu e botões de latão D5.
- Motor rev. 10 e um espaçador de 43 mm (30 g) entre o anel de empuxo e o motor. As peças da estrutura rev. 1.4 pesam 41 g, o que tira uns 3 m.
- 2,519 kg sem motor, 3,704 kg no lançamento e 2,76 calibres de estabilidade.
- Saída do trilho a uns 25 a 27 m/s.
- Campo Mourão: 585 m de altitude, 27 °C e 945 hPa.
- Vento de leste, que aumenta com a altura. Trilho de 4 m a 85°.

Quanto cada ajuste mudou no apogeu, partindo do caso ideal de 1.117 m (contas feitas com o motor rev. 9):

| Ajuste | Efeito |
| --- | --- |
| Pintura comum em vez de superfície perfeita | −40 m |
| 100 g a mais de construção à mão | −38 m |
| Arrasto dos botões | −22 m |
| Vento | −18 m |
| Curva de empuxo mais realista | −9 m |
| Ar mais ralo na altitude | +29 m |
| Coifa inteira impressa (cerca de 30 g a mais) | −9 m |

**Ainda é estimado:** carga útil, eletrônica, os 100 g extras, o Cd do paraquedas e toda a curva de empuxo. O motor não passou por queima estática.

O RocketPy foi conferido com o motor rev. 9 e a coifa impressa: 1.007, 820 e 1.007 m, contra 1.007, 820 e 1.006 m salvos no OpenRocket 24.12.

## OpenRocket ou RocketPy?

| | OpenRocket | RocketPy |
| --- | --- | --- |
| O que é | programa com janela, desenha o foguete | biblioteca de Python, por código |
| Calcula o arrasto | sim | não, você informa |
| Massa e CG | soma das peças | você informa |
| Clima | valores simples | previsão real do dia |
| Muitos voos de uma vez | limitado | sim, com Monte Carlo |
| Bom para | projetar | analisar o voo e a área de queda |

Os dois se completam: projete no OpenRocket e leve massa, CG e arrasto para o RocketPy.

## Rodar o notebook

1. Entre no [Google Colab](https://colab.research.google.com) e escolha Arquivo, Fazer upload de notebook.
2. Suba o `.ipynb`.
3. Rode uma célula por vez com Shift + Enter, de cima para baixo.

O notebook usa a estrutura rev. 1.2 ideal, com 2,393 kg (30 g são do espaçador). Resultado: 1.065 m com o motor rev. 10, contra 1.094 m com o rev. 9. Ele inclui o voo balístico e uma varredura de vento.

Uma lição aprendida: crie um foguete novo para cada voo. Reaproveitar o mesmo com paraquedas gera erros de divisão por zero.

## O que a LASC pede

Pela seção 10 do manual de 2026 (RCSM, Ed. 7, Rev. 1):

- O RocketPy é a ferramenta oficial, e a organização também aceita `.ork`.
- A equipe entrega o voo nominal e o balístico (regra CRS 10.1.11).

O conversor que transforma `.ork` em RocketPy (RocketSerializer 0.2.0) foi testado e **perde as aletas do Teiú**, porque só lê aletas trapezoidais e elípticas. Para o Teiú, entregue o `.py` ou `.ipynb`.

Para aprender: [aula em vídeo](https://www.youtube.com/watch?v=nBL_1zhV2zg) e [documentação do RocketPy](https://docs.rocketpy.org).


---

<!-- arquivo: 05_compras/Compras.md -->

# Compras do Teiú

A lista completa está em `Lista_de_compras_Teiu.xlsx`, com três abas: a lista com preços, os links achados e a base de lançamento. O `.csv` tem só a primeira aba.

## Totais

| | Valor |
| --- | --- |
| A comprar | R$ 3.791,93 |
| Opcionais | R$ 2.834,59 |
| Já tem (1 kg de PETG-CF) | R$ 240,00 |
| Base de lançamento, à parte | cerca de R$ 870 a R$ 910 |

O total inclui R$ 1.000 reservados para o motor. Não há itens do propelente. Preços de 17 a 24/12/2026.

## O que mudou depois que a lista foi feita

A coluna "Atenção" marca cada linha. As principais:

- **Mola:** a certa é ø62 × 150, fio 3,5, com 7 espiras no total. A lista ainda diz ø60. Compre uma só opção, a do Mercado Livre ou a do AliExpress.
- **Botão de trilho 1010:** não comprar. Ele fica frouxo no trilho da LASC.
- **Parafuso do botão:** M4×20 de cabeça chata, e não M4×16. Espere a aprovação do D5.
- **Discos quentes:** alumínio de 2 mm, e não G10. As medidas mudaram em 27/12: corte só pela folha 8 da rev. 1.5.
- **Cauda:** agora é impressa em PETG-CF e trocada a cada voo. São 16,6 g por peça, e o filamento de 1 kg que vocês já têm dá e sobra.
- **Tecido de fibra:** a cauda não usa mais. Tubos e aletas pedem 1,08 m². Uma peça de 1,3 m² dá, com pouca sobra para refazer.
- **Silicone de alta temperatura:** além do forro, agora cola a cauda no anel. Cada troca gasta um pouco, então confira o tubo antes de cada lançamento.
- **JB Weld:** só para colar os discos de alumínio entre si e no compensado.
- **Drogue e Jolly Logic:** fora do projeto.
- **Durepoxi:** dispensável, porque a coifa agora é inteira impressa.
- **Tinta branca:** a pintura escolhida é laranja e preta.

## O que ainda não está na lista

A carenagem e a pintura pedem alguns itens que não foram somados no total:

| Item | Para quê | Preço visto |
| --- | --- | --- |
| Adesivo vinil branco impresso e laminado, 1 m² | tubos e aletas; dá um jogo e um reserva | a partir de R$ 77/m² |
| Tinta laranja, igual à amostra do adesivo | coifa | cotar |
| Tinta preta que aguente 100 °C | cauda | cotar |
| Tinta preta comum | ponta da coifa, filetes e bordas das aletas | cotar |
| Verniz | bordas do adesivo nas aletas | cotar |
| Massa rápida automotiva | furinhos que o primer mostrar | cotar |
| Disco diamantado ou serra de dente fino | cortar tubos e G10 | cotar |
| Balança de 0,1 g | dosar o epóxi e pesar as peças | cotar |

O adesivo e as tintas só valem se a equipe escolher o método proposto em `08_imagens_e_pintura/Pintura_e_acabamento.pdf`.

## Em que ordem comprar

1. **Mola** e **G10**, porque demoram. A mola leva uns 30 dias, e o G10 vem da China.
2. **Carenagem:** tecido, epóxi, cera, lixas, máscara, luvas, microesfera, microfibra, PVC, insertos e parafusos M4.
3. **Discos:** compensado naval, alumínio, sílica e JB Weld.
4. **Anel de empuxo e traseiro:** barras e porcas M5, parafusos M3, trava-rosca.
5. **Recuperação:** servo, tecido, linhas, cordão, elos.
6. **Eletrônica:** só depois de definir o circuito do servo.
7. **Pintura** no fim. O adesivo só pode ser impresso depois de medir o tubo pronto.

## Mais barato na cidade

PVC DN75 (1,5 m), lixas, luvas, copos e palitos, filme stretch, trava-rosca. Microfibra de vidro pode ser trocada por flocos de algodão nas colagens. O peel ply é opcional: filme stretch e lixa resolvem.

## Dúvidas comuns

**Manta de 300 g com resina de poliéster serve?** Não sozinha. Colagens e aletas precisam de epóxi.

**Posso comprar a mola de ø60 × 150 de estoque?** Não. Ela tem 13 espiras e empurra só 66 N, menos da metade do necessário.

**Como saber se a placa é mesmo G10?** Uma placa de 235 × 235 × 2 mm pesa uns 200 g, e o ferro de solda não derrete o material.


---

<!-- arquivo: 06_competicoes_e_regras/Competicoes_e_regras.md -->

# Competições e regras

Pesquisa de 19/12/2026. Confira datas e regras antes de decidir.

## Onde o Teiú pode voar

| Evento | Serve? | Observação |
| --- | --- | --- |
| LASC | sim, categoria de 1 km | Alvo da versão do ano que vem. A de 2026 foi de 2 a 5/09 em Iacanga (SP) |
| Festival Brasileiro de Minifoguetes (BAR) | sim, na categoria H1k, quando existir | Hoje sem edição com 1 km marcada para 2027 |
| Lançamentos da UFPR em Campo Largo (PR) | sim, como voo de teste | Não é competição e não tem calendário fixo |
| Recorde brasileiro pela BAR | sim | Pode ser feito fora de festival |

## Festival Brasileiro de Minifoguetes

- Organizado pela Associação Brasileira de Minifoguetes (BAR). Nasceu em Curitiba, com o Grupo de Foguetes Carl Sagan, da UFPR. A primeira edição foi em 2014, e a de 2017 reuniu 39 equipes de 11 estados.
- As categorias são por altura-alvo. Em 2018 eram H50, H100, H200, H500, H1k, H2k e H3048.
- Na H1k de 2017 só valiam apogeus entre 600 e 1.400 m, medidos por altímetro a bordo. O Teiú cabe nessa faixa.
- Pela norma BAR-2/2020, o Teiú é um minifoguete experimental de classe I.
- Hoje a edição nacional virou o Festival BARANOFF, para iniciantes. A de 2026 foi cancelada por falta de equipes. O regional Sudeste só teve H100, H200 e H300, com 2ª edição prevista para 2027. No Nordeste há o festival da FAERNE.
- Virar sócio da BAR é de graça e dá apoio para pedir a autorização da Aeronáutica.

## Campo Largo

O grupo da UFPR marcou um lançamento para 31/01/2027 na Fazenda Ipê. A equipe já viu que **não dá tempo** para essa data. Para as próximas:

- [Plano de experimentos do grupo da UFPR](https://fogueteufpr.blogspot.com/2026/03/plano-de-experimentos-em-solo-e-voo-do.html): é onde aparecem os lançamentos de Campo Largo.
- [Agenda do campo da UFPR](https://fogueteufpr.blogspot.com/2023/05/agenda-de-lancamentos-em-curitiba-hub.html): só foguetes pequenos, o Teiú não cabe.
- Instagram [@foguetes.bar](https://www.instagram.com/foguetes.bar/) e [site da BAR](https://abmf.bar.org.br/).
- E-mail público do grupo: minifoguete@gmail.com. Vale contar do Teiú e perguntar pela próxima data. Pedem aviso com pelo menos 5 dias.

## O que não serve para o Teiú

- OBAFOG, MOBFOG e Jornada de Foguetes: escolares.
- Supercopa de Foguetes e copas regionais: garrafa PET.
- Competição da UCS: só escolas da Serra Gaúcha.
- IREC, no Texas: universitária, de 3 km para cima.
- AEB Propulsão Acadêmica: edital de apoio, não é competição.

## Regras da LASC que mexem no projeto

Do manual de 2026 (RCSM, Ed. 7, Rev. 1). O de 2027 ainda não tinha saído.

| Tema | Regra | No Teiú |
| --- | --- | --- |
| Trilho | 4 m, alumínio 40×40, canal 8, para até 1.500 m (FLT 4.4.1) | botão D5 feito para esse canal |
| Ângulo | 80° ±5°, até 70° (FLT 4.3.1) | 85° |
| Saída do trilho | 30 m/s, ou acima de 15 m/s com análise (FLT 4.3.4) | 26 a 28 m/s, com simulação |
| Vento | até 10 m/s (FLT 4.3.3) | limite adotado de 8,3 m/s |
| Estabilidade | mínimo de 1,5 calibre | mínima de 1,93 |
| Recuperação | evento único permitido até 1.500 m | um paraquedas no apogeu |
| Botões | parafuso de metal, impresso permitido, trocáveis sem desmontar (STR 6.4) | atende |
| Botão de trás | aguenta o peso do foguete em pé (STR 6.4.2 e 6.4.9) | calculado, falta testar |
| Simulação | nominal e balística (CRS 10.1.11) | feitas |
| Distância | todos a 150 m antes de armar (PRS 5.5.3) | mesma distância |

A LASC fornece a base e o disparo para motor sólido. A base desenhada neste pacote é para os voos de teste. Essa leitura ainda não foi confirmada com a organização.

**A conferir:** a carga útil mínima da categoria. O projeto usa 500 g, e um resumo não oficial fala em 800 g.

## Fontes

- [Manual da LASC 2026](https://drive.google.com/file/d/1DaXG9qtbM-zhMkzatPvX9gXicT2ZWJ1p/view) e [página de documentos](https://www.lasc.space/documentation)
- [BAR](https://abmf.bar.org.br/) e [norma BAR-2/2020](https://gesam.ipoli.macae.ufrj.br/wp-content/uploads/2023/05/norma-BAR-2-2020_versao_2020-12-03.pdf)
- [Categorias do festival de 2018](https://minifoguete.blogspot.com/2017/10/festival-2018-7-apresentacao.html) e [resultados de 2017](https://minifoguete.blogspot.com/2017/05/festival-2017-48-resultados-finais.html)
- [BARANOFF](https://fogueteufpr.blogspot.com/2024/10/hub-do-festival-baranoff-de.html), [Regional Sudeste](https://www.fho.edu.br/noticia/4301), [FAERNE](https://sites.google.com/view/faerne)
- [Recordes da BAR](https://fogueteufpr.blogspot.com/2025/03/aeroespaconautica-2025-2.html)
- [IREC](https://aiaa.org/events/2026-international-rocket-engineering-competition-irec/), [AEB Propulsão Acadêmica](https://www.gov.br/aeb/pt-br/acoes-e-programas/aeb-escola-1/propulsao-academica), [UCS](https://www.ucs.br/site/midia/arquivos/regulamento-8a-competicao-foguetes.pdf)


---

<!-- arquivo: 07_permissoes_voo_de_teste/Permissoes_voo_de_teste.md -->

> Este texto está só no `.zip` do pacote de 26/12/2026, e não nesta pasta.

# Permissões para o voo de teste

Levantamento de 15/12/2026, supondo lançamento no Paraná. Não é parecer jurídico: confirme com cada órgão.

Não existe uma licença única. São quatro frentes: espaço aéreo, Exército, local e registro na AEB.

## 1. Espaço aéreo (DECEA): obrigatório

O apogeu passa de 150 m, então é preciso um aviso aos pilotos (NOTAM). O pedido se chama SDIA e é feito em [sdia.decea.mil.br](https://sdia.decea.mil.br), conforme a ICA 53-4 de 2025. No Paraná, quem analisa é o CINDACTA II, em Curitiba.

- Prazo oficial: 9 dias de antecedência. Um grupo de Curitiba levou umas 4 semanas no primeiro pedido. **Mande com pelo menos 30 dias.**
- O pedido leva:
  - data, horário e uma data reserva
  - coordenadas do ponto de lançamento
  - raio da área e teto em pés
  - massa, comprimento, diâmetro, velocidade, apogeu e tempo de voo
  - finalidade e contato do responsável
- Sugestão para o Teiú: 1 km de raio e 6.000 pés acima do terreno, longe de aeródromos.
- A ANAC só entra se for em área povoada ou com público.

**Atenção ao raio.** Essa sugestão é de 15/12. A simulação de 24/12 põe o pouso conservador a 1,4 km. Refaça a conta com o vento previsto e considere um raio maior.

Dados para preencher:

| Campo | Valor |
| --- | --- |
| Massa no lançamento | 3,89 kg |
| Comprimento e diâmetro | 1.178 mm e 77 mm |
| Velocidade máxima | cerca de 156 m/s |
| Apogeu | cerca de 1.010 m; pior caso para cima, 1.120 m |
| Tempo de voo | 3 a 4 minutos |

## 2. Exército

Motor e foguete desse tipo são produtos controlados (Portaria 118-COLOG/2019), e o Decreto 10.030/2019 exige registro para fabricar e usar. O caminho é pela escola, com o professor responsável, consultando antes o SFPC da 5ª Região Militar. Pergunte também como transportar o motor carregado até o campo.

## 3. Local

- Autorização do dono por escrito.
- Pelo manual da AEB, para um foguete como o Teiú:
  - área de pelo menos 450 m de diâmetro
  - 500 m até casas ocupadas ou rodovias movimentadas
  - nenhuma árvore com mais de 20 m e nenhuma linha de transmissão
- O mínimo da AEB é pouco para a deriva do Teiú. Quanto maior o campo, melhor.
- Evite a época seca. Avisar os bombeiros é recomendável. Não foi achada lei que obrigue.

## 4. AEB

O lançamento é registrado pelo formulário do site ou pelo adastra@aeb.gov.br. É um registro, não uma autorização. Quem registra precisa ter 18 anos ou mais, então o ideal é que seja o professor.

Regras para o dia:

- público a pelo menos 60 m; com motor experimental, o recomendado aqui é 100 m, e a base usa 150 m, como a LASC
- vento até 30 km/h e visibilidade de 8 km
- só de dia
- trilho a no máximo 5° da vertical
- ignição elétrica remota, com chave de bloqueio
- se falhar, esperar 5 minutos antes de chegar perto
- extintores à mão

## Antes do voo

O motor passa primeiro pelo teste de pressão com água e depois pela queima estática, com o professor. A norma BAR-2/2020 só aceita voo com motor aprovado na queima estática.

## Ordem sugerida

1. Falar com o professor e consultar o Exército.
2. Fechar o local e a autorização por escrito.
3. Queima estática aprovada.
4. Pedir a SDIA, com 30 dias.
5. Registrar na AEB.

Uma alternativa mais simples é voar numa sessão já organizada, como as de Campo Largo. Ver `06_competicoes_e_regras`.

## Fontes

- [ICA 53-4, DECEA](https://sysaga.decea.mil.br/download/64) e [prazos da SDIA](https://aisweb.decea.mil.br/downloads/PRAZOS_PARA_SDIA.pdf)
- [Manual de segurança da AEB](https://www.gov.br/aeb/pt-br/servicos/manuais_da_aeb/manuais/arquivos/manual_de_seguranca_e_boas_praticas_foguetemodelismo_26_06_2023.pdf)
- [Experiência de um grupo com o CINDACTA II](https://brazilianspace.blogspot.com/2015/09/autorizacao-para-lancar-minifoguetes.html)
- [Norma BAR-2/2020](https://gesam.ipoli.macae.ufrj.br/wp-content/uploads/2023/05/norma-BAR-2-2020_versao_2020-12-03.pdf)
- [Decreto 10.030/2019](https://www2.camara.leg.br/legin/fed/decret/2019/decreto-10030-30-setembro-2019-789175-normaatualizada-pe.html)


---

<!-- arquivo: 08_imagens_e_pintura/Pintura_e_acabamento.md -->

# Imagens e pintura do Teiú

A pintura atual se chama **Couro + Bote**, de 25/12/2026. O corpo é laranja, com a cabeça do teiú de boca aberta no tubo de cima, a pele preta e branca subindo da cauda e as aletas só com a pele. A ponta da coifa e a cauda são pretas.

![Teiú com a pintura atual, na base de lançamento](couro_bote_na_base.jpg)

![Frente e os dois lados](couro_bote_tres_vistas.jpg)

As imagens são de um modelo 3D feito com as medidas reais do foguete e da base. Por fora, ele é igual ao desenho rev. 1.3, já com os botões de trilho novos (D5).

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
- Corte o adesivo também em x 690, 710 e 1128, para o foguete continuar desmontando.
- Deixe livres os furos de pressão e das chaves (x 700), a ventilação (x 445), os pinos de armar (x 560) e os parafusos.
- **Peso:** a pintura completa deve somar de 80 a 100 g (estimativa). A simulação mais realista tem 100 g de folga para a construção à mão, e isso gasta quase tudo. Pese antes e depois.
- **Calor:** preto esquenta mais no sol, e a coifa é de PETG-CF, que amolece perto de 74 °C. Deixe o foguete na sombra até a hora de voar.
- **Direitos:** a cabeça do teiú foi tirada de uma foto com a marca do Portal das Missões. Antes de usar no foguete ou publicar, peça autorização a eles ou redesenhe a cabeça do zero.


---

<!-- arquivo: 99_versoes_antigas/LEIA.txt -->

Arquivos do motor rev. 9 (cano de 363 mm, garganta 10,70), guardados em 26/12/2026 quando o motor passou para a rev. 10.
Nada foi apagado: para voltar, copie de volta para a pasta de mesmo nome.

Em 26/12/2026 entraram também a estrutura rev. 1.3 (01_estrutura) e as contas da base com o motor rev. 9 (03_base_de_lancamento), quando a estrutura passou para a rev. 1.4.
De Carenagem, Materiais e Recuperação só mudou o número da revisão citada no texto.

Em 27/12/2026 entrou a estrutura rev. 1.4 (estrutura_rev1.4_2026-12-26), quando a cauda passou de fibra para impressa em PETG-CF (rev. 1.5).
Lá estão, nas mesmas subpastas de antes, todos os arquivos que mudaram ou saíram nesse dia. Para voltar, copie de volta para a pasta de mesmo nome.
Atenção: os discos de alumínio Q1 a Q8 da rev. 1.4 têm 1,2 mm a mais no diâmetro e não servem na cauda nova. Não corte por eles.


---

<!-- arquivo: 02_recuperacao/calculos_mola.txt -->

# 02_recuperacao/calculos_mola.txt

```
Foguete Teiú - recuperação com mola (rev. 3, 20/12/2026)
Base: estrutura rev. 1.1 (20/12/2026), que já inclui a recuperação rev. 2.
Estações x em mm da ponta da coifa.

O QUE MUDOU NA REV. 3
  1. Mola comprada pronta (pedido de 19/12/2026: não depender de fazer uma).
     AliExpress, Ustinian-xhb Store, sob encomenda, 2 peças: aço mola 65Mn, arame 3,5, Dext 62, L0 150,
     7 espiras no total (5 ativas), pontas fechadas e retificadas.
     A de estoque do anúncio (3,5 x 60 x 150) tem 13 espiras (12,5 ativas): k 0,66 N/mm, sólida com 45,5 mm,
     só 66 N e 3,3 J armada a 50 mm. Não serve.
     O Ø62 foi escolhido em vez do Ø60 porque as borboletas + contraporcas M5 (r 22) chegam a r 26,6 no canto do
     sextavado: com Ø60 (interno 53, r 26,5) encostariam; com Ø62 (interno 55, r 27,5) sobram 0,9 mm.
  2. Armada com 40 mm, como na rev. 2: pistão, pinos de armar (x 560), furos do tubo e tampa não mudam.
     Só o pistão solto vai mais longe: para em x 440 (era 450).
  3. Garras do pistão e do assento refeitas para o Ø62: parede em r 32,25, lábio em r 29,75
     (eram 33,0 e 30,5). Assento continua ø74,5 / ø56 (a espira, r 27,5-31, apoia 3 dos 3,5 mm).
  4. Geometria da estrutura rev. 1 passada para o desenho da recuperação: antepara da coifa em 2 discos de
     compensado naval 6 mm (x 278-290, 4 M4x20), espiga 48 (28 no tubo), tampa da baia em 2 discos de compensado
     (ø74,8 / ø70,6), luva 600-756, assento com 3 parafusos 3,5 x 10 (o de 16 rompe o disco de baixo).

MOLA (aço mola 65Mn, G = 78,5 GPa)
  d 3,5 | D 58,5 (De 62,0, Di 55,0) | C = D/d 16,7 | Kw 1,085
  espiras ativas 5, totais 7 (pontas fechadas e retificadas)
  k = G d^4 / (8 D^3 n) = 1,47 N/mm (calculada; pedir ao vendedor ~1,5 N/mm)
  L0 150 | armada 40 | curso 110 | sólida 24,5
  F armada 162 N | tensão 610 MPa (39% de Sut ~1570, estimado) | no sólido 185 N, 696 MPa (44%)
  energia armada 0,5 k s^2 = 8,9 J | passo 28,6 | arame 1286 mm | massa ~97 g | L0/D 2,56 (estável)
  Aceitar na chegada: L0 150 ± 3, De ≤ 63, interno ≥ 54, força a 40 mm entre 130 N (7 J) e 195 N (servo com FS 1,5).
Separação: coifa + pacote 1,16 kg contra corpo 2,01 kg (massa reduzida 0,73 kg):
  v = raiz(2E/mu) = 4,9 m/s sem perdas; ~4 m/s com perdas.

ESTAÇÕES (rev. 3)
  servo 219,2-256 | nervuras 236-246 | trava x 262 (0° e 180°) | espiga 230-278 | antepara da coifa 278-290 (2 x 6)
  grampo U da coifa 290-320 | pacote 294-565 | pistão armado: fundo 547-550, saia até 580 | pistão livre: fundo em 440
  assento 590-594 | tampa 594-606 | pinos de armar x 560 | furo de ventilação x 445
  baia de eletrônica 606-756 | luva 600-756 | anel de empuxo 756-774

TRAVA (servo MG996R, 9,4 kg·cm a 4,8 V) - sem mudança de geometria
  carga: 162 N da mola + ~10 N de inércia = 172 N nos 2 pinos
  atrito 0,3 -> torque 5,3 kg·cm; FS 1,8 com o MG996R a 4,8 V

AMARRAÇÃO DA COIFA
  grampo U M5 inox -> antepara de compensado 2 x 6 -> 4 M4x20 em insertos de latão na espiga -> espiga colada na coifa.
  Confirmar no teste em solo de 30 kg (folha 4).

MASSAS (g)
  rev. 3 contra a rev. 2: mola 7,5; assento -1,5 -> 6,0

OPENROCKET 24.12 (Teiu-recuperacao-rev3.ork = Teiu-estrutura-rev1.1.ork com a mola e o assento novos)
  sem motor 2,388 kg, CG 538 | lançamento 3,783 kg, CG 699 | fim da queima 3,215 kg, CG 650 | CP 900 (M 0,3)
  estabilidade 2,62 cal (lançamento) / 3,25 cal (fim da queima)   [estrutura rev. 1.1 sem a troca: 2,61 / 3,24, apogeu 1.081 m]
  simulações (trilho a 5°, rajadas aleatórias de 10%: o caso conservador varia ~±15 m entre rodadas)
    A nominal, trilho 2 m:     apogeu 1.077 m em 14,8 s | trilho 19,9 m/s | abertura 19,8 m/s | pouso 214 s, deriva 97 m | estab. mín. 2,39
    A conservador, trilho 2 m: apogeu   890 m em 13,7 s | trilho 18,8 m/s | abertura 24,1 m/s | pouso 178 s, deriva 457 m | estab. mín. 1,97
    B nominal (drogue + principal a 200 m): apogeu 1.076 m | drogue 23,5 m/s | principal abre a 23,5 m/s | pouso 90 s, deriva 197 m | estab. mín. 2,36
    B conservador:             apogeu   894 m | principal abre a 23,9 m/s | pouso 81 s, deriva 63 m | estab. mín. 2,04
    A nominal, trilho 4 m:     apogeu 1.081 m | saída do trilho 28,4 m/s
    A conservador, trilho 4 m: apogeu   896 m | saída do trilho 26,8 m/s
  descida vertical sob o principal: 5,3 m/s (config. A), 5,2 m/s (config. B); sob o drogue 23,6 m/s.
```


---

<!-- arquivo: 05_compras/Lista_de_compras_Teiu.csv -->

# 05_compras/Lista_de_compras_Teiu.csv

```
Item;Qtd;Preço un. (R$);Total (R$);Situação;Grupo;Fonte do preço;Para quê / observação;Atenção (27/12/2026)
Motor Teiú I360-E rev. 10 (cano Al 50 × 3 × 320 mm);1;1000,00;1000,00;Comprar;Motor;valor fixo;valor reservado para o motor;Pedir junto, em alumínio, o anel de centragem ø55 × ø50,2 × 8 mm (folha 9 da estrutura).
Tecido de fibra de vidro 200 g/m², peça de 1,3 m²;2;34,90;69,80;Comprar;Laminação e acabamento;Mercado Livre;"tubos (4 camadas) e ponta a ponta das aletas; os tubos pedem uma peça de ~1 m de largura";A coifa (desde 24/12) e a cauda (desde 27/12) não levam mais fibra. Tubos e aletas pedem 1,08 m²: uma peça de 1,3 m² dá, com pouca sobra para refazer.
Resina epóxi de laminação + endurecedor, kit 1 kg;1;127,00;127,00;Comprar;Laminação e acabamento;Mercado Livre;laminação, selar os discos de compensado e as colagens;
Microesfera de vidro oca, 100 g;1;28,00;28,00;Comprar;Laminação e acabamento;Mercado Livre;filetes R6 das aletas;
Microfibra de vidro picada, 600 g;1;16,00;16,00;Comprar;Laminação e acabamento;Mercado Livre;carga da cola estrutural das aletas;
Sílica coloidal (Aerosil 200), 100 g;1;20,80;20,80;Comprar;Laminação e acabamento;Mercado Livre;engrossar o epóxi para colar os discos de compensado;
JB Weld Original 8265-S, 57 g;1;64,00;64,00;Comprar;Laminação e acabamento;Mercado Livre;colar os 8 discos de alumínio do anel traseiro, entre si e no compensado (parte quente, aguenta ~260 °C);Os discos quentes são de alumínio de 2 mm, não de G10. Não usar para colar a cauda: ela vai com silicone.
Peel ply 1,0 × 1,4 m;1;58,41;58,41;Comprar;Laminação e acabamento;Mercado Livre;acabamento da laminação;
Cera desmoldante de carnaúba, 425 g;1;29,88;29,88;Comprar;Laminação e acabamento;Mercado Livre;molde de PVC;
Fita larga transparente (PP) 45 mm;1;8,00;8,00;Comprar;Laminação e acabamento;Mercado Livre;desmoldante em espiral sobre o molde de PVC;Filme stretch de palete também serve de desmoldante.
Filme stretch, rolo pequeno;1;15,00;15,00;Comprar;Laminação e acabamento;estimado;compactar a laminação dos tubos;
Rolete metálico de laminação nº 1;1;36,65;36,65;Comprar;Laminação e acabamento;Mercado Livre;tirar bolhas da laminação;
Pincéis, copos medidores e palitos;1;25,00;25,00;Comprar;Laminação e acabamento;estimado;mistura e aplicação da resina;
Luvas nitrílicas, caixa com 100;1;33,00;33,00;Comprar;Laminação e acabamento;Mercado Livre;proteção ao laminar;
Máscara PFF2, 10 un.;1;30,00;30,00;Comprar;Laminação e acabamento;estimado;"lixar fibra e G10 (pó de vidro); lixar molhado";
Kit de lixas d'água 80 a 2000;1;37,00;37,00;Comprar;Laminação e acabamento;Mercado Livre;preparar colagens e acabamento;
Álcool isopropílico, 1 L;1;26,00;26,00;Comprar;Laminação e acabamento;Mercado Livre;limpar antes de colar;
Primer cinza spray, kit com 3;1;59,00;59,00;Comprar;Laminação e acabamento;Mercado Livre;base da pintura;
Tinta spray branca, kit com 2;1;44,00;44,00;Comprar;Laminação e acabamento;Mercado Livre;cor clara para o foguete não esquentar no sol;A pintura escolhida é laranja e preta. Ver a proposta de adesivo e tinta em 08_imagens_e_pintura antes de comprar.
Durepoxi, 100 g;1;19,00;19,00;Comprar;Laminação e acabamento;Mercado Livre;ponta da coifa (opção 2 da folha 3);Dispensável: a coifa agora é inteira impressa, com a ponta maciça.
Tubo de PVC esgoto DN75, 1,5 m;1;25,67;25,67;Comprar;Materiais e molde;Mercado Livre;molde dos dois tubos de fibra;
Placa de G10/FR-4 2 mm, 235 × 235 mm: aletas (R$ 67,42 + frete R$ 29,08 + impostos estimados);1;140,00;140,00;Comprar;Materiais e molde;AliExpress;"4 aletas + 8 discos do anel traseiro (sobra da placa); confirmar que é epóxi + vidro (não fenolite); G10 não vai no laser";Só as 4 aletas saem desta placa. Os 8 discos agora são de alumínio. Na chegada, conferir peso de ~200 g.
Chapa de alumínio 2 mm, 30 × 30 cm: discos quentes do anel traseiro;1;51,00;51,00;Comprar;Materiais e molde;Mercado Livre;;Discos Q1 a Q8 do anel traseiro. MEDIDAS NOVAS em 27/12: 1,2 mm a menos no diâmetro. Cortar só pela folha 8 da rev. 1.5. Não vai no laser.
Compensado naval de virola 6 mm, 79 × 54 cm;1;44,71;44,71;Comprar;Materiais e molde;Mercado Livre;"10 discos da folha 8 (antepara, tampa, anel de empuxo, anel traseiro e disco de teste); frete grátis; sobra bastante";Também saem daqui os 9 anéis do espaçador do motor (folha 9).
Papel de fibra cerâmica 1 mm, 2 × 0,61 m;1;120,00;120,00;Comprar;Materiais e molde;Mercado Livre;forro da cauda e junta do flange (sobra para muitos voos);Um forro novo por lançamento, com 3 recortes para os parafusos M3.
Fita de alumínio de alta temperatura;1;19,00;19,00;Comprar;Materiais e molde;Mercado Livre;por cima do forro da cauda;
Silicone de alta temperatura (vermelho);1;19,00;19,00;Comprar;Materiais e molde;Mercado Livre;colar a cauda no anel traseiro e o forro cerâmico na cauda;A cauda é trocada a cada lançamento e gasta silicone de novo. Conferir o tubo antes de cada voo.
Filamento PETG-CF 1 kg;1;240,00;240,00;Já tem;Materiais e molde;Mercado Livre;coifa, espiga, luva, anel de chaves, trenó, pistão, assento da mola (~450 g no total) e caudas (16,6 g cada);A coifa agora é uma peça só, de 146 g. Conte também uma coifa reserva e ao menos 2 caudas por lançamento.
Serra-copo bimetal 54 mm;1;45,92;45,92;Opcional;Materiais e molde;Mercado Livre;"furo ø56 dos discos de G10 (serrar e lixar até a linha); a tico-tico também resolve";Para os discos de alumínio. O furo é ø56: serrar com 54 e lixar.
Insertos de latão M4 × 6 para impressão 3D, 50 un.;1;27,90;27,90;Comprar;Fixadores;Mercado Livre;espiga da coifa (4), luva da baia (4) e botão dianteiro (1);O inserto comprado tem ø5 por fora: imprimir o furo com ~ø4,4, e não ø5,6.
Parafuso abaulado ISO 7380 inox M4 × 20, 10 un.;1;24,09;24,09;Comprar;Fixadores;Mercado Livre;antepara da coifa na espiga (4);
Parafuso abaulado allen M4 × 6, aço 10.9, 100 un. (tubo superior na luva);1;18,50;18,50;Comprar;Fixadores;Mercado Livre;tubo superior na luva (4);Com o botão D5 em x 665, um dos 4 dá lugar a um M4×20 de cabeça chata.
"Parafuso abaulado allen M4 × 8, aço 10.9, 100 un. (anel traseiro; o M4 × 10 encosta no furo do motor)";1;18,50;18,50;Comprar;Fixadores;Mercado Livre;anel traseiro no tubo (3, cortar para 8 mm);Já é M4×8, não precisa cortar.
Porca sextavada M4 inox, 100 un.;1;28,32;28,32;Comprar;Fixadores;Mercado Livre;porcas cativas do anel traseiro (3 + 1 do botão traseiro);
Parafuso cabeça chata allen inox M4 × 16, 10 un. (botões de trilho);1;18,40;18,40;Comprar;Fixadores;Mercado Livre;"botões de trilho (2); cortar para 14 mm";Curto para o botão D5, que pede M4×20 de cabeça chata. Não comprar antes de aprovar o D5.
Parafuso allen inox M3 × 35, 10 un.;1;33,40;33,40;Comprar;Fixadores;Mercado Livre;3 passantes do anel traseiro (se achar cabeça abaulada ISO 7380, melhor);Não foi achado abaulado neste tamanho. O cilíndrico DIN 912 também cabe.
Porca sextavada M3 inox, 20 un.;1;17,90;17,90;Comprar;Fixadores;Mercado Livre;porcas dos 3 M3 do anel traseiro;
Barra roscada M5 inox, 500 mm, 2 un.;1;27,00;27,00;Comprar;Fixadores;Mercado Livre;2 barras de 189 mm da baia;
Porca borboleta M5 inox, 10 un.;1;19,00;19,00;Comprar;Fixadores;Mercado Livre;fecham a tampa da baia;
Porca sextavada M5 inox, 20 un.;1;21,00;21,00;Comprar;Fixadores;Mercado Livre;contraporcas (2) e porcas cativas no anel de empuxo (2);
Arruela aba larga inox M5 (5 × 20), 20 un.;1;35,82;35,82;Comprar;Fixadores;Mercado Livre;cativas no disco B do anel de empuxo (2) e apoio das borboletas;A de aba larga achada no Mercado Livre tem ø15. Serve, colada no rebaixo.
Porcas autotravantes M5 inox + arruelas;1;20,00;20,00;Comprar;Fixadores;estimado;grampos U (4);
Grampo U (U-bolt) inox 5 mm, 2 un.;1;48,00;48,00;Comprar;Fixadores;Mercado Livre;cordão na antepara da coifa e na tampa da baia;
Parafuso cabeça chata para madeira 3,5 × 10, kit;1;10,00;10,00;Comprar;Fixadores;estimado;"assento da mola na tampa (3); o de 16 sai pela borda do disco de baixo";
Trava-rosca média (tipo Loctite 243);1;40,00;40,00;Comprar;Fixadores;estimado;barras M5 nas porcas cativas do anel de empuxo;
Botões de trilho 1010, par;1;30,00;30,00;Comprar;Fixadores;estimado;"imprimir em PETG-CF ou tornear em POM; presos por M4 cabeça chata";NÃO COMPRAR. O 1010 fica frouxo no canal 8. Usar o botão D5, impresso ou torneado.
Mola de compressão 65Mn 3,5 × 60 × 150 (AliExpress);2;117,00;234,00;Comprar;Recuperação;AliExpress;"ejeção da coifa; 7 a 9 espiras no total (ideal 7,5); 1 para os testes em solo; preço com frete e imposto";MUDOU. A mola certa é ø62 × 150, fio 3,5, 7 espiras no total, sob medida. A de ø60 de estoque é fraca. Ver a aba Links.
Servo MG996R (engrenagem de metal);2;46,30;92,60;Comprar;Recuperação;Mercado Livre;"trava da coifa; 1 de reserva para os testes em solo";
Barra de aço prata ø4 × 500 mm;1;37,99;37,99;Comprar;Recuperação;Mercado Livre;2 pinos de trava ø4 × 20 (sobra muito);
Corda de piano ø1,5 mm, 1 m;1;15,00;15,00;Comprar;Recuperação;estimado;varetas do servo até os pinos (loja de aeromodelismo);
Cabo extensor de servo 30 cm (3 vias);2;8,00;16,00;Comprar;Recuperação;estimado;cabo do servo da coifa até a baia (passa pela tampa a 315°);
Passa-fio de borracha 8 mm, 5 un.;1;24,81;24,81;Comprar;Recuperação;Mercado Livre;furo G da antepara (cabo do servo);
Lubrificante seco PTFE, spray 120 ml;1;61,67;61,67;Opcional;Recuperação;Mercado Livre;"pinos de trava e pistão; grafite em pó também serve";Existe opção mais barata: spray PTFE seco de 300 ml por R$ 26,45. Também vai no canal do trilho.
Tecido ripstop de náilon 39 g/m², 1,50 m de largura (metro);3;34,00;102,00;Comprar;Recuperação;Mercado Livre;paraquedas principal cruciforme 2,10 × 0,70 m e drogue 0,48 m;Sem drogue desde 21/12: só o paraquedas principal.
Cordelete de náilon 2 mm 0,7 kN, 20 m;1;71,00;71,00;Comprar;Recuperação;Mercado Livre;8 linhas do paraquedas;
Fita tubular de náilon 16 mm (metro);5;14,00;70,00;Comprar;Recuperação;Mercado Livre;cordão de choque de 4,0 m com as laçadas;
Elo rápido oval inox 5 mm;3;15,00;45,00;Comprar;Recuperação;Mercado Livre;ligações do cordão;
Destorcedor inox;1;35,00;35,00;Comprar;Recuperação;Mercado Livre;entre o cordão e o paraquedas;
Tecido de aramida (Kevlar) 500 × 1200 mm;1;144,00;144,00;Opcional;Recuperação;Mercado Livre;"a ejeção por mola não precisa de manta; só como protetor do cordão na boca do tubo";Dispensável.
Linha de costura de náilon reforçada;1;20,00;20,00;Comprar;Recuperação;estimado;costura do paraquedas;
Placa ESP32-C3 Super Mini;1;39,90;39,90;Comprar;Eletrônica;Mercado Livre;comando do servo: detecta o apogeu e solta a trava (circuito a definir);O circuito de comando do servo ainda não foi projetado.
Sensor barométrico BMP280 (módulo I2C);1;20,00;20,00;Comprar;Eletrônica;estimado;"apogeu; o BMP390 (R$ 77 no Mercado Livre) é mais preciso";
UBEC 5 V / 3 A (entrada 2S a 6S);1;37,00;37,00;Comprar;Eletrônica;Mercado Livre;alimenta o servo e a placa;
Bateria LiPo 2S 7,4 V 1000 mAh;1;159,90;159,90;Comprar;Eletrônica;Mercado Livre;uma de 450 a 500 mAh também serve e custa menos;
Carregador balanceador LiPo iMax B3 Pro;1;57,99;57,99;Comprar;Eletrônica;Mercado Livre;carregar a LiPo;
Buzzer ativo 5 V;1;13,99;13,99;Comprar;Eletrônica;Mercado Livre;aviso de pronto e de apogeu;
Placas perfuradas 5 × 7 cm, 10 un.;1;19,00;19,00;Comprar;Eletrônica;Mercado Livre;montar o comando do servo;
Chave externa (tipo parafuso ou mini chave);2;10,00;20,00;Comprar;Eletrônica;estimado;ligar a eletrônica pelos furos do anel de chaves;
Fio flexível 26 AWG, 10 m;1;37,00;37,00;Comprar;Eletrônica;Mercado Livre;fiação da baia;
Termo-retrátil sortido;1;20,00;20,00;Comprar;Eletrônica;estimado;isolar emendas;
Altímetro de duplo evento (ref. Missile Works RRC3, US$ 79,99);1;920,00;920,00;Opcional;Eletrônica;importado;"só registra o voo (não comanda o servo); bom para conferir o apogeu";Opcional. Para a H1k da BAR é preciso altímetro a bordo.
Baterias 9 V alcalinas, par;1;44,00;44,00;Opcional;Eletrônica;Mercado Livre;só se usar o RRC3;
Clipes para bateria 9 V;1;10,00;10,00;Opcional;Eletrônica;estimado;só se usar o RRC3;
Liberador de paraquedas Jolly Logic Chute Release (US$ 139,95);1;1609,00;1609,00;Opcional;Opcionais;importado;só na configuração B (drogue + principal a 200 m);Fora: a equipe decidiu usar um paraquedas só.
```
