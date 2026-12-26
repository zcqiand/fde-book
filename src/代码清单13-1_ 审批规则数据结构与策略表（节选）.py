@dataclass(frozen=True)
class ApprovalRule:
    rule_id: str
    name: str
    trigger_condition: str
    risk_levels: tuple[str, ...]
    tools: tuple[str, ...]
    min_amount: int
    timeout_seconds: int
    fallback_approver: str
    on_timeout: str
    requires_human: bool
    simulated_latency_ms: int

# @impl M06.F01.I01
APPROVAL_POLICY: tuple[ApprovalRule, ...] = (
    ApprovalRule(
        "AP-01",
        "高风险动作审批",
        "风险等级=high（外部副作用或不可逆动作）",
        ("high",),
        (),
        0,
        300,
        "owner_backup",
        "deny",
        True,
        180000,
    ),
    ApprovalRule(
        "AP-02",
        "大额变更二次审批",
        "风险等级∈{medium,high} 且工具∈{update_crm,refund,transfer_funds} 且金额>=1000",
        ("medium", "high"),
        ("update_crm", "refund", "transfer_funds"),
        1000,
        600,
        "finance_lead",
        "deny",
        True,
        240000,
    ),
    # AP-03、AP-04 两条同构，全表见表 13-1
    ApprovalRule(
        "AP-05",
        "超时兜底升级",
        "高风险执行类工具审批超时后升级到值班负责人",
        ("high",),
        ("run_shell", "install_package"),
        0,
        900,
        "duty_manager",
        "deny",
        True,
        300000,
    ),
    ApprovalRule(
        "AP-06",
        "低风险自动放行",
        "风险等级=low 且工具∈{read_file,list_dir,query_metrics,write_file}",
        ("low",),
        ("read_file", "list_dir", "query_metrics", "write_file"),
        0,
        30,
        "ops_lead",
        "deny",
        False,
        0,
    ),
)