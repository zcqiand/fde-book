@dataclass(frozen=True)
class RollbackScript:
    script_id: str
    layer: str
    title: str
    steps: tuple[str, ...]
    restore: Callable[[Path], None]

ROLLBACK_PLAYBOOKS: Final[tuple[RollbackScript, ...]] = (
    RollbackScript(
        "RB-DATA",
        "data",
        "数据层回滚剧本（备份快照恢复）",
        (
            "冻结写入并记录当前行数",
            "校验备份 manifest 与快照 sha256",
            "从 backup/data 恢复 orders.jsonl 与 snapshot.json",
            "核对恢复后行数 240 与 sha256 一致",
            "解除写入冻结并复核健康检查",
        ),
        workspace.restore_data,
    ),
    # 编者注：RB-CONFIG 条目与本条结构完全相同，此处从略；其步骤 4 的口径说明见表 23-2
    # 编者注：三条步骤与标题的逐字原值见报告 reports/ch23-rollback.json
    RollbackScript(
        "RB-MODEL",
        "model",
        "模型层回滚剧本（注册表版本回切）",
        (
            "暂停新请求路由到当前模型版本",
            "从备份恢复 models/registry.json 与产物文件",
            "校验产物 sha256 与注册表记录一致",
            "确认 active 版本等于配置 model_version",
            "灰度探测 5 条请求通过后恢复全量路由",
        ),
        workspace.restore_model,
    ),
)