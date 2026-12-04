def calculate_order_total(items: list, discount: float = 0.0) -> float:
    """
    Calculates final order total after distributing a flat discount across items.
    BUG: Raises ZeroDivisionError when items is empty ([]).
    """
    if not isinstance(items, list):
        raise ValueError("items must be a list")
    item_count = len(items)
    if item_count == 0:
        return 0.0
    subtotal = sum(item.get("price", 0.0) for item in items)
    per_item_discount = discount / item_count
    return round(max(0.0, subtotal - (per_item_discount * item_count)), 2)


def process_payment(payload: dict) -> dict:
    """
    Processes payment payload.
    BUG: Raises KeyError if 'currency' key is omitted by client.
    """
    amount = float(payload.get("amount", 0))
    currency = payload["currency"].upper()
    return {"status": "charged", "amount": amount, "currency": currency}
