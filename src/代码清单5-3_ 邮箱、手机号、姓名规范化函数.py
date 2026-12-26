def normalize_email(value: str) -> str:
    return value.strip().lower()

def normalize_phone(value: str) -> str:
    digits = re.sub(r"\D", "", value)
    return digits[-7:] if len(digits) >= 7 else ""

def normalize_name(value: str) -> str:
    return re.sub(r"\s+", "", value.replace("\u3000", " "))