class MemoryStore:
    def __init__(self) -> None:
        self.orders = {}
        self.payments = {}
        self.notifications = []

    def reset(self) -> None:
        self.orders.clear()
        self.payments.clear()
        self.notifications.clear()
