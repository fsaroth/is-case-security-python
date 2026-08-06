from repository import database


def buscar_por_id(account_id):
    return database.ACCOUNTS.get(account_id)


def listar_todas():
    return list(database.ACCOUNTS.values())


def preco_atual(symbol):
    return database.MARKET_PRICES.get(symbol, 0.0)


def simbolos_disponiveis():
    return list(database.MARKET_PRICES.keys())
