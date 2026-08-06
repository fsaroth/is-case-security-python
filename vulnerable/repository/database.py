from entity.user import User
from entity.account import Account, Position
from entity.statement import Statement

USERS = {}
ACCOUNTS = {}
ORDERS = {}
STATEMENTS = {}

MARKET_PRICES = {
    "PETR4": 38.42,
    "VALE3": 61.15,
    "ITUB4": 33.87,
    "BBDC4": 14.02,
    "MGLU3": 9.31,
    "WEGE3": 52.60,
}

_sequences = {"order": 0, "statement": 0, "user": 0}


def next_id(entidade):
    _sequences[entidade] += 1
    return _sequences[entidade]


def carregar_dados_iniciais():
    """Popula a base em memória com massa de teste."""
    USERS.clear()
    ACCOUNTS.clear()
    ORDERS.clear()
    STATEMENTS.clear()
    for chave in _sequences:
        _sequences[chave] = 0

    usuarios = [
        User(user_id=1, username="alice", password="Primavera2024",
             role="user", account_id="ACC-1001",
             email="alice.souza@example.com", cpf="312.884.109-55",
             telefone="+55 11 98812-4471"),
        User(user_id=2, username="bruno", password="Corinthians!99",
             role="user", account_id="ACC-1002",
             email="bruno.pereira@example.com", cpf="045.771.238-10",
             telefone="+55 11 99630-2218"),
        User(user_id=3, username="carla", password="Rio@2023xyz",
             role="user", account_id="ACC-1003",
             email="carla.mendes@example.com", cpf="778.412.900-32",
             telefone="+55 21 98177-9034"),
        User(user_id=4, username="admin", password="admin123",
             role="admin", account_id="ACC-9000",
             email="admin@investplatform.local", cpf="000.000.000-00",
             telefone="+55 11 3000-0000"),
    ]
    for usuario in usuarios:
        USERS[usuario.user_id] = usuario
        _sequences["user"] = max(_sequences["user"], usuario.user_id)

    contas = [
        Account("ACC-1001", 1, 15420.75, [
            Position("PETR4", 300, 35.10),
            Position("ITUB4", 500, 30.44),
        ]),
        Account("ACC-1002", 2, 88190.40, [
            Position("VALE3", 1200, 58.90),
            Position("WEGE3", 400, 49.15),
            Position("MGLU3", 3000, 12.80),
        ]),
        Account("ACC-1003", 3, 2310.09, [
            Position("BBDC4", 150, 15.60),
        ]),
        Account("ACC-9000", 4, 0.0, []),
    ]
    for conta in contas:
        ACCOUNTS[conta.account_id] = conta
        STATEMENTS[conta.account_id] = []

    lancamentos = [
        ("ACC-1001", "DEPOSITO", 20000.00, "TED recebida - Banco 341", "2026-01-08T09:14:22"),
        ("ACC-1001", "COMPRA", -10530.00, "Compra de 300 PETR4", "2026-01-12T14:02:51"),
        ("ACC-1001", "COMPRA", -15220.00, "Compra de 500 ITUB4", "2026-02-03T11:47:19"),
        ("ACC-1001", "DIVIDENDO", 412.75, "Dividendos ITUB4", "2026-03-15T00:00:00"),
        ("ACC-1001", "DEPOSITO", 20758.00, "TED recebida - Banco 001", "2026-04-01T08:33:07"),
        ("ACC-1002", "DEPOSITO", 200000.00, "TED recebida - Banco 237", "2025-11-20T10:05:44"),
        ("ACC-1002", "COMPRA", -70680.00, "Compra de 1200 VALE3", "2025-12-02T15:21:36"),
        ("ACC-1002", "COMPRA", -19660.00, "Compra de 400 WEGE3", "2026-01-19T13:12:08"),
        ("ACC-1002", "COMPRA", -38400.00, "Compra de 3000 MGLU3", "2026-02-27T16:44:52"),
        ("ACC-1002", "DIVIDENDO", 16930.40, "JCP VALE3", "2026-04-10T00:00:00"),
        ("ACC-1003", "DEPOSITO", 5000.00, "PIX recebido", "2026-03-05T19:58:13"),
        ("ACC-1003", "COMPRA", -2340.00, "Compra de 150 BBDC4", "2026-03-06T10:11:29"),
        ("ACC-1003", "TAXA", -349.91, "Taxa de custódia trimestral", "2026-04-01T00:00:00"),
    ]
    for account_id, tipo, valor, descricao, data in lancamentos:
        statement_id = next_id("statement")
        STATEMENTS[account_id].append(
            Statement(statement_id, account_id, tipo, valor, descricao, data)
        )
