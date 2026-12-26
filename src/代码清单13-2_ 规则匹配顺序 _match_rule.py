def _match_rule(action: WorkAction) -> ApprovalRule | None:
    for rule in APPROVAL_POLICY:
        if rule.risk_levels and action.risk_level not in rule.risk_levels:
            continue
        if rule.tools and action.tool not in rule.tools:
            continue
        if action.amount < rule.min_amount:
            continue
        return rule
    return None