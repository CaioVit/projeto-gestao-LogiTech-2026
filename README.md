# LogiTech Distribuição — Projeto Integrador 2026

**Sistema de Apoio à Gestão de Estoque e Distribuição**  
**Empresa fictícia • Dados integralmente simulados • Protótipo acadêmico**

## 1. Visão geral
O projeto demonstra como combinar gestão de projetos, análise de dados, segurança da informação e pesquisa operacional para apoiar decisões logísticas. A solução organiza uma base de dez produtos e vendas simuladas de dois meses, calcula indicadores, identifica itens abaixo da demanda e compara alternativas de reposição e distribuição.

## 2. Problema e objetivo
**Problema:** como organizar dados de estoque e demanda e utilizar indicadores e modelos quantitativos para apoiar decisões de reposição e distribuição com premissas transparentes e controles básicos de segurança?

**Objetivo:** construir um protótipo reproduzível com ETL, três KPIs, visualizações, análise inicial de segurança/LGPD e dois modelos de otimização.

## 3. Estrutura do repositório

```text
01-Gestao-de-Projetos/       Termo de abertura, EAP, RACI, custos, riscos e comunicação
02-Analise-de-Dados/         CSVs, ETL, KPIs, testes e gráfico
03-Seguranca/                Ameaças, LGPD, Matriz GUT e autenticação
04-Pesquisa-Operacional/     Modelos de reposição, distribuição e cenários
05-Entrega-Final/            Relatório, caderno, slides, PDF, roteiro e checklist
```

A divisão foi organizada por frentes de trabalho/disciplina, mantendo a pasta de entrega final separada. Como o arquivo do portal fornecido mostra os links das páginas específicas, mas não traz o conteúdo delas, confira nas páginas 3–6 se os nomes e os entregáveis de cada disciplina correspondem exatamente a esta organização.

## 4. Requisitos
- Python 3.10 ou superior.
- Bibliotecas padrão do Python para ETL, KPIs, testes e modelos.
- `matplotlib` para gerar o gráfico (instalação via `requirements.txt`).

## 5. Como executar
Execute os comandos a partir da raiz do repositório.

```bash
# Instalar dependência de visualização
python -m pip install -r requirements.txt

# Preparar a base e calcular indicadores
python 02-Analise-de-Dados/scripts/etl.py
python 02-Analise-de-Dados/scripts/kpis.py

# Gerar o gráfico
python 02-Analise-de-Dados/scripts/visualizacoes.py

# Executar os modelos
python 04-Pesquisa-Operacional/modelo_estoque.py
python 04-Pesquisa-Operacional/modelo_distribuicao.py

# Executar cenários e testes
python 04-Pesquisa-Operacional/cenarios.py
python 02-Analise-de-Dados/scripts/testes_basicos.py
```

O ETL gera/atualiza `02-Analise-de-Dados/dados/estoque_tratado.csv`. O gráfico é salvo em `02-Analise-de-Dados/graficos/estoque_vs_demanda.png`.

## 6. Indicadores
1. **Valor estimado do estoque:** soma de estoque atual × custo unitário.
2. **SKUs abaixo da demanda:** quantidade de SKUs em que estoque atual < demanda mensal, e seu percentual sobre o total.
3. **Cobertura média:** média de estoque atual ÷ demanda mensal, expressa em meses.

A saída também apresenta vendas médias mensais e itens críticos como informações complementares.

## 7. Modelos de Pesquisa Operacional
- **Reposição:** enumera quantidades inteiras de compra por SKU e minimiza custo de compra + custo fixo de pedido + penalidade por falta.
- **Distribuição:** distribui a demanda de três regiões entre dois centros, minimizando custo unitário de transporte e respeitando capacidades e atendimento integral.
- **Cenários:** testa alterações de demanda, custo, penalidade e capacidade.

As funções objetivo e os parâmetros são didáticos, não custos comerciais reais.

## 8. Segurança e privacidade
Os dados operacionais são simulados. Não versionar nomes completos, RAs, documentos, senhas, tokens ou dados pessoais. A análise LGPD é introdutória e não equivale a parecer jurídico ou certificação.

## 9. Regras de compartilhamento e entrega
A página de apresentação da disciplina orienta criar uma pasta compartilhada na nuvem com os integrantes, organizar os materiais por disciplina, adicionar o professor à pasta e encaminhar a entrega por e-mail. A identificação dos integrantes (nome completo e RA) deve aparecer somente no documento final enviado ao professor, não no repositório.

A página de apresentação informa a data de fechamento de **30 de novembro de 2026**. O roteiro de vídeo deste repositório foi preparado para aproximadamente 10 minutos; confirme a duração máxima oficial na página 11 do portal antes de gravar. Confira também as instruções complementares das páginas específicas.

## 10. Materiais finais
- `05-Entrega-Final/Caderno_Projeto.docx`: documento editável completo.
- `05-Entrega-Final/Relatorio_Projeto_Integrador.pdf`: versão em PDF.
- `05-Entrega-Final/Apresentacao.pptx`: apresentação.
- `05-Entrega-Final/roteiro_video.md`: roteiro sugerido.
- `05-Entrega-Final/checklist_validacao.md`: conferência antes do envio.

## 11. Limitações
A amostra contém dez SKUs, dois meses simulados e apenas dois centros/três regiões. Os modelos são determinísticos e não consideram lead time, incerteza, frota, janelas de entrega ou dados reais. Resultados servem para demonstrar método e não devem ser interpretados como recomendações de uma operação comercial.
