from datetime import date

from analytics import (
    count_by_priority,
    count_by_status,
    find_duplicate_ids,
    find_overdue,
)
from models import create_work_order


def sample_orders():
    return [
        create_work_order(1, "A", "", "open", "high", "2026-11-01"),
        create_work_order(2, "B", "", "in_progress", "low", "2026-12-31"),
        create_work_order(3, "C", "", "closed", "high", "2026-01-01"),
        create_work_order(4, "D", "", "open", "medium", ""),
    ]


def test_count_by_status():
    counts = count_by_status(sample_orders())
    assert counts == {"open": 2, "in_progress": 1, "closed": 1}


def test_count_by_priority():
    counts = count_by_priority(sample_orders())
    assert counts == {"low": 1, "medium": 1, "high": 2}


def test_counts_for_empty_list():
    assert count_by_status([]) == {"open": 0, "in_progress": 0, "closed": 0}


def test_find_overdue():
    today = date(2026, 12, 4)
    overdue = find_overdue(sample_orders(), today)
    # Order 1 is past due and open. Order 2 is in the future.
    # Order 3 is past due but closed. Order 4 has no due date.
    assert len(overdue) == 1
    assert overdue[0]["id"] == 1


def test_find_duplicate_ids():
    orders = sample_orders()
    orders.append(create_work_order(1, "Copy of A"))
    orders.append(create_work_order(1, "Another copy"))
    orders.append(create_work_order(2, "Copy of B"))
    assert find_duplicate_ids(orders) == [1, 2]


def test_no_duplicate_ids():
    assert find_duplicate_ids(sample_orders()) == []
