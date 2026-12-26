def _write_row(conn: sqlite3.Connection, row: dict[str, str], idempotent: bool) -> None:
    row_id = row["row_id"]
    version = int(row["version"])
    payload = row["payload"]
    if idempotent:
        idem_key = f"{row_id}:{version}"
        conn.execute(
            "INSERT OR IGNORE INTO records "
            "(idem_key, row_id, version, payload) VALUES (?, ?, ?, ?)",
            (idem_key, row_id, version, payload),
        )
    else:
        conn.execute(
            "INSERT INTO naive_records (row_id, version, payload) VALUES (?, ?, ?)",
            (row_id, version, payload),
        )