# Termo de Abertura — Project Charter

**Projeto:** Sistema de Apoio à Gestão de Estoque e Distribuição — LogiTech Distribuição  
**Organização:** empresa fictícia, criada exclusivamente para fins acadêmicos  
**Patrocinador/cliente simulado:** direção de operações da LogiTech  
**Responsável:** equipe acadêmica (papel de coordenação)  
**Horizonte:** projeto acadêmico de 2026

## 1. Justificativa
A empresa fictícia LogiTech Distribuição precisa consolidar dados de estoque, demanda e vendas para apoiar decisões de reposição e alocação de entregas. A ausência de indicadores consistentes pode dificultar a identificação de itens críticos e a comparação de alternativas de distribuição. O projeto demonstra, em escala acadêmica, como gestão, análise de dados, segurança da informação e pesquisa operacional podem apoiar essas decisões.

## 2. Problema
Como organizar dados simulados de estoque e vendas, identificar itens com risco de falta e comparar decisões de reposição e distribuição, considerando custos, capacidades e controles básicos de segurança?

## 3. Objetivo geral
Desenvolver um protótipo acadêmico reproduzível que integre dados, indicadores, controles de segurança e modelos quantitativos para apoiar a gestão de estoque e distribuição.

## 4. Objetivos específicos
- Estruturar bases CSV coerentes de produtos, estoque, demanda e vendas.
- Implementar um processo ETL com validações e saída reproduzível.
- Calcular indicadores de valor de estoque, itens abaixo da demanda e cobertura média.
- Mapear ameaças, propor controles e realizar uma análise introdutória da LGPD.
- Priorizar riscos por meio da Matriz GUT.
- Formular e executar modelos discretos de reposição e distribuição.
- Comparar cenários, registrar resultados e explicitar limitações.

## 5. Escopo incluído
Preparação e validação de dados simulados; scripts Python; KPIs e gráficos; gestão do projeto (EAP, RACI, custos, riscos e comunicação); análise inicial de segurança/LGPD; Matriz GUT; política de autenticação; modelo de reposição; modelo de transporte; cenários; relatório, apresentação e roteiro de vídeo.

## 6. Fora do escopo
Implantação comercial; operação real de armazém; integração com ERP, transportadoras ou sistemas externos; compras automatizadas; uso de dados pessoais reais; previsão estatística de demanda; auditoria formal ou certificação de conformidade.

## 7. Entregáveis e critérios de aceitação
| Entregável | Critério de aceitação |
|---|---|
| Dados e ETL | CSV de entrada documentados; validações executadas; CSV tratado gerado sem erro |
| KPIs e visualização | Fórmulas documentadas; resultados reproduzíveis; gráfico legível |
| Gestão | Termo de abertura, EAP, RACI, custos, riscos e comunicação coerentes entre si |
| Segurança | Ativos, ameaças, controles, GUT, política de autenticação e limites da análise LGPD documentados |
| Pesquisa operacional | Dois modelos executáveis, com variáveis, objetivo, restrições e cenários comparáveis |
| Entrega final | Relatório e apresentação coerentes com os resultados realmente executados |

## 8. Premissas
- Todos os dados operacionais são simulados e não representam uma empresa real.
- As demandas mensais são parâmetros projetados fornecidos na base didática.
- Os registros de vendas representam dois meses simulados (setembro e outubro de 2026).
- Os custos de reposição, penalidades e transporte são parâmetros didáticos, não cotações reais.
- Python 3.10 ou superior está disponível para executar os scripts.

## 9. Restrições
Escopo e prazo acadêmicos; informações limitadas a dez SKUs, dois meses de vendas, dois centros e três regiões; modelos determinísticos; sem dados pessoais reais.

## 10. Partes interessadas
| Parte interessada | Interesse | Estratégia de envolvimento |
|---|---|---|
| Professor da disciplina | Aderência às orientações e avaliação | Compartilhar pasta e entregar relatório/apresentação |
| Equipe acadêmica | Execução e integração dos artefatos | Reuniões, matriz RACI e revisão por pares |
| Gestão fictícia de operações | Decisões simuladas sobre estoque e distribuição | Validar premissas e interpretar indicadores |
| Usuários fictícios do processo | Disponibilidade de produtos | Representados pela demanda simulada |

## 11. Estimativa de custos
A estimativa acadêmica consolidada é de **R$ 130,00**, composta por rateio mensal de internet (R$ 80,00) e reserva estimada (R$ 50,00). Computador, armazenamento em plano gratuito e ferramentas Python são tratados como recursos sem desembolso adicional. A estimativa não representa orçamento comercial nem despesa efetivamente comprovada.

## 12. Riscos principais
Baixa representatividade dos dados; erros de ETL/KPIs; atraso na integração; modelo quantitativo inadequado; perda de arquivos; exposição de informações. Ver plano de riscos e Matriz GUT.

## 13. Aprovação
O escopo e os critérios devem ser validados pelo professor. Os papéis da RACI são funcionais e devem ser distribuídos entre os integrantes reais antes da entrega.
