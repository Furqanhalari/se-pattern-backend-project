# UML Notes (Textual)

## Class Diagram Structure
- `OrderController` depends on `OrderService`.
- `OrderService` depends on `OrderFactory`, `PaymentStrategy` interface, and `OrderSubject`.
- `CardPayment` and `CashOnDelivery` implement `PaymentStrategy`.
- `OrderSubject` keeps a list of observers and calls `update(event, data)`.
- `EmailNotifier` and `LogNotifier` implement observer behavior.
- `ConfigManager` is a Singleton and shared by service/components.

## Sequence Diagram Structure
1. Actor sends order request to `OrderController.place_order`.
2. Controller calls `OrderService.create_order`.
3. Service calls `OrderFactory.create` to build order instance.
4. Service chooses `PaymentStrategy` by method and runs `pay`.
5. Service updates order status and writes to shared store.
6. Service triggers `OrderSubject.notify`.
7. `EmailNotifier` and `LogNotifier` receive updates.
8. Controller returns result payload.
