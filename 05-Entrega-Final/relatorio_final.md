# LOGITECH DISTRIBUIÇÃO
## Projeto Integrador — Sistema de Apoio à Gestão de Estoque e Distribuição

**Instituição:** [preencher]  
**Curso:** [preencher]  
**Disciplinas:** Gestão de Projetos, Análise de Dados, Segurança da Informação e Pesquisa Operacional  
**Integrantes:** [inserir nomes e RAs na versão final]  
**Docente:** [preencher]  
**Local:** [cidade] — 2026

## Resumo
Este projeto apresenta um protótipo acadêmico de apoio à gestão de estoque e distribuição para a empresa fictícia LogiTech Distribuição. A proposta integra gestão de projetos, análise de dados com Python, segurança da informação e pesquisa operacional. Foi criada uma base simulada de produtos, estoque e vendas, processada por ETL. São calculados indicadores de valor do estoque, itens abaixo da demanda mensal e cobertura média. A segurança é abordada por mapeamento de ameaças, controles, princípios da LGPD e Matriz GUT. Por fim, são implementados modelos simplificados de reposição e distribuição. Os dados são simulados e não comprovam ganhos em uma operação real.

**Palavras-chave:** logística; estoque; análise de dados; segurança da informação; otimização.

## 1 Introdução
O controle de estoque e a distribuição exigem informações organizadas para apoiar decisões de reposição e atendimento da demanda. Dados dispersos ou analisados sem critérios podem contribuir para excesso ou falta de produtos, custos e atrasos. Este projeto propõe um protótipo integrado para demonstrar métodos de apoio à decisão.

## 2 Problema e objetivos
**Problema:** como organizar dados de estoque e demanda e utilizar indicadores e otimização para apoiar decisões logísticas, considerando controles básicos de segurança?

**Objetivo geral:** desenvolver um protótipo acadêmico integrado para apoiar a gestão de estoque e distribuição.

**Objetivos específicos:** estruturar base simulada; executar ETL; calcular três KPIs; produzir visualização; identificar ameaças; discutir princípios da LGPD; priorizar riscos pela GUT; formular dois modelos de otimização.

## 3 Metodologia
Estudo aplicado e demonstrativo, com dados inteiramente simulados. O processo abrange definição de escopo, preparação de CSV, ETL em Python, cálculo de indicadores, análise qualitativa de segurança e modelos determinísticos de otimização. Requer Python 3.10 ou superior.

## 4 Gestão de Projetos
O Termo de Abertura define justificativa, objetivos, escopo e exclusões. A EAP divide o trabalho em gestão, dados, segurança, pesquisa operacional e encerramento. A RACI distribui responsabilidades por papéis e deve ser adaptada aos integrantes reais. Custos, riscos e comunicação estão documentados nos arquivos desta pasta.

## 5 Análise de Dados
A base contém dez produtos e registros simulados de vendas em dois meses. O ETL valida quantidades, padroniza campos, agrega vendas por produto e calcula cobertura de estoque.
**KPIs:** (1) valor estimado do estoque = soma de estoque × custo unitário; (2) percentual de SKUs cujo estoque é inferior à demanda mensal; (3) cobertura média = média do estoque dividido pela demanda mensal. Os resultados numéricos devem ser obtidos pela execução dos scripts e inseridos pelo grupo. Cobertura e estoque abaixo da demanda devem ser interpretados junto a prazo de entrega, sazonalidade e estoque de segurança.

## 6 Segurança da Informação e LGPD
Foram mapeadas ameaças relacionadas a credenciais compartilhadas, exposição de arquivos, malware, alterações não revisadas, phishing e perda de dados. Recomenda-se MFA, contas individuais, privilégio mínimo, revisão de código, atualização de dispositivos e backups testados. O protótipo não utiliza dados pessoais. A análise da LGPD é introdutória e não constitui parecer jurídico ou certificação de conformidade.

## 7 Pesquisa Operacional
**Reposição:** o modelo minimiza custo de compra, custo fixo de pedido e penalidade didática por falta. A variável de decisão é a quantidade inteira comprada por produto; o script enumera quantidades entre zero e cem.

**Distribuição:** o modelo aloca demanda de três regiões entre dois centros, minimizando custos unitários de transporte e respeitando capacidade e atendimento integral da demanda. A busca exaustiva demonstra o conceito sem Excel Solver.

**Cenários:** testar aumento de demanda, custo de compra, penalidade por falta e redução de capacidade, registrando os resultados efetivamente obtidos.

## 8 Resultados e discussão
Executar os scripts e inserir nesta seção os valores, saídas e gráficos gerados. Conferir os cálculos por amostragem e registrar limitações. Não afirmar resultados que não tenham sido executados e verificados.

## 9 Conclusão
O protótipo demonstra a integração entre gestão, dados, segurança e otimização. A análise organiza informações; os controles reduzem riscos; e os modelos comparam alternativas sob restrições. Como evolução, recomenda-se utilizar dados autorizados e anonimizados, ampliar o histórico, considerar incertezas e validar os modelos com profissionais da área.

## Referências iniciais
BRASIL. Lei nº 13.709, de 14 de agosto de 2018. Lei Geral de Proteção de Dados Pessoais.  
PROJECT MANAGEMENT INSTITUTE. *A Guide to the Project Management Body of Knowledge (PMBOK Guide).* 7. ed. Newtown Square: PMI, 2021.  

