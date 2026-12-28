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
