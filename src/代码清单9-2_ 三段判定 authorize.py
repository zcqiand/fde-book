def _normalize_resource(resource: str) -> str:
    return resource.strip().replace("\\", "/")

def _has_traversal(path: str) -> bool:
    parts = [part for part in path.split("/") if part]
    return ".." in parts

# @impl M02.F01.I02
def authorize(request: ActionRequest) -> AuthzDecision:
    """授权判定：显式拒绝优先 -> 允许规则 -> 默认拒绝。"""
    resource = _normalize_resource(request.resource)
    if _has_traversal(resource):
        return AuthzDecision(False, "PATH-GUARD", "资源路径含 .. 越界片段")
    matched: list[AuthzRule] = []
    for rule in AUTHZ_TABLE:
        role_ok = rule.role == "*" or rule.role == request.role
        tool_ok = rule.tool == "*" or rule.tool == request.tool
        action_ok = rule.action == "*" or rule.action == request.action
        resource_ok = fnmatch.fnmatch(resource, rule.resource_pattern)
        if role_ok and tool_ok and action_ok and resource_ok:
            matched.append(rule)
    for rule in matched:
        if rule.effect == "deny":
            return AuthzDecision(False, rule.rule_id, rule.reason)
    if matched:
        rule = matched[0]
        return AuthzDecision(True, rule.rule_id, rule.reason)
    return AuthzDecision(False, "DEFAULT-DENY", "默认拒绝：无匹配授权规则")