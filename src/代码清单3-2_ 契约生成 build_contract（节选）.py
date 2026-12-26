# @impl M03.F01.I01
def build_contract() -> Contract:
    """字段级契约：类型 / 可空 / 值域 / 演进策略。"""
    fields: tuple[FieldContract, ...] = (
        FieldContract(
            "order_id",
            "string",
            False,
            {"pattern": r"^ORD-\d{6}$"},
            "breaking-major",
            "订单主键，六位数字编号",
        ),
        FieldContract(
            "customer_name",
            "string",
            False,
            {"min_length": 2, "max_length": 20},
            "additive-optional",
            "合成客户姓名",
        ),
        FieldContract(
            "currency",
            "string",
            False,
            {"enum": list(synthetic.CURRENCIES)},
            "deprecate-two-minor",
            "币种代码，缩窄枚举走破坏性版本，废弃值保留两个次版本",
        ),
        FieldContract(
            "amount",
            "decimal",
            False,
            {"min": "0.01", "max": "100000.00"},
            "breaking-major",
            "订单金额，十进制两位小数",
        ),
    )
    return Contract(version=CONTRACT_VERSION, fields=fields)