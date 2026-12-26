def drift_report() -> dict[str, object]:
    """生成 ch19 读数：5 个漂移场景的告警时延/漏报 + 无漂移对照误报。"""
    scenarios_out: list[dict[str, object]] = []
    latencies: list[int] = []
    detected_count = 0
    for scenario in DRIFT_SCENARIOS:
        items = simulate(scenario)
        alerts = detect(items)
        first_day = min((alert.day for alert in alerts), default=None)
        latency = first_day - scenario.injected_day if first_day is not None else None
        detected = latency is not None and latency >= 0
        expected_fired = any(alert.rule_id == scenario.expected_rule for alert in alerts)
        if detected and latency is not None:
            detected_count += 1
            latencies.append(latency)
        # ……（逐场景仿真与告警判定省略，全文见仓）

    control_items = simulate(CONTROL_SCENARIO)
    control_alerts = detect(control_items, start_day=CONTROL_START_DAY)
    monitored_windows = (DAYS - CONTROL_START_DAY + 1) * len(DRIFT_RULES)

    scenarios_total = len(DRIFT_SCENARIOS)
    missed_count = scenarios_total - detected_count
    return {
        "chapter": "ch19",
        "title": "线上抽样与漂移",
        "synthetic_data": True,
        "seed": SEED,
        "sampling_plan": online_sample_plan(),
        "drift_rules": [
            {
                "rule_id": rule.rule_id,
                "metric": rule.metric,
                "label": rule.label,
                "threshold": rule.threshold,
                "window_days": rule.window_days,
                "min_samples": rule.min_samples,
            }
            for rule in DRIFT_RULES
        ],
        "scenarios": scenarios_out,
        "detection": {
            "scenarios": scenarios_total,
            "detected": detected_count,
            "missed": missed_count,
            "detection_rate": round(detected_count / scenarios_total, 6),
            "miss_rate": round(missed_count / scenarios_total, 6),
            "mean_latency_days": round(sum(latencies) / len(latencies), 6) if latencies else None,
            "max_latency_days": max(latencies) if latencies else None,
        },
        "control": {
            "days": DAYS,
            "monitored_from_day": CONTROL_START_DAY,
            "monitored_windows": monitored_windows,
            "alerts": len(control_alerts),
            "false_alarm_rate": round(len(control_alerts) / monitored_windows, 6),
        },
    }