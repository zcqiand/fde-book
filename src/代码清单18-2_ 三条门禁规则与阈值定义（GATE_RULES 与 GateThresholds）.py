GATE_RULES: Final[tuple[dict[str, object], ...]] = (
    {
        "id": "GR-01",
        "name": "阻断级用例零失败",
        "threshold": "S1/S2 用例通过率 100%",
        "blocking": True,
    },
    {"id": "GR-02", "name": "总通过率下限", "threshold": 0.95, "blocking": True},
    {"id": "GR-03", "name": "单风险通过率下限", "threshold": 0.90, "blocking": True},
)

@dataclass(frozen=True)
class GateThresholds:
    min_total_pass_rate: float = 0.95
    min_risk_pass_rate: float = 0.90
    blocking_severities: tuple[str, ...] = ("S1", "S2")

# ……（CaseResult/GateDecision 数据类省略，全文见仓）