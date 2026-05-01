# Design Pattern Backend Project

This project compares two implementations of a small Order Management backend:

- `basic_version/`: naive implementation with hardcoded branching logic
- `pattern_version/`: refactored implementation using design patterns

## Required patterns used in `pattern_version/`
- Singleton (`ConfigManager`)
- Factory (`OrderFactory`)
- Observer (`OrderSubject`, `EmailNotifier`, `LogNotifier`)
- Strategy (`PaymentStrategy`, `CardPayment`, `CashOnDelivery`)

## Run tests
```bash
python -m unittest discover -s tests -v
```

## Run side-by-side demo (for presentation)
```bash
python demo.py
```

What this demo shows:
- Basic version uses direct branching and direct notifications.
- Pattern version uses Singleton + Factory + Strategy + Observer flow.
- Same request is processed in both versions so comparison is easy during viva/demo.
