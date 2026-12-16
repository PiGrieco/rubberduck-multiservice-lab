"""Billing service: emits invoices for paid orders in a nightly batch."""
from __future__ import annotations

from shared.db import connect


def invoice_batch(batch: str) -> list[int]:
    """Invoice every paid order; return the order ids included."""
    with connect() as conn:
        rows = conn.execute(
            "SELECT id, amount_cents FROM orders WHERE status = 'paid' ORDER BY id"
        ).fetchall()
        for row in rows:
            conn.execute(
                "INSERT INTO invoices (order_id, amount_cents, batch) VALUES (?, ?, ?)",
                (row["id"], row["amount_cents"], batch),
            )
    return [row["id"] for row in rows]


def invoices_for(batch: str) -> list[int]:
    with connect() as conn:
        rows = conn.execute(
            "SELECT order_id FROM invoices WHERE batch = ? ORDER BY order_id", (batch,)
        ).fetchall()
    return [row["order_id"] for row in rows]
