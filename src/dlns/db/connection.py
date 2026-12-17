import sqlite3
from pathlib import Path
#Pathlib is for the ubuntu/windows file path differences !

#If we change the folder structure to move schema.sql or this file, update this as well...
SCHEMA_PATH = Path(__file__).parent / "schema.sql"


def apply_schema(conn: sqlite3.Connection) -> None:
    conn.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))

def connect(path: str | Path) -> sqlite3.Connection:
    Path(path).parent.mkdir(parents = True, exist_ok = True)
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row

    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("PRAGMA journal_mode = WAL")

    apply_schema(conn)
    return conn