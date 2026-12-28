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
