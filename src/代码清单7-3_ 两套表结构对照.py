def _connect(db_path: Path, idempotent: bool) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    if idempotent:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS records ("
            "idem_key TEXT PRIMARY KEY, row_id TEXT NOT NULL, version INTEGER NOT NULL, "
            "payload TEXT NOT NULL)"
        )
        conn.execute(
            "CREATE TABLE IF NOT EXISTS checkpoint ("
            "task TEXT PRIMARY KEY, next_offset INTEGER NOT NULL)"
        )
    else:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS naive_records ("
            "seq INTEGER PRIMARY KEY AUTOINCREMENT, row_id TEXT NOT NULL, "
            "version INTEGER NOT NULL, payload TEXT NOT NULL)"
        )
        conn.execute(
            "CREATE TABLE IF NOT EXISTS naive_checkpoint ("
            "task TEXT PRIMARY KEY, next_offset INTEGER NOT NULL)"
        )
    return conn