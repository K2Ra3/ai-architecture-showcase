# A Deterministic Trading Core

**Architecture note by Markley Ra**

> **Sanitized public summary.** This note intentionally omits the concrete architecture, implementation details, strategy logic, thresholds, data structures, and private development roadmap. It is published only to demonstrate design principles and engineering direction; the underlying system remains private.

Most AI trading demos optimize for prediction. This project starts from a different question:

> How do you build a trading system whose state remains explainable, reproducible, and governable when models, data providers, and execution venues change?

The answer is a small deterministic core surrounded by replaceable adapters. Intelligence may propose; it may not rewrite the rules of accounting, risk, or execution.

## Design principles

1. **Core sovereignty**  
   Ledger semantics, risk authority, execution events, lifecycle rules, and audit definitions belong to the core. External services do not define them.

2. **One execution truth**  
   Portfolio state changes through a single class of execution event. Signals, model outputs, and venue messages are inputs, not accounting facts.

3. **Risk cannot be bypassed**  
   Every proposed action must pass the same risk gate. No model, strategy, or adapter receives a privileged path around it.

4. **Adapters translate; they do not govern**  
   Market data, research tools, AI components, interfaces, and venues live outside the core. Their timestamps, precision, ordering, and credentials are normalized at the boundary.

5. **Replaceable intelligence**  
   Models and strategies can be added, compared, disabled, or removed without changing the core contract. A component that cannot be removed safely does not belong near the core.

6. **Audit before autonomy**  
   Important state transitions should be reconstructable from recorded events. If a decision cannot be replayed and explained, it is not ready for greater autonomy.

## Layered architecture

```text
Research / AI / Market Data / User Interfaces
                    |
             Adapter Boundary
        normalization + isolation
                    |
        Governed Strategy Modules
          propose, never authorize
                    |
             Deterministic Core
      risk gate + ledger + lifecycle
                    |
          Paper Execution Boundary
```

The dependency direction is deliberate: outer layers may depend on core contracts, but the core does not depend on a particular model, data vendor, interface, or venue.

## Current stage

- Paper-only research and engineering system
- Modular core with automated regression tests
- Independent architecture review before major implementation stages
- Current work focuses on execution-event idempotency, unified audit, lifecycle integrity, and safe adapter closure/rollback
- No live trading and no real exchange credentials in the development environment

## What this project is not

- It is not a signal-selling product.
- It does not treat model confidence as risk approval.
- It does not allow external tools to become hidden owners of ledger or execution semantics.
- It does not measure progress by how autonomous the system appears, but by whether its behavior remains bounded, testable, and explainable.

## Builder's note

I am interested in systems where intelligence expands what can be explored without weakening the rules that protect capital, evidence, and human authority. The long-term goal is not merely an automated trader, but a durable financial-system kernel that can be inspected, tested, and extended without losing its center.
