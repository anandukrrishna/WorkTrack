import pytest

from models import create_work_order
from storage import load_work_orders, save_work_orders


def test_save_and_load(tmp_path):
    # tmp_path is a temporary folder, so the real data file is never touched
    file_path = tmp_path / "work_orders.json"
    orders = [create_work_order(1, "Task one"),
              create_work_order(2, "Task two", "Details", "closed", "high", "2026-12-10")]

    assert save_work_orders(orders, file_path) is True
    loaded = load_work_orders(file_path)
    assert loaded == orders


def test_missing_file_gives_empty_list(tmp_path):
    file_path = tmp_path / "does_not_exist.json"
    assert load_work_orders(file_path) == []


def test_save_creates_missing_folder(tmp_path):
    file_path = tmp_path / "new_folder" / "work_orders.json"
    save_work_orders([create_work_order(1, "Task")], file_path)
    assert file_path.exists()


def test_invalid_json_raises_error(tmp_path):
    file_path = tmp_path / "broken.json"
    file_path.write_text("this is not json", encoding="utf-8")
    with pytest.raises(ValueError):
        load_work_orders(file_path)
