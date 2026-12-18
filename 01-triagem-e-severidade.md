# 01 — Triagem e Matriz de Severidade

Define como classificar incidentes e solicitações de suporte para priorizar o que impacta a operação.

## Matriz de Severidade e SLA Alvo

| Nível | Impacto Operacional | Exemplos Típicos | Primeira Resposta (Alvo) | Contorno / Resolução (Alvo) |
| :--- | :--- | :--- | :--- | :--- |
| **P0 (Crítica)** | Operação parada ou bloqueio total de faturamento/caixa | Queda geral do ERP, falha de emissão fiscal em massa | Até 15 min | Até 4 h (contorno) |
| **P1 (Alta)** | Fluxo principal degradado com paliativo existente | Lentidão severa em módulo crítico, divergência de saldo | Até 1 h | Até 8 h |
| **P2 (Média)** | Falha pontual ou dúvida operacional sem parada | Erro em relatório secundário, ajuste de permissão | Até 4 h | Até 24 h |
| **P3 (Baixa)** | Melhoria, solicitação estética ou dúvida geral | Sugestão de fluxo, consulta documental | Até 1 dia útil | Conforme backlog |

## Critérios de Escalonamento
- Escalone para **N2 / Banco de Dados** quando houver suspeita de inconsistência, travamento ou divergência de carga.
- Escalone para **Produto / Engenharia / Planejamento e Desenvolvimento ** quando o comportamento exigir correção de código no sistema ou mudança de regra.
