class ConfigManager:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.settings = {
                "express_fee": 50,
                "max_card_amount": 10000,
            }
            cls._instance.store = {
                "orders": {},
                "payments": {},
                "notifications": [],
            }
        return cls._instance

    def get(self, key, default=None):
        return self.settings.get(key, default)

    def reset_store(self) -> None:
        self.store["orders"].clear()
        self.store["payments"].clear()
        self.store["notifications"].clear()
