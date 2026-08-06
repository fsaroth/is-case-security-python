class Position:
    def __init__(self, symbol, quantity, average_price):
        self.symbol = symbol
        self.quantity = quantity
        self.average_price = average_price

    def to_dict(self, current_price):
        return {
            "symbol": self.symbol,
            "quantity": self.quantity,
            "average_price": round(self.average_price, 2),
            "current_price": round(current_price, 2),
            "total_value": round(self.quantity * current_price, 2),
        }


class Account:
    def __init__(self, account_id, owner_id, balance, positions=None):
        self.account_id = account_id
        self.owner_id = owner_id
        self.balance = balance
        self.positions = positions or []

    def find_position(self, symbol):
        for position in self.positions:
            if position.symbol == symbol:
                return position
        return None

    def __repr__(self):
        return f"<Account {self.account_id} owner={self.owner_id} balance={self.balance}>"
