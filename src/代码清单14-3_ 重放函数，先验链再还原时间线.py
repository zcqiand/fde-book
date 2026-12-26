# @impl M07.F01.I02
def replay(events: Sequence[Mapping[str, object]]) -> list[dict[str, object]]:
    """重放脚本：先验链，再按 seq 还原任务时间线。"""
    if not verify_chain(events):
        raise ValueError("审计链校验失败，拒绝重放")
    ordered = sorted(events, key=lambda event: cast(int, event["seq"]))
    return [
        {
            "seq": cast(int, event["seq"]),
            "ts": str(event["ts"]),
            "actor": str(event["actor"]),
            "action": str(event["action"]),
            "tool": str(event["tool"]),
            "target": str(event["target"]),
            "decision": str(event["decision"]),
            "hash_prefix": str(event["hash"])[:12],
        }
        for event in ordered
    ]