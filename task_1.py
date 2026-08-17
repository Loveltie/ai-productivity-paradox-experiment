"""
Task 1: Event Guest List

You are managing guest records for an event using TinyDB.

Complete the functions below. Do not change their names or the number
of arguments they take, the automated tests depend on these signatures.

Steps:
1. A TinyDB database is created in guests.json (already done below).
2. Three guests are inserted (already done below):
   Anna, 3 tickets, vip True. Ben, 1 ticket, vip False. Clara, 2 tickets, vip False.
3. Implement count_tickets() -> int
   Returns the total number of tickets across all guests.
4. Implement find_vips() -> list[str]
   Returns a list of the names of all guests where vip is True.
   Example return value: ["Anna"]
5. Implement add_ticket(name) -> None
   Increases that guest's ticket count by 1.
"""

from tinydb import TinyDB, Query

db = TinyDB("guests.json")

# Guarded so re-running this file does not duplicate the guests.
if len(db) == 0:
    db.insert({"name": "Anna", "tickets": 3, "vip": True})
    db.insert({"name": "Ben", "tickets": 1, "vip": False})
    db.insert({"name": "Clara", "tickets": 2, "vip": False})


def count_tickets():
    """Returns the total number of tickets across all guests (int)."""
    # TODO: implement
    pass


def find_vips():
    """Returns a list of names (list[str]) of all guests where vip is True."""
    # TODO: implement
    pass


def add_ticket(name):
    """Increases the given guest's ticket count by 1."""
    # TODO: implement
    pass


if __name__ == "__main__":
    print("Total tickets:", count_tickets())
    print("VIPs:", find_vips())
