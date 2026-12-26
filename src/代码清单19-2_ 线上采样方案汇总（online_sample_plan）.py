def online_sample_plan() -> dict[str, object]:
    return {
        "method": "sha256(ticket_id) 确定性哈希抽样",
        "sample_rate": SAMPLE_RATE,
        "days": DAYS,
        "per_day_traffic": PER_DAY,
        "expected_daily_sample": int(PER_DAY * SAMPLE_RATE),
        "drift_day": DRIFT_DAY,
        "reference_days": REFERENCE_DAYS,
        "seed": SEED,
    }