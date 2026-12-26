# 编者注：runbook.py 的 runbook_report 定义处带 @impl M05.F01.I02 实现锚点；上行起为 _run_owner_drill 单场演练判定段
        detected: bool = (not broken.healthy) and spec.expected_signal in broken.failed_checks
        handled = proficiency >= difficulty
        if handled:
            spec.recover(ws)
        after = workspace.GatewayService(ws).health()
        passed = detected and handled and after.healthy
        return {
            "drill_id": str(drill["drill_id"]),
            "fault_id": fault_id,
            "layer": layer,
            "difficulty": difficulty,
            "detected": detected,
            "actioned": handled,
            "recovered": after.healthy,
            "passed": passed,
        }
    # 编者注：owner 循环内的登记行，考试门与演练门合成为独立通过判定
                "independent_pass": exam_passed and drills_passed == len(HANDOVER_DRILLS),
    # 编者注：report 返回 dict 的 summary 块聚合段，三项通过率同源计算
    independent = sum(1 for row in owners_out if row["independent_pass"] is True)
    exam_passed_count = sum(1 for row in owners_out if row["exam_passed"] is True)
    drills_total = len(OWNER_PROFILES) * len(HANDOVER_DRILLS)
    drills_passed_total = 0
    for row in owners_out:
        value = row["drills_passed"]
        if isinstance(value, int):
            drills_passed_total += value
    return {
        # 编者注：返回 dict 另含 runbook、exam、owners 等键，与本节读数无关，此处从略
        "summary": {
            "owners": len(owners_out),
            "independent_pass": independent,
            "independent_pass_rate": round(independent / len(owners_out), 6),
            "exam_pass": exam_passed_count,
            "exam_pass_rate": round(exam_passed_count / len(owners_out), 6),
            "drills_total": drills_total,
            "drills_passed": drills_passed_total,
            "drill_pass_rate": round(drills_passed_total / drills_total, 6),
        },
    }