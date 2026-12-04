import pytest

from operations import (
    add_work_order,
    close_work_order,
    filter_by_priority,
    filter_by_status,
    find_work_order,
    get_work_order,
    update_work_order,
)


def make_orders():
    """Return a fresh list with two work orders for each test."""
    orders = []
    add_work_order(orders, "1", "Fix login", "", "open", "high", "2026-12-10")
    add_work_order(orders, "2", "Write docs", "", "in_progress", "low", "")
    return orders


def test_create_valid_work_order():
    orders = []
    order = add_work_order(orders, "101", "Fix login issue",
                           "Investigate failure", "open", "high", "2026-12-10")
    assert len(orders) == 1
    assert order["id"] == 101
    assert order["title"] == "Fix login issue"


def test_defaults_when_status_and_priority_blank():
    orders = []
    order = add_work_order(orders, "5", "Task")
    assert order["status"] == "open"
    assert order["priority"] == "medium"


def test_reject_invalid_id():
    orders = []
    with pytest.raises(ValueError):
        add_work_order(orders, "abc", "Title")
    assert orders == []


def test_reject_empty_title():
    orders = []
    with pytest.raises(ValueError):
        add_work_order(orders, "1", "   ")
    assert orders == []


def test_reject_invalid_status_and_priority():
    orders = []
    with pytest.raises(ValueError):
        add_work_order(orders, "1", "Title", status="done")
    with pytest.raises(ValueError):
        add_work_order(orders, "1", "Title", priority="urgent")
    assert orders == []


def test_reject_duplicate_id():
    orders = make_orders()
    with pytest.raises(ValueError):
        add_work_order(orders, "1", "Another title")
    assert len(orders) == 2


def test_find_existing_work_order():
    orders = make_orders()
    order = find_work_order(orders, 2)
    assert order["title"] == "Write docs"


def test_missing_work_order():
    orders = make_orders()
    assert find_work_order(orders, 999) is None
    with pytest.raises(ValueError):
        get_work_order(orders, "999")


def test_update_work_order():
    orders = make_orders()
    update_work_order(orders, "1", title="Fix login bug", priority="low")
    order = find_work_order(orders, 1)
    assert order["title"] == "Fix login bug"
    assert order["priority"] == "low"


def test_update_blank_fields_keep_old_values():
    orders = make_orders()
    update_work_order(orders, "1", title="", status="", due_date="")
    order = find_work_order(orders, 1)
    assert order["title"] == "Fix login"
    assert order["status"] == "open"
    assert order["due_date"] == "2026-12-10"


def test_update_with_invalid_value_changes_nothing():
    orders = make_orders()
    with pytest.raises(ValueError):
        update_work_order(orders, "1", title="New title", status="bad")
    assert find_work_order(orders, 1)["title"] == "Fix login"


def test_update_missing_work_order():
    orders = make_orders()
    with pytest.raises(ValueError):
        update_work_order(orders, "999", title="X")


def test_close_work_order():
    orders = make_orders()
    close_work_order(orders, "1")
    assert find_work_order(orders, 1)["status"] == "closed"


def test_close_missing_work_order():
    orders = make_orders()
    with pytest.raises(ValueError):
        close_work_order(orders, "999")


def test_filter_by_status():
    orders = make_orders()
    result = filter_by_status(orders, "in_progress")
    assert len(result) == 1
    assert result[0]["id"] == 2


def test_filter_by_priority():
    orders = make_orders()
    result = filter_by_priority(orders, "high")
    assert len(result) == 1
    assert result[0]["id"] == 1
    assert filter_by_priority(orders, "medium") == []


def test_filter_with_invalid_value():
    orders = make_orders()
    with pytest.raises(ValueError):
        filter_by_status(orders, "done")
