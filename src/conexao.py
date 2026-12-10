import os
import sqlite3
from src.excecoes import ConexaoBancoError


class ConexaoDB:
    CAMINHO_BANCO = os.path.join("database", "db_manutencao_senai.db")

    @staticmethod
    def obter_conexao():
        try:
            if not os.path.exists("database"):
                raise ConexaoBancoError("Pasta 'database' não encontrada no projeto.")
            conexao = sqlite3.connect(ConexaoDB.CAMINHO_BANCO)
            return conexao
        except sqlite3.Error as erro:
            raise ConexaoBancoError(
                f"Falha ao conectar ao banco de dados SQLite.\nDetalhe técnico: {erro}"
            )