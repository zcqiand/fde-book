    low_pool = [item for item in population if item.stratum == "low"]
    high_pool = [item for item in population if item.stratum == "high"]
    golden_rng = random.Random(SEED + 300)
    golden = [low_pool[i] for i in sorted(golden_rng.sample(range(len(low_pool)), GOLDEN_COUNT))]
    bad_rng = random.Random(SEED + 400)
    bad = [high_pool[i] for i in sorted(bad_rng.sample(range(len(high_pool)), BAD_COUNT))]