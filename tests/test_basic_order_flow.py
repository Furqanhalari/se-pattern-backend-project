import unittest

from basic_version.controllers.order_controller import OrderController
from basic_version.services.order_service import OrderService
from basic_version.storage.memory_store import MemoryStore


class TestBasicOrderFlow(unittest.TestCase):
    def setUp(self) -> None:
        self.store = MemoryStore()
        self.controller = OrderController(OrderService(self.store))

    def test_order_creation_standard_card(self):
        result = self.controller.place_order({
            "user_id": "U-1",
            "order_type": "standard",
            "amount": 300,
            "payment_method": "card",
        })
        self.assertEqual(result["status"], "PAID")
        self.assertEqual(result["final_amount"], 300)
        self.assertEqual(len(self.store.notifications), 1)

    def test_order_creation_express_adds_fee(self):
        result = self.controller.place_order({
            "user_id": "U-2",
            "order_type": "express",
            "amount": 300,
            "payment_method": "cod",
        })
        self.assertEqual(result["final_amount"], 350)


if __name__ == "__main__":
    unittest.main()
