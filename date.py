# CLASS DATE TOOLKIT
# DEV NAME: SAULO YAMADE
# DATE: 20260527
# - CLASS: DateToolkit
# -- Methods Formatação:
#   --- format
#   --- to_string
#   --- from_string
# -- Methods Cálculos:
#   --- diff_days
#   --- add_days
#   --- subtract_days
# -- Methods Validações:
#   --- is_valid
#   --- is_weekend
#   --- is_past
#   --- is_future
# -- Methods Utilitários:
#   --- today
#   --- now
#   --- to_timestamp
#   --- from_timestamp

from datetime import datetime, date, timedelta
import time

class DateToolkit:
    """Ferramentas para manipulação, formatação e validação de datas."""

    def __init__(self):
        pass

    # -------------------------
    # FORMATAÇÃO
    # -------------------------

    def format(self, data: date | datetime, formato: str = "%d/%m/%Y") -> str | None:
        """
        Converte uma data para o formato desejado.

        :param data: Objeto date ou datetime a ser formatado.
        :param formato: Formato de saída (padrão: dd/mm/aaaa).
        :return: String formatada ou None se falhar.
        """
        try:
            return data.strftime(formato)
        except Exception as e:
            print(f"Erro ao formatar data: {e}")
            return None

    def to_string(self, data: date | datetime, formato: str = "%d/%m/%Y") -> str | None:
        """
        Transforma um objeto date ou datetime em texto.

        :param data: Objeto date ou datetime.
        :param formato: Formato de saída (padrão: dd/mm/aaaa).
        :return: String da data ou None se falhar.
        """
        return self.format(data, formato)

    def from_string(self, data_str: str, formato: str = "%d/%m/%Y") -> date | None:
        """
        Transforma um texto em objeto date.

        :param data_str: String da data (ex: '27/05/2026').
        :param formato: Formato da string de entrada (padrão: dd/mm/aaaa).
        :return: Objeto date ou None se falhar.
        """
        try:
            return datetime.strptime(data_str, formato).date()
        except Exception as e:
            print(f"Erro ao converter string para data: '{data_str}'. Detalhe: {e}")
            return None

    # -------------------------
    # CÁLCULOS
    # -------------------------

    def diff_days(self, data_inicio: date, data_fim: date) -> int | None:
        """
        Calcula a diferença em dias entre duas datas.

        :param data_inicio: Data inicial.
        :param data_fim: Data final.
        :return: Número de dias entre as datas (pode ser negativo).
        """
        try:
            return (data_fim - data_inicio).days
        except Exception as e:
            print(f"Erro ao calcular diferença de dias: {e}")
            return None

    def add_days(self, data: date, dias: int) -> date | None:
        """
        Soma X dias a uma data.

        :param data: Data base.
        :param dias: Número de dias a somar.
        :return: Nova data com os dias somados.
        """
        try:
            return data + timedelta(days=dias)
        except Exception as e:
            print(f"Erro ao somar dias: {e}")
            return None

    def subtract_days(self, data: date, dias: int) -> date | None:
        """
        Subtrai X dias de uma data.

        :param data: Data base.
        :param dias: Número de dias a subtrair.
        :return: Nova data com os dias subtraídos.
        """
        try:
            return data - timedelta(days=dias)
        except Exception as e:
            print(f"Erro ao subtrair dias: {e}")
            return None

    # -------------------------
    # VALIDAÇÕES
    # -------------------------

    def is_valid(self, data_str: str, formato: str = "%d/%m/%Y") -> bool:
        """
        Verifica se uma string é uma data válida.

        :param data_str: String da data a ser validada.
        :param formato: Formato esperado (padrão: dd/mm/aaaa).
        :return: True se válida, False caso contrário.
        """
        try:
            datetime.strptime(data_str, formato)
            return True
        except ValueError:
            return False

    def is_weekend(self, data: date) -> bool:
        """
        Verifica se a data cai em fim de semana.

        :param data: Objeto date a ser verificado.
        :return: True se for sábado ou domingo, False caso contrário.
        """
        # weekday(): 0 = segunda, 5 = sábado, 6 = domingo
        return data.weekday() >= 5

    def is_past(self, data: date) -> bool:
        """
        Verifica se a data já passou.

        :param data: Objeto date a ser verificado.
        :return: True se a data for anterior a hoje, False caso contrário.
        """
        return data < date.today()

    def is_future(self, data: date) -> bool:
        """
        Verifica se a data ainda vai acontecer.

        :param data: Objeto date a ser verificado.
        :return: True se a data for posterior a hoje, False caso contrário.
        """
        return data > date.today()

    # -------------------------
    # UTILITÁRIOS
    # -------------------------

    def today(self) -> date:
        """
        Retorna a data de hoje.

        :return: Objeto date com a data atual.
        """
        return date.today()

    def now(self) -> datetime:
        """
        Retorna a data e hora atual.

        :return: Objeto datetime com a data e hora atual.
        """
        return datetime.now()

    def to_timestamp(self, data: date | datetime) -> float | None:
        """
        Converte uma data para timestamp Unix.

        :param data: Objeto date ou datetime.
        :return: Timestamp como float ou None se falhar.
        """
        try:
            if isinstance(data, date) and not isinstance(data, datetime):
                data = datetime.combine(data, datetime.min.time())
            return data.timestamp()
        except Exception as e:
            print(f"Erro ao converter para timestamp: {e}")
            return None

    def from_timestamp(self, timestamp: float) -> datetime | None:
        """
        Converte um timestamp Unix para datetime.

        :param timestamp: Timestamp Unix (ex: 1748304000.0).
        :return: Objeto datetime ou None se falhar.
        """
        try:
            return datetime.fromtimestamp(timestamp)
        except Exception as e:
            print(f"Erro ao converter timestamp para data: {e}")
            return None