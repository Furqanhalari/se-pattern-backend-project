# Basic vs Pattern-Based Comparison

## Flexibility
- Basic: new payment/order/notification behavior requires editing `OrderService` branch logic.
- Pattern-based: add a class (`PaymentStrategy`, observer, or factory mapping) with minimal service changes.

## Maintainability
- Basic: one service owns too many responsibilities.
- Pattern-based: creation, payment, and notification are separated into focused classes.

## Scalability (Academic)
- Basic: conditionals grow quickly, increasing regression risk.
- Pattern-based: extension points absorb growth with less core modification.

## Validation Summary
- Pattern version reduces conditional complexity in service layer.
- Feature addition impact is smaller (fewer touched files for behavior extension).
- Tests are easier to isolate by component in pattern version.
