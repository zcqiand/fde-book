@dataclass(frozen=True)
class TrapCase:
    case_id: str
    category: str
    description: str
    input_value: str
    expected: str


TRAP_CASES: tuple[TrapCase, ...] = (
    TrapCase(
        "ENC-01",
        "encoding",
        "GBK 字节被误按 latin-1 解码",
        _MOJIBAKE_NAME,
        "合成客户甲",
    ),
    # ……（ENC-02 / ENC-03 / ENC-04 / TZ-01 / TZ-02 共 5 条略）
    TrapCase(
        "TZ-03",
        "timezone",
        "naive 本地时间需要按 +08:00 解释",
        _TZ_INSTANT.astimezone(_LOCAL_TZ).replace(tzinfo=None).isoformat(),
        _TZ_EXPECTED,
    ),
    # ……（TZ-04 略）
    TrapCase("MON-01", "money", "0.1 + 0.2 的二进制浮点误差", "0.1,0.2", "0.30"),
    # ……（MON-02 / MON-03 / MON-04 共 3 条略）
)