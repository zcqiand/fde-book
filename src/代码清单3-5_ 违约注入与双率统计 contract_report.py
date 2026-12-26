def contract_report(rows: Sequence[dict[str, str]]) -> dict[str, object]:
    """注入违约并统计报警触发率与误报率。"""
    contract = build_contract()
    base = dict(rows[0]) if rows else {}
    false_alarms = sum(1 for row in rows if validate_row(row, contract))
    scenarios: list[dict[str, object]] = []
    triggered = 0
    injected = 0
    for field_name, bad_value in _violation_scenarios():
        injected += 1
        mutated = dict(base)
        if field_name in ("created_at", "updated_at"):
            pass
        mutated[field_name] = bad_value
        violations = validate_row(mutated, contract)
        hit = len(violations) > 0
        if hit:
            triggered += 1
        scenarios.append(
            {
                "field": field_name,
                "injected": bad_value,
                "detected": hit,
                "codes": sorted({v.code for v in violations}),
            }
        )
    return {
        "contract_version": contract.version,
        "contract_fields": len(contract.fields),
        "evolution_policies": sorted({field.evolution for field in contract.fields}),
        "violations_injected": injected,
        "alerts_triggered": triggered,
        "alert_trigger_rate": round(triggered / injected, 6) if injected else 0.0,
        "false_alarm_rows": false_alarms,
        "false_alarm_rate": round(false_alarms / len(rows), 6) if rows else 0.0,
        "scenarios": scenarios,
    }