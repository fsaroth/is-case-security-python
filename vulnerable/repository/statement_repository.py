from repository import database


def listar_por_conta(account_id, limit=None):
    lancamentos = database.STATEMENTS.get(account_id, [])
    ordenados = sorted(lancamentos, key=lambda item: item.data, reverse=True)
    if limit is not None:
        return ordenados[:limit]
    return ordenados


def registrar(statement):
    database.STATEMENTS.setdefault(statement.account_id, []).append(statement)
    return statement
