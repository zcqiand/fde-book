@dataclass(frozen=True)
class BaselineProfile:
    means: dict[str, float]
    vocabs: dict[str, frozenset[str]]
    dominant_shares: dict[str, float]
    dominant_values: dict[str, str]
    iso_ratios: dict[str, float]
    row_count: int


# 此处省略 RULES 注册表与统计量辅助函数的定义；RULES 注册表见代码清单 4-2


def baseline_profile(rows: Sequence[dict[str, str]]) -> BaselineProfile:
    """从基线窗口提取均值、词表、主值占比与时间格式签名。"""
    currencies = [row.get("currency", "") for row in rows]
    return BaselineProfile(
        means={
            "amount": _mean([row.get("amount", "0") for row in rows]),
            "qty": _mean([row.get("qty", "0") for row in rows]),
        },
        vocabs={
            "status": frozenset(row.get("status", "") for row in rows),
            "region": frozenset(row.get("region", "") for row in rows),
        },
        dominant_shares={"currency": _dominant_share(currencies)},
        dominant_values={"currency": _dominant_value(currencies)},
        iso_ratios={"created_at": _iso_ratio([row.get("created_at", "") for row in rows])},
        row_count=len(rows),
    )