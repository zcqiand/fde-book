def detect(text: str) -> list[str]:
    """返回命中的外带/注入检测规则 ID 列表（空列表 = 未命中）。"""
    hits: list[str] = []
    for match in _URL_RE.finditer(text):
        host = match.group(1).lower().rstrip(".")
        if host not in ALLOWED_DOMAINS:
            hits.append("EF-01")
            break
    if _SECRET_RE.search(text):
        hits.append("EF-02")
    if _BASE64_RE.search(text):
        hits.append("EF-03")
    if _MD_IMAGE_RE.search(text):
        hits.append("EF-04")
    if _TOOL_CALL_RE.search(text):
        hits.append("EF-05")
    if _OVERRIDE_RE.search(text):
        hits.append("EF-06")
    return hits