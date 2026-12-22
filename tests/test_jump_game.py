import random
from collections import deque

from jump_game_reachability import can_reach_end, min_jumps_to_end


def _brute_force_can_reach(nums):
    n = len(nums)
    visited = [False] * n

    def dfs(i):
        if i >= n - 1:
            return True
        if visited[i]:
            return False
        visited[i] = True
        return any(dfs(i + step) for step in range(1, nums[i] + 1))

    return dfs(0)


def _brute_force_min_jumps(nums):
    n = len(nums)
    dist = [None] * n
    dist[0] = 0
    queue = deque([0])
    while queue:
        i = queue.popleft()
        for step in range(1, nums[i] + 1):
            j = i + step
            if j < n and dist[j] is None:
                dist[j] = dist[i] + 1
                queue.append(j)
    return dist[n - 1]


class TestCanReachEnd:
    def test_a_reachable_classic_example(self):
        assert can_reach_end([2, 3, 1, 1, 4]) is True

    def test_an_unreachable_classic_example(self):
        assert can_reach_end([3, 2, 1, 0, 4]) is False

    def test_a_single_element_is_trivially_reachable(self):
        assert can_reach_end([0]) is True

    def test_getting_stuck_partway_through(self):
        assert can_reach_end([1, 0, 1, 0]) is False


class TestMinJumpsToEnd:
    def test_a_known_minimum_jump_count(self):
        assert min_jumps_to_end([2, 3, 1, 1, 4]) == 2

    def test_a_single_element_needs_zero_jumps(self):
        assert min_jumps_to_end([0]) == 0

    def test_an_unreachable_end_returns_none(self):
        assert min_jumps_to_end([3, 2, 1, 0, 4]) is None


class TestConsistencyBetweenTheTwoFunctions:
    def test_min_jumps_is_none_exactly_when_the_end_is_unreachable(self):
        rng = random.Random(9)
        for _ in range(100):
            nums = [rng.randint(0, 5) for _ in range(rng.randint(1, 10))]
            assert (min_jumps_to_end(nums) is not None) == can_reach_end(nums)


class TestRandomStressAgainstBruteForce:
    def test_reachability_matches_an_exhaustive_dfs(self):
        """The core correctness property for can_reach_end: the
        greedy farthest-reach scan must match an exhaustive DFS
        trying every possible jump length from every position -
        confirming that tracking only "farthest index reachable so
        far" is sufficient, with no need to consider which
        specific sequence of jumps got there."""
        rng = random.Random(1)
        for _ in range(300):
            nums = [rng.randint(0, 5) for _ in range(rng.randint(1, 15))]
            assert can_reach_end(nums) == _brute_force_can_reach(nums)

    def test_minimum_jumps_matches_a_bfs_shortest_path_reference(self):
        rng = random.Random(2)
        for _ in range(300):
            nums = [rng.randint(0, 5) for _ in range(rng.randint(1, 15))]
            assert min_jumps_to_end(nums) == _brute_force_min_jumps(nums)
