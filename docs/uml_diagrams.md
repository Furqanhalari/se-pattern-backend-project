# UML Diagrams (Mermaid Source + Render References)

This file contains source definitions for the class and sequence diagrams.  
Rendered images are provided as:
- `class_diagram.png`
- `sequence_diagram.png`

## Class Diagram (Mermaid)

```mermaid
classDiagram
    class OrderController {
      +place_order(request_data)
    }

    class OrderService {
      +create_order(user_id, order_type, amount, payment_method)
      +set_payment_strategy(method, strategy)
    }

    class ConfigManager {
      +get(key, default)
      +reset_store()
      <<Singleton>>
    }

    class OrderFactory {
      +create(order_type, order_id, user_id, base_amount)
    }

    class PaymentStrategy {
      <<interface>>
      +pay(amount)
    }
    class CardPayment
    class CashOnDelivery

    class OrderSubject {
      +attach(observer)
      +notify(event, data)
    }

    class EmailNotifier {
      +update(event, data)
    }
    class LogNotifier {
      +update(event, data)
    }

    OrderController --> OrderService : uses
    OrderService --> ConfigManager : reads_config_store
    OrderService --> OrderFactory : creates_order
    OrderService --> PaymentStrategy : executes_payment
    CardPayment ..|> PaymentStrategy : implements
    CashOnDelivery ..|> PaymentStrategy : implements
    OrderService --> OrderSubject : publishes_events
    OrderSubject --> EmailNotifier : notifies
    OrderSubject --> LogNotifier : notifies
```

## Sequence Diagram (Mermaid)

```mermaid
sequenceDiagram
    actor Client
    participant Controller as OrderController
    participant Service as OrderService
    participant Factory as OrderFactory
    participant Strategy as PaymentStrategy
    participant Subject as OrderSubject
    participant Email as EmailNotifier
    participant Log as LogNotifier

    Client->>Controller: place_order(request_data)
    Controller->>Service: create_order(...)
    Service->>Factory: create(order_type, ...)
    Factory-->>Service: Order
    Service->>Strategy: pay(amount)
    Strategy-->>Service: paid/failed
    Service->>Subject: notify(event, data)
    Subject->>Email: update(event, data)
    Subject->>Log: update(event, data)
    Service-->>Controller: result
    Controller-->>Client: response
```
