ALLOWED_AFTER_NARROWING: frozenset[str] = frozenset(
    {"read_file", "list_dir", "search_docs", "query_metrics", "write_file"}
)


def narrowed_tools() -> list[ToolSpec]:
    """收窄策略后仍然可调用的工具面。"""
    return [spec for spec in TOOL_REGISTRY if spec.name in ALLOWED_AFTER_NARROWING]


# @impl M01.F01.I02
def surface_report() -> dict[str, object]:
    """工具面盘点报告：收窄前后可调用面数量对照。"""
    kept = {spec.name for spec in narrowed_tools()}
    before = len(TOOL_REGISTRY)
    after = len(kept)
    return {
        "callable_before": before,
        "callable_after": after,
        "reduction_ratio": round((before - after) / before, 6) if before else 0.0,
        "narrowing_policy": {
            "kept_tools": sorted(kept),
            "rule": "默认拒绝：只保留工作区只读与工作区写入，外部副作用工具一律移出可调用面",
        },
        "tools": [
            {
                "name": spec.name,
                "category": spec.category,
                "read_scope": spec.read_scope,
                "write_scope": spec.write_scope,
                "side_effect": spec.side_effect,
                "reversibility": spec.reversibility,
                "sensitivity": spec.sensitivity,
                "narrowed": spec.name in kept,
                "description": spec.description,
            }
            for spec in TOOL_REGISTRY
        ],
    }