# 编者注：runbook.py 模块 docstring 带 @impl M05.F01.I01 实现锚点，清单摘录节选自同文件
RUNBOOK: Final[dict[str, object]] = {
    "title": "合成网关服务 runbook（日常操作 / 排障 / 升级路径）",
    "synthetic": True,
    "sections": [
        {
            "section_id": "R-01",
            "category": "日常操作",
            "title": "每日启动与健康检查",
            "items": [
                "核对健康检查 8 项：config_readable/config_valid/key_present/"
                "quota_available/no_stale_lock/model_registry_ok/data_integrity/no_crash_marker",
                "任一 false 先按排障章节处置，禁止带病放量",
            ],
        },
        # 编者注：R-02 至 R-06 共 5 段与本条结构完全相同，此处从略；R-07（升级路径段）同结构，其两条 items 原值在 26.3 节逐字给出
    ],
    # 编者注：escalation（分级升级矩阵）与 troubleshooting_flows（排障流程）两键与 sections 同级，此处从略
}