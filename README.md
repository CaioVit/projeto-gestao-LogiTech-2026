# projeto-gestao-LogiTech-2026
**Empresa fictícia. Todos os dados operacionais são simulados.**

## Problema
Dificuldades no acompanhamento de estoque, identificação de demanda e planejamento da distribuição.

## Objetivo
Desenvolver um protótipo acadêmico integrado com ETL, três KPIs, visualizações, análise de segurança/LGPD e dois modelos de otimização.

## Estrutura
- `01-Gestao-de-Projetos`: Project Charter, EAP, RACI, custos, riscos e comunicação.
- `02-Analise-de-Dados`: dados CSV, ETL, KPIs e gráfico.
- `03-Seguranca`: ameaças, LGPD, GUT e autenticação.
- `04-Pesquisa-Operacional`: reposição, distribuição e cenários.
- `05-Entrega-Final`: relatório, apresentação e roteiro de vídeo.

## Execução
Python 3.10+. Execute na raiz:
`python 02-Analise-de-Dados/scripts/etl.py`
`python 02-Analise-de-Dados/scripts/kpis.py`
`python 04-Pesquisa-Operacional/modelo_estoque.py`
`python 04-Pesquisa-Operacional/modelo_distribuicao.py`

Gráficos: `python -m pip install matplotlib` e depois `python 02-Analise-de-Dados/scripts/visualizacoes.py`.

**Integridade:** revisar o conteúdo, adaptar à orientação do professor, executar e validar os códigos, substituir papéis genéricos da RACI e inserir apenas resultados realmente obtidos. Não apresentar dados simulados como reais.
