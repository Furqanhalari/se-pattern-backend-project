# Software Requirements Specification (SRS)

## 1. Introduction

### 1.1 Purpose
This document defines the requirements for an academic Order Management backend project built to demonstrate software design quality improvements using design patterns. The project contains two implementations:
- `basic_version`: naive, tightly coupled design
- `pattern_version`: refactored design using Singleton, Factory, Observer, and Strategy

### 1.2 Scope
The system supports a minimal order flow:
- Receive order request
- Create order (`standard` or `express`)
- Process payment (`card` or `cod`)
- Update order status
- Notify listeners of status change

This is a semester-level educational backend and is not intended for production use.

### 1.3 Definitions, Acronyms, and Abbreviations
- SRS: Software Requirements Specification
- UML: Unified Modeling Language
- API: Application Programming Interface
- COD: Cash on Delivery

### 1.4 References
- IEEE-style SRS structure (course requirement)
- Project rubric and deliverables shared by course instructor

### 1.5 Overview
This SRS describes functional requirements, non-functional requirements, system models, and validation criteria aligned to course rubric categories: problem definition, technical depth, UML clarity, testing, and performance comparison.

## 2. Overall Description

### 2.1 Product Perspective
The product is a standalone backend prototype with in-memory storage. It has two parallel implementations for educational comparison:
- Basic implementation with hardcoded conditional logic
- Pattern-based implementation with modular extensible components

### 2.2 Product Functions
- Accept order placement request
- Compute final amount by order type
- Process payment by selected method
- Update and persist order/payment state in memory
- Trigger notifications on order events
- Return operation result for demonstration

### 2.3 User Classes and Characteristics
- Student Developer: implements and tests both versions
- Course Evaluator/Instructor: runs demo and checks rubric alignment

### 2.4 Operating Environment
- OS: Windows/Linux/macOS
- Runtime: Python 3.x
- No external database required
- Execution mode: CLI/test runner

### 2.5 Design and Implementation Constraints
- Must include required patterns: Singleton, Factory, Observer, Strategy
- Must keep architecture simple and understandable
- Must avoid complex infrastructure and distributed systems
- Must be implementable within 2–3 weeks

### 2.6 Assumptions and Dependencies
- Single-process execution
- In-memory storage resets between runs
- No authentication, authorization, or external integrations required

## 3. Specific Requirements

### 3.1 Functional Requirements

#### FR-1: Create Order
- The system shall accept `user_id`, `order_type`, `amount`, and `payment_method`.
- The system shall create an order ID and initial status.

#### FR-2: Apply Order Type Rule
- The system shall support at least two order types: `standard` and `express`.
- `express` shall apply an additional fee.

#### FR-3: Process Payment
- The system shall support at least two payment methods: `card` and `cod`.
- The system shall mark payment as success or failure and update order status.

#### FR-4: Persist In-Memory Data
- The system shall maintain orders, payments, and notifications in in-memory storage for the current run.

#### FR-5: Notification
- Basic version shall create notification directly in service logic.
- Pattern version shall publish event notifications to observers.

#### FR-6: Compare Architectures
- The system shall provide both implementations for side-by-side comparison during demonstration.

### 3.2 Pattern-Specific Requirements

#### PR-1 Singleton
- The pattern version shall use a singleton class (`ConfigManager`) for shared config and store access.

#### PR-2 Factory
- The pattern version shall use a factory (`OrderFactory`) to create order objects by type.

#### PR-3 Strategy
- The pattern version shall use payment strategies (`PaymentStrategy`) and allow runtime strategy selection.

#### PR-4 Observer
- The pattern version shall use subject-observer notification flow with at least two concrete observers.

### 3.3 Non-Functional Requirements

#### NFR-1 Simplicity
- The code shall remain understandable for undergraduate project evaluation.

#### NFR-2 Maintainability
- Pattern version shall separate responsibilities into distinct classes/modules.

#### NFR-3 Testability
- Core flows shall be validated via unit tests.

#### NFR-4 Extensibility
- Adding a new payment method in pattern version shall be possible with minimal service changes.

#### NFR-5 Demonstrability
- The project shall provide a runnable demo to show both versions and differences.

## 4. External Interface Requirements

### 4.1 User Interface
- CLI-based demonstration via `demo.py`
- Test-based verification via Python `unittest`

### 4.2 Software Interfaces
- Internal module interfaces between controller, service, patterns, and models
- No external APIs or database interfaces required

### 4.3 Communication Interfaces
- Not applicable (single-process backend prototype)

## 5. System Models

### 5.1 Class Model (Text)
- `OrderController` delegates requests to `OrderService`
- Basic service contains branching creation/payment/notification logic
- Pattern service composes:
  - `OrderFactory`
  - `PaymentStrategy` implementations
  - `OrderSubject` + observers
  - `ConfigManager` singleton

### 5.2 Sequence Model (Text)
1. Actor sends order request to controller.
2. Controller calls service.
3. Service creates order (factory in pattern version).
4. Service executes payment (strategy in pattern version).
5. Service updates order status/store.
6. Service sends notifications (observer in pattern version).
7. Controller returns result.

## 6. Verification and Validation

### 6.1 Unit Testing
- Verify order creation in both versions
- Verify strategy switching in pattern version
- Verify observer notification delivery in pattern version

### 6.2 Comparison Validation (Academic)
- Compare conditional complexity between versions
- Compare files/classes touched for feature extension
- Compare coupling and maintainability at code-structure level

## 7. Traceability to Rubric
- Problem Definition: addressed by dual-version architecture motivation
- Technical Depth: explicit implementation of four required patterns
- System UML: class/sequence structures documented
- Testing: unit tests included and executable
- Performance Comparison/Validation: logical maintainability and extensibility comparison
- SRS: this IEEE-style document provides formal specification alignment
- Use of Design & Architecture Pattern: fully covered in `pattern_version`

## 8. Future Enhancements (Out of Scope)
- Persistent database integration
- REST API endpoints
- User authentication and role management
- Metrics dashboard for deeper empirical benchmarking
