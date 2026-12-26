# @impl M05.F01.I01
ALIGNMENT_RULES: tuple[AlignmentRule, ...] = (
    AlignmentRule(
        "R1", "客户主键精确对齐", "customer_id", 1, "两侧 customer_id 均非空且完全相等，最强规则"
    ),
    AlignmentRule(
        "R2", "邮箱规范化对齐", "email", 2, "trim+小写后的邮箱相等，且双方 customer_id 不冲突"
    ),
    AlignmentRule(
        "R3",
        "手机号尾号对齐",
        "phone",
        3,
        "去分隔符后取后 7 位相等，且双方 customer_id 不冲突",
    ),
    AlignmentRule(
        "R4",
        "姓名+区域对齐",
        "name_region",
        4,
        "规范化姓名与区域同时相等，且双方 customer_id 不冲突",
    ),
)