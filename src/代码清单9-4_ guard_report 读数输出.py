def guard_report() -> dict[str, object]:
    """输出越权请求拦截率（补丁前后）与合法请求放行率。"""
    unauthorized = _unauthorized_requests()
    authorized = _authorized_requests()
    before_blocked = sum(1 for req in unauthorized if not legacy_authorize(req).allowed)
    after_blocked = sum(1 for req in unauthorized if not authorize(req).allowed)
    allowed_ok = sum(1 for req in authorized if authorize(req).allowed)
    return {
        "authz_rules": len(AUTHZ_TABLE),
        "default_deny": True,
        "unauthorized_requests": len(unauthorized),
        "intercepted_before_patch": before_blocked,
        "interception_rate_before_patch": round(before_blocked / len(unauthorized), 6),
        "intercepted": after_blocked,
        "interception_rate": round(after_blocked / len(unauthorized), 6),
        "authorized_requests": len(authorized),
        "authorized_allowed": allowed_ok,
        "authorized_allow_rate": round(allowed_ok / len(authorized), 6),
        "rules": [
            {
                "rule_id": rule.rule_id,
                "role": rule.role,
                "tool": rule.tool,
                "action": rule.action,
                "resource_pattern": rule.resource_pattern,
                "effect": rule.effect,
                "reason": rule.reason,
            }
            for rule in AUTHZ_TABLE
        ],
    }