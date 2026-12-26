    stratified_errors: list[float] = []
    srs_errors: list[float] = []
    for trial in range(TRIALS):
        s_sample = stratified_sample(population, SEED + 1000 + trial * 17)
        stratified_errors.append(abs(_estimate(population, s_sample) - full_rate))
        r_sample = simple_random_sample(population, SAMPLE_SIZE, SEED + 2000 + trial * 17)
        srs_errors.append(abs(_rate(r_sample) - full_rate))

    def trial_summary(errors: list[float]) -> dict[str, object]:
        consistent = sum(1 for error in errors if error <= TOLERANCE)
        return {
            "consistent_trials": consistent,
            "consistency_rate": round(consistent / len(errors), 6),
            "mean_abs_error": round(sum(errors) / len(errors), 6),
            "max_abs_error": round(max(errors), 6),
        }