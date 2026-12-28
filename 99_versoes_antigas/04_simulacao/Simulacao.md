# Simulação do Teiú

## Qual número usar

| Caso | Apogeu | Pouso | Para que serve |
| --- | --- | --- | --- |
| **Provável** | 1.007 m | uns 630 m a favor do vento | expectativa para o voo de teste |
| Conservador | 820 m | uns 1,4 km | tamanho do campo e busca |
| Balístico (paraquedas não abre) | 1.006 m | uns 470 m contra o vento | segurança |
| Ideal, estrutura rev. 1.3 | 1.081 m | - | comparação com projetos antigos |

O provável usa vento de 2,5 m/s. O conservador usa motor 10% mais fraco e vento de 6 m/s. O campo ideal é grande e com vento fraco.

## O que tem na pasta

- `openrocket/Teiu_atualizado_2026-12-24_coifa_3D.ork`: o modelo mais atual, para o OpenRocket 24.12.
- `openrocket/Teiu-I420EG9R.eng`: curva de empuxo provável.
- `openrocket/Teiu-I420EG9R-90pct.eng`: a mesma com 10% a menos.
- `rocketpy/Teiu_primeiro_voo_RocketPy.ipynb`: notebook didático em português.

## Abrir no OpenRocket

1. Copie os dois `.eng` para `%APPDATA%\OpenRocket\ThrustCurves`.
2. Abra ou reinicie o OpenRocket e carregue o `.ork`.
3. Na aba de simulações, rode de novo. Sem os `.eng` na pasta, só aparecem os resultados salvos.

Os arquivos `.ork` das pastas `01_estrutura` e `02_recuperacao` usam uma curva antiga, `Teiu-I420EG9`, que não veio no pacote. Para simular com eles, troque o motor por `Teiu-I420EG9R`.

## O que o modelo atualizado considera

- Estrutura rev. 1.3 (coifa inteira impressa), recuperação rev. 3, um paraquedas no apogeu e botões de latão D5.
- 2,495 kg sem motor, 3,890 kg no lançamento e 2,64 calibres de estabilidade.
- Campo Mourão: 585 m de altitude, 27 °C e 945 hPa.
- Vento de leste, que aumenta com a altura. Trilho de 4 m a 85°.

Quanto cada ajuste mudou no apogeu, partindo do caso ideal de 1.117 m:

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

O RocketPy foi conferido com a coifa anterior, de fibra, e deu quase o mesmo nos três casos: 1.018, 830 e 1.018 m, contra 1.016, 830 e 1.017 m do OpenRocket.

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

O notebook usa a estrutura rev. 1.2 ideal, com 2,363 kg. Resultado: 1.094 m, contra 1.093 m do OpenRocket para essa mesma revisão. Ele inclui o voo balístico e uma varredura de vento.

Uma lição aprendida: crie um foguete novo para cada voo. Reaproveitar o mesmo com paraquedas gera erros de divisão por zero.

## O que a LASC pede

Pela seção 10 do manual de 2026 (RCSM, Ed. 7, Rev. 1):

- O RocketPy é a ferramenta oficial, e a organização também aceita `.ork`.
- A equipe entrega o voo nominal e o balístico (regra CRS 10.1.11).

O conversor que transforma `.ork` em RocketPy (RocketSerializer 0.2.0) foi testado e **perde as aletas do Teiú**, porque só lê aletas trapezoidais e elípticas. Para o Teiú, entregue o `.py` ou `.ipynb`.

Para aprender: [aula em vídeo](https://www.youtube.com/watch?v=nBL_1zhV2zg) e [documentação do RocketPy](https://docs.rocketpy.org).
