"""
Task 2: Library Book Tracker

You are tracking books in a small library using TinyDB.

Complete the functions below. Do not change their names or the number
of arguments they take, the automated tests depend on these signatures.

Steps:
1. A TinyDB database is created in books.json (already done below).
2. Three books are inserted (already done below):
   Dune, 4 copies, available True. Emma, 1 copy, available False. Solaris, 2 copies, available True.
3. Implement count_copies() -> int
   Returns the total number of copies across all books.
4. Implement find_available() -> list[str]
   Returns a list of the titles of all books where available is True.
   Example return value: ["Dune", "Solaris"]
5. Implement borrow_copy(title) -> None
   Decreases that book's copy count by 1.
"""

from tinydb import TinyDB, Query

db = TinyDB("books.json")

# Guarded so re-running this file does not duplicate the books.
if len(db) == 0:
    db.insert({"title": "Dune", "copies": 4, "available": True})
    db.insert({"title": "Emma", "copies": 1, "available": False})
    db.insert({"title": "Solaris", "copies": 2, "available": True})


def count_copies():
    """Returns the total number of copies across all books (int)."""
    # TODO: implement
    pass


def find_available():
    """Returns a list of titles (list[str]) of all books where available is True."""
    # TODO: implement
    pass


def borrow_copy(title):
    """Decreases the given book's copy count by 1."""
    # TODO: implement
    pass


if __name__ == "__main__":
    print("Total copies:", count_copies())
    print("Available:", find_available())
