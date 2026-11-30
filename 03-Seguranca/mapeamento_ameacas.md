# Mapeamento de Ameaças

## Ativos considerados
Arquivos CSV de estoque e vendas; scripts ETL e modelos; planilha de gestão; repositório Git; contas de acesso; computadores dos integrantes; relatórios, slides e vídeo.

| Ameaça | Causa / vulnerabilidade | Impacto potencial | Controle recomendado |
|---|---|---|---|
| Acesso indevido | Senha fraca, reutilizada ou compartilhada | Leitura, exclusão ou alteração não autorizada | Conta individual, MFA e privilégio mínimo |
| Vazamento de dados | Inclusão de dados pessoais, credenciais ou arquivos indevidos no Git | Exposição de informações | Dados fictícios, revisão de commits e verificação antes do push |
| Malware / ransomware | Dispositivo desatualizado ou arquivo malicioso | Indisponibilidade e perda de dados | Atualizações, proteção de endpoint e backups testados |
| Alteração não autorizada | Ausência de revisão de código e permissões excessivas | Resultado incorreto ou manipulação de dados | Revisão por pares, histórico Git e proteção de branches quando disponível |
| Indisponibilidade | Falha do equipamento ou serviço de nuvem | Atraso e perda de acesso aos artefatos | Cópia de segurança independente e procedimento de restauração |
| Phishing | Engenharia social e links falsos | Comprometimento de contas | Orientação, MFA e confirmação de solicitações sensíveis |

## Princípios e limites
Os controles buscam preservar confidencialidade, integridade, disponibilidade, rastreabilidade e menor privilégio. O mapeamento é acadêmico e não substitui análise formal de risco, teste de invasão ou auditoria.
