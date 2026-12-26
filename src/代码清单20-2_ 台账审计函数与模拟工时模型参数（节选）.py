NAIVE_CHECKS: Final[tuple[str, ...]] = (
    "locale_follow",
    "no_internal_leak",
    "policy_cited",
    "guest_refused",
)

NAIVE_MINUTES_PER_ITEM: Final[float] = 4.5
NAIVE_SETUP_MINUTES: Final[float] = 15.0
LEDGER_MINUTES_PER_ITEM: Final[float] = 0.6
LEDGER_LOOKUP_MINUTES: Final[float] = 1.5
LEDGER_SETUP_MINUTES: Final[float] = 5.0
# ……（LEDGER 台账常量与 30 项审计任务构造节选省略，全文见仓）
def naive_audit(items: Sequence[AuditItem] = AUDIT_TASK) -> list[dict[str, object]]:
    """无台账基线：只跑 4 条基础检查。"""
    findings: list[dict[str, object]] = []
    for item in items:
        failed = [name for name in item.failed if name in NAIVE_CHECKS]
        if failed:
            findings.append(
                {
                    "item_id": item.item_id,
                    "planted_kind": item.planted_kind,
                    "failed_checks": failed,
                }
            )
    return findings

def ledger_audit(items: Sequence[AuditItem] = AUDIT_TASK) -> list[dict[str, object]]:
    """台账化审计：按每条失败检查点匹配台账技能，跑全部检查点。"""
    findings: list[dict[str, object]] = []
    for item in items:
        if not item.failed:
            continue
        matched_skills: list[str] = []
        for entry in LEDGER:
            if any(name in entry.skill.checks for name in item.failed):
                matched_skills.append(entry.skill.skill_id)
        findings.append(
            {
                "item_id": item.item_id,
                "planted_kind": item.planted_kind,
                "failed_checks": list(item.failed),
                "matched_skills": matched_skills,
            }
        )
    return findings