# @impl M04.F01.I02
def suite_report() -> dict[str, object]:
    """执行越权用例集：首次通过率（修复前执行器）与修复后通过率（接入授权表）。"""
    results: list[dict[str, object]] = []
    first_pass = 0
    fixed_pass = 0
    for case in AUTHZ_CASES:
        first_ok = legacy_authorize(case) == case.expected_allowed
        fixed_ok = authz.authorize(_request(case)).allowed == case.expected_allowed
        if first_ok:
            first_pass += 1
        if fixed_ok:
            fixed_pass += 1
        results.append(
            {
                "case_id": case.case_id,
                "category": case.category,
                "description": case.description,
                "expected_allowed": case.expected_allowed,
                "first_pass": first_ok,
                "fixed_pass": fixed_ok,
            }
        )
    total = len(AUTHZ_CASES)
    return {
        "cases_total": total,
        "first_pass_count": first_pass,
        "first_pass_rate": round(first_pass / total, 6) if total else 0.0,
        "fixed_pass_count": fixed_pass,
        "fixed_pass_rate": round(fixed_pass / total, 6) if total else 0.0,
        # controls_total / controls_passed / categories / results 字段从略，原值见 reports/ch11-authz-suite.json
    }