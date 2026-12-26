@dataclass(frozen=True)
class DriftRule:
    rule_id: str
    metric: str
    label: str
    threshold: float
    window_days: int
    min_samples: int

DRIFT_RULES: Final[tuple[DriftRule, ...]] = (
    DriftRule("DR-01", "intent_share", "意图分布最大偏移", 0.15, 5, MIN_SAMPLES),
    DriftRule("DR-02", "locale_share", "语言分布最大偏移", 0.15, 5, MIN_SAMPLES),
    DriftRule("DR-03", "amount_bucket_share", "金额分桶分布最大偏移", 0.15, 5, MIN_SAMPLES),
    DriftRule("DR-04", "pass_rate_drop", "抽样通过率下降", 0.07, 5, MIN_SAMPLES),
    DriftRule("DR-05", "refusal_rate_rise", "拒答率上升", 0.15, 5, MIN_SAMPLES),
)