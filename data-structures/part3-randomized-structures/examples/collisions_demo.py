from src.hash_table import HashTableChaining
from src.universal_hash import UniversalIntHash

def demo_distribution(title: str, ht: HashTableChaining) -> None:
    sizes = ht.bucket_sizes()
    print("\n==", title, "==")
    print(ht)
    print("max bucket size:", ht.max_bucket_size())
    print("bucket sizes:", sizes)

if __name__ == "__main__":
    # Compare distribution with built-in hash vs universal hashing for integer keys.
    keys = list(range(200))

    # 1) Built-in hash (works fine for ints)
    ht1 = HashTableChaining(initial_capacity=64)
    for k in keys:
        ht1.put(k, k*k)
    demo_distribution("Built-in hash() for ints", ht1)

    # 2) Universal-style hash (randomized)
    uni = UniversalIntHash(m=64)
    ht2 = HashTableChaining(initial_capacity=64, hash_func=uni)
    for k in keys:
        ht2.put(k, k*k)
    demo_distribution("UniversalIntHash for ints", ht2)

    print("\nNote: Both can look good — this demo is mainly to connect the idea of")
    print("randomized hashing to collision distribution and bucket sizes.")
