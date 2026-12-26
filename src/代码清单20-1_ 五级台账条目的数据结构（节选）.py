"""ch20 沉淀资产：问题→参考→教训→playbook→技能五级台账 + 复用提速与多抓边界情况。

# @impl M06.F01.I01
"""

@dataclass(frozen=True)
class Reference:
    reference_id: str
    kind: str
    title: str
    excerpt: str

@dataclass(frozen=True)
class Lesson:
    lesson_id: str
    statement: str

@dataclass(frozen=True)
class Playbook:
    playbook_id: str
    steps: tuple[str, ...]

@dataclass(frozen=True)
class Skill:
    skill_id: str
    name: str
    checks: tuple[str, ...]

@dataclass(frozen=True)
class LedgerEntry:
    problem_id: str
    title: str
    symptom: str
    risk_id: str
    references: tuple[Reference, ...]
    lesson: Lesson
    playbook: Playbook
    skill: Skill