# @impl M06.F01.I04
def precision_report(rows: Sequence[dict[str, str]]) -> dict[str, object]:
    """汇总 12 类陷阱用例、时区错位条数与金额对账差额（修复前后）。"""
    case_results = [
        {
            "case_id": case.case_id,
            "category": case.category,
            "description": case.description,
            "passed": _case_passed(case),
        }
        for case in TRAP_CASES
    ]
    encoding_cases = [r for r in case_results if r["category"] == "encoding"]
    encoding_fixed = sum(1 for r in encoding_cases if r["passed"])

    tz_data = _timezone_dataset(rows)
    misaligned_before = sum(1 for raw, canonical in tz_data if _broken_timestamp(raw) != canonical)
    misaligned_after = sum(1 for raw, canonical in tz_data if normalize_timestamp(raw) != canonical)

    amounts = [row["amount"] for row in rows]
    expected = sum((Decimal(a) for a in amounts), Decimal("0"))
    float_total = 0.0
    for amount in amounts:
        float_total += float(amount)
    diff_before = abs(Decimal(str(float_total)) - expected)
    decimal_total = Decimal("0")
    for amount in amounts:
        decimal_total += Decimal(amount)
    diff_after = abs(decimal_total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) - expected)

    return {
        "trap_case_count": len(TRAP_CASES),
        "trap_case_passed": sum(1 for r in case_results if r["passed"]),
        "trap_cases": case_results,
        "encoding_total": len(encoding_cases),
        "encoding_fixed": encoding_fixed,
        "timezone_total": len(tz_data),
        "timezone_misalignment_before": misaligned_before,
        "timezone_misalignment_after": misaligned_after,
        "money_rows": len(amounts),
        "money_expected_total": f"{expected:.2f}",
        "money_diff_before": f"{diff_before:.12f}",
        "money_diff_after": f"{diff_after:.2f}",
    }