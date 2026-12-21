"""Reference solution — Exercise 12, Best choice now.  SPOILER.

Pattern: **greedy with an exchange argument** (course lesson 12).

Approach
    A: sort windows by end. Inspect at the end of the first window not yet covered.
    Exchange: any solution has an inspection inside the first-ending uncovered window;
    moving it to that window's end keeps it inside and can only cover more later windows.
    B: sort both; walk snacks small to large with a pointer at the least demanding unfed
    person; a snack that can't satisfy them satisfies nobody left, so skip it.
    C: BFS by layers, compressed: [i .. cur_end] are stones reachable with `jumps`
    jumps; `farthest` is the reach with one more. Passing cur_end forces a jump.

Complexity
    A, B: O(n log n) for sorting, then O(n). C: O(n) time, O(1) space.

Edge cases that commonly break submissions
    - A: windows are inclusive: a window starting exactly at the last inspection is
      covered (use start > last, not >=).
    - B: giving the biggest snack to the hungriest person first: fine only if done
      carefully; the small-to-small rule is simpler to prove.
    - C: greedily jumping to the stone with the largest reach[i] value instead of the
      largest i + reach[i]; off-by-one on the last stone; [0] needs 0 jumps.

What interviewers look for (junior → senior)
    States the greedy rule *and* why it's safe, and can produce a counterexample for a
    plausible wrong rule (e.g. "earliest start first" for interval problems).

Follow-ups
    - A with weights (each section has a cost): no longer greedy, needs DP.
    - C with costs per jump: Dijkstra / DP.
    - "Can I reach the end at all?" for C: track only the farthest reach.
"""


def min_inspections(windows: list[tuple[int, int]]) -> int:
    count, last = 0, float("-inf")
    for start, end in sorted(windows, key=lambda w: w[1]):
        if start > last:
            count += 1
            last = end
    return count


def feed_team(needs: list[int], snacks: list[int]) -> int:
    needs, snacks = sorted(needs), sorted(snacks)
    fed = 0
    for s in snacks:
        if fed < len(needs) and s >= needs[fed]:
            fed += 1
    return fed


def fewest_hops(reach: list[int]) -> int:
    n = len(reach)
    jumps, cur_end, farthest = 0, 0, 0
    for i in range(n - 1):
        if i > cur_end:
            return -1
        farthest = max(farthest, i + reach[i])
        if i == cur_end:
            if farthest <= i:
                return -1
            jumps += 1
            cur_end = farthest
            if cur_end >= n - 1:
                break
    return jumps if cur_end >= n - 1 else -1
