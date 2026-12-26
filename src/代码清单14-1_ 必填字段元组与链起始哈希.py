TASK_ID = "task-2026-001"
GENESIS_HASH = "0" * 64
REQUIRED_FIELDS: tuple[str, ...] = (
    "seq",
    "ts",
    "task_id",
    "actor",
    "action",
    "tool",
    "target",
    "decision",
    "input_digest",
    "prev_hash",
    "hash",
)