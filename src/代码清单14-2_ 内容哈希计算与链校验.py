def _compute_hash(payload: Mapping[str, object]) -> str:
    canonical = json.dumps(payload, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()

def verify_chain(events: Sequence[Mapping[str, object]]) -> bool:
    """校验序号连续、prev_hash 衔接与每条事件的内容哈希。"""
    prev_hash = GENESIS_HASH
    for expected_seq, event in enumerate(events, start=1):
        if event.get("seq") != expected_seq:
            return False
        if event.get("prev_hash") != prev_hash:
            return False
        payload = {key: value for key, value in event.items() if key != "hash"}
        if event.get("hash") != _compute_hash(payload):
            return False
        prev_hash = str(event.get("hash"))
    return True