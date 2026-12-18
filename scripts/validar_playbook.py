from pathlib import Path
import sys


# Arquivos obrigatórios para considerar a v1 do playbook pronta para o GitHub.
ARQUIVOS_OBRIGATORIOS = [
    "README.md",
    "01-triagem-e-severidade.md",
    "02-fluxo-atendimento-e-escalonamento.md",
    "03-implantacao-e-parametrizacao.md",
    "04-operacao-assistida.md",
    "templates/checklist-implantacao-unidade.md",
    "templates/modelo-comunicacao-incidente.md",
]


def validar_estrutura(raiz_repositorio: Path) -> list[str]:
    """Retorna uma lista de problemas encontrados na estrutura do playbook."""
    problemas: list[str] = []

    for caminho_relativo in ARQUIVOS_OBRIGATORIOS:
        arquivo = raiz_repositorio / caminho_relativo
        if not arquivo.exists():
            problemas.append(f"Ausente: {caminho_relativo}")
            continue

        # Evita arquivos vazios ou apenas com espaços em branco.
        conteudo = arquivo.read_text(encoding="utf-8").strip()
        if not conteudo:
            problemas.append(f"Vazio: {caminho_relativo}")

    return problemas


def main() -> int:
    raiz = Path(__file__).resolve().parent.parent
    problemas = validar_estrutura(raiz)

    if problemas:
        print("Pendências encontradas no playbook:")
        for item in problemas:
            print(f"- {item}")
        return 1

    print("Playbook validado: todos os arquivos obrigatórios existem e têm conteúdo.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
