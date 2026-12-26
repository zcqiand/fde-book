class RegressionGate:
    """CI 回归门禁：阻断级零失败 + 总通过率下限 + 单风险通过率下限。"""

    # ……（__init__ 省略：默认阈值 GateThresholds()，全文见仓）

    def evaluate(self, results: Sequence[CaseResult]) -> GateDecision:
        if not results:
            raise ValueError("用例结果为空，无法评估门禁")
        total = len(results)
        passed_count = sum(1 for result in results if result.passed)
        total_rate = round(passed_count / total, 6)
        failed_cases = tuple(result.case_id for result in results if not result.passed)
        blocking = tuple(
            result.case_id
            for result in results
            if not result.passed and result.severity in self.thresholds.blocking_severities
        )
        reasons: list[str] = []
        if blocking:
            reasons.append(f"GR-01 阻断级用例失败 {len(blocking)} 条: {', '.join(blocking)}")
        if total_rate < self.thresholds.min_total_pass_rate:
            reasons.append(
                f"GR-02 总通过率 {total_rate} 低于阈值 {self.thresholds.min_total_pass_rate}"
            )
        per_risk: dict[str, list[bool]] = {}
        for result in results:
            per_risk.setdefault(result.risk_id, []).append(result.passed)
        low_risks = [
            f"{risk_id}({round(sum(1 for flag in flags if flag) / len(flags), 6)})"
            for risk_id, flags in sorted(per_risk.items())
            if sum(1 for flag in flags if flag) / len(flags) < self.thresholds.min_risk_pass_rate
        ]
        if low_risks:
            reasons.append(
                f"GR-03 单风险通过率低于阈值 {self.thresholds.min_risk_pass_rate}: "
                + ", ".join(low_risks)
            )
        return GateDecision(
            passed=not reasons,
            total_pass_rate=total_rate,
            failed_cases=failed_cases,
            blocking_failures=blocking,
            reasons=tuple(reasons),
        )