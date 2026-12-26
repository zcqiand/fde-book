@dataclass(frozen=True)
class RollbackDrill:
    drill_id: str
    layer: str
    script_id: str
    fault_title: str
    inject: Callable[[Path], None]

ROLLBACK_DRILLS: Final[tuple[RollbackDrill, ...]] = (
    RollbackDrill(
        "RBK-01", "data", "RB-DATA", "数据快照校验不一致", faults.inject_snapshot_corrupt
    ),
    RollbackDrill(
        "RBK-02", "data", "RB-DATA", "数据半写丢行（239/240）", faults.inject_partial_write
    ),
    RollbackDrill("RBK-03", "data", "RB-DATA", "数据多写脏行（241/240）", _inject_data_extra_row),
    RollbackDrill(
        "RBK-04", "config", "RB-CONFIG", "配置文件截断损坏", faults.inject_config_truncate
    ),
    # 编者注：RBK-05 至 RBK-08 共 4 条与本条结构完全相同，此处从略
    # 编者注：9 条逐字段原值见报告 reports/ch23-rollback.json
    RollbackDrill("RBK-09", "model", "RB-MODEL", "模型产物哈希被篡改", _inject_artifact_tamper),
)