def check_evolution(old: Contract, new: Contract) -> list[str]:
    """演进策略检查：只允许可空新增；破坏性变更必须显式升级主版本策略。"""
    errors: list[str] = []
    old_map = old.by_name()
    new_map = new.by_name()
    for name, old_field in old_map.items():
        if name not in new_map:
            if old_field.evolution != "deprecate-two-minor":
                errors.append(f"字段 {name} 被移除需先走 deprecate-two-minor 策略")
            continue
        new_field = new_map[name]
        if old_field.type != new_field.type:
            errors.append(
                f"字段 {name} 类型变更 {old_field.type} -> {new_field.type}（breaking-major）"
            )
        old_enum = old_field.constraints.get("enum")
        new_enum = new_field.constraints.get("enum")
        if isinstance(old_enum, list) and isinstance(new_enum, list):
            removed = [item for item in old_enum if item not in new_enum]
            if removed and old_field.evolution != "deprecate-two-minor":
                errors.append(f"字段 {name} 枚举值被移除 {removed}，不允许静默缩窄")
    for name, new_field in new_map.items():
        if name in old_map:
            continue
        if not new_field.nullable or new_field.evolution != "additive-optional":
            errors.append(f"新增字段 {name} 必须 nullable=true 且 evolution=additive-optional")
    return errors