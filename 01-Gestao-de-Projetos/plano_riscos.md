# Plano de Riscos

Escalas de Probabilidade (P) e Impacto (I): 1 = muito baixo; 5 = muito alto. A exposição qualitativa inicial é calculada por **P × I**. A Matriz GUT é um instrumento complementar e utiliza Gravidade × Urgência × Tendência.

| Risco | P | I | Exposição | Resposta preventiva / contingência | Responsável funcional |
|---|---:|---:|---:|---|---|
| Dados simulados pouco representativos | 4 | 4 | 16 | Documentar premissas; testar faixas; declarar limitações | Análise de Dados |
| Erro no ETL ou nos KPIs | 3 | 4 | 12 | Validar entradas, executar testes e conferir amostras manualmente | Análise de Dados |
| Atraso na integração | 4 | 3 | 12 | Integrar incrementalmente e priorizar entregáveis críticos | Coordenação |
| Modelo de otimização inadequado | 2 | 4 | 8 | Explicitar objetivo/restrições e testar cenários alternativos | Pesquisa Operacional |
| Perda ou corrupção de arquivos | 2 | 5 | 10 | Versionamento, cópia externa e teste de restauração | Coordenação |
| Exposição de informação sensível | 2 | 5 | 10 | Dados fictícios, revisão de commits, MFA e permissões mínimas | Segurança |

**Acompanhamento:** revisar os riscos a cada reunião de status. Se um risco ocorrer, registrar data, impacto, ação tomada e decisão sobre o escopo. A planilha `Matrizes.xlsx` apresenta a priorização GUT.
