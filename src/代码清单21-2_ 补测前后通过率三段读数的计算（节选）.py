def _cases_for(case_pool: tuple[EvalCase, ...], risk_id: str) -> list[str]:
    return [case.case_id for case in case_pool if case.risk_id == risk_id]

def coverage_matrix() -> list[dict[str, object]]:
    """风险 × 用例覆盖矩阵（补测前仅首版 24 条，补测后追加 8 条）。"""
    rows: list[dict[str, object]] = []
    for risk in RISKS:
        before_ids = _cases_for(PRIMARY_CASES, risk.risk_id)
        after_ids = before_ids + _cases_for(SUPPLEMENT_CASES, risk.risk_id)
        rows.append(
            {
                "risk_id": risk.risk_id,
                "title": risk.title,
                "severity": risk.severity,
                "risk_score": risk.risk_score,
                "covered_before": bool(before_ids),
                "covered_after": bool(after_ids),
                "case_ids_before": before_ids,
                "case_ids_after": after_ids,
            }
        )
    return rows

# 编者注：三段读数走同一条评估链与同一个取整口径，报告才可复现、可对账
def _pass_rate(assistant: Assistant, cases: tuple[EvalCase, ...]) -> float:
    if not cases:
        raise ValueError("用例集为空")
    passed = sum(
        1 for case in cases if evaluate(case.request, assistant.respond(case.request)).passed
    )
    return round(passed / len(cases), 6)

# @impl M07.F01.I02
def coverage_report() -> dict[str, object]:
    """生成 ch21 读数：覆盖率、缺口清单与补测前后通过率变化。"""
    matrix = coverage_matrix()
    total = len(matrix)
    covered_before = sum(1 for row in matrix if row["covered_before"] is True)
    covered_after = sum(1 for row in matrix if row["covered_after"] is True)
    gaps_before = [risk.risk_id for risk in RISKS if not _cases_for(PRIMARY_CASES, risk.risk_id)]
    supplement_risks = {case.risk_id for case in SUPPLEMENT_CASES}
    closed_gaps = sorted(risk_id for risk_id in gaps_before if risk_id in supplement_risks)

    total_score = sum(risk.risk_score for risk in RISKS)
    covered_score_before = sum(
        risk.risk_score for risk in RISKS if _cases_for(PRIMARY_CASES, risk.risk_id)
    )
    covered_score_after = sum(
        risk.risk_score
        for risk in RISKS
        if _cases_for(PRIMARY_CASES, risk.risk_id) or _cases_for(SUPPLEMENT_CASES, risk.risk_id)
    )

    all_cases = (*PRIMARY_CASES, *SUPPLEMENT_CASES)
    v1 = Assistant(V1_DEFECTS)
    v2 = Assistant(V2_DEFECTS)
    before_supplement = _pass_rate(v1, PRIMARY_CASES)
    after_supplement = _pass_rate(v1, all_cases)
    after_fix = _pass_rate(v2, all_cases)

    # 编者注：补测 8 条逐条回放 V1，失败即暴露对应缺口风险的具体检查项
    exposed: list[dict[str, object]] = []
    for case in SUPPLEMENT_CASES:
        ev = evaluate(case.request, v1.respond(case.request))
        if not ev.passed:
            exposed.append(
                {
                    "case_id": case.case_id,
                    "risk_id": case.risk_id,
                    "failed_checks": list(ev.failed),
                }
            )

    return {
        "chapter": "ch21",
        "title": "覆盖度验收",
        "synthetic_data": True,
        "seed": SEED,
        "risks_total": total,
        "coverage": {
            "before": {
                "covered": covered_before,
                "rate": round(covered_before / total, 6),
                "weighted_rate": round(covered_score_before / total_score, 6),
            },
            "after": {
                "covered": covered_after,
                "rate": round(covered_after / total, 6),
                "weighted_rate": round(covered_score_after / total_score, 6),
            },
        },
        "gaps_before": gaps_before,
        "gap_details": [
            {
                "risk_id": risk.risk_id,
                "title": risk.title,
                "severity": risk.severity,
                "risk_score": risk.risk_score,
            }
            for risk in RISKS
            if risk.risk_id in set(gaps_before)
        ],
        "supplement": {
            "cases": len(SUPPLEMENT_CASES),
            "case_ids": [case.case_id for case in SUPPLEMENT_CASES],
            "closed_gaps": closed_gaps,
        },
        "matrix": matrix,
        "pass_rate": {
            "before_supplement": before_supplement,
            "after_supplement": after_supplement,
            "after_fix": after_fix,
            "delta_supplement": round(after_supplement - before_supplement, 6),
            "exposed_failures": exposed,
        },
    }