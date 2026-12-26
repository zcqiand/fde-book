def stratified_sample(
    population: Sequence[PopulationItem], seed: int
) -> tuple[PopulationItem, ...]:
    """按分层配额确定性抽样（每层独立随机，样本量固定）。"""
    rng = random.Random(seed)
    chosen: list[PopulationItem] = []
    for spec in STRATA:
        pool = [item for item in population if item.stratum == spec.name]
        if len(pool) < spec.sample_n:
            raise ValueError(f"分层 {spec.name} 样本不足: {len(pool)} < {spec.sample_n}")
        indices = sorted(rng.sample(range(len(pool)), spec.sample_n))
        chosen.extend(pool[index] for index in indices)
    return tuple(chosen)

def simple_random_sample(
    population: Sequence[PopulationItem],
    size: int,
    seed: int,
) -> tuple[PopulationItem, ...]:
    """简单随机抽样（不打分层，用于对照）。"""
    rng = random.Random(seed)
    indices = sorted(rng.sample(range(len(population)), size))
    return tuple(population[index] for index in indices)

def _rate(items: Sequence[PopulationItem]) -> float:
    if not items:
        return 0.0
    return sum(1 for item in items if item.passed) / len(items)

def _estimate(population: Sequence[PopulationItem], sample: Sequence[PopulationItem]) -> float:
    total = len(population)
    estimate = 0.0
    for spec in STRATA:
        stratum_sample = [item for item in sample if item.stratum == spec.name]
        estimate += (spec.population / total) * _rate(stratum_sample)
    return estimate