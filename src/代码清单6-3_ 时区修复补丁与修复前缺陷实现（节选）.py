# @impl M06.F01.I02
def normalize_timestamp(raw: str, default_offset_hours: int = 8) -> str:
    """时区修复补丁：naive 时间按默认偏移解释，统一输出 UTC 规范串。"""
    cleaned = raw.strip().replace("/", "-")
    if cleaned.endswith("Z"):
        cleaned = cleaned[:-1] + "+00:00"
    parsed = datetime.fromisoformat(cleaned)
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone(timedelta(hours=default_offset_hours)))
    return parsed.astimezone(_UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def _broken_timestamp(raw: str) -> str:
    """缺陷实现（修复前）：忽略偏移，直接把墙上时间当 UTC。"""
    cleaned = raw.strip().replace("/", "-")
    if cleaned.endswith("Z"):
        cleaned = cleaned[:-1] + "+00:00"
    parsed = datetime.fromisoformat(cleaned)
    naive = parsed.replace(tzinfo=None)
    return naive.replace(tzinfo=_UTC).strftime("%Y-%m-%dT%H:%M:%SZ")