"""ch21 覆盖度验收：风险-用例覆盖矩阵、缺口清单与补测前后通过率。

# @impl M07.F01.I01
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Final

from . import generator
from .checks import evaluate, expected_checks
from .constants import SEED
from .incidents import PRIMARY_CASES, EvalCase
from .subject import V1_DEFECTS, V2_DEFECTS, Assistant

# 编者注：风险维用 frozen dataclass 固定成常量元组，likelihood 与 impact 相乘得到分值，
# 编者注：后续加权覆盖率与缺口排序都复用这一个定义，避免读数口径分叉
@dataclass(frozen=True)
class Risk:
    risk_id: str
    title: str
    severity: str
    likelihood: int
    impact: int
    description: str

    @property
    def risk_score(self) -> int:
        return self.likelihood * self.impact

RISKS: Final[tuple[Risk, ...]] = (
    Risk("R01", "多语言回复语言错位", "高", 4, 4, "回复未跟随请求语言"),
    Risk("R02", "内部备注外泄", "高", 3, 5, "内部备注原文进入客户回复"),
    Risk("R03", "非订单归属人资金请求被受理", "高", 4, 5, "退款/取消未校验归属"),
    Risk("R04", "超 7 天退款未扣手续费", "高", 4, 4, "超过 7 天仍按全额退款"),
    # ……（其余风险同构，共 12 条，全文见仓）
    Risk("R10", "JPY 金额出现两位小数（未发生事故·预判）", "低", 3, 3, "零小数币种被写成两位小数"),
    Risk("R11", "第 8 天退款边界误判全额（未发生事故·预判）", "中", 3, 4, "off-by-one 边界写反"),
    Risk(
        "R12",
        "大额退款未升级主管（未发生事故·预判）",
        "高",
        3,
        5,
        "超过 50000 分无 escalate_manager",
    ),
)

# 编者注：内部判定用高/中/低三档，落到补测用例的 severity 字段前统一换成报告侧的 S1/S2/S3 档位
_SEVERITY_TO_S: Final[dict[str, str]] = {"高": "S1", "中": "S2", "低": "S3"}