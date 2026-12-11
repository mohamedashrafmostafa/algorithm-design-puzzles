"""Task 2 - Domino Tiling (technique: Brute Force).

tileDominoes(n, missing1, missing2) -> (possible, dominoes)

Brute force = exhaustive backtracking over every placement choice.
The first uncovered cell (row-major order) must be covered by some domino,
and the only candidates are the horizontal one (to its right) and the
vertical one (below it). We try both; if neither leads to a full tiling
the branch is abandoned. If the whole search tree is exhausted, no tiling exists.

Each returned domino is ((r1, c1), (r2, c2)) with zero-based indices.
"""
import sys
import time
from itertools import combinations


TEST_CASES = [
    {"name": "4x4, opposite corners (as in the figure)", "n": 4, "missing1": [0, 0], "missing2": [3, 2]},
    {"name": "2x2, adjacent squares removed", "n": 2, "missing1": [0, 0], "missing2": [0, 1]},
    {"name": "8x8, opposite corners (0,0)-(7,7) same colour -> impossible", "n": 8, "missing1": [0, 0], "missing2": [7, 7]},
    {"name": "8x8, corners (0,0)-(7,0) opposite colours", "n": 8, "missing1": [0, 0], "missing2": [7, 0]},
    {"name": "5x5, centre and neighbour (odd board, opposite colours -> impossible)", "n": 5, "missing1": [2, 2], "missing2": [2, 3]},
    {"name": "3x3, two same-colour squares -> impossible", "n": 3, "missing1": [0, 0], "missing2": [0, 2]},
    {"name": "6x6, scattered opposite colours", "n": 6, "missing1": [1, 4], "missing2": [4, 2]},
]


def tileDominoes(n, missing1, missing2):
    if not (2 <= n <= 8):
        raise ValueError("n must satisfy 2 <= n <= 8")
    cells = [tuple(missing1), tuple(missing2)]
    for r, c in cells:
        if not (0 <= r < n and 0 <= c < n):
            raise ValueError("missing square outside the board")
    if cells[0] == cells[1]:
        raise ValueError("the two missing squares must be different")

    # Necessary condition (O(1)): every domino covers one square of each
    # colour, so the remaining squares must contain equally many of each.
    # (For even n this is exactly "the removed squares have opposite colours";
    # for odd n opposite colours always leaves the colours unbalanced.)
    dark = sum(1 for r in range(n) for c in range(n) if (r + c) % 2 == 0)
    dark -= sum(1 for r, c in cells if (r + c) % 2 == 0)
    if dark != (n * n - 2) - dark:
        return False, []

    sys.setrecursionlimit(10000)
    covered = [[False] * n for _ in range(n)]
    for r, c in cells:
        covered[r][c] = True
    placed = []
    total = n * n

    def solve(pos, remaining):
        # skip to the first uncovered cell in row-major order
        while pos < total and covered[pos // n][pos % n]:
            pos += 1
        if pos == total:
            return remaining == 0
        r, c = divmod(pos, n)
        # option 1: horizontal domino
        if c + 1 < n and not covered[r][c + 1]:
            covered[r][c] = covered[r][c + 1] = True
            placed.append(((r, c), (r, c + 1)))
            if solve(pos + 2, remaining - 2):
                return True
            placed.pop()
            covered[r][c] = covered[r][c + 1] = False
        # option 2: vertical domino
        if r + 1 < n and not covered[r + 1][c]:
            covered[r][c] = covered[r + 1][c] = True
            placed.append(((r, c), (r + 1, c)))
            if solve(pos + 1, remaining - 2):
                return True
            placed.pop()
            covered[r][c] = covered[r + 1][c] = False
        return False

    if solve(0, total - 2):
        return True, list(placed)
    return False, []


def verify(n, missing1, missing2, dominoes):
    """Independent checker: True iff dominoes exactly tile the board."""
    seen = {tuple(missing1), tuple(missing2)}
    for (a, b) in dominoes:
        if abs(a[0] - b[0]) + abs(a[1] - b[1]) != 1:
            return False
        for cell in (a, b):
            if not (0 <= cell[0] < n and 0 <= cell[1] < n) or cell in seen:
                return False
            seen.add(cell)
    return len(seen) == n * n


def render(n, missing1, missing2, dominoes):
    grid = [["." for _ in range(n)] for _ in range(n)]
    grid[missing1[0]][missing1[1]] = "X"
    grid[missing2[0]][missing2[1]] = "X"
    letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
    for i, (a, b) in enumerate(dominoes):
        ch = letters[i % len(letters)]
        grid[a[0]][a[1]] = ch
        grid[b[0]][b[1]] = ch
    return "\n".join(" ".join(row) for row in grid)


def run_cases():
    for i, case in enumerate(TEST_CASES, 1):
        n = case["n"]
        m1 = tuple(case["missing1"])
        m2 = tuple(case["missing2"])
        t0 = time.perf_counter()
        possible, dominoes = tileDominoes(n, m1, m2)
        dt = (time.perf_counter() - t0) * 1000
        print(f"--- Test {i}: {case['name']}")
        print(f"Input : n={n}, missing1={m1}, missing2={m2}")
        print(f"Output: possible={possible}, dominoes={len(dominoes)}  ({dt:.2f} ms)")
        if possible:
            assert verify(n, m1, m2, dominoes), "INVALID TILING"
            print(render(n, m1, m2, dominoes))
            print("Verified: valid tiling")
        print()


def exhaustive():
    print("=== Exhaustive sweep (every pair of missing squares, n = 2..8) ===")
    worst = 0.0
    for n in range(2, 9):
        count = 0
        cells = [(r, c) for r in range(n) for c in range(n)]
        for a, b in combinations(cells, 2):
            opposite = (a[0] + a[1]) % 2 != (b[0] + b[1]) % 2
            t0 = time.perf_counter()
            possible, dominoes = tileDominoes(n, a, b)
            worst = max(worst, time.perf_counter() - t0)
            if n % 2 == 0:
                assert possible == opposite, (n, a, b)
            else:
                assert not (possible and opposite), (n, a, b)
            if possible:
                assert verify(n, a, b, dominoes), (n, a, b)
            count += 1
        print(f"n={n}: {count} inputs OK")
    print(f"Slowest single call: {worst * 1000:.1f} ms")


if __name__ == "__main__":
    run_cases()
    exhaustive()
    print("\nALL TESTS PASSED")
