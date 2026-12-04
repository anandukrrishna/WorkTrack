from models import create_work_order


def test_create_work_order_with_all_fields():
    order = create_work_order(101, "Fix login issue", "Investigate failure",
                              "open", "high", "2026-12-10")
    assert order["id"] == 101
    assert order["title"] == "Fix login issue"
    assert order["description"] == "Investigate failure"
    assert order["status"] == "open"
    assert order["priority"] == "high"
    assert order["due_date"] == "2026-12-10"


def test_create_work_order_uses_defaults():
    order = create_work_order(1, "Simple task")
    assert order["description"] == ""
    assert order["status"] == "open"
    assert order["priority"] == "medium"
    assert order["due_date"] == ""
