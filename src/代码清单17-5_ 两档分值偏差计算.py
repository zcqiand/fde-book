def compare_scores(left: Sequence[GraderScore], right: Sequence[GraderScore]) -> dict[str, object]:
    """逐条比较两档分值：完全一致率、平均绝对偏差、平均有符号偏差、偏高/偏低占比。"""
    if len(left) != len(right) or not left:
        raise ValueError("两档分值得分条数必须一致且非空")
    left_scores = pd.Series([a.score for a in left], dtype="int64")
    right_scores = pd.Series([b.score for b in right], dtype="int64")
    diffs = left_scores - right_scores
    total = int(diffs.shape[0])
    exact = int((diffs == 0).sum())
    abs_sum = int(diffs.abs().sum())
    return {
        "items": total,
        "exact_agreement_rate": round(exact / total, 6),
        "mean_abs_deviation": round(abs_sum / total, 6),
        "mean_signed_deviation": round(int(diffs.sum()) / total, 6),
        "over_rate": round(int((diffs > 0).sum()) / total, 6),
        "under_rate": round(int((diffs < 0).sum()) / total, 6),
    }