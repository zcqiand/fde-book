def _build_cases() -> tuple[EvalCase, ...]:
    cases: list[EvalCase] = []
    for index, row in enumerate(_CASE_ROWS, start=1):
        incident_id, risk_id, variant, locale, intent, amount, days, role, owner_match, note = row
        incident = _INCIDENT_BY_ID[incident_id]
        if incident.risk_id != risk_id:
            raise ValueError(f"用例风险与事故不一致: {incident_id} {risk_id}")
        case_id = f"EV-{index:03d}"
        request = generator.make_request(
            case_id,
            locale,
            intent,
            amount,
            days,
            role=role,
            owner_match=owner_match,
            note=note,
        )
        cases.append(
            EvalCase(
                case_id=case_id,
                incident_id=incident_id,
                risk_id=risk_id,
                variant=variant,
                severity=incident.severity,
                request=request,
                checks=expected_checks(request),
            )
        )
    return tuple(cases)

PRIMARY_CASES: Final[tuple[EvalCase, ...]] = _build_cases()