# Playbook de Triagem, SLAs e Operação Assistida (Suporte Técnico)

Guia operacional estruturado para padronizar triagem de incidentes, metas de SLA,
fluxo de escalonamento, implantação/parametrização de unidades e acompanhamento em
operação assistida.

> Nota: cenários, exemplos de ERP e métricas deste repositório são fictícios e
> genéricos, elaborados para fins de portfólio e padronização de processos.

## Objetivos
- Padronizar a classificação de severidade (P1–P4) e a leitura de impacto operacional.
- Definir critérios objetivos de diagnóstico, contorno, causa raiz e escalonamento.
- Estruturar viradas de unidade (parametrização, testes e capacitação) com checklist.
- Conduzir operação assistida com critérios claros de encerramento e transição ao N1/N2.

## Estrutura do Repositório
- `01-triagem-e-severidade.md` — matriz de severidade, SLAs alvo e gatilhos iniciais.
- `02-fluxo-atendimento-e-escalonamento.md` — investigação, registro e passagem de bastão.
- `03-implantacao-e-parametrizacao.md` — preparação, configuração e validação pré-virada.
- `04-operacao-assistida.md` — monitoramento pós-go-live, ajustes e critérios de saída.
- `templates/checklist-implantacao-unidade.md` — checklist marcável de implantação.
- `templates/modelo-comunicacao-incidente.md` — templates de abertura, atualização e resolução.
- `scripts/validar_playbook.py` — validador em Python 3 (biblioteca padrão) da estrutura v1.

## Projetos Relacionados
- [Auditoria de Consistência de Dados e Análise de SLAs (SQL)](https://github.com/EduPiccolini/sql-auditoria-dados-e-slas) — base simulada e consultas em PostgreSQL para detectar inconsistências e medir indicadores de fila/SLA.
- [Analisador de Logs e Validador de Planilhas (Python 3)](https://github.com/EduPiccolini/python-analisador-logs-validacao-csv) — automação com biblioteca padrão do Python 3 para validar CSVs operacionais, resumir logs e gerar relatórios de apoio ao diagnóstico.

## Como Validar a Estrutura Localmente
Execute a partir da raiz do repositório:

```bash
python3 scripts/validar_playbook.py
