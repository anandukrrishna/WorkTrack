import pytest

from validation import (
    validate_due_date,
    validate_id,
    validate_priority,
    validate_status,
    validate_title,
)


def test_valid_id():
    assert validate_id("101") == 101


def test_invalid_ids():
    for bad_id in ["abc", "", "-5", "0", "1.5"]:
        with pytest.raises(ValueError):
            validate_id(bad_id)


def test_empty_title_is_rejected():
    with pytest.raises(ValueError):
        validate_title("   ")


def test_status_and_priority():
    assert validate_status(" IN_PROGRESS ") == "in_progress"
    assert validate_priority("High") == "high"
    with pytest.raises(ValueError):
        validate_status("done")
    with pytest.raises(ValueError):
        validate_priority("urgent")


def test_due_date():
    assert validate_due_date("2026-12-10") == "2026-12-10"
    assert validate_due_date("") == ""  # due date is optional
    for bad_date in ["10-12-2026", "2026-13-45", "tomorrow"]:
        with pytest.raises(ValueError):
            validate_due_date(bad_date)
