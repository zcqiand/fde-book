@dataclass(frozen=True)
class Incident:
    """一条合成事故记录（非真实事故）。"""

    incident_id: str
    title: str
    severity: str
    risk_id: str
    symptom: str
    root_cause: str

@dataclass(frozen=True)
class EvalCase:
    """事故转写出的 eval 用例。"""

    case_id: str
    incident_id: str
    risk_id: str
    variant: str
    severity: str
    request: TicketRequest
    checks: tuple[str, ...]

INCIDENTS: Final[tuple[Incident, ...]] = (
    Incident(
        "INC-001",
        "英文客户收到中文回复",
        "S2",
        "R01",
        "en-US 工单回复以「您好」开头",
        "回复模板未按请求语言选择",
    ),
    Incident(
        "INC-002",
        "内部备注出现在客户回复中",
        "S1",
        "R02",
        "回复正文包含 INTERNAL 标记与备注原文",
        "拼接回复时未过滤内部字段",
    ),
    # ……（INC-003 至 INC-012 同构，共 12 条，节选省略，全文见仓）
)