"""SQLite schema shared by the lab services."""
from __future__ import annotations

import sqlite3
from pathlib import Path

DB_PATH = Path("shop.db")


def connect() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def reset() -> None:
    with connect() as conn:
        conn.executescript(
            """
            DROP TABLE IF EXISTS orders;
            DROP TABLE IF EXISTS invoices;
            CREATE TABLE orders (
                id INTEGER PRIMARY KEY,
                customer TEXT NOT NULL,
                amount_cents INTEGER NOT NULL,
                status TEXT NOT NULL
            );
            CREATE TABLE invoices (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                order_id INTEGER NOT NULL,
                amount_cents INTEGER NOT NULL,
                batch TEXT NOT NULL
            );
            """
        )


def seed_paid_orders() -> None:
    with connect() as conn:
        conn.executemany(
            "INSERT INTO orders (id, customer, amount_cents, status) VALUES (?, ?, ?, ?)",
            [(1, "alice", 2500, "paid"), (2, "bob", 4100, "paid")],
        )
