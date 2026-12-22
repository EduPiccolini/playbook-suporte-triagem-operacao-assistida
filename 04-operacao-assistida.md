# 04 — Operação Assistida

Guia para conduzir o acompanhamento pós-virada em produção, registrar ajustes
operacionais e encerrar a operação assistida com segurança.

## 1. Janela e Rituais de Acompanhamento
- **Duração sugerida:** 5 a 15 dias úteis após o go-live (ajustável conforme o porte
  da unidade ou criticidade do fluxo).
- **Ritual diário (15–30 min):** revisar incidentes abertos, gargalos de fila,
  pendências de parametrização e próximos marcos.
- **Canal de contingência:** manter canal visível para abertura rápida de P1/P2,
  evitando pedidos paralelos sem registro.

## 2. Priorização e Tratamento de Intercorrências
- **Bloqueios operacionais (P1/P2):** atuação imediata conforme `01-triagem-e-severidade.md`
  e `02-fluxo-atendimento-e-escalonamento.md`.
- **Dúvidas recorrentes de uso:** consolidar respostas curtas e publicar em FAQ/KB
  para reduzir repetição na fila.
- **Ajustes de configuração/integração:** registrar antes e depois, impacto em
  fechamento/conciliação e responsável pela validação.

## 3. Indicadores de Acompanhamento (Leitura Operacional)
| Indicador | O que Observa | Sinal de Atenção |
| :--- | :--- | :--- |
| **Volume de chamados/dia** | Demanda pós-virada por categoria | Pico sustentado após D+3 |
| **Incidentes P1/P2 abertos** | Risco de parada ou impacto fiscal/ERP | Reincidência do mesmo bloqueio |
| **SLA de 1ª resposta e contorno** | Capacidade de resposta da equipe | Estouro recorrente na janela |
| **Pendências de parametrização** | Lacunas de cadastro ou regra | Itens sem dono ou sem prazo |

## 4. Critérios de Encerramento e Transição (Exit Criteria)
A operação assistida só deve ser encerrada quando todos os pontos abaixo forem atendidos:
- **Zero incidentes P1** abertos ou sem contorno validado.
- **Estabilidade de SLAs** dentro da meta combinada nos últimos dias da janela.
- **Pendências de implantação** classificadas (encerradas ou convertidas em backlog
  priorizado com aceite do responsável).
- **Autonomia operacional:** usuários e N1/parceiro executam a rotina principal
  sem dependência constante do time de implantação.

## 5. Encerramento e Handoff para Rotina
- Registrar ata final com resumo de incidentes, ajustes aplicados e lições aprendidas.
- Atualizar `templates/checklist-implantacao-unidade.md` (se aplicável) e transferir
  a conta para o fluxo padrão de suporte.
