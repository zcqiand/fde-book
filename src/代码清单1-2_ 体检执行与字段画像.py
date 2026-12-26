# @impl M01.F01.I02
def run_checks(rows: Sequence[dict[str, str]]) -> list[CheckResult]:
    """逐项执行 24 项体检并返回异常计数。"""
    predicates = _check_predicates()
    return [
        CheckResult(
            check_id=check.check_id,
            name=check.name,
            dimension=check.dimension,
            sampling_method=check.sampling_method,
            anomaly_count=predicates[check.check_id](rows),
            rows_evaluated=len(rows),
        )
        for check in CHECKS
    ]


def field_profiles(rows: Sequence[dict[str, str]]) -> list[dict[str, object]]:
    """用 pandas 生成字段画像：非空数、空值数、去重值数、高频样例值。"""
    frame = tabular.rows_frame(rows, synthetic.FIELDS)
    row_count = int(frame.shape[0])
    profiles: list[dict[str, object]] = []
    for name in synthetic.FIELDS:
        series = frame[name]
        non_null_series = series[series != ""]
        counts = non_null_series.value_counts()
        items = [(str(value), int(count)) for value, count in counts.items()]
        top_values = sorted(items, key=lambda kv: (-kv[1], kv[0]))[:3]
        non_null = int(non_null_series.shape[0])
        profiles.append(
            {
                "field": name,
                "row_count": row_count,
                "non_null": non_null,
                "null_count": row_count - non_null,
                "distinct": int(counts.shape[0]),
                "top_values": [value for value, _ in top_values],
            }
        )
    return profiles