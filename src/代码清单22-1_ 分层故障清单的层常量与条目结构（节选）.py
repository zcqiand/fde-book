# 编者注：FAULT_LAYERS 固定五个依赖层，清单分层依据是依赖结构而非故障严重度
FAULT_LAYERS: Final[tuple[str, ...]] = ("runtime", "filesystem", "data", "config", "model")

@dataclass(frozen=True)
class FaultSpec:
    fault_id: str
    layer: str
    title: str
    description: str
    target: str
    expected_signal: str
    recovery_procedure: str
    inject: Callable[[Path], None]
    recover: Callable[[Path], None]

FAULT_CATALOG: Final[tuple[FaultSpec, ...]] = (
    FaultSpec(
        "FI-01",
        "runtime",
        "worker 进程异常退出",
        "模拟 worker 进程崩溃退出并遗留 2 条待重放 inflight 任务",
        "run/crash.flag + run/inflight.json",
        "no_crash_marker",
        "重启 worker：清理 crash 标记，把 inflight 任务重放到 replayed.log",
        inject_crash,
        recover_crash,
    ),
    FaultSpec(
        "FI-02",
        "runtime",
        "残余锁文件阻塞重启",
        "上一实例异常退出遗留 run/worker.lock，新实例启动被拒",
        "run/worker.lock",
        "no_stale_lock",
        "确认无存活进程后删除残余锁文件并重启",
        inject_lock,
        recover_lock,
    ),
    # 编者注：FI-03 至 FI-10 共 8 条与本条结构完全相同，此处从略；
    # 编者注：10 条逐字段原值见报告 reports/ch22-fault-catalog.json
)