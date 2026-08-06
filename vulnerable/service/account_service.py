from repository import account_repository, statement_repository, user_repository


class NegocioError(Exception):
    def __init__(self, mensagem, status=400):
        super().__init__(mensagem)
        self.mensagem = mensagem
        self.status = status


def montar_portfolio(account_id):
    conta = account_repository.buscar_por_id(account_id)
    if conta is None:
        raise NegocioError("Conta nao encontrada", status=404)

    titular = user_repository.buscar_por_id(conta.owner_id)

    ativos = []
    valor_investido = 0.0
    for posicao in conta.positions:
        preco = account_repository.preco_atual(posicao.symbol)
        ativos.append(posicao.to_dict(preco))
        valor_investido += posicao.quantity * preco

    return {
        "account_id": conta.account_id,
        "balance": round(conta.balance, 2),
        "assets": ativos,
        "invested_value": round(valor_investido, 2),
        "total_value": round(conta.balance + valor_investido, 2),
        "owner": titular.to_dict() if titular else None,
    }


def montar_extratos(account_id, limit):
    conta = account_repository.buscar_por_id(account_id)
    if conta is None:
        raise NegocioError("Conta nao encontrada", status=404)

    lancamentos = statement_repository.listar_por_conta(account_id, limit)
    return {
        "account_id": account_id,
        "count": len(lancamentos),
        "statements": [lancamento.to_dict() for lancamento in lancamentos],
    }
