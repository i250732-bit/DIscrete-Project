from null_model_stats import run_null_model_and_stats, print_z_table

realA, muA, sdA, zA, flagsA = run_null_model_and_stats(
    f"Dept {dA}", edgesA, count_triads, n_random=N_RANDOM, attempt_factor=ATTEMPT_FACTOR, base_seed=SEED
)
realB, muB, sdB, zB, flagsB = run_null_model_and_stats(
    f"Dept {dB}", edgesB, count_triads, n_random=N_RANDOM, attempt_factor=ATTEMPT_FACTOR, base_seed=SEED
)

print_z_table(dA, realA, muA, sdA, zA, dB, realB, muB, sdB, zB)