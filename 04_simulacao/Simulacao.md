# Simulação do Teiú

## Qual número usar

| Caso | Apogeu | Pouso | Para que serve |
| --- | --- | --- | --- |
| **Provável** | 965 m | uns 580 m a favor do vento | expectativa para o voo de teste |
| Conservador | 780 m | uns 1,3 km | tamanho do campo e busca |
| Balístico (paraquedas não abre) | 965 m | uns 470 m contra o vento | segurança |
| Ideal, estrutura rev. 1.3 e motor rev. 9 | 1.081 m | - | comparação com projetos antigos |

O provável usa vento de 2,5 m/s. O conservador usa motor 10% mais fraco e vento de 6 m/s. O campo ideal é grande e com vento fraco.

Os números são do RocketPy, de 29/12/2026, com a estrutura rev. 1.6 e o motor rev. 10 (cano de 320 mm).

**Coifa em 2 peças e trava nova (estrutura rev. 1.6):** o foguete fica 59 g mais pesado, tudo no nariz. O apogeu provável cai de 985 para 965 m, e a estabilidade sobe de 2,75 para 2,84 calibres. O OpenRocket 23.09 mostra a mesma queda, de 22 m, com vento constante de 2 m/s: de 994 para 972 m.

## A meta de 1 km

Com o motor rev. 10, o provável fica uns 35 m abaixo de 1 km. O que muda esse número:

| Caso | Apogeu provável |
| --- | --- |
| Estrutura rev. 1.6 e motor rev. 10 | 965 m |
| 100 g a menos no foguete | 1.002 m |
| Carga útil de 0,8 kg em vez de 0,5 kg | 861 m |
| Carga útil de 1,0 kg | 797 m |

Estas opções foram calculadas antes, com a coifa de peça única. Desconte uns 20 m de cada uma:

| Caso, com a estrutura anterior | Apogeu provável |
| --- | --- |
| Motor rev. 10, garganta ø10,00 | 985 m |
| Garganta ø9,50 (exige cano 6061-T6 ou 6351-T6) | 1.031 m |
| Cano de 340 mm | 1.083 m |
| Motor rendendo como o Impulser de Nakka (129 s) | 1.183 m |
| Cano de aço em vez de alumínio | 756 m |
| Só cortar o cano, sem refazer grãos e tubeira | 800 m |

No caso conservador nenhuma versão chega a 1 km. A atual dá 780 m. A queima estática é que vai dizer em qual caso o motor está.

## O que tem na pasta

- `openrocket/Teiu_atualizado_2026-12-29_coifa_2_pecas.ork`: o modelo mais atual, para o OpenRocket 24.12. O 23.09 também abre, mas não lê o vento que aumenta com a altura.
- `openrocket/Teiu-I360EG10.eng`: curva de empuxo provável.
- `openrocket/Teiu-I360EG10-90pct.eng`: a mesma com 10% a menos.
- `rocketpy/Teiu_primeiro_voo_RocketPy.ipynb`: notebook didático em português, já com o motor rev. 10.

Os arquivos do motor rev. 9 estão em `99_versoes_antigas`.

## Abrir no OpenRocket

1. Copie os dois `.eng` para `%APPDATA%\OpenRocket\ThrustCurves`.
2. Abra ou reinicie o OpenRocket e carregue o `.ork`.
3. Na aba de simulações, rode de novo. O `.ork` novo vem sem resultados salvos: sem os `.eng` na pasta, ele abre sem motor.

O `.ork` da pasta `01_estrutura` já usa esses mesmos `.eng`.

## O que o modelo atualizado considera

- Estrutura rev. 1.6 (coifa em 2 peças e cauda impressa), recuperação rev. 4, um paraquedas no apogeu e botões de latão D5. O peso do liberador da coifa ainda é provisório.
- Motor rev. 10 e um espaçador de 43 mm (30 g) entre o anel de empuxo e o motor. As peças da estrutura rev. 1.4 pesam 41 g, o que tira uns 3 m.
- 2,578 kg sem motor, 3,763 kg no lançamento e 2,84 calibres de estabilidade.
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

O notebook usa a estrutura rev. 1.6 ideal, com 2,488 kg sem motor. Resultado: 1.027 m, o mesmo do OpenRocket. Com a estrutura rev. 1.2, mais leve, dava 1.065 m. Ele inclui o voo balístico e uma varredura de vento.

Uma lição aprendida: crie um foguete novo para cada voo. Reaproveitar o mesmo com paraquedas gera erros de divisão por zero.

## O que a LASC pede

Pela seção 10 do manual de 2026 (RCSM, Ed. 7, Rev. 1):

- O RocketPy é a ferramenta oficial, e a organização também aceita `.ork`.
- A equipe entrega o voo nominal e o balístico (regra CRS 10.1.11).

O conversor que transforma `.ork` em RocketPy (RocketSerializer 0.2.0) foi testado e **perde as aletas do Teiú**, porque só lê aletas trapezoidais e elípticas. Para o Teiú, entregue o `.py` ou `.ipynb`.

Para aprender: [aula em vídeo](https://www.youtube.com/watch?v=nBL_1zhV2zg) e [documentação do RocketPy](https://docs.rocketpy.org).
