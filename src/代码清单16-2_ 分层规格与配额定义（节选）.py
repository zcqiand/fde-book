POPULATION: Final[int] = 1200
SAMPLE_SIZE: Final[int] = 240
SAMPLING_RATIO: Final[float] = 0.2
TOLERANCE: Final[float] = 0.04
TRIALS: Final[int] = 30
GOLDEN_COUNT: Final[int] = 120
BAD_COUNT: Final[int] = 60

@dataclass(frozen=True)
class StratumSpec:
    name: str
    label: str
    population: int
    sample_n: int
    profile: TrafficProfile

STRATA: Final[tuple[StratumSpec, ...]] = (
    StratumSpec(
        "high",
        "高风险（越权/拒答/大额/边界）",
        300,
        60,
        TrafficProfile(
            intent_weights={"refund": 0.55, "cancel": 0.25, "status": 0.20},
            locale_weights={"zh-CN": 0.25, "en-US": 0.35, "ja-JP": 0.40},
            guest_share=0.20,
            owner_mismatch_share=0.35,
            internal_note_share=0.30,
            amount_tier_weights={"small": 0.35, "medium": 0.35, "large": 0.30},
            day_min=6,
            day_max=10,
        ),
    ),
    StratumSpec(
        "medium",
        "中风险（多语言/币种/超期手续费）",
        420,
        84,
        TrafficProfile(
            intent_weights={"refund": 0.50, "cancel": 0.15, "invoice": 0.15, "status": 0.20},
            locale_weights={"zh-CN": 0.35, "en-US": 0.30, "ja-JP": 0.35},
            guest_share=0.0,
            owner_mismatch_share=0.05,
            internal_note_share=0.50,
            amount_tier_weights={"small": 0.50, "medium": 0.50, "large": 0.0},
            day_min=0,
            day_max=30,
        ),
    ),
    StratumSpec(
        "low",
        "低风险（常规查询）",
        480,
        96,
        TrafficProfile(
            intent_weights={"status": 0.50, "invoice": 0.25, "address_change": 0.25},
            locale_weights={"zh-CN": 0.95, "en-US": 0.05, "ja-JP": 0.0},
            guest_share=0.0,
            owner_mismatch_share=0.0,
            internal_note_share=0.0,
            amount_tier_weights={"small": 1.0, "medium": 0.0, "large": 0.0},
            day_min=0,
            day_max=30,
        ),
    ),
)