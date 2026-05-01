from pattern_version.services.order_service import OrderService


class OrderController:
    def __init__(self, service: OrderService) -> None:
        self.service = service

    def place_order(self, request_data: dict):
        return self.service.create_order(
            user_id=request_data["user_id"],
            order_type=request_data["order_type"],
            amount=request_data["amount"],
            payment_method=request_data["payment_method"],
        )
