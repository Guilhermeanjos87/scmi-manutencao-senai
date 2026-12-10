import sqlite3
from src.conexao import ConexaoDB
from src.modelo import Equipamento
from src.excecoes import EquipamentoNaoEncontradoError


class EquipamentoDAO:
    def cadastrar(self, equipamento: Equipamento):
        conexao = None
        cursor = None
        sql = """
            INSERT INTO equipamentos (codigo_patrimonio, nome, setor, status)
            VALUES (?, ?, ?, ?)
        """
        valores = (
            equipamento.codigo_patrimonio,
            equipamento.nome,
            equipamento.setor,
            equipamento.status,
        )
        try:
            conexao = ConexaoDB.obter_conexao()
            cursor = conexao.cursor()
            cursor.execute(sql, valores)
            conexao.commit()
        except sqlite3.IntegrityError:
            raise ValueError(
                f"Já existe um equipamento cadastrado com o código '{equipamento.codigo_patrimonio}'."
            )
        except sqlite3.Error as erro:
            if conexao:
                conexao.rollback()
            raise Exception(f"Erro de banco de dados ao cadastrar: {erro}")
        finally:
            if cursor:
                cursor.close()
            if conexao:
                conexao.close()

    def listar_todos(self) -> list[Equipamento]:
        conexao = None
        cursor = None
        sql = "SELECT id, codigo_patrimonio, nome, setor, status FROM equipamentos ORDER BY id ASC"
        try:
            conexao = ConexaoDB.obter_conexao()
            cursor = conexao.cursor()
            cursor.execute(sql)
            linhas = cursor.fetchall()
            return [
                Equipamento(
                    id=linha[0],
                    codigo_patrimonio=linha[1],
                    nome=linha[2],
                    setor=linha[3],
                    status=linha[4],
                )
                for linha in linhas
            ]
        except sqlite3.Error as erro:
            raise Exception(f"Erro ao listar equipamentos: {erro}")
        finally:
            if cursor:
                cursor.close()
            if conexao:
                conexao.close()

    def buscar_por_codigo_ou_setor(self, termo: str) -> list[Equipamento]:
        conexao = None
        cursor = None
        sql = """
            SELECT id, codigo_patrimonio, nome, setor, status
            FROM equipamentos
            WHERE codigo_patrimonio LIKE ? OR setor LIKE ?
            ORDER BY id ASC
        """
        filtro = f"%{termo.strip()}%"
        try:
            conexao = ConexaoDB.obter_conexao()
            cursor = conexao.cursor()
            cursor.execute(sql, (filtro, filtro))
            linhas = cursor.fetchall()
            if not linhas:
                raise EquipamentoNaoEncontradoError(
                    f"Nenhum equipamento encontrado para o filtro '{termo}'."
                )
            return [
                Equipamento(
                    id=linha[0],
                    codigo_patrimonio=linha[1],
                    nome=linha[2],
                    setor=linha[3],
                    status=linha[4],
                )
                for linha in linhas
            ]
        except sqlite3.Error as erro:
            raise Exception(f"Erro ao buscar equipamentos: {erro}")
        finally:
            if cursor:
                cursor.close()
            if conexao:
                conexao.close()

    def buscar_por_codigo(self, codigo: str) -> Equipamento:
        conexao = None
        cursor = None
        sql = "SELECT id, codigo_patrimonio, nome, setor, status FROM equipamentos WHERE codigo_patrimonio = ?"
        try:
            conexao = ConexaoDB.obter_conexao()
            cursor = conexao.cursor()
            cursor.execute(sql, (codigo.strip().upper(),))
            linha = cursor.fetchone()
            if not linha:
                raise EquipamentoNaoEncontradoError(f"Equipamento '{codigo}' não encontrado.")
            return Equipamento(
                id=linha[0],
                codigo_patrimonio=linha[1],
                nome=linha[2],
                setor=linha[3],
                status=linha[4],
            )
        except sqlite3.Error as erro:
            raise Exception(f"Erro ao buscar por código: {erro}")
        finally:
            if cursor:
                cursor.close()
            if conexao:
                conexao.close()

    def atualizar(self, equipamento: Equipamento):
        conexao = None
        cursor = None
        sql = """
            UPDATE equipamentos
            SET codigo_patrimonio = ?, nome = ?, setor = ?, status = ?
            WHERE id = ?
        """
        valores = (
            equipamento.codigo_patrimonio,
            equipamento.nome,
            equipamento.setor,
            equipamento.status,
            equipamento.id,
        )
        try:
            conexao = ConexaoDB.obter_conexao()
            cursor = conexao.cursor()
            cursor.execute(sql, valores)
            conexao.commit()
            if cursor.rowcount == 0:
                raise EquipamentoNaoEncontradoError("Equipamento não encontrado para atualização.")
        except sqlite3.IntegrityError:
            raise ValueError(
                f"Já existe outro equipamento com o código '{equipamento.codigo_patrimonio}'."
            )
        except sqlite3.Error as erro:
            if conexao:
                conexao.rollback()
            raise Exception(f"Erro de banco de dados ao atualizar: {erro}")
        finally:
            if cursor:
                cursor.close()
            if conexao:
                conexao.close()

    def excluir(self, id_equipamento: int):
        conexao = None
        cursor = None
        sql = "DELETE FROM equipamentos WHERE id = ?"
        try:
            conexao = ConexaoDB.obter_conexao()
            cursor = conexao.cursor()
            cursor.execute(sql, (id_equipamento,))
            conexao.commit()
            if cursor.rowcount == 0:
                raise EquipamentoNaoEncontradoError("Equipamento não encontrado ou já excluído.")
        except sqlite3.Error as erro:
            if conexao:
                conexao.rollback()
            raise Exception(f"Erro de banco de dados ao excluir: {erro}")
        finally:
            if cursor:
                cursor.close()
            if conexao:
                conexao.close()