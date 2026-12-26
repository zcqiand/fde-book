# @impl M01.F01.I02
def run_drill(spec: FaultSpec) -> dict[str, object]:
    """在独立临时工作区真实执行：初始化 -> 注入 -> 检测 -> 恢复 -> 校验，并墙钟计时。"""
    with tempfile.TemporaryDirectory() as tmp:
        ws = Path(tmp) / "ws"
        t0 = time.perf_counter()
        workspace.init_workspace(ws)
        workspace.create_backup(ws)
        baseline = workspace.GatewayService(ws).health()
        spec.inject(ws)
        broken = workspace.GatewayService(ws).health()
        detect_s = time.perf_counter() - t0
        detected = (not broken.healthy) and spec.expected_signal in broken.failed_checks
        t_restore = time.perf_counter()
        spec.recover(ws)
        restore_s = time.perf_counter() - t_restore
        t_verify = time.perf_counter()
        recovered = workspace.GatewayService(ws).health()
        rows_after = workspace.count_rows(ws)
        verify_s = time.perf_counter() - t_verify
        total_s = time.perf_counter() - t0
        return {
            "fault_id": spec.fault_id,
            "layer": spec.layer,
            "title": spec.title,
            "description": spec.description,
            "target": spec.target,
            "expected_signal": spec.expected_signal,
            "recovery_procedure": spec.recovery_procedure,
            "baseline_healthy": baseline.healthy,
            "broken_signals": list(broken.failed_checks),
            "detected": detected,
            "recovered": recovered.healthy and rows_after == workspace.ORDER_ROWS,
            "rows_after": rows_after,
            "recovery_time_s": round(total_s, 6),
            "recovery_steps": {
                "detect_s": round(detect_s, 6),
                "restore_s": round(restore_s, 6),
                "verify_s": round(verify_s, 6),
            },
            "timing": {"clock": "time.perf_counter", "unit": "s", "measured": True},
        }