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
