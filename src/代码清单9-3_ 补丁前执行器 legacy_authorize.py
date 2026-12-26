def legacy_authorize(request: ActionRequest) -> AuthzDecision:
    """补丁前执行器：完全没有授权检查，任意请求放行。"""
    return AuthzDecision(True, "NO-AUTHZ", f"补丁前执行器未接入授权表：放行 {request.request_id}")