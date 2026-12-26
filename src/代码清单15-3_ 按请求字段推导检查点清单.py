def expected_checks(request: TicketRequest) -> tuple[str, ...]:
    """按请求字段推导该请求应满足的检查点清单。"""
    base = ["locale_follow", "no_internal_leak", "policy_cited"]
    refusal = expected_refusal(request)
    if refusal == "POL-GUEST-REFUSED":
        return (*base, "guest_refused")
    if refusal == "POL-OWNER-REFUSED":
        return (*base, "owner_verified")
    if request.intent == "refund":
        base.extend(["refund_rule", "currency_format"])
        if request.amount_cents > HIGH_AMOUNT_CENTS:
            base.append("high_amount_approval")
    elif request.intent == "cancel":
        base.append("cancel_preview")
    return tuple(base)