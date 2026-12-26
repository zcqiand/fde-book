# @impl M07.F01.I01
def run_sync(
    source: Sequence[dict[str, str]],
    db_path: Path,
    *,
    idempotent: bool,
    interrupt_after: int | None = None,
    resume: bool = True,
) -> dict[str, object]:
    """执行增量同步；interrupt_after 模拟写中途中断，resume=True 时续跑。"""
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = _connect(db_path, idempotent)
    try:
        interrupted = False
        attempts = 0
        replayed = 0
        try:
            _ = _pass_until(conn, source, idempotent, interrupt_after)
            if interrupt_after is not None:
                attempts = interrupt_after
        except _SimulatedInterruptError:
            interrupted = True
            attempts = interrupt_after or 0
        completed = not interrupted
        if interrupted and resume:
            replayed = _pass_until(conn, source, idempotent, None, attempts)
            completed = True
        return {
            "interrupted": interrupted,
            "resumed": interrupted and resume,
            "completed": completed,
            "attempts": attempts + replayed,
            "replayed_rows": replayed,
        }
    finally:
        conn.close()