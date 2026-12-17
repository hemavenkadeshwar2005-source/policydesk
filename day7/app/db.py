"""SQLite database wrapper: explicit transactions and repeatable migrations."""

import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

MIGRATIONS = Path(__file__).parent / "migrations"


def _split_sql(script: str) -> list[str]:
    statements: list[str] = []
    buffer = ""
    for line in script.splitlines(keepends=True):
        buffer += line
        if sqlite3.complete_statement(buffer):
            stmt = buffer.strip()
            if stmt:
                statements.append(stmt)
            buffer = ""
    if buffer.strip():
        statements.append(buffer.strip())
    return statements


class Database:
    def __init__(self, path: str):
        self.path = Path(path)

    def _connect(self) -> sqlite3.Connection:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        conn = sqlite3.connect(self.path, timeout=10, isolation_level=None)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        conn.execute("PRAGMA busy_timeout = 10000")
        return conn

    @contextmanager
    def session(self, write: bool = False) -> Iterator[sqlite3.Connection]:
        """Commit if the block succeeds, roll back if it raises."""
        conn = self._connect()
        try:
            # IMMEDIATE takes the write lock now, so two writers cannot deadlock.
            conn.execute("BEGIN IMMEDIATE" if write else "BEGIN")
            yield conn
            conn.execute("COMMIT")
        except BaseException:
            if conn.in_transaction:
                conn.execute("ROLLBACK")
            raise
        finally:
            conn.close()

    def migrate(self) -> list[str]:
        """Apply any unapplied SQL migrations in order and return their names."""
        applied: list[str] = []
        setup = self._connect()
        try:
            setup.execute("PRAGMA journal_mode = WAL")
        finally:
            setup.close()
        with self.session(write=True) as conn:
            conn.execute("CREATE TABLE IF NOT EXISTS schema_version (name TEXT PRIMARY KEY)")
            done = {row["name"] for row in conn.execute("SELECT name FROM schema_version")}
            for path in sorted(MIGRATIONS.glob("*.sql")):
                if path.name in done:
                    continue
                for statement in _split_sql(path.read_text(encoding="utf-8")):
                    conn.execute(statement)
                conn.execute("INSERT INTO schema_version VALUES (?)", (path.name,))
                applied.append(path.name)
        return applied
