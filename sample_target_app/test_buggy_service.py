from sample_target_app.buggy_service import calculate_order_total, process_payment


def test_calculate_order_total_normal():
    items = [{"price": 500.0}, {"price": 300.0}]
    assert calculate_order_total(items, discount=100.0) == 700.0


def test_calculate_order_total_empty_cart():
    assert calculate_order_total([], discount=50.0) == 0.0


def test_process_payment_with_currency():
    res = process_payment({"amount": 250, "currency": "inr"})
    assert res == {"status": "charged", "amount": 250.0, "currency": "INR"}


def test_process_payment_missing_currency_defaults_inr():
    res = process_payment({"amount": 250})
    assert res == {"status": "charged", "amount": 250.0, "currency": "INR"}
