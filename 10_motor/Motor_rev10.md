# Motor do Teiú, rev. 10

Texto de apoio ao `Desenho_motor_Teiu_I360E_rosca_grafite_rev10_formato_Nakka.pdf`. Se algo aqui for diferente do desenho, vale o desenho. Tudo é calculado: o motor ainda não passou por hidrostático nem por queima estática.

## O que mudou da rev. 9

| Item | Rev. 9 | Rev. 10 |
| --- | --- | --- |
| Caixa | ø50,8 × ø44,45, pontas ø55 | cano ø50 × 3 (furo ø44), reto |
| Comprimento da caixa | 363 mm | 320 mm |
| Motor montado | 410,6 mm | 367,4 mm |
| Anel O | 39 × 3, entre a câmara e a rosca | 41 × 3, na boca do cano, por fora da rosca |
| Rosca | M48 × 1,5 | M46 × 1,5 |
| Grãos (4) | 42,15 × 19 × 73 mm | 41,7 × 16 × 65,7 mm |
| Propelente | 568 g | 535 g |
| Garganta e saída | ø10,70 e ø31 | ø10,00 e ø25,5 |
| Motor vazio e carregado | 827 g e 1.395 g | cerca de 650 g e 1.185 g |

## Como a perda ficou pequena

| | Impulso | Diferença |
| --- | --- | --- |
| Rev. 9 | 630 N·s | - |
| Só cortar o cano para 320 mm | 522 N·s | −17% |
| Rev. 10 | 600 N·s | −5% |

Três mudanças recuperaram a maior parte:

1. **Fechos mais curtos.** A tampa e a tubeira entram 22 mm no cano, em vez de 26,5 e 32,5. Sobra mais espaço para os grãos.
2. **Furo do grão menor**, de 19 para 16 mm. A área do furo fica 2,56 vezes a da garganta. Nakka pede no mínimo 2, e mais em grão comprido.
3. **Tubeira com saída menor**, mais perto da expansão ideal para essa pressão.

O espaçador de 3 mm entre os grãos ficou. Nakka suspeita que espaço curto entre grãos de KNSB estraga a curva de empuxo.

## Pressão e empuxo

| | Garganta ø10,00 | Garganta ø9,50 (opção) |
| --- | --- | --- |
| Kn, do começo ao pico | 287 a 317 | 318 a 351 |
| Pressão máxima prevista | 3,7 MPa | 4,9 MPa |
| Com propelente mais denso e rápido | 4,3 MPa | 5,4 MPa |
| Empuxo máximo | 379 N | 459 N |
| Impulso | 600 N·s | 614 N·s |
| Hidrostático | 6,3 MPa | 8,4 MPa |

A taxa de queima é a tabela do KNSB de Nakka. O rendimento foi ajustado para repetir a curva da rev. 9, com impulso específico de 114 s. O Impulser de Nakka, também de KNSB, entrega 129 s. Se o Teiú chegar perto disso, sobra empuxo.

## O cano aguenta?

O ponto mais fraco é a ponta: 2 mm de parede no fundo da rosca e 1,8 mm no assento do anel O. A tabela mostra quantas vezes a tensão no fundo da rosca cabe no escoamento do material, a frio:

| Liga | Escoamento | Em 3,8 MPa | No hidrostático de 6,3 MPa |
| --- | --- | --- | --- |
| 6063-T5 | 110 MPa | 2,5 | 1,5 (1,3 com cano torto) |
| 6063-T6 | 170 MPa | 3,9 | 2,4 |
| 6061-T6 | 240 MPa | 5,5 | 3,3 |
| 6351-T6 | 255 MPa | 5,9 | 3,6 |

- Os filetes trabalham folgados: 15 MPa no hidrostático, com 10 mm de rosca engatada.
- **A liga do cano precisa ser confirmada** com o vendedor. Prefira 6061-T6 ou 6351-T6. Tubo de serralheria costuma ser 6063-T5.
- Se o cano for de aço, o motor fica uns 700 g mais pesado e o apogeu cai para perto de 760 m.

## Anel O por fora da rosca

**O que melhora:** o anel entra direto na boca lisa do cano e não raspa nos filetes ao montar.

**O que muda:** a rosca passa a trabalhar com a pressão e o gás da câmara. Antes o anel barrava o gás antes dela. Por isso:

1. Encha os filetes de graxa de silicone.
2. Ponha massa de vedação na borda de dentro da tampa e da tubeira, contra o liner.
3. Lave a rosca com água quente logo depois de cada queima fria. O resíduo do KNSB ataca o alumínio e pode travar a rosca.
4. Troque os anéis a cada queima.

## O que muda no foguete

Os flanges continuam ø55 e o flange da tubeira fica no mesmo lugar (x 1135). A saída da tubeira fica 0,4 mm além da cauda. A estrutura rev. 1.4 já traz as duas peças que faltavam, na folha 9 do desenho:

- **Frente:** um espaçador de compensado de 43 mm entre o anel de empuxo e a tampa do motor.
- **Trás:** um anel de alumínio ø55 × ø50,2 × 8 sobre o cano, no lugar do ressalto ø55 da rev. 9. Ele entra no cano antes de rosquear a tubeira.

Juntas, elas pesam 41 g. A simulação conta 30 g, e a diferença tira uns 3 m do apogeu.

A tubeira ficou mais leve, então pode esquentar mais que os 180 a 190 °C estimados para a rev. 9. Meça na queima estática.

## Ordem dos testes

1. Hidrostático com água a 6,3 MPa, com a tampa 2A e todos longe.
2. Queima estática com a garganta ø10,00, medindo empuxo e pressão.
3. Se a pressão ficar perto de 3,7 MPa e o cano for 6061-T6 ou 6351-T6, novo hidrostático a 8,4 MPa e estática com a garganta ø9,50.
4. Voo só depois de uma estática dentro do previsto.

## Scripts

Em `scripts`, para Python 3 com numpy e matplotlib:

- `geom10.py`: fonte de todas as medidas e das massas.
- `balistica_knsb.py`: Kn, pressão, empuxo e impulso.
- `gerar_eng.py pasta`: gera os dois `.eng`.
- `desenho_rev10.py saida.pdf`: gera o desenho.

## Fontes

- Nakka: [Epoch](https://www.nakka-rocketry.net/epoch.html), [cálculo de pressão e Kn](https://www.nakka-rocketry.net/design1.html), [taxa de queima medida](https://www.nakka-rocketry.net/bntest.html), [furo e garganta](https://www.nakka-rocketry.net/burnrate.html), [Impulser](https://www.nakka-rocketry.net/impulser.html), [Kappa](https://www.nakka-rocketry.net/kappa.html) e [espaço entre grãos](https://www.nakka-rocketry.net/preview.html).
- Escoamento das ligas: valores mínimos usuais de extrudados (ASTM B221). Confira no certificado do cano.
