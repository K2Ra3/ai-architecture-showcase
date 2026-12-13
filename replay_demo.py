"""A standalone teaching example. All units and event names are synthetic."""

from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class Delivery:
    event: str
    units: int


@dataclass(frozen=True)
class Step:
    delivery: Delivery
    decision: str
    balance: int


def replay(deliveries: Iterable[Delivery]) -> list[Step]:
    """Fold one ordered stream from zero, recording a decision per delivery."""
    accepted: dict[str, int] = {}
    balance = 0
    halted = False
    trace = []
    for item in deliveries:
        if not isinstance(item.event, str) or not item.event.strip():
            raise ValueError("An event needs a nonempty name")
        if type(item.units) is not int or item.units <= 0:
            raise ValueError("Expected a positive whole number of units")

        if item.event in accepted:
            if accepted[item.event] == item.units:
                decision = "duplicate"
            else:
                decision = "conflict"
                halted = True
        elif halted:
            decision = "blocked"
        else:
            accepted[item.event] = item.units
            balance += item.units
            decision = "applied"
        trace.append(Step(item, decision, balance))
    return trace


EXAMPLE = (
    Delivery("A", 3),
    Delivery("A", 3),
    Delivery("B", 3),
    Delivery("A", 4),
    Delivery("C", 2),
)


if __name__ == "__main__":
    for step in replay(EXAMPLE):
        item = step.delivery
        print(f"{item.event} +{item.units}  {step.decision:<9}  balance={step.balance}")
