"""Run the order-to-invoice flow and print the first eligible batch."""
from shared.db import reset, seed_paid_orders
from billing.service import invoice_batch, invoices_for


def main() -> None:
    reset()
    seed_paid_orders()
    emitted = invoice_batch("2026-12-15")
    print("expected order ids: [1, 2]")
    print("emitted order ids: ", emitted)
    print("invoices in batch: ", invoices_for("2026-12-15"))


if __name__ == "__main__":
    main()
