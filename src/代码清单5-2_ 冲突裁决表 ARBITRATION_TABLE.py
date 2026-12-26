ARBITRATION_TABLE: tuple[ConflictRule, ...] = (
    ConflictRule(
        "VETO-ID",
        "两侧 customer_id 均非空且不相等",
        "禁止合并",
        "主键冲突一票否决，较弱规则不得跨越主键边界",
    ),
    ConflictRule(
        "PRIORITY",
        "多条规则给出同一候选簇",
        "取最强等级规则结果",
        "规则强度 R1 > R2 > R3 > R4",
    ),
    ConflictRule(
        "REVIEW-MULTI",
        "同一条记录命中多个不同真实候选簇",
        "转人工复核",
        "候选簇超过一个且无最强规则裁决时不自动合并",
    ),
)