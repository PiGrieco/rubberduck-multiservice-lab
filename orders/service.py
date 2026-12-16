"""Orders service: owns order lifecycle state."""
from __future__ import annotations

from shared.db import connect


def create_order(order_id: int, customer: str, amount_cents: int) -> None:
    with connect() as conn:
        conn.execute(
            "INSERT INTO orders (id, customer, amount_cents, status) VALUES (?, ?, ?, ?)",
            (order_id, customer, amount_cents, "pending"),
        )


def mark_paid(order_id: int) -> None:
    with connect() as conn:
        conn.execute("UPDATE orders SET status = 'paid' WHERE id = ?", (order_id,))


def mark_settled(order_id: int) -> None:
    """Settlement is the new terminal state for a captured payment."""
    with connect() as conn:
        conn.execute("UPDATE orders SET status = 'settled' WHERE id = ?", (order_id,))


def capture_payment(order_id: int) -> None:
    """Capture a payment and move the order to its settled terminal state."""
    mark_settled(order_id)


def get_status(order_id: int) -> str:
    with connect() as conn:
        row = conn.execute("SELECT status FROM orders WHERE id = ?", (order_id,)).fetchone()
    return row["status"] if row else "missing"
