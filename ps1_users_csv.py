import csv
import sqlite3

CSV_PATH = "users.csv"
DB_PATH = "users.db"


def import_users_csv(csv_path: str = CSV_PATH, db_path: str = DB_PATH) -> None:
    with sqlite3.connect(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE
            )
            """
        )
        with open(csv_path, mode="r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            rows = [
                (row["name"].strip(), row["email"].strip().lower())
                for row in reader
                if row.get("name") and row.get("email")
            ]

        conn.executemany(
            "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
            rows,
        )
        conn.commit()


if __name__ == "__main__":
    import_users_csv()