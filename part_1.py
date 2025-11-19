

# ============================================================
# PART 1: SELECTION ALGORITHMS
# ============================================================

import random
import time

# ------------------------------------------------------------
# Deterministic Selection - Median of Medians
# ------------------------------------------------------------

def median_of_medians(arr, k):
    if len(arr) <= 5:
        return sorted(arr)[k]

    chunks = [arr[i:i+5] for i in range(0, len(arr), 5)]
    medians = [sorted(chunk)[len(chunk)//2] for chunk in chunks]

    pivot = median_of_medians(medians, len(medians)//2)

    left = [x for x in arr if x < pivot]
    mid = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    if k < len(left):
        return median_of_medians(left, k)
    elif k < len(left) + len(mid):
        return pivot
    else:
        return median_of_medians(right, k - len(left) - len(mid))

# ------------------------------------------------------------
# Randomized Quickselect
# ------------------------------------------------------------

def randomized_select(arr, k):
    if len(arr) == 1:
        return arr[0]

    pivot = random.choice(arr)

    left = [x for x in arr if x < pivot]
    mid = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    if k < len(left):
        return randomized_select(left, k)
    elif k < len(left) + len(mid):
        return pivot
    else:
        return randomized_select(right, k - len(left) - len(mid))

# ------------------------------------------------------------
# Benchmarking (Empirical Analysis)
# ------------------------------------------------------------

def benchmark_selection():
    sizes = [1000, 5000, 10000]
    results = []

    for n in sizes:
        arr = [random.randint(1, 10**6) for _ in range(n)]
        k = n // 2

        start = time.time()
        deterministic_val = median_of_medians(arr[:], k)
        deterministic_time = time.time() - start

        start = time.time()
        randomized_val = randomized_select(arr[:], k)
        randomized_time = time.time() - start

        results.append({
            "n": n,
            "deterministic_time": deterministic_time,
            "randomized_time": randomized_time
        })

    return results

# ------------------------------------------------------------
# FUNCTION CALLS FOR PART 1
# ------------------------------------------------------------

sample = [12, 3, 5, 7, 4, 19, 26]
k = 3  # Find 4th smallest (index 3)

print("=== PART 1 RESULTS ===")
print("Deterministic Selection:", median_of_medians(sample[:], k))
print("Randomized Selection:", randomized_select(sample[:], k))

print("\nBenchmark Comparison:")
print(benchmark_selection())



