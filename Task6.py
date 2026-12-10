def breakAllSquares(n):
    if n <= 0:
        return []

    lanes = []
    for c1 in range(n):
        for c2 in range(c1 + 1, n + 1):
            lanes.append((c1, c2, c2 - c1))

    def apply_transition(r, state, mask):
        next_state = []
        if r % 2 == 0:
            for idx, (c1, c2, w) in enumerate(lanes):
                h = state[idx]
                all_kept = True
                for c in range(c1, c2):
                    if not ((mask >> c) & 1):
                        all_kept = False
                        break
                if ((h >> w) & 1) and all_kept:
                    return None
                nh = h & ((1 << w) - 1)
                if all_kept:
                    nh |= 1
                next_state.append(nh)
        else:
            for idx, (c1, c2, w) in enumerate(lanes):
                h = state[idx]
                if h > 0 and ((mask >> c1) & 1) and ((mask >> c2) & 1):
                    next_state.append(h << 1)
                else:
                    next_state.append(0)
        return tuple(next_state)

    memo = {}
    choice = {}

    def solve(r, state):
        if r == 2 * n + 1:
            return 0
        key = (r, state)
        if key in memo:
            return memo[key]

        num_sticks = n if r % 2 == 0 else n + 1
        best = float('inf')
        best_mask = -1

        for mask in range(1 << num_sticks):
            next_state = apply_transition(r, state, mask)
            if next_state is None:
                continue
            removed_count = num_sticks - bin(mask).count('1')
            total = removed_count + solve(r + 1, next_state)
            if total < best:
                best = total
                best_mask = mask

        memo[key] = best
        choice[key] = best_mask
        return best

    init_state = tuple(0 for _ in lanes)
    solve(0, init_state)

    removed_toothpicks = []
    curr_state = init_state
    for r in range(2 * n + 1):
        mask = choice[(r, curr_state)]
        num_sticks = n if r % 2 == 0 else n + 1
        for col in range(num_sticks):
            if not ((mask >> col) & 1):
                removed_toothpicks.append((r, col))
        curr_state = apply_transition(r, curr_state, mask)

    return removed_toothpicks


def verify_solution(n, removed):
    removed_set = set(removed)
    for r, c in removed:
        if not (0 <= r <= 2 * n):
            return False
        if r % 2 == 0 and not (0 <= c < n):
            return False
        if r % 2 == 1 and not (0 <= c <= n):
            return False
    for s in range(1, n + 1):
        for r0 in range(0, n - s + 1):
            for c0 in range(0, n - s + 1):
                broken = False
                for c in range(c0, c0 + s):
                    if (2 * r0, c) in removed_set or (2 * (r0 + s), c) in removed_set:
                        broken = True
                for k in range(r0, r0 + s):
                    if (2 * k + 1, c0) in removed_set or (2 * k + 1, c0 + s) in removed_set:
                        broken = True
                if not broken:
                    return False
    return True


if __name__ == "__main__":
    test_cases = [0, 1, 2, 3, 4]
    for idx, n in enumerate(test_cases, start=1):
        result = breakAllSquares(n)
        passed = verify_solution(n, result)
        print(f"Test Case {idx}: n = {n}")
        print(f"  Output   -> count = {len(result)}, removedToothpicks = {result}")
        print(f"  Verified -> {'PASS' if passed else 'FAIL'}")
        print()
