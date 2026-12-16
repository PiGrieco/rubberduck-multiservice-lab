from shared.db import reset, seed_paid_orders
from billing.service import invoice_batch, invoices_for


def test_paid_orders_are_invoiced():
    reset()
    seed_paid_orders()
    assert invoice_batch("b1") == [1, 2]
    assert invoices_for("b1") == [1, 2]
