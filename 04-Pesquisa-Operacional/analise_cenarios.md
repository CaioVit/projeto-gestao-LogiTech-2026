# Análise de Cenários

Os cenários abaixo são testes de sensibilidade com parâmetros didáticos. Os valores não são cotações nem previsões operacionais.

## 1. Reposição de estoque
O modelo minimiza custo de compra + custo fixo de pedido + penalidade por unidade em falta. Na referência, o custo fixo é R$ 12,00 por pedido, a penalidade é R$ 14,00 por unidade não atendida e o limite de enumeração é 100 unidades por SKU.

| Cenário | Compra sugerida (un.) | Falta residual (un.) | Custo objetivo |
|---|---:|---:|---:|
| Base | 20 | 8 | R$ 332,00 |
| Demanda mensal +20% | 33 | 12 | R$ 497,40 |
| Custo unitário +10% | 12 | 16 | R$ 344,80 |
| Penalidade por falta em dobro | 28 | 0 | R$ 340,00 |

**Leitura:** o aumento de demanda eleva a compra sugerida e o custo. O aumento de custo torna menos atraente repor alguns itens. Quando a penalidade por falta dobra, o modelo passa a repor o papel higiênico e elimina a falta residual. A função objetivo é um instrumento didático e não representa o custo total real de uma operação.

## 2. Distribuição
Demanda das regiões: R1 = 40, R2 = 35, R3 = 25 unidades. Capacidades: Centro A = 60 e Centro B = 50. Custos unitários simulados: A = (4, 6, 5) e B = (5, 4, 7) para as regiões 1 a 3.

| Cenário | Custo mínimo | Volume A | Volume B |
|---|---:|---:|---:|
| Base | R$ 430,00 | 60 | 40 |
| Capacidade A reduzida para 50 | R$ 440,00 | 50 | 50 |
| Capacidade B reduzida para 40 | R$ 430,00 | 60 | 40 |
| Custo da rota A → Região 1 +20% | R$ 458,00 | 60 | 40 |

**Leitura:** reduzir A em 10 unidades desloca 10 unidades para B e aumenta o custo em R$ 10,00. Reduzir B de 50 para 40 não altera a solução, pois o cenário-base já utiliza somente 40 unidades de B. O aumento de 20% no custo da rota A→R1 eleva o custo total em R$ 28,00, embora a alocação ótima permaneça igual.

## 3. Limitações
Os modelos são determinísticos e utilizam dados simulados. Não consideram incerteza de demanda, lead time, estoque de segurança, múltiplos períodos, veículos, janelas de entrega, distância geográfica, custos fixos de transporte por rota ou restrições reais de fornecedores. A enumeração é viável pelo pequeno tamanho do problema; problemas maiores exigiriam solver de otimização.
