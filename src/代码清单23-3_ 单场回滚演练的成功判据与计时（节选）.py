# 编者注：函数入口的临时工作区创建、备份创建、注入与检出段从略，此处从判据段起摘
rows_before = workspace.ORDER_ROWS
data_loss = max(rows_before - rows_after, 0) if rows_after >= 0 else rows_before
verified_healthy = after.healthy
success = (
    detected_broken and verified_healthy and rows_after == rows_before and data_loss == 0
)
return {
    "drill_id": drill.drill_id,
    "layer": drill.layer,
    "rollback_script": drill.script_id,
    "fault_title": drill.fault_title,
    "baseline_healthy": baseline.healthy,
    "broken_signals": list(broken.failed_checks),
    "detected_broken": detected_broken,
    "verified_healthy": verified_healthy,
    "success": success,
    "rows_before": rows_before,
    "rows_after": rows_after,
    "data_loss_rows": data_loss,
    "recovery_time_s": round(total_s, 6),
    "recovery_steps": {
        "detect_s": round(detect_s, 6),
        "apply_s": round(apply_s, 6),
        "verify_s": round(verify_s, 6),
    },
    "timing": {"clock": "time.perf_counter", "unit": "s", "measured": True},
}