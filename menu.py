

class MenuToolkit:
    """Ferramentas para criação de menus interativos no terminal."""

    def __init__(self):
        pass

    def select(self, titulo: str, opcoes: list) -> str | None:
        """
        Exibe um menu de seleção para o usuário e retorna a opção escolhida.

        :param titulo: O título exibido acima das opções.
        :param opcoes: Lista de opções disponíveis (ex: ['Copel', 'Tecsys']).
        :return: O texto da opção escolhida, ou None se a opção for inválida.
        """

        print(f"\n{titulo}")
        print("-" * len(titulo))

        for i, opcao in enumerate(opcoes, start=1):
            print(f"{i} - {opcao}")

        print("-" * len(titulo))

        escolha = input("Digite o número da opção desejada: ").strip()

        if not escolha.isdigit() or not 1 <= int(escolha) <= len(opcoes):
            print(f"Opção inválida: '{escolha}'. Escolha um número entre 1 e {len(opcoes)}.")
            return None

        opcao_escolhida = opcoes[int(escolha) - 1]
        print(f"Você selecionou: {opcao_escolhida}")
        return opcao_escolhida