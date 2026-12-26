# 编者注：postmortem_report 定义处带 @impl M04.F01.I02 实现锚点，此处节选读数聚合段
    executed: list[dict[str, object]] = []
    for case in REGRESSION_CASES:
        executed.append(
            {
                "case_id": case.case_id,
                "action_item_id": case.action_item_id,
                "title": case.title,
                "passed": bool(case.check()),
            }
        )
    passed = sum(1 for row in executed if row["passed"] is True)
    testable = [item for item in ACTION_ITEMS if item["type"] == "test"]
    converted = [item for item in testable if item["linked_case_id"] is not None]
    return {
        # 编者注：返回 dict 另含模板与样例等键、action_items 块另含 items 明细键，与本节读数无关，此处从略
        "action_items": {
            "total": len(ACTION_ITEMS),
            "converted_to_cases": len(converted),
            "process_items": len(ACTION_ITEMS) - len(testable),
            "conversion_rate": round(len(converted) / len(ACTION_ITEMS), 6),
            "testable_items": len(testable),
            "testable_conversion_rate": round(len(converted) / len(testable), 6),
        },
        "regression_cases": {
            "total": len(REGRESSION_CASES),
            "passed": passed,
            "pass_rate": round(passed / len(REGRESSION_CASES), 6),
            "cases": executed,
        },
    }