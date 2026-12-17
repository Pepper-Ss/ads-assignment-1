from __future__ import annotations


def sum_divisible_in_range(low: int, high: int, k: int) -> int:
    """Return the sum of all integers x in [low, high] divisible by k (k > 0)."""
    if low > high:
        return 0

    first = -(-low // k) * k   # smallest multiple of k that is >= low
    last = (high // k) * k     # largest multiple of k that is <= high

    if first > last:
        return 0

    count = (last - first) // k + 1
    return count * (first + last) // 2


def find_balance_point(weights: list[int]) -> int:
    """Return the smallest index i where left sum == right sum, else -1."""
    total = sum(weights)
    left = 0

    for i, w in enumerate(weights):
        right = total - left - w
        if left == right:
            return i
        left += w   # update AFTER the check: index i is not part of its own left side

    return -1
    
    # TODO (Commit 4): Implement in O(n) time (avoid nested loops or slicing sum)
    


def has_schedule_conflict(slots: list[tuple[int, int]]) -> bool:
    """Return True if any two half-open slots [start, end) overlap."""
    if len(slots) < 2:
        return False

    ordered = sorted(slots)          # sorts by start, then end: O(n log n)

    for i in range(1, len(ordered)):
        prev_end = ordered[i - 1][1]
        cur_start = ordered[i][0]
        if cur_start < prev_end:     # strictly less: touching is fine
            return True

    return False
