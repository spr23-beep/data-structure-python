from src.probability_basics import expected_value, simulate_coin_flips, simulate_bucket_collisions

if __name__ == "__main__":
    # Expected value demo (fair die)
    die = {1: 1/6, 2: 1/6, 3: 1/6, 4: 1/6, 5: 1/6, 6: 1/6}
    print("E[die] =", expected_value(die))  # should be 3.5

    # Simulation demo
    print("Coin flip heads proportion (10k trials):", simulate_coin_flips(10_000))

    # Collision intuition demo
    print("Avg collisions (keys=50, buckets=100):", simulate_bucket_collisions(50, 100, trials=3000))
    print("Avg collisions (keys=200, buckets=100):", simulate_bucket_collisions(200, 100, trials=3000))

