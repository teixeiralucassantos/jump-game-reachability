"""Jump-game reachability, built from scratch via greedy farthest-
reach tracking: given an array where `nums[i]` is the maximum jump
length from index `i`, determines whether the last index is
reachable from the first, and (separately) the minimum number of
jumps needed to get there - both in O(n) time with a single linear
scan, no explicit graph or per-position branching search needed."""

from __future__ import annotations

__all__ = ["can_reach_end", "min_jumps_to_end"]


def can_reach_end(nums: list[int]) -> bool:
    """Whether the last index of `nums` is reachable from index 0,
    where `nums[i]` is the farthest a single jump from index `i`
    can go.

    `farthest` tracks the greatest index reachable using any
    combination of jumps made so far. Scanning left to right,
    index `i` is only even reachable if `i <= farthest`; whenever
    it is, `farthest` is extended to `max(farthest, i + nums[i])`.
    This greedy tracking is sufficient (no need to try every
    possible sequence of jump lengths) because only the single
    number "how far can I possibly reach so far" matters for
    reachability - which specific jumps got there is irrelevant to
    whether a *later* position can be reached.
    """
    farthest = 0
    for i, jump in enumerate(nums):
        if i > farthest:
            return False
        farthest = max(farthest, i + jump)
        if farthest >= len(nums) - 1:
            return True
    return True


def min_jumps_to_end(nums: list[int]) -> int | None:
    """The minimum number of jumps needed to reach the last index
    from index 0, or None if the end is unreachable.

    This tracks the current jump's reach (`current_end`, the
    farthest index reachable using exactly `jumps` jumps so far)
    separately from the farthest reach achievable with one more
    jump (`farthest`). Every time the scan reaches `current_end`,
    one more jump has become necessary to go any further, so
    `jumps` increments and `current_end` catches up to `farthest` -
    this is the same idea as a breadth-first search expanding one
    "level" (one additional jump) at a time, without ever building
    an explicit graph of positions and edges.
    """
    n = len(nums)
    if n <= 1:
        return 0

    jumps = 0
    current_end = 0
    farthest = 0

    for i in range(n - 1):
        farthest = max(farthest, i + nums[i])
        if i == current_end:
            jumps += 1
            current_end = farthest
            if current_end >= n - 1:
                return jumps
            if current_end <= i:
                return None

    return None
