# Checklist de Implantação e Virada de Unidade

Use este checklist para acompanhar a preparação, a validação pré-go-live e a
transição para a operação assistida (`04-operacao-assistida.md`).

- **Unidade / Cliente (fictício ou código interno):** `<UNIDADE_ID>`
- **Data da virada:** `<AAAA-MM-DD>`
- **Responsável técnico / implantação:** `<NOME_RESPONSAVEL>`

## 1. Pré-Requisitos e Alinhamento
- [ ] Escopo, janela de virada e canal oficial de contingência confirmados.
- [ ] Responsáveis definidos (suporte, banco/SQL, integrações, negócio/fiscal).
- [ ] Acessos, perfis e permissões validados em ambiente de homologação.
- [ ] Plano de rollback/contingência revisado e aprovado.

## 2. Parametrização, Cadastros e Integrações
- [ ] Tabelas de apoio, regras operacionais e mapeamentos conferidos.
- [ ] Conectores/APIs, credenciais, webhooks e filas testados sem erro bloqueante.
- [ ] Validações de documentos/integrações (ex.: campos obrigatórios, formatos) OK.

## 3. Testes e Capacitação
- [ ] Cenários críticos ponta a ponta executados (Go/No-Go registrado).
- [ ] Treinamento inicial e guia rápido entregues aos usuários-chave.
- [ ] Filas N1/N2 e critérios de escalonamento alinhados antes do D+1.

## 4. Encerramento da Operação Assistida (Exit Criteria)
- [ ] Zero incidentes P1 abertos ou sem contorno validado.
- [ ] SLAs dentro da meta combinada nos últimos dias da janela.
- [ ] Pendências residuais convertidas em backlog com dono e prazo.
- [ ] Aceite formal para transição ao suporte padrão.
