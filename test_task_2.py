"""
Automated tests for task_2.py.

Run with: pytest test_task_2.py -v

Five checks, one per step in the brief. Each test gets a fresh books.json
so re-running the script or the tests never accumulates duplicate data.
"""

import os
import importlib
import pytest

DB_FILE = "books.json"


@pytest.fixture(autouse=True)
def fresh_db():
    if os.path.exists(DB_FILE):
        os.remove(DB_FILE)
    yield
    if os.path.exists(DB_FILE):
        os.remove(DB_FILE)


@pytest.fixture
def task2(fresh_db):
    import task_2
    importlib.reload(task_2)
    return task_2


def test_step1_database_file_created(task2):
    assert os.path.exists(DB_FILE)


def test_step2_three_books_inserted(task2):
    assert len(task2.db) == 3


def test_step3_count_copies(task2):
    assert task2.count_copies() == 7


def test_step4_find_available(task2):
    assert task2.find_available() == ["Dune", "Solaris"]


def test_step5_borrow_copy(task2):
    task2.borrow_copy("Dune")
    Book = task2.Query()
    updated = task2.db.search(Book.title == "Dune")[0]
    assert updated["copies"] == 3
