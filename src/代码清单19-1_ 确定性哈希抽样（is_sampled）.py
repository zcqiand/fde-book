def is_sampled(ticket_id: str) -> bool:
    """确定性哈希抽样：sha256(ticket_id) 前 8 位落入 sample_rate 即入样。"""
    digest = hashlib.sha256(ticket_id.encode("utf-8")).hexdigest()
    value = int(digest[:8], 16) / 0xFFFFFFFF
    return value < SAMPLE_RATE