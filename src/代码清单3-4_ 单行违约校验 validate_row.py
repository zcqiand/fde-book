# @impl M03.F01.I02
def validate_row(row: Mapping[str, str], contract: Contract) -> list[Violation]:
    """校验单行是否违反字段级契约。"""
    violations: list[Violation] = []
    for field in contract.fields:
        violations.extend(_validate_field(row.get(field.name, ""), field))
    created = row.get("created_at", "")
    updated = row.get("updated_at", "")
    if created and updated and _DATETIME_RE.fullmatch(created) and _DATETIME_RE.fullmatch(updated):
        try:
            created_dt = datetime.fromisoformat(created.replace("Z", "+00:00"))
            updated_dt = datetime.fromisoformat(updated.replace("Z", "+00:00"))
        except ValueError:
            return violations
        if updated_dt < created_dt:
            violations.append(Violation("updated_at.order", "updated_at", "更新时间早于创建时间"))
    return violations