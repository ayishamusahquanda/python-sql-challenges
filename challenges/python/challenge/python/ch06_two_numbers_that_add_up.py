import time


# ---------- Solution 1: try every pair (slow) ----------
def two_sum_slow(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):   # j starts after i, so no number pairs with itself
            if nums[i] + nums[j] == target:
                return (i, j)
    return None



# ---------- Solution 2: walk the list once (fast) ----------
def two_sum_fast(nums, target):
    seen = {}  # number -> position where we saw it
    for position, number in enumerate(nums):
        complement = target - number          # the partner we need
        if complement in seen:                # have we already passed it?
            return (seen[complement], position)
        seen[number] = position               # remember this number for later
    return None



# ---------- Tests ----------
def is_valid(nums, target, result):
    i, j = result
    return i != j and nums[i] + nums[j] == target


tests = [
    ([2, 7, 11, 15], 9, True),
    ([3, 2, 4], 6, True),
    ([3, 3], 6, True),          # duplicates
    ([-3, 4, 3, 90], 0, True),  # negative numbers
    ([1, 2, 3], 100, False),    # no answer
    ([], 5, False),             # empty list
    ([5], 10, False),           # one number can't pair with itself
]

for nums, target, should_find in tests:
    for func in (two_sum_slow, two_sum_fast):
        result = func(nums, target)
        if should_find:
            assert is_valid(nums, target, result), (func.__name__, nums, target, result)
        else:
            assert result is None, (func.__name__, nums, target, result)
print("All tests passed")


# ---------- Comparison ----------
def time_it(func, nums, target):
    start = time.perf_counter()
    result = func(nums, target)
    return result, time.perf_counter() - start


def make_worst_case(n):
    # Numbers 0..n-1. The ONLY pair that adds to this target is the last two,
    # so both versions have to go through the whole list.
    nums = list(range(n))
    target = (n - 2) + (n - 1)
    return nums, target


print("\nSlow version at growing sizes:")
previous = None
for n in (1_000, 2_000, 4_000, 8_000, 16_000):
    nums, target = make_worst_case(n)
    result, secs = time_it(two_sum_slow, nums, target)
    note = f"  (x{secs / previous:.1f} vs previous)" if previous else ""
    print(f"n={n:>7,}: {secs:8.4f} s{note}")
    previous = secs

nums, target = make_worst_case(100_000)

result, fast_secs = time_it(two_sum_fast, nums, target)
print(f"\nFast version, n=100,000: {fast_secs:.5f} s  result={result}")

RUN_FULL_SLOW = True   # change to True for the real 100,000 comparison
if RUN_FULL_SLOW:
    print("\nRunning slow version on 100,000 numbers... this can take several minutes.")
    result, slow_secs = time_it(two_sum_slow, nums, target)
    print(f"Slow version, n=100,000: {slow_secs:.2f} s  result={result}")
    print(f"The fast version was about {slow_secs / fast_secs:,.0f} times quicker.")