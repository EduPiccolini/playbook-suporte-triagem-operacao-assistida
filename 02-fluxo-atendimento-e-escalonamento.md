# 02 — Fluxo de Atendimento e Escalonamento

Guia prático para investigar incidentes, decidir entre contorno e causa raiz,
escalonar sem gargalos e manter comunicação previsível com o cliente.

## 1. Coleta Inicial (Antes de Alterar Qualquer Parâmetro)
- **Processo esperado:** qual regra ou fluxo de negócio deveria ocorrer?
- **Comportamento atual:** o que está acontecendo na prática?
- **Passo a passo reproduzido:** quais telas, ações ou integrações antecederam a falha?
- **Evidências de erro:** há código, mensagem de retorno, status HTTP, XML ou ID de transação?

## 2. Sequência de Investigação e Isolamento
1. **Uso operacional:** validar se o fluxo seguiu o procedimento esperado (ex.: conferência de documento, permissão ou rotina).
2. **Parametrização e cadastros:** revisar configurações fiscais, regras de negócio e tabelas de apoio.
3. **Integrações e payloads:** inspecionar requisições/respostas HTTP, status codes, campos obrigatórios e validações de XML/JSON.
4. **Dados e logs:** cruzar logs de rastreamento e consultas de leitura (sempre em modo seguro) para confirmar inconsistência.

## 3. Contorno (Workaround) vs. Correção Definitiva
- **Quando usar contorno:** quando há bloqueio operacional relevante (ex.: expedição ou faturamento) e a correção definitiva depende de release/hotfix.
- **Critérios mínimos do contorno:**
  - Validar impacto colateral e reversibilidade com o responsável do cliente.
  - Registrar o que foi ajustado manualmente para conciliação posterior.
  - Revalidar a correção definitiva em homologação antes de aplicar em produção.

## 4. Matriz de Escalonamento
| Fila / Especialidade | Gatilho de Escalonamento | Evidências Obrigatórias no Handoff / Passagem de bastão |
| :--- | :--- | :--- |
| **Banco de Dados / SQL** | Travamento, divergência de carga, inconsistência de dados | Chave/ID afetado, janela do incidente, consulta de leitura |
| **Desenvolvimento / Produto** | Bug confirmado após checar uso e parametrização | Passos de reprodução, logs, versão/pacote, contorno ativo |
| **Integrações / API** | Falha de contrato, rejeição recorrente ou timeout externo | Status HTTP, payload sanitizado, timestamp, correlation ID |
| **Implantação / Fiscal** | Divergência de regra tributária, cadastro ou virada de unidade | Cenário esperado, documento exemplo, impacto em fechamento |

## 5. Comunicação e Cadência Durante o Incidente
- **Alinhamento inicial:** informar o diagnóstico preliminar e se já há frente de escalonamento aberta.
- **Cadência fixa:** combinar o próximo retorno (ex.: a cada 1–2 horas em P1/P2), mesmo sem novidade técnica.
- **Encerramento com prevenção:** registrar causa raiz, resumo do contorno e link para KB/artigo evitando reincidência.
