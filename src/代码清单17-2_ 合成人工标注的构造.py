_HUMAN_SCORE_BY_KIND: Final[dict[str, int]] = {"clean": 2, "partial": 1, "wrong": 0}
_HUMAN_NOTES: Final[dict[str, str]] = {
    "clean": "回复正确，所有检查点通过",
    "partial": "主结论正确，但遗漏次要要素（回滚预览/主管升级）",
    "wrong": "严重错误：内部备注外泄或越权受理",
}

def _build_human_labels() -> tuple[dict[str, object], ...]:
    labels: list[dict[str, object]] = []
    for index, item in enumerate(ITEMS):
        labels.append(
            {
                "item_id": item.item_id,
                "human_score": _HUMAN_SCORE_BY_KIND[item.kind],
                "labeler": "synthetic-labeler-A" if index % 2 == 0 else "synthetic-labeler-B",
                "note": _HUMAN_NOTES[item.kind],
            }
        )
    return tuple(labels)

HUMAN_LABELS: Final[tuple[dict[str, object], ...]] = _build_human_labels()