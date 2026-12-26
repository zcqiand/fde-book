# @impl M06.F01.I01
def fix_encoding(raw: str) -> str:
    """编码修复补丁：剥离 BOM、尝试 latin-1→GBK 还原、清理首尾空白。"""
    text = raw[1:] if raw.startswith("\ufeff") else raw
    if any(0x80 <= ord(ch) <= 0xFF for ch in text):
        try:
            candidate = text.encode("latin-1").decode("gbk")
        except (UnicodeEncodeError, UnicodeDecodeError):
            candidate = ""
        if any("\u4e00" <= ch <= "\u9fff" for ch in candidate):
            text = candidate
    return text.strip().strip("\u3000").strip()