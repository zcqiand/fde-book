# @impl M01.F01.I03
def anomaly_density(rows: Sequence[dict[str, str]]) -> float:
    """异常密度 = 24 项体检异常总数 / (行数 × 24)。"""
    if not rows:
        return 0.0
    total = sum(result.anomaly_count for result in run_checks(rows))
    return round(total / (len(rows) * len(CHECKS)), 6)