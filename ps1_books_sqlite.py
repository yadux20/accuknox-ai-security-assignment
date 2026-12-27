import sqlite3
import urllib.request
import json

API_URL = "https://example.org/api/books"
DB_PATH = "books.db"


def fetch_and_store_books(api_url: str = API_URL, db_path: str = DB_PATH) -> None:
    with urllib.request.urlopen(api_url, timeout=10) as resp:
        payload = json.loads(resp.read().decode("utf-8"))

    books = payload.get("books", payload if isinstance(payload, list) else [])

    with sqlite3.connect(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                publication_year INTEGER
            )
            """
        )
        rows = [
            (
                str(b.get("title", "")).strip(),
                str(b.get("author", "")).strip(),
                b.get("publication_year"),
            )
            for b in books
            if b.get("title") and b.get("author")
        ]
        conn.executemany(
            "INSERT INTO books (title, author, publication_year) VALUES (?, ?, ?)",
            rows,
        )
        conn.commit()

        cursor = conn.execute(
            "SELECT id, title, author, publication_year FROM books ORDER BY id"
        )
        for row in cursor.fetchall():
            print(row)


if __name__ == "__main__":
    fetch_and_store_books()