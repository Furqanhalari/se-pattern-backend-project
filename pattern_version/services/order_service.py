from pattern_version.models.order import Payment
from pattern_version.patterns.factory.order_factory import OrderFactory
from pattern_version.patterns.observer.email_notifier import EmailNotifier
from pattern_version.patterns.observer.log_notifier import LogNotifier
from pattern_version.patterns.observer.order_subject import OrderSubject
from pattern_version.patterns.singleton.config_manager import ConfigManager
from pattern_version.patterns.strategy.card_payment import CardPayment
from pattern_version.patterns.strategy.cash_on_delivery import CashOnDelivery


class OrderService:
    def __init__(self) -> None:
        self.config = ConfigManager()
        self.store = self.config.store
        self.factory = OrderFactory(express_fee=self.config.get("express_fee"))

        self.subject = OrderSubject()
        self.subject.attach(EmailNotifier(self.store))
        self.subject.attach(LogNotifier(self.store))

        self.payment_strategies = {
            "card": CardPayment(self.config.get("max_card_amount")),
            "cod": CashOnDelivery(),
        }

    def set_payment_strategy(self, method: str, strategy) -> None:
        self.payment_strategies[method] = strategy

    def create_order(self, user_id: str, order_type: str, amount: float, payment_method: str):
        order_id = f"ORD-{len(self.store['orders']) + 1}"

        order = self.factory.create(
            order_type=order_type,
            order_id=order_id,
            user_id=user_id,
            base_amount=amount,
        )

        try:
            strategy = self.payment_strategies[payment_method]
        except KeyError as exc:
            raise ValueError(f"Unsupported payment_method: {payment_method}") from exc

        paid = strategy.pay(order.amount)
        self.store["payments"][order.order_id] = Payment(order_id=order.order_id, method=strategy.method_name, paid=paid)

        event = "order_paid" if paid else "payment_failed"
        order.status = "PAID" if paid else "PAYMENT_FAILED"
        self.store["orders"][order.order_id] = order

        self.subject.notify(event, {
            "order_id": order.order_id,
            "status": order.status,
            "amount": order.amount,
        })

        return {
            "order_id": order.order_id,
            "status": order.status,
            "final_amount": order.amount,
            "notifications_sent": 2,
        }
