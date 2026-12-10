class ConexaoBancoError(Exception):
    """Lançada quando ocorre falha ao conectar ou acessar o arquivo do banco SQLite."""
    pass


class EquipamentoNaoEncontradoError(Exception):
    """Lançada quando uma busca, atualização ou exclusão não encontra o registro."""
    pass