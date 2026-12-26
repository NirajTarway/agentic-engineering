"""Three versions of one small app. Given: do not change it."""
import sqlite3


def seed(customers=250):
    con = sqlite3.connect(":memory:")
    con.execute("CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT)")
    con.executemany("INSERT INTO customers VALUES (?, ?)", [(i, f"Customer {i}") for i in range(1, customers + 1)])
    con.commit()
    return con


class V1:
    """Knows only the old column."""
    @staticmethod
    def save(con, id, name):
        con.execute("INSERT INTO customers (id, name) VALUES (?, ?) ON CONFLICT (id) DO UPDATE SET name = excluded.name", (id, name))
        con.commit()

    @staticmethod
    def read(con, id):
        return con.execute("SELECT name FROM customers WHERE id = ?", (id,)).fetchone()[0]


class V2:
    """Writes both columns; reads the new one, or the old one where the new one is empty."""
    @staticmethod
    def save(con, id, name):
        con.execute("INSERT INTO customers (id, name, display_name) VALUES (?, ?, ?) ON CONFLICT (id) DO UPDATE "
                    "SET name = excluded.name, display_name = excluded.display_name", (id, name, name))
        con.commit()

    @staticmethod
    def read(con, id):
        return con.execute("SELECT COALESCE(display_name, name) FROM customers WHERE id = ?", (id,)).fetchone()[0]


class V3:
    """Knows only the new column."""
    @staticmethod
    def save(con, id, name):
        con.execute("INSERT INTO customers (id, display_name) VALUES (?, ?) ON CONFLICT (id) DO UPDATE "
                    "SET display_name = excluded.display_name", (id, name))
        con.commit()

    @staticmethod
    def read(con, id):
        return con.execute("SELECT display_name FROM customers WHERE id = ?", (id,)).fetchone()[0]
