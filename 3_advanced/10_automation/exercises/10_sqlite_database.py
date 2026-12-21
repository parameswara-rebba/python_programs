"""Exercise: SQLite database

Read lessons/10_sqlite_database.py first. Replace each `pass` with your own code, then run:
    python 3_advanced/10_automation/exercises/10_sqlite_database.py
Keep going until every line says PASS. Stuck for 15 minutes? Compare with solutions/10_sqlite_database.py.
"""

import sqlite3


def create_db():
    """Return an in-memory connection with a table
    contacts(id INTEGER PRIMARY KEY, name TEXT, phone TEXT)."""
    pass  # write your code here


def add_contact(conn, name, phone):
    """Insert a contact using ? placeholders, commit, and return the new row's id (cursor.lastrowid)."""
    pass  # write your code here


def find_phone(conn, name):
    """Return the phone of the contact with that name, or None."""
    pass  # write your code here


def all_names(conn):
    """Return every contact name in alphabetical order."""
    pass  # write your code here


def demo():
    conn = create_db()
    first_id = add_contact(conn, "Ravi", "555-0101")
    add_contact(conn, "Ana", "555-0202")
    return first_id, find_phone(conn, "Ana"), find_phone(conn, "Zed"), all_names(conn)


# ---- checking helpers: you do not need to change anything below this line ----
def check(name, func, expected):
    """Run func() and print PASS if it returns expected, otherwise FAIL."""
    try:
        got = func()
    except Exception as error:  # a crash counts as a FAIL, with the reason
        print(f"FAIL  {name}: raised {type(error).__name__}: {error}")
        return
    try:
        status = "PASS" if got == expected else "FAIL"
        print(f"{status}  {name}: got {got!r}, expected {expected!r}")
    except Exception as error:
        print(f"FAIL  {name}: raised {type(error).__name__}: {error}")


if __name__ == "__main__":
    check("contacts database", demo, (1, "555-0202", None, ["Ana", "Ravi"]))
