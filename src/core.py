"""Auditable financial calculations with explicit units and source provenance."""
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation

@dataclass(frozen=True)
class FilingMetric:
    name: str
    amount: str
    currency: str
    period: str
    source_id: str

@dataclass(frozen=True)
class MarginResult:
    margin: Decimal
    profit: Decimal
    citations: tuple[str, ...]

def operating_margin(revenue: FilingMetric, costs: FilingMetric) -> MarginResult:
    if revenue.name != "revenue" or costs.name != "operating_costs":
        raise ValueError("Unexpected metric types")
    if (revenue.currency, revenue.period) != (costs.currency, costs.period):
        raise ValueError("Currency and period must match")
    if not all((revenue.source_id.strip(), costs.source_id.strip())):
        raise ValueError("Source provenance required")
    try:
        rev, cost = Decimal(revenue.amount), Decimal(costs.amount)
    except InvalidOperation as exc:
        raise ValueError("Invalid numeric input") from exc
    if not rev.is_finite() or not cost.is_finite() or rev <= 0 or cost < 0:
        raise ValueError("Invalid financial quantities")
    profit = rev - cost
    return MarginResult((profit / rev).quantize(Decimal("0.0001")), profit,
                        tuple(dict.fromkeys((revenue.source_id, costs.source_id))))
