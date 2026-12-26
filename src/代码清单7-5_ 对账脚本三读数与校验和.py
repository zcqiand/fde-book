# @impl M07.F01.I02
def reconcile(source: Sequence[dict[str, str]], db_path: Path) -> dict[str, object]:
    """对账脚本：丢行数、重行数、校验和比对。"""
    target = _target_rows(db_path)
    by_row: dict[str, list[tuple[int, str]]] = {}
    for row_id, version, payload in target:
        by_row.setdefault(row_id, []).append((version, payload))

    lost = 0
    source_digest = hashlib.sha256()
    target_digest = hashlib.sha256()
    for row in sorted(source, key=lambda r: r["row_id"]):
        row_id = row["row_id"]
        expected_version = int(row["version"])
        source_digest.update(f"{row_id}:{expected_version}:{row['payload']}\n".encode())
        versions = by_row.get(row_id, [])
        if not versions:
            lost += 1
            continue
        latest_version = max(v for v, _ in versions)
        if latest_version < expected_version:
            lost += 1
        latest = next((p for v, p in versions if v == latest_version), "")
        target_digest.update(f"{row_id}:{latest_version}:{latest}\n".encode())

    duplicated = len(target) - len(by_row)
    return {
        "expected_rows": len(source),
        "target_rows": len(target),
        "target_distinct_rows": len(by_row),
        "lost_rows": lost,
        "duplicated_rows": duplicated,
        "checksum_match": source_digest.hexdigest() == target_digest.hexdigest(),
        "source_checksum": source_digest.hexdigest()[:16],
        "target_checksum": target_digest.hexdigest()[:16],
    }