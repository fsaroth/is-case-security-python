class Statement:
    def __init__(self, statement_id, account_id, tipo, valor, descricao, data):
        self.statement_id = statement_id
        self.account_id = account_id
        self.tipo = tipo
        self.valor = valor
        self.descricao = descricao
        self.data = data

    def to_dict(self):
        return {
            "statement_id": self.statement_id,
            "account_id": self.account_id,
            "tipo": self.tipo,
            "valor": round(self.valor, 2),
            "descricao": self.descricao,
            "data": self.data,
        }
