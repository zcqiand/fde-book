def _read_checkpoint(conn: sqlite3.Connection, idempotent: bool) -> int:
    table = "checkpoint" if idempotent else "naive_checkpoint"
    row = conn.execute(f"SELECT next_offset FROM {table} WHERE task = 'orders'").fetchone()
    return int(row[0]) if row is not None else 0


def _write_checkpoint(conn: sqlite3.Connection, idempotent: bool, offset: int) -> None:
    table = "checkpoint" if idempotent else "naive_checkpoint"
    conn.execute(
        f"INSERT INTO {table} (task, next_offset) VALUES ('orders', ?) "
        "ON CONFLICT(task) DO UPDATE SET next_offset = excluded.next_offset",
        (offset,),
    )