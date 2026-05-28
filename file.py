import os

class FileToolkit:
    """Ferramentas para manipulação de arquivos e diretórios."""

    def __init__(self):
        pass

    def list_files(self, folder_path: str) -> list | None:
        """
        Retorna uma lista com o caminho completo de todos os arquivos de uma pasta.

        :param folder_path: O caminho da pasta a ser lida (ex: '/home/user/documentos').
        :return: Lista com os caminhos completos dos arquivos, False se a pasta não existir.
        """

        if not os.path.exists(folder_path):
            print(f"Pasta '{folder_path}' não encontrada.")
            return False

        if not os.path.isdir(folder_path):
            print(f"'{folder_path}' não é uma pasta.")
            return False

        arquivos = [
            os.path.join(folder_path, arquivo)
            for arquivo in os.listdir(folder_path)
            if os.path.isfile(os.path.join(folder_path, arquivo))
        ]

        print(f"{len(arquivos)} arquivo(s) encontrado(s) em '{folder_path}'.")
        return arquivos