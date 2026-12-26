# 编者注：模块级实现锚点 M03.F01.I01 位于本文件 docstring，常量即表 24-2 的代码形态
BREAKER_ID: Final[str] = "CB-01"
FAILURE_RATE_THRESHOLD: Final[float] = 0.5
MIN_REQUESTS: Final[int] = 20
WINDOW_REQUESTS: Final[int] = 20
COOLDOWN_REQUESTS: Final[int] = 40
HALF_OPEN_PROBES: Final[int] = 5
HALF_OPEN_FAILURE_THRESHOLD: Final[float] = 0.4
DEGRADE_FAILURE_THRESHOLD: Final[float] = 0.35

BREAKER_CONFIG: Final[dict[str, object]] = {
    "breaker_id": BREAKER_ID,
    "failure_rate_threshold": FAILURE_RATE_THRESHOLD,
    "min_requests": MIN_REQUESTS,
    "window_requests": WINDOW_REQUESTS,
    "cooldown_requests": COOLDOWN_REQUESTS,
    "half_open_probes": HALF_OPEN_PROBES,
    "half_open_failure_threshold": HALF_OPEN_FAILURE_THRESHOLD,
    "degrade_failure_threshold": DEGRADE_FAILURE_THRESHOLD,
}