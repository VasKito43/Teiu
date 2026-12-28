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
