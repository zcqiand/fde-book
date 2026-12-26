def run_pipeline(
    assistant: Assistant,
    cases: Sequence[EvalCase] = PRIMARY_CASES,
) -> dict[str, object]:
    """模拟一次 CI 回归流水线：跑用例 -> 过门禁 -> 出报告字段。"""
    gate = RegressionGate()
    results = evaluate_assistant(assistant, cases)
    decision = gate.evaluate(results)
    return {
        "pipeline_steps": ["eval_suite", "risk_gate", "report"],
        "cases": len(results),
        "gate_passed": decision.passed,
        "total_pass_rate": decision.total_pass_rate,
        "failed_cases": list(decision.failed_cases),
        "blocking_failures": list(decision.blocking_failures),
        "reasons": list(decision.reasons),
    }