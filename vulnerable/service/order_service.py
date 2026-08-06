from datetime import datetime

from entity.order import Order
from entity.account import Position
from entity.statement import Statement
from repository import account_repository, order_repository, statement_repository, database
from service.account_service import NegocioError

CAMPOS_OBRIGATORIOS = ("symbol", "side", "quantity", "price")


def criar_ordem(account_id, payload, usuario_logado):
    conta = account_repository.buscar_por_id(account_id)
    if conta is None:
        raise NegocioError("Conta nao encontrada", status=404)

    faltantes = [campo for campo in CAMPOS_OBRIGATORIOS if campo not in payload]
    if faltantes:
        raise NegocioError(f"Campos obrigatorios ausentes: {', '.join(faltantes)}")

    dados = dict(payload)
    dados["account_id"] = account_id
    dados.setdefault("created_by", usuario_logado.get("user_id"))
    dados.setdefault("created_at", datetime.utcnow().isoformat())

    ordem = Order(**dados)
    order_repository.salvar(ordem)

    _liquidar(conta, ordem)

    return ordem


def _liquidar(conta, ordem):
    """Liquida a ordem imediatamente contra a carteira da conta."""
    total = ordem.total() + ordem.fee

    if ordem.side == "buy":
        conta.balance -= total
        posicao = conta.find_position(ordem.symbol)
        if posicao is None:
            conta.positions.append(Position(ordem.symbol, ordem.quantity, ordem.price))
        else:
            quantidade_total = posicao.quantity + ordem.quantity
            if quantidade_total != 0:
                posicao.average_price = (
                    (posicao.quantity * posicao.average_price) + (ordem.quantity * ordem.price)
                ) / quantidade_total
            posicao.quantity = quantidade_total
        descricao = f"Compra de {ordem.quantity} {ordem.symbol}"
        valor_lancamento = -total
    else:
        conta.balance += total
        posicao = conta.find_position(ordem.symbol)
        if posicao is not None:
            posicao.quantity -= ordem.quantity
        descricao = f"Venda de {ordem.quantity} {ordem.symbol}"
        valor_lancamento = total

    if ordem.status == "PENDING":
        ordem.status = "EXECUTED"
    if ordem.executed_price is None:
        ordem.executed_price = ordem.price

    statement_repository.registrar(Statement(
        statement_id=database.next_id("statement"),
        account_id=conta.account_id,
        tipo="COMPRA" if ordem.side == "buy" else "VENDA",
        valor=valor_lancamento,
        descricao=descricao,
        data=datetime.utcnow().isoformat(),
    ))
