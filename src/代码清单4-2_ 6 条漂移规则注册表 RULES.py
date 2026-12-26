# @impl M04.F01.I01
RULES: tuple[DriftRule, ...] = (
    DriftRule(
        "DR-01",
        "unit_scale",
        "amount",
        "mean_relative_shift",
        0.4,
        "金额单位换算（元/分）导致均值相对偏移超过 40%",
    ),
    DriftRule(
        "DR-02",
        "enum_vocabulary",
        "status",
        "unseen_value_ratio",
        0.02,
        "状态枚举词表出现超过 2% 的基线未见取值",
    ),
    DriftRule(
        "DR-03",
        "date_format_semantic",
        "created_at",
        "format_mismatch_ratio",
        0.05,
        "时间字段脱离 ISO 8601 形态（如切到 epoch 秒）超过 5%",
    ),
    DriftRule(
        "DR-04",
        "currency_switch",
        "currency",
        "dominant_share_change",
        0.4,
        "主币种占比变化超过 40 个百分点",
    ),
    DriftRule(
        "DR-05",
        "distribution_skew",
        "qty",
        "mean_relative_shift",
        0.4,
        "数量分布均值相对偏移超过 40%",
    ),
    DriftRule(
        "DR-06",
        "token_case_rename",
        "region",
        "unseen_value_ratio",
        0.02,
        "区域词表出现超过 2% 的基线未见取值（含大小写改写）",
    ),
)
DRIFT_KINDS: tuple[str, ...] = tuple(rule.drift_kind for rule in RULES)