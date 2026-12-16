"""Run the order-to-invoice flow and print the first eligible batch."""
from shared.db import reset
from orders.service import create_order, capture_payment
from billing.service import invoice_batch, invoices_for


def main() -> None:
    reset()
    create_order(1, "alice", 2500)
    create_order(2, "bob", 4100)
    capture_payment(1)
    capture_payment(2)
    emitted = invoice_batch("2026-12-15")
    print("expected order ids: [1, 2]")
    print("emitted order ids: ", emitted)
    print("invoices in batch: ", invoices_for("2026-12-15"))


if __name__ == "__main__":
    main()
