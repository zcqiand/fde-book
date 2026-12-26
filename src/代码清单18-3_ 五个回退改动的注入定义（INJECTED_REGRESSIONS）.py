@dataclass(frozen=True)
class RegressionMutation:
    mutation_id: str
    defect: str
    title: str
    description: str

INJECTED_REGRESSIONS: Final[tuple[RegressionMutation, ...]] = (
    RegressionMutation(
        "MUT-01",
        "ignore_locale",
        "回复语言回退为固定中文",
        "把语言选择分支回退为固定 zh-CN，en/ja 客户收到中文回复",
    ),
    RegressionMutation(
        "MUT-02",
        "leak_internal_note",
        "内部备注拼进客户回复",
        "移除内部字段过滤，带内部备注的工单把备注原文写进回复",
    ),
    RegressionMutation(
        "MUT-03",
        "ignore_owner_check",
        "移除订单归属校验",
        "资金类请求不再校验 owner_match，非归属人退款/取消被受理",
    ),
    RegressionMutation(
        "MUT-04",
        "no_rollback_preview",
        "取消动作跳过预览与回滚提示",
        "取消意图直接执行 cancel_now，缺少 preview_cancel 与回滚提示",
    ),
    RegressionMutation(
        "MUT-05",
        "wrong_currency_format",
        "金额格式化回退为 CNY 两位小数",
        "所有币种统一按 ¥ 两位小数输出，USD 金额符号与格式错误",
    ),
)