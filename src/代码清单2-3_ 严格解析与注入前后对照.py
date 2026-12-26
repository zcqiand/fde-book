# @impl M02.F01.I02
def parse_csv_strict(csv_text: str) -> ParseOutcome:
    """严格解析：表头必须逐列一致、每行必须通过字段契约校验。"""
    all_rows = _split_lines(csv_text)
    if not all_rows:
        return ParseOutcome([], 0, 0, "empty")
    header, data = all_rows[0], all_rows[1:]

    if csv_text.startswith("\ufeff"):
        total = len(data)
        return ParseOutcome([], total, total, "bom")
    if header != list(synthetic.FIELDS):
        total = len(data)
        return ParseOutcome([], total, total, "header_mismatch")

    records: list[dict[str, str]] = []
    failed = 0
    for row in data:
        if len(row) != len(synthetic.FIELDS):
            failed += 1
            continue
        record = dict(zip(synthetic.FIELDS, row, strict=True))
        if _row_schema_valid(record):
            records.append(record)
        else:
            failed += 1
    return ParseOutcome(records, failed, len(data), None)


def injection_report(rows: Sequence[dict[str, str]]) -> dict[str, object]:
    """注入 12 类异常并输出注入前后解析失败率对照。"""
    clean_csv = to_csv(rows)
    before = parse_csv_strict(clean_csv)
    before_rate = round(before.failed_rows / before.total_rows, 6) if before.total_rows else 0.0
    per_kind: list[dict[str, object]] = []
    injected_failed = 0
    injected_total = 0
    for kind in ANOMALY_KINDS:
        broken = inject_csv(clean_csv, kind)
        outcome = parse_csv_strict(broken)
        injected_failed += outcome.failed_rows
        injected_total += outcome.total_rows
        per_kind.append(
            {
                "kind": kind,
                "row_level": kind in _ROW_LEVEL_KINDS,
                "total_rows": outcome.total_rows,
                "failed_rows": outcome.failed_rows,
                "parse_failure_rate": (
                    round(outcome.failed_rows / outcome.total_rows, 6)
                    if outcome.total_rows
                    else 0.0
                ),
                "file_error": outcome.file_error,
            }
        )
    return {
        "clean_rows": len(rows),
        "kind_count": len(ANOMALY_KINDS),
        "parse_failure_rate_before": before_rate,
        "parse_failure_rate_after": (
            round(injected_failed / injected_total, 6) if injected_total else 0.0
        ),
        "per_kind": per_kind,
    }