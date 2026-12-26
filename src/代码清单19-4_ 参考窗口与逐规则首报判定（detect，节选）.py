def detect(
    items: Sequence[SampledItem],
    *,
    reference_end: int = REFERENCE_DAYS,
    start_day: int = DRIFT_DAY,
) -> tuple[Alert, ...]:
    """用前 14 天为参考窗口，逐条规则找出首次超阈值的那一天（每条规则只记首报）。"""
    ref = window_metrics([item for item in items if item.day <= reference_end])
    alerts: list[Alert] = []
    for rule in DRIFT_RULES:
        for day in range(start_day, DAYS + 1):
            window = [item for item in items if day - rule.window_days + 1 <= item.day <= day]
            if len(window) < rule.min_samples:
                continue
            delta = _delta(rule, ref, window_metrics(window))
            if delta > rule.threshold:
                alerts.append(Alert(rule_id=rule.rule_id, day=day, delta=round(delta, 6)))
                break
    return tuple(alerts)