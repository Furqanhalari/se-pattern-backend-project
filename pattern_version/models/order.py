from dataclasses import dataclass


@dataclass
class User:
    user_id: str
    name: str


@dataclass
class Order:
    order_id: str
    user_id: str
    amount: float
    status: str = "CREATED"


@dataclass
class StandardOrder(Order):
    pass


@dataclass
class ExpressOrder(Order):
    pass


@dataclass
class Payment:
    order_id: str
    method: str
    paid: bool


@dataclass
class Notification:
    event: str
    message: str
