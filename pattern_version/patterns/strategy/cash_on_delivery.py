from pattern_version.patterns.strategy.payment_strategy import PaymentStrategy


class CashOnDelivery(PaymentStrategy):
    @property
    def method_name(self) -> str:
        return "cod"

    def pay(self, amount: float) -> bool:
        return True
