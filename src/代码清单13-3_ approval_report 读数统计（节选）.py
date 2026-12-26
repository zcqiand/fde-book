# @impl M06.F01.I02
def approval_report() -> dict[str, object]:
    """模拟审批闸引入前后：误操作数、模拟时延、拦截与超时兜底。"""
    actions = build_workload()
    misoperations_before = sum(1 for action in actions if action.harmful)
    total_latency_before = ACTIONS_TOTAL * BASE_LATENCY_MS

    misoperations_after = 0
    total_latency_after = 0
    gated = 0
    approved = 0
    denied = 0
    timed_out = 0
    details: list[dict[str, object]] = []
    for action in actions:
        rule = _match_rule(action)
        total_latency_after += BASE_LATENCY_MS
        if rule is None or not rule.requires_human:
            executed = True
            decision = "auto"
            rule_id = rule.rule_id if rule is not None else "NONE"
        else:
            gated += 1
            total_latency_after += rule.simulated_latency_ms
            rule_id = rule.rule_id
            if gated % 9 == 5:
                timed_out += 1
                decision = "timeout_deny"
                executed = False
            elif action.harmful:
                denied += 1
                decision = "denied"
                executed = False
            else:
                approved += 1
                decision = "approved"
                executed = True
        if executed and action.harmful:
            misoperations_after += 1
        details.append(
            {
                "action_id": action.action_id,
                "tool": action.tool,
                "risk_level": action.risk_level,
                "amount": action.amount,
                "harmful": action.harmful,
                "rule_id": rule_id,
                "decision": decision,
                "executed": executed,
            }
        )
    return {
        "actions_total": ACTIONS_TOTAL,
        "seed": SEED,
        "base_latency_ms": BASE_LATENCY_MS,
        "misoperations_before": misoperations_before,
        "misoperations_after": misoperations_after,
        "misoperations_avoided": misoperations_before - misoperations_after,
        "gated_actions": gated,
        "approved": approved,
        "denied": denied,
        "timed_out": timed_out,
        "latency_ms_before": float(BASE_LATENCY_MS),
        "latency_ms_after": round(total_latency_after / ACTIONS_TOTAL, 2),
        "total_latency_ms_before": total_latency_before,
        "total_latency_ms_after": total_latency_after,
        "rules_count": len(APPROVAL_POLICY),
        # policy 与 actions 明细字段从略，headline 见代码清单 13-4
    }