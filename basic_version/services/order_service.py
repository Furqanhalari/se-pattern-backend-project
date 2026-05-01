from basic_version.models.order import Notification, Order, Payment


class OrderService:
    """Naive service with hardcoded conditionals and tight coupling."""

    def __init__(self, store) -> None:
        self.store = store

    def create_order(self, user_id: str, order_type: str, amount: float, payment_method: str):
        order_id = f"ORD-{len(self.store.orders) + 1}"

        # Hardcoded order-type branching in core service
        if order_type == "standard":
            final_amount = amount
        elif order_type == "express":
            final_amount = amount + 50
        else:
            raise ValueError(f"Unsupported order_type: {order_type}")

        order = Order(order_id=order_id, user_id=user_id, order_type=order_type, amount=final_amount)

        # Hardcoded payment branching in core service
        if payment_method == "card":
            paid = final_amount <= 10000
        elif payment_method == "cod":
            paid = True
        else:
            raise ValueError(f"Unsupported payment_method: {payment_method}")

        payment = Payment(order_id=order_id, method=payment_method, paid=paid)

        if paid:
            order.status = "PAID"
            event = "order_paid"
        else:
            order.status = "PAYMENT_FAILED"
            event = "payment_failed"

        self.store.orders[order_id] = order
        self.store.payments[order_id] = payment

        # Direct notification logic (no observer/event abstraction)
        if order.status == "PAID":
            message = f"Order {order_id} paid using {payment_method}."
        else:
            message = f"Order {order_id} payment failed for {payment_method}."

        self.store.notifications.append(Notification(event=event, message=message))

        return {
            "order_id": order.order_id,
            "status": order.status,
            "final_amount": order.amount,
            "notification": message,
        }
