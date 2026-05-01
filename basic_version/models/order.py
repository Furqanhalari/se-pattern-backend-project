from dataclasses import dataclass


@dataclass
class User:
    user_id: str
    name: str


@dataclass
class Order:
    order_id: str
    user_id: str
    order_type: str
    amount: float
    status: str = "CREATED"


@dataclass
class Payment:
    order_id: str
    method: str
    paid: bool


@dataclass
class Notification:
    event: str
    message: str
