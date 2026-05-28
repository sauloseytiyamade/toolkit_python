# CLASS NETWORK TOOLKIT
# DEV NAME: SAULO YAMADE
# DATE: 20260527
# - CLASS: ValidatorToolkit
# -- Methods: 
#   --- is_longer_than

class ValidatorToolkit:
    """Ferramentas para validação de dados."""

    def __init__(self):
        pass

    def is_longer_than(self, value: str, min_length: int) -> bool:
        """
        Valida se uma string possui tamanho maior que o mínimo exigido.

        :param value: O texto a ser validado.
        :param min_length: Tamanho mínimo exigido.
        :return: True se válido, False caso contrário.
        """
        if len(value) > min_length:
            return True

        return False