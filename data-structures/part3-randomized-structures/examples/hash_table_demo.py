from src.hash_table import HashTableChaining

if __name__ == "__main__":
    ht = HashTableChaining()

    # Insert
    ht.put("apple", 3)
    ht.put("banana", 5)
    ht.put("orange", 2)

    print(ht)
    print("apple ->", ht.get("apple"))
    print("contains 'banana'?", ht.contains("banana"))

    # Update
    ht.put("banana", 99)
    print("banana updated ->", ht.get("banana"))

    # Remove
    removed = ht.remove("orange")
    print("removed orange ->", removed)
    print("contains 'orange'?", ht.contains("orange"))

    print("items:", ht.items())
