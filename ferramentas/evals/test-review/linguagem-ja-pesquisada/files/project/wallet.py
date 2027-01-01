class InsufficientFunds(Exception):
    pass


class Wallet:
    def __init__(self, balance_cents: int = 0) -> None:
        self.balance_cents = balance_cents

    def deposit(self, amount_cents: int) -> None:
        self.balance_cents += amount_cents

    def withdraw(self, amount_cents: int) -> None:
        self.balance_cents -= amount_cents
        if self.balance_cents < 0:
            raise InsufficientFunds
