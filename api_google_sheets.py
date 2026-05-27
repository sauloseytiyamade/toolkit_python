import os.path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

class GoogleSheets:
    """
    Exemplo de uso
    ---------------------------------
    >>> from google_sheets import GoogleSheets
    >>> 
    >>> # Inicializa o cliente (solicita login na primeira execução)
    >>> google_client = GoogleSheets(client_secret_path="client_secret.json")
    >>> 
    >>> # Define o ID da planilha e o intervalo desejado
    >>> SPREADSHEET_ID = "seu_id_da_planilha_aqui"
    >>> RANGE_NAME = "Abas!A1:B10"
    >>> 
    >>> # Busca as linhas
    >>> dados = google_client.read_range(SPREADSHEET_ID, RANGE_NAME)
    >>> for linha in dados:
    ...     if linha and linha[0].strip():
    ...         print(linha)
    """
    
    # Escopo padrão para ler e escrever em planilhas
    SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]

    def __init__(self, client_secret_path: str = "client_secret.json", token_path: str = "token.json"):
        self.client_secret_path = client_secret_path
        self.token_path = token_path
        self.creds = None
        self.service = None
        
        # Inicializa a autenticação automaticamente ao criar o objeto
        self._authenticate()

    def _authenticate(self):
        """Gerencia o fluxo de autenticação e cria o serviço da API."""
        # Tenta carregar o token existente
        if os.path.exists(self.token_path):
            self.creds = Credentials.from_authorized_user_file(self.token_path, self.SCOPES)
        
        # Se não houver credenciais válidas, força o login
        if not self.creds or not self.creds.valid:
            if self.creds and self.creds.expired and self.creds.refresh_token:
                self.creds.refresh(Request())
            else:
                if not os.path.exists(self.client_secret_path):
                    raise FileNotFoundError(
                        f"Arquivo de credenciais do Google '{self.client_secret_path}' não encontrado. "
                        "Baixe-o do Google Cloud Console."
                    )
                flow = InstalledAppFlow.from_client_secrets_file(self.client_secret_path, self.SCOPES)
                self.creds = flow.run_local_server(port=0)
            
            # Salva o token para as próximas execuções
            with open(self.token_path, "w") as token:
                token.write(self.creds.to_json())

        # Constrói o serviço do Google Sheets
        self.service = build("sheets", "v4", credentials=self.creds)

    def read_range(self, spreadsheet_id: str, range_name: str) -> list:
        """
        Lê um intervalo específico de uma planilha do Google.
        Retorna uma lista de listas (linhas e colunas).
        """
        try:
            sheet = self.service.spreadsheets()
            result = sheet.values().get(spreadsheetId=spreadsheet_id, range=range_name).execute()
            return result.get("values", [])
        except HttpError as err:
            print(f"Erro na API do Google Sheets (Leitura): {err}")
            return []


    def update_range(self, spreadsheet_id: str, range_name: str, values: list, value_input_option: str = "USER_ENTERED") -> dict:
        """
        Atualiza ou escreve valores em um intervalo específico da planilha.
        
        :param spreadsheet_id: ID da planilha do Google.
        :param range_name: Intervalo (ex: "Maio!A2:C2" ou "A1:B2").
        :param values: Lista de listas contendo os dados a serem gravados.
        :param value_input_option: "USER_ENTERED" (interpreta fórmulas, datas e números) 
                                   ou "RAW" (insere como texto puro).
        """
        try:
            body = {"values": values}
            
            result = (
                self.service.spreadsheets()
                .values()
                .update(
                    spreadsheetId=spreadsheet_id,
                    range=range_name,
                    valueInputOption=value_input_option,
                    body=body,
                )
                .execute()
            )
            
            print(f"Sucesso: {result.get('updatedCells')} células atualizadas.")
            return result
            
        except HttpError as err:
            print(f"Erro na API do Google Sheets (Escrita): {err}")
            return {"error": str(err)}