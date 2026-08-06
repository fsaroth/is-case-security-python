from datetime import datetime


class Order:
    def __init__(self, order_id=None, account_id=None, symbol=None, side=None,
                 quantity=0, price=0.0, status="PENDING", fee=0.0,
                 executed_price=None, created_at=None, created_by=None):
        self.order_id = order_id
        self.account_id = account_id
        self.symbol = symbol
        self.side = side
        self.quantity = quantity
        self.price = price
        self.status = status
        self.fee = fee
        self.executed_price = executed_price
        self.created_at = created_at or datetime.utcnow().isoformat()
        self.created_by = created_by

    def total(self):
        return self.quantity * self.price

    def to_dict(self):
        return {
            "order_id": self.order_id,
            "account_id": self.account_id,
            "symbol": self.symbol,
            "side": self.side,
            "quantity": self.quantity,
            "price": self.price,
            "status": self.status,
            "fee": self.fee,
            "executed_price": self.executed_price,
            "total": round(self.total(), 2),
            "created_at": self.created_at,
            "created_by": self.created_by,
        }
