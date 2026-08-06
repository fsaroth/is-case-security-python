from repository import database


def salvar(order):
    if order.order_id is None:
        order.order_id = database.next_id("order")
    database.ORDERS[order.order_id] = order
    return order


def buscar_por_id(order_id):
    return database.ORDERS.get(order_id)


def listar_por_conta(account_id):
    return [o for o in database.ORDERS.values() if o.account_id == account_id]
