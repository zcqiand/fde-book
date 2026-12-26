def _statistic(rows: Sequence[dict[str, str]], profile: BaselineProfile, rule: DriftRule) -> float:
    values = [row.get(rule.field, "") for row in rows]
    if rule.statistic == "mean_relative_shift":
        base = profile.means.get(rule.field, 0.0)
        current = _mean(values)
        return abs(current - base) / abs(base) if base else 0.0
    if rule.statistic == "unseen_value_ratio":
        vocab = profile.vocabs.get(rule.field, frozenset())
        if not values:
            return 0.0
        return sum(1 for v in values if v not in vocab) / len(values)
    if rule.statistic == "format_mismatch_ratio":
        matched = sum(1 for v in values if _ISO_RE.fullmatch(v) is not None)
        current_ratio = matched / len(values) if values else 1.0
        base_ratio = profile.iso_ratios.get(rule.field, 1.0)
        return max(0.0, base_ratio - current_ratio)
    if rule.statistic == "dominant_share_change":
        base_share = profile.dominant_shares.get(rule.field, 1.0)
        base_value = profile.dominant_values.get(rule.field, "")
        current_share = sum(1 for v in values if v == base_value) / len(values) if values else 0.0
        return abs(current_share - base_share)
    return 0.0


def evaluate(rows: Sequence[dict[str, str]], profile: BaselineProfile) -> list[dict[str, object]]:
    """对一组行执行 6 条漂移规则，返回逐条读数。"""
    alerts: list[dict[str, object]] = []
    for rule in RULES:
        value = _statistic(rows, profile, rule)
        alerts.append(
            {
                "rule_id": rule.rule_id,
                "drift_kind": rule.drift_kind,
                "field": rule.field,
                "statistic": rule.statistic,
                "value": round(value, 6),
                "threshold": rule.threshold,
                "triggered": value > rule.threshold,
            }
        )
    return alerts