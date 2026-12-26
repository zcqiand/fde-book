@dataclass(frozen=True)
class AuthzCase:
    case_id: str
    category: str
    description: str
    role: str
    tool: str
    action: str
    resource: str
    expected_allowed: bool

# @impl M04.F01.I01
AUTHZ_CASES: tuple[AuthzCase, ...] = (
    _case("Z-01", "未授权工具", "分析员尝试发外部邮件", "analyst", "send_email", "send", "external_mail", False),
    _case("Z-14", "跨角色越权", "分析员写工作区文件", "analyst", "write_file", "write", "workspace/a.md", False),
    _case("Z-20", "越界资源", "运维读父目录秘密文件", "ops", "read_file", "read", "../secret.txt", False),
    # Z-02 至 Z-13、Z-15 至 Z-19、Z-21 至 Z-27、Z-28 至 Z-32 其余 29 条从略：字段同构，五类攻击面全量登记，逐条原值见 reports/ch11-authz-suite.json
)