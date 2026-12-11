import sqlite3  # Importa a biblioteca do SQLite3 para tratar erros específicos do banco
from src.conexao import obter_conexao  # Importa a função que abre a conexão com o arquivo .db
from src.modelo import Equipamento  # Importa a classe Equipamento para converter dados em objetos
from src.excecoes import ConexaoBancoError, EquipamentoNaoEncontradoError  # Importa nossas exceções personalizadas


class EquipamentoDAO:
    """Classe responsável por todas as operações de banco de dados (CRUD) dos equipamentos."""

    def inserir(self, eq: Equipamento):
        # Comando SQL parametrizado (? evita ataques de SQL Injection)
        sql = "INSERT INTO equipamentos (codigo, nome, setor, status) VALUES (?, ?, ?, ?)"
        try:
            # Abre a conexão com o banco e salva/fecha automaticamente ao terminar o bloco
            with obter_conexao() as conn:
                # Executa o INSERT substituindo cada '?' pelos dados do equipamento
                cursor = conn.execute(sql, (eq.codigo, eq.nome, eq.setor, eq.status))
                # Recupera o ID numérico gerado automaticamente pelo banco (AUTOINCREMENT)
                eq.id = cursor.lastrowid
                # Retorna o objeto completo agora com o ID preenchido
                return eq
        except sqlite3.IntegrityError:
            # Dispara erro amigável se o código já existir no banco (regra UNIQUE)
            raise ValueError(f"Já existe um equipamento cadastrado com o código '{eq.codigo}'.")
        except sqlite3.Error as e:
            # Dispara erro de conexão se houver falha técnica no SQLite3
            raise ConexaoBancoError(f"Erro ao inserir equipamento: {e}")

    def listar_todos(self):
        # Busca todos os equipamentos ordenados do mais recente (maior ID) para o mais antigo
        sql = "SELECT id, codigo, nome, setor, status FROM equipamentos ORDER BY id DESC"
        try:
            # Abre a conexão com o banco de dados
            with obter_conexao() as conn:
                # Executa a consulta e traz todas as linhas encontradas
                rows = conn.execute(sql).fetchall()
                # Converte cada linha do banco em um objeto Equipamento e retorna a lista
                return [Equipamento(r["codigo"], r["nome"], r["setor"], r["status"], r["id"]) for r in rows]
        except sqlite3.Error as e:
            # Trata falha de leitura no banco
            raise ConexaoBancoError(f"Erro ao listar equipamentos: {e}")

    def buscar_por_termo(self, termo):
        # Procura equipamentos onde o termo apareça no código, nome OU setor
        sql = """SELECT id, codigo, nome, setor, status FROM equipamentos
                 WHERE codigo LIKE ? OR nome LIKE ? OR setor LIKE ? ORDER BY id DESC"""
        # Adiciona '%' antes e depois para buscar trechos no meio das palavras
        padrao = f"%{termo.strip()}%"
        try:
            # Abre a conexão com o banco
            with obter_conexao() as conn:
                # Executa a busca passando o padrão para os três campos (código, nome e setor)
                rows = conn.execute(sql, (padrao, padrao, padrao)).fetchall()
                # Se nenhuma linha for encontrada, lança nossa exceção personalizada
                if not rows:
                    raise EquipamentoNaoEncontradoError(f"Nenhum equipamento encontrado para '{termo}'.")
                # Retorna a lista de objetos Equipamento encontrados
                return [Equipamento(r["codigo"], r["nome"], r["setor"], r["status"], r["id"]) for r in rows]
        except sqlite3.Error as e:
            # Trata falha técnica durante a consulta
            raise ConexaoBancoError(f"Erro ao buscar equipamentos: {e}")

    def atualizar(self, eq: Equipamento):
        # Atualiza os dados apenas do equipamento que corresponde ao ID informado (WHERE id=?)
        sql = "UPDATE equipamentos SET codigo=?, nome=?, setor=?, status=? WHERE id=?"
        try:
            # Abre a conexão com o banco
            with obter_conexao() as conn:
                # Executa a atualização passando os novos valores e o ID no final
                cursor = conn.execute(sql, (eq.codigo, eq.nome, eq.setor, eq.status, eq.id))
                # Verifica se alguma linha foi alterada; se for 0, o ID não existe no banco
                if cursor.rowcount == 0:
                    raise EquipamentoNaoEncontradoError("Equipamento não encontrado para atualização.")
        except sqlite3.IntegrityError:
            # Impede alterar o código para um que já pertença a outro equipamento
            raise ValueError(f"O código '{eq.codigo}' já pertence a outro equipamento.")
        except sqlite3.Error as e:
            # Trata falha técnica ao atualizar
            raise ConexaoBancoError(f"Erro ao atualizar equipamento: {e}")

    def excluir(self, eq_id):
        # Remove do banco exclusivamente o equipamento com o ID selecionado
        sql = "DELETE FROM equipamentos WHERE id=?"
        try:
            # Abre a conexão com o banco
            with obter_conexao() as conn:
                # Executa a exclusão (a vírgula em '(eq_id,)' cria uma tupla de 1 item exigida pelo SQLite)
                cursor = conn.execute(sql, (eq_id,))
                # Verifica se o registro realmente existia e foi apagado
                if cursor.rowcount == 0:
                    raise EquipamentoNaoEncontradoError("Equipamento não encontrado para exclusão.")
        except sqlite3.Error as e:
            # Trata falha técnica ao excluir
            raise ConexaoBancoError(f"Erro ao excluir equipamento: {e}")