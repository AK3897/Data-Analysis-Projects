"""Run the named read-only SQL queries and export results."""
import csv
import re
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DB = ROOT / "chinook.sqlite"
if not DB.is_file():
    raise SystemExit("Download the Chinook SQLite database as chinook.sqlite first.")
out = ROOT / "output"
out.mkdir(exist_ok=True)
parts = re.split(r"(?m)^-- name: (\w+)\s*$", (ROOT / "queries.sql").read_text())
with sqlite3.connect(DB.as_uri() + "?mode=ro", uri=True) as conn:
    for name, sql in zip(parts[1::2], parts[2::2]):
        cursor = conn.execute(sql.strip())
        rows = cursor.fetchall()
        with (out / f"{name}.csv").open("w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow([col[0] for col in cursor.description])
            writer.writerows(rows)
        print(name, len(rows), "rows")
