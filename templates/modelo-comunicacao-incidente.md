# Modelos de Comunicação de Incidente

Templates curtos para manter alinhamento objetivo durante incidentes,
contornos temporários e encerramentos.

## 1. Aviso Inicial (Abertura / Triagem)
- **Severidade:** `<P1 / P2 / P3 / P4>` | **Chamado:** `<ID_CHAMADO>`
- **Impacto atual:** `<resumo objetivo do que está bloqueado ou degradado>`
- **Ação em curso:** `<diagnóstico inicial / frente acionada>`
- **Próxima atualização:** `<horário ou intervalo de SLA>`

## 2. Atualização de Andamento (Cadência)
- **Status:** `<Investigando / Contorno em validação / Escalonado para <FILA>>`
- **Evidência / Avanço:** `<o que foi isolado desde a última mensagem>`
- **Contorno (se aplicável):** `<resumo do paliativo e eventual conciliação>`
- **Próxima atualização:** `<horário>`

## 3. Resolução e Prevenção (Encerramento)
- **Resumo:** `<incidente normalizado / contorno ativo até release <VERSAO>>`
- **Causa raiz (preliminar ou confirmada):** `<bug / parametrização / integração / uso>`
- **Ações pós-incidente:** `<ajuste definitivo, conciliação de dados ou artigo de KB>`
