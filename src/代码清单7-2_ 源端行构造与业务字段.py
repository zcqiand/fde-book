def build_source_rows(
    count: int = SOURCE_ROWS, seed: int = synthetic.SEED + 7
) -> list[dict[str, str]]:
    rng = random.Random(seed)
    rows: list[dict[str, str]] = []
    for index in range(count):
        version = 1 + (index * 7) % 5
        payload_sum = rng.randrange(1000, 9999)
        rows.append(
            {
                "row_id": f"ROW-{index:04d}",
                "version": str(version),
                "payload": f"payload-{index:04d}-v{version}-{payload_sum}",
            }
        )
    return rows