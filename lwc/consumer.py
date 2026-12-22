"""Check itemized consumer offers independently of the screening verdicts."""

from decimal import Decimal
from statistics import median

from .files import EVIDENCE, read_json


def cost(items, quotes):
    """Include purchase prices and one mandatory charge per checkout.

    A quote for repeated visits already includes the charge for each visit.
    No prices are inferred for protocols that we could not locate.
    """
    if not items:
        return None
    if len(items) != len(set(items)):
        raise ValueError("Count each item once or use an explicit multiple-visit quote")
    purchases = Decimal(0)
    fees = {}
    for item in items:
        q = quotes[item]
        purchases += Decimal(str(q["price"]))
        service = Decimal(str(q.get("fee", 0)))
        provider = q["provider"]
        if provider in fees and fees[provider] != service:
            raise ValueError(f"Conflicting charges from {provider}")
        fees[provider] = service
    return float(purchases + sum(fees.values()))


def check_costs(routes, quotes):
    price = read_json(EVIDENCE / "consumer.json")
    for item, q in quotes.items():
        if (
            not q.get("product")
            or not q["provider"]
            or not q["source"].startswith("https://")
            or q["price"] < 0
            or q.get("fee", 0) < 0
            or (q.get("fee") and not q.get("service"))
        ):
            raise ValueError(f"Untraceable price {item}")
    referenced = set()
    for r in [*routes.values(), *price["options"]]:
        items = r["items"]
        referenced.update(items)
        if r.get("total") != cost(items, quotes):
            raise ValueError(f"Price discrepancy in {items}")
    benchmark = median(o["total"] for o in price["options"])
    if price["benchmark"] != benchmark or benchmark <= 0 or referenced != quotes.keys():
        raise ValueError("Reference visit or consumer quote coverage mismatch")
    for name, r in routes.items():
        if type(r["available"]) is not bool or (r["available"] and not r["items"]):
            raise ValueError(f"Missing cost or availability for {name}")
        if r["allow"] is not (r["available"] and r["total"] <= benchmark):
            raise ValueError(f"Inconsistent access decision for {name}")
    return price
