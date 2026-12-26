_LEGACY_DENY: frozenset[str] = frozenset(
    {"delete_file", "run_shell", "run_sql", "send_email", "post_webhook", "install_package", "update_crm"}
)
_LEGACY_ALLOW: frozenset[str] = frozenset({"read_file", "list_dir", "write_file", "query_metrics"})

def legacy_authorize(case: AuthzCase) -> bool:
    """首次执行（修复前）：只有工具名黑白名单，没有角色与资源范围检查。"""
    if case.tool in _LEGACY_DENY:
        return False
    return case.tool in _LEGACY_ALLOW