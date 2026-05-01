from pattern_version.patterns.strategy.payment_strategy import PaymentStrategy


class CardPayment(PaymentStrategy):
    def __init__(self, max_amount: float) -> None:
        self.max_amount = max_amount

    @property
    def method_name(self) -> str:
        return "card"

    def pay(self, amount: float) -> bool:
        return amount <= self.max_amount
