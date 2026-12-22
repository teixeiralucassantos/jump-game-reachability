# jump-game-reachability

Jump-game reachability, built entirely from scratch via greedy
farthest-reach tracking: given an array where each position's
value is the maximum jump length from there, determines whether
the last index is reachable from the first, and the minimum number
of jumps needed - both in O(n) with a single linear scan.

## Decisions worth knowing

- **`can_reach_end` only needs to track one number: the farthest
  index reachable so far** (`farthest`), extended to
  `max(farthest, i + nums[i])` at every position still reachable.
  Which specific sequence of jumps got there is irrelevant to
  whether a later position can be reached - only the single
  "how far can I possibly go" value matters, which is what makes a
  greedy linear scan sufficient instead of needing to try every
  possible combination of jump lengths.
- **`min_jumps_to_end` tracks two horizons separately**: the
  farthest reach achievable with one more jump (`farthest`) versus
  the farthest reach already guaranteed with the jumps counted so
  far (`current_end`). Whenever the scan reaches `current_end`, one
  more jump has become necessary to go any further, so `jumps`
  increments and `current_end` catches up to `farthest` - this is
  the same idea as a breadth-first search expanding one "level"
  (one additional jump) at a time, without ever building an
  explicit graph.
- **The two functions always agree on reachability**:
  `min_jumps_to_end` returns `None` exactly when `can_reach_end`
  returns `False`, which the demo and a dedicated consistency test
  both verify directly rather than assuming it from each
  function's own correctness separately.

## Usage

```python
from jump_game_reachability import can_reach_end, min_jumps_to_end

can_reach_end([2, 3, 1, 1, 4])     # True
min_jumps_to_end([2, 3, 1, 1, 4])  # 2
can_reach_end([3, 2, 1, 0, 4])     # False (stranded at the zero)
```

## Tests

`pytest` (10 tests) plus an end-to-end demo: a stepping-stones
river-crossing scenario, a stranded-frog unreachable case, a
consistency check between the two functions, and 300 random arrays
matched against an exhaustive DFS reachability search and a BFS
shortest-path reference.

- `test_reachability_matches_an_exhaustive_dfs` and
  `test_minimum_jumps_matches_a_bfs_shortest_path_reference` are
  the strongest available correctness checks, confirming the
  greedy O(n) scans never disagree with an exhaustive search over
  every possible jump sequence.

## Known limitations

- Jump lengths must be non-negative; a negative value in `nums`
  would behave unpredictably (jumping backward), which is outside
  the problem this implementation targets.
- `min_jumps_to_end` assumes 0-indexed, forward-only jumps, matching
  `can_reach_end`'s own assumptions.
