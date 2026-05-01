from abc import ABC, abstractmethod


class PaymentStrategy(ABC):
    @property
    @abstractmethod
    def method_name(self) -> str:
        pass

    @abstractmethod
    def pay(self, amount: float) -> bool:
        pass
