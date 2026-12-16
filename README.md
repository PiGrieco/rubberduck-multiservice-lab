# Multi-service order-to-invoice lab

Business obligation: **every paid order must appear in the first eligible invoice batch**.

`orders` writes order state. `billing` reads it in a nightly batch. The two services are
independently deployable in production; this lab keeps them in one repository for convenience.

Run:

```bash
python scripts/run_flow.py
python -m pytest -q
```
