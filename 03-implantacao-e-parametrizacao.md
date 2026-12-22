# 03 — Implantação e Parametrização

Roteiro operacional para preparar, configurar e validar novas unidades, clientes ou
módulos antes da virada para produção.

## 1. Alinhamento e Escopo Inicial
- **Responsáveis (RACI simplificado):** definir dono da unidade/cliente, suporte de
  implantação, banco/integrações e aprovação de negócio.
- **Janela de virada:** registrar data/hora, duração prevista, freeze de alterações e
  canal oficial de contingência.
- **Dependências:** confirmar credenciais, certificados, filas de atendimento e
  integrações com ERP/APIs.

## 2. Parametrização e Cadastros Base
- **Perfis e acessos:** validar papéis, alçadas e segregação mínima antes do treino.
- **Regras e tabelas de apoio:** conferir parâmetros fiscais/operacionais, séries,
  naturezas e mapeamentos de códigos (evitando colisões entre cadastros).
- **Integrações e conectores:** testar autenticação, webhooks/filas, formatos
  JSON/XML e tratamento de timeout ou rejeição.

## 3. Testes Pré-Virada e Critério de Go/No-Go
- **Cenários críticos:** cobrir fluxo principal, exceções comuns e contingência.
- **Evidências:** registrar massa de teste, resultado esperado, resultado obtido e
  responsável pela aprovação.
- **Bloqueio de virada (No-Go):** falhas P1 sem contorno validado ou divergência
  grave em dados/integrações adiam o go-live.

## 4. Rollback e Passagem para Operação Assistida
- **Plano de contingência:** documentar como reverter parâmetros ou pausar filas
  sem corromper histórico.
- **Checklist de saída:** anexar o `templates/checklist-implantacao-unidade.md`
  preenchido e iniciar o monitoramento do `04-operacao-assistida.md`.
