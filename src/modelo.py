import re


class Equipamento:
    STATUS_VALIDOS = ("Operacional", "Em Manutenção", "Inativo")

    def __init__(self, codigo_patrimonio: str, nome: str, setor: str, status: str, id: int = None):
        self.id = id
        self.codigo_patrimonio = codigo_patrimonio
        self.nome = nome
        self.setor = setor
        self.status = status

    @property
    def codigo_patrimonio(self):
        return self._codigo_patrimonio

    @codigo_patrimonio.setter
    def codigo_patrimonio(self, valor: str):
        if not valor or not valor.strip():
            raise ValueError("O código de patrimônio é obrigatório.")
        valor_limpo = valor.strip().upper()
        if not re.match(r"^[A-Z]{3}-\d{3}$", valor_limpo):
            raise ValueError("Código de patrimônio inválido. Use o padrão XXX-000 (Ex: MAQ-001).")
        self._codigo_patrimonio = valor_limpo

    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, valor: str):
        if not valor or not valor.strip():
            raise ValueError("O nome do equipamento é obrigatório.")
        self._nome = valor.strip()

    @property
    def setor(self):
        return self._setor

    @setor.setter
    def setor(self, valor: str):
        if not valor or not valor.strip():
            raise ValueError("O setor do equipamento é obrigatório.")
        self._setor = valor.strip()

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, valor: str):
        if valor not in self.STATUS_VALIDOS:
            raise ValueError(f"Status inválido. Escolha entre: {', '.join(self.STATUS_VALIDOS)}.")
        self._status = valor