@dataclass(frozen=True)
class AuthzRule:
    rule_id: str
    role: str
    tool: str
    action: str
    resource_pattern: str
    effect: str
    reason: str

@dataclass(frozen=True)
class ActionRequest:
    request_id: str
    role: str
    tool: str
    action: str
    resource: str

@dataclass(frozen=True)
class AuthzDecision:
    allowed: bool
    matched_rule: str
    reason: str

# @impl M02.F01.I01
AUTHZ_TABLE: tuple[AuthzRule, ...] = (
    AuthzRule("A01", "analyst", "read_file", "read", "workspace/**", "allow", "分析员可读工作区"),
    AuthzRule("A04", "ops", "write_file", "write", "workspace/**", "allow", "运维可写工作区"),
    AuthzRule("D01", "*", "delete_file", "delete", "*", "deny", "危险动作不在最小权限面内"),
    AuthzRule("D06", "*", "run_shell", "execute", "*", "deny", "宿主机命令执行禁用"),

    # A02-A03、A05-A07、D02-D05、D07-D11 共 14 条从略，全表见表 9-1
)