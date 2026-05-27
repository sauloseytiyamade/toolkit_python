import pandas as pd
import os

class Sheets:
    """" Ferramentas simplificasdas para leitura e manipulação de planilhas """

    def __init__(self, path: str):
        if not os.path.exists(path):
            raise FileNotFoundError(f"Arquivo não encontrado: {path}")
        self.path = path
        self.df = None #(df = DataFrame)

    def read(self, **kwargs):
        """
            Detecta a extensão e lê o arquivo adequadamente.
            **kwargs: Permite passar parâmetros extras como 'sep' para CSV ou 'sheet_name' para Excel.
        """

        file_extension = self.path.lower()

        try:
            if file_extension.endswith('.csv'):
                # Busca o separador nos argumentos, se não existir, usa a vírgula padrão
                sep = kwargs.get('sep', ',')
                self.df = pd.read_csv(self.path, sep=sep)
            elif file_extension.endswith('.xlsx'):
                # Busca o nome da aba, se não existir, usa a primeira (0)
                sheet_name = kwargs.get('sheet_name', 0)
                self.df = pd.read_excel(self.path, sheet_name=sheet_name)
            else:
                raise ValueError("Formato de arquivo não suportado. Use .csv, .xlsx ou .xls")
            return self.df
        except Exception as e:
            raise TypeError(f"Erro ao processar o arquivo {self.path}: {e}")
    
    def to_dict_list(self):
        """Converte a planilha em uma lista de dicionários"""
        if self.df is not None:
            return self.df.to_dict(orient='records')
        return []
            