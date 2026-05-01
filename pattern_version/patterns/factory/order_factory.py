from pattern_version.models.order import ExpressOrder, StandardOrder


class OrderFactory:
    def __init__(self, express_fee: float) -> None:
        self.express_fee = express_fee

    def create(self, order_type: str, order_id: str, user_id: str, base_amount: float):
        creators = {
            "standard": lambda: StandardOrder(order_id=order_id, user_id=user_id, amount=base_amount),
            "express": lambda: ExpressOrder(order_id=order_id, user_id=user_id, amount=base_amount + self.express_fee),
        }
        try:
            return creators[order_type]()
        except KeyError as exc:
            raise ValueError(f"Unsupported order_type: {order_type}") from exc
