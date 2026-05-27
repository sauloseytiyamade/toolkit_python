import re
import os

class InputTools:
    """Classe para receber e validar inputs do usuário."""

    def __init__(self):
        print("Classe Inputs inicializada com sucesso!")

    def validate_serial_number(self, serial: str, min_length: int = 8) -> bool:
        """
        Valida se um número de série possui o tamanho mínimo exigido.

        :param serial: O número de série a ser validado.
        :param min_length: Tamanho mínimo aceito (padrão: 8).
        :return: True se válido, False caso contrário.
        """
        if len(serial) > min_length:
            print(f"Número de série '{serial}' validado com sucesso!")
            return True

        print(f"Número de série inválido: '{serial}'. Deve ter mais de {min_length} caracteres.")
        return False