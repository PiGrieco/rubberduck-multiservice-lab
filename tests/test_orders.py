from shared.db import reset
from orders.service import capture_payment, create_order, get_status, mark_paid


def test_order_can_be_marked_paid():
    reset()
    create_order(1, "alice", 2500)
    mark_paid(1)
    assert get_status(1) == "paid"


def test_capture_payment_marks_settled():
    reset()
    create_order(1, "alice", 2500)
    capture_payment(1)
    assert get_status(1) == "settled"
