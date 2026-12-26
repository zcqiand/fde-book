# @impl M06.F01.I03
def solve_money(expr: str) -> str:
    """金额修复补丁：全程 Decimal，统一两位小数、ROUND_HALF_UP。"""
    total = sum((Decimal(part.strip()) for part in expr.split(",")), Decimal("0"))
    return str(total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))