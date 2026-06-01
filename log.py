# CLASS LOG TOOLKIT
# DEV NAME: SAULO YAMADE
# DATE: 20260527
# - CLASS: LogToolkit
# -- Methods:
#   --- info
#   --- success
#   --- warning
#   --- error
#   --- debug

import sqlite3
import os
from datetime import datetime

class LogToolkit:
    """Ferramentas para registro de logs em arquivo texto ou SQLite."""

    def __init__(self, destination: str = "file", filepath: str = "log.txt"):
        """
        :param destination: Destino do log — 'file' para texto, 'sqlite' para banco de dados.
        :param filepath: Caminho do arquivo de log ou do banco SQLite.
        """
        self.destination = destination
        self.filepath = filepath

        if self.destination == "sqlite":
            self._init_sqlite()

        print(f"Classe LogToolkit inicializada! Destino: {destination} | Arquivo: {filepath}")

    def _init_sqlite(self):
        """Cria a tabela de logs no SQLite se ainda não existir."""
        conn = sqlite3.connect(self.filepath)
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS logs (
                id        INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT    NOT NULL,
                level     TEXT    NOT NULL,
                message   TEXT    NOT NULL
            )
        """)
        conn.commit()
        conn.close()

    def _timestamp(self) -> str:
        """Retorna o timestamp atual formatado."""
        return datetime.now().strftime("%Y%m%d %H:%M:%S")

    def _save(self, level: str, message: str):
        """Direciona o log para o destino correto."""
        if self.destination == "file":
            self._save_file(level, message)
        elif self.destination == "sqlite":
            self._save_sqlite(level, message)

    def _save_file(self, level: str, message: str):
        """Salva o log em arquivo texto."""
        linha = f"[{self._timestamp()}] [{level}] {message}\n"
        with open(self.filepath, "a", encoding="utf-8") as f:
            f.write(linha)

    def _save_sqlite(self, level: str, message: str):
        """Salva o log no banco SQLite."""
        conn = sqlite3.connect(self.filepath)
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO logs (timestamp, level, message) VALUES (?, ?, ?)",
            (self._timestamp(), level, message)
        )
        conn.commit()
        conn.close()

    # -------------------------
    # MÉTODOS PÚBLICOS
    # -------------------------

    def info(self, message: str):
        """Registra uma mensagem informativa."""
        self._save("INFO", message)

    def success(self, message: str):
        """Registra uma mensagem de sucesso."""
        self._save("SUCCESS", message)

    def warning(self, message: str):
        """Registra um aviso."""
        self._save("WARNING", message)

    def error(self, message: str):
        """Registra um erro."""
        self._save("ERROR", message)

    def debug(self, message: str):
        """Registra uma mensagem de debug."""
        self._save("DEBUG", message)