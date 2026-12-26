# 编者注：本文件 docstring 带 @impl M04.F01.I01 实现锚点，清单摘录节选自同文件；注入函数与健康检查口径沿用第 22 章
@dataclass(frozen=True)
class RegressionCase:
    case_id: str
    action_item_id: str
    title: str
    check: Callable[[], bool]

def _check_rt01() -> bool:
    with tempfile.TemporaryDirectory() as tmp:
        ws = Path(tmp) / "ws"
        workspace.init_workspace(ws)
        faults.inject_flag_misconfig(ws)
        report = workspace.GatewayService(ws).health()
        return (not report.healthy) and "config_valid" in report.failed_checks

def _check_rt04() -> bool:
    with tempfile.TemporaryDirectory() as tmp:
        ws = Path(tmp) / "ws"
        workspace.init_workspace(ws)
        path = ws / workspace.CONFIG_REL
        cfg: object = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(cfg, dict):
            return False
        breaker = cfg.get("breaker")
        if not isinstance(breaker, dict):
            return False
        breaker["failure_rate_threshold"] = 1.8
        path.write_text(json.dumps(cfg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        report = workspace.GatewayService(ws).health()
        return (not report.healthy) and "config_valid" in report.failed_checks

REGRESSION_CASES: Final[tuple[RegressionCase, ...]] = (
    RegressionCase(
        "RT-01", "AI-01", "非法配置（degrade_mode/熔断阈值）被健康检查拦截", _check_rt01
    ),
    RegressionCase("RT-02", "AI-02", "模型产物哈希被篡改时健康检查失败", _check_rt02),
    # 编者注：RT-03 至 RT-06 共 4 条与本条结构完全相同，此处从略
)