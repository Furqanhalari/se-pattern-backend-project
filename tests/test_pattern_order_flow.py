import unittest

from pattern_version.controllers.order_controller import OrderController
from pattern_version.patterns.singleton.config_manager import ConfigManager
from pattern_version.patterns.strategy.payment_strategy import PaymentStrategy
from pattern_version.services.order_service import OrderService


class AlwaysFailPayment(PaymentStrategy):
    @property
    def method_name(self) -> str:
        return "failpay"

    def pay(self, amount: float) -> bool:
        return False


class TestPatternOrderFlow(unittest.TestCase):
    def setUp(self) -> None:
        ConfigManager().reset_store()
        self.service = OrderService()
        self.controller = OrderController(self.service)

    def test_order_creation_uses_factory_and_strategy(self):
        result = self.controller.place_order({
            "user_id": "U-1",
            "order_type": "express",
            "amount": 100,
            "payment_method": "card",
        })
        self.assertEqual(result["status"], "PAID")
        self.assertEqual(result["final_amount"], 150)

    def test_payment_strategy_switching(self):
        self.service.set_payment_strategy("failpay", AlwaysFailPayment())
        result = self.controller.place_order({
            "user_id": "U-9",
            "order_type": "standard",
            "amount": 200,
            "payment_method": "failpay",
        })
        self.assertEqual(result["status"], "PAYMENT_FAILED")

    def test_observer_notifications_sent(self):
        self.controller.place_order({
            "user_id": "U-3",
            "order_type": "standard",
            "amount": 50,
            "payment_method": "cod",
        })
        notifications = ConfigManager().store["notifications"]
        self.assertEqual(len(notifications), 2)
        self.assertTrue(any(n.message.startswith("[Email]") for n in notifications))
        self.assertTrue(any(n.message.startswith("[Log]") for n in notifications))


if __name__ == "__main__":
    unittest.main()
