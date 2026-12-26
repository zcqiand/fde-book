@dataclass(frozen=True)
class ExamQuestion:
    question_id: str
    category: str
    difficulty: float
    prompt: str
    expected_answer: str
    runbook_ref: str

EXAM_PASS_THRESHOLD: Final[int] = 8

EXAM_QUESTIONS: Final[tuple[ExamQuestion, ...]] = (
    ExamQuestion(
        "EX-01",
        "日常操作",
        0.2,
        "每日巡检必须核对的健康检查项有哪些？",
        "config_readable/config_valid/key_present/quota_available/no_stale_lock/"
        "model_registry_ok/data_integrity/no_crash_marker 共 8 项",
        "R-01",
    ),
    ExamQuestion(
        "EX-05",
        "排障",
        0.5,
        "data_integrity=false 且行数为 239，用哪本回滚剧本？恢复后应为多少行？",
        "RB-DATA，恢复后应为 240 行且 sha256 一致",
        "R-05",
    ),
    # 编者注：EX-02、EX-03、EX-04、EX-06 至 EX-10 共 8 条与本条结构完全相同，此处从略
    # 编者注：10 道题的题面与参考答案逐字原值见表 26-4
)