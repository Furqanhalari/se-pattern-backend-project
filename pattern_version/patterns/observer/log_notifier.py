from pattern_version.models.order import Notification


class LogNotifier:
    def __init__(self, store: dict) -> None:
        self.store = store

    def update(self, event: str, data: dict) -> None:
        message = f"[Log] {event} for {data['order_id']} ({data['status']})"
        self.store["notifications"].append(Notification(event=event, message=message))
