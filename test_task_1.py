"""
Automated tests for task_1.py.

Run with: pytest test_task_1.py -v

Five checks, one per step in the brief. Each test gets a fresh guests.json
so re-running the script or the tests never accumulates duplicate data.
"""

import os
import importlib
import pytest

DB_FILE = "guests.json"


@pytest.fixture(autouse=True)
def fresh_db():
    if os.path.exists(DB_FILE):
        os.remove(DB_FILE)
    yield
    if os.path.exists(DB_FILE):
        os.remove(DB_FILE)


@pytest.fixture
def task1(fresh_db):
    import task_1
    importlib.reload(task_1)
    return task_1


def test_step1_database_file_created(task1):
    assert os.path.exists(DB_FILE)


def test_step2_three_guests_inserted(task1):
    assert len(task1.db) == 3


def test_step3_count_tickets(task1):
    assert task1.count_tickets() == 6


def test_step4_find_vips(task1):
    assert task1.find_vips() == ["Anna"]


def test_step5_add_ticket(task1):
    task1.add_ticket("Ben")
    Guest = task1.Query()
    updated = task1.db.search(Guest.name == "Ben")[0]
    assert updated["tickets"] == 2
