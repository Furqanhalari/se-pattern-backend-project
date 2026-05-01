from basic_version.controllers.order_controller import OrderController as BasicOrderController
from basic_version.services.order_service import OrderService as BasicOrderService
from basic_version.storage.memory_store import MemoryStore
from pattern_version.controllers.order_controller import OrderController as PatternOrderController
from pattern_version.patterns.singleton.config_manager import ConfigManager
from pattern_version.services.order_service import OrderService as PatternOrderService


def run_basic_demo() -> None:
    print("=== BASIC VERSION DEMO ===")
    store = MemoryStore()
    controller = BasicOrderController(BasicOrderService(store))

    request = {
        "user_id": "STUDENT-1",
        "order_type": "express",
        "amount": 500,
        "payment_method": "card",
    }
    result = controller.place_order(request)
    print("Request:", request)
    print("Result:", result)
    print("Notifications in store:", [n.message for n in store.notifications])
    print()


def run_pattern_demo() -> None:
    print("=== PATTERN VERSION DEMO ===")
    config = ConfigManager()
    config.reset_store()

    controller = PatternOrderController(PatternOrderService())
    request = {
        "user_id": "STUDENT-1",
        "order_type": "express",
        "amount": 500,
        "payment_method": "card",
    }
    result = controller.place_order(request)
    notifications = [n.message for n in config.store["notifications"]]

    print("Request:", request)
    print("Result:", result)
    print("Observer notifications:", notifications)
    print()


if __name__ == "__main__":
    run_basic_demo()
    run_pattern_demo()
