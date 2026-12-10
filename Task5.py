import random
import time
from functools import lru_cache

def seatKnights(n, friends):
    if n < 3:
        return []
    FULL = (1 << n) - 1

    @lru_cache(maxsize=None)
    def can_finish(mask, last):
        if mask == FULL:
            return bool(friends[last][0])
        for u in range(n):
            if not mask >> u & 1 and friends[last][u]:
                if can_finish(mask | 1 << u, u):
                    return True
        return False
    if not can_finish(1, 0):
        return []
    seating, mask, last = ([0], 1, 0)
    while mask != FULL:
        for u in range(n):
            if not mask >> u & 1 and friends[last][u] and can_finish(mask | 1 << u, u):
                seating.append(u)
                mask |= 1 << u
                last = u
                break
    return seating

def is_valid_seating(n, friends, seating):
    if len(seating) != n or sorted(seating) != list(range(n)):
        return False
    return all((friends[seating[i]][seating[(i + 1) % n]] for i in range(n)))

def satisfies_dirac(n, friends):
    for i in range(n):
        for j in range(n):
            if friends[i][j] != friends[j][i]:
                return False
    return all((2 * sum((1 for u in range(n) if u != v and friends[v][u])) >= n for v in range(n)))

def graph_from_edges(n, edges):
    g = [[False] * n for _ in range(n)]
    for a, b in edges:
        g[a][b] = g[b][a] = True
    return g

def complete_graph(n):
    return [[i != j for j in range(n)] for i in range(n)]

def random_dirac_graph(n, rng, p=0.5):
    g = [[False] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            if rng.random() < p:
                g[i][j] = g[j][i] = True
    need = (n + 1) // 2
    for v in range(n):
        while sum(g[v]) < need:
            u = rng.choice([x for x in range(n) if x != v and (not g[v][x])])
            g[v][u] = g[u][v] = True
    return g

def run_test(name, n, friends, expect_possible=True):
    print(f'--- {name} (n={n}) ---')
    print('Dirac condition holds:', satisfies_dirac(n, friends))
    start = time.perf_counter()
    seating = seatKnights(n, friends)
    elapsed = time.perf_counter() - start
    if seating:
        ok = is_valid_seating(n, friends, seating)
        print('Seating :', seating, '-> valid' if ok else '-> INVALID')
        assert ok, 'algorithm returned an invalid seating'
        assert expect_possible
    else:
        print('Seating : none exists')
        assert not expect_possible
    print(f'Time    : {elapsed:.4f}s\n')

def main():
    run_test('Test 1: square of friends', 4, graph_from_edges(4, [(0, 1), (1, 2), (2, 3), (3, 0)]))
    run_test('Test 2: all friends', 5, complete_graph(5))
    run_test('Test 3: two groups, exactly n/2 friends', 6, graph_from_edges(6, [(a, b) for a in range(3) for b in range(3, 6)]))
    run_test('Test 4: two groups of 4', 8, graph_from_edges(8, [(a, b) for a in range(4) for b in range(4, 8)]))
    rng = random.Random(7)
    run_test('Test 5: random graph, odd n', 9, random_dirac_graph(9, rng))
    run_test('Test 6: rule violated (bowtie)', 5, graph_from_edges(5, [(0, 1), (1, 2), (2, 0), (0, 3), (3, 4), (4, 0)]), expect_possible=False)
    rng = random.Random(2026)
    count = 0
    for n in range(3, 12):
        for _ in range(30):
            g = random_dirac_graph(n, rng, p=rng.choice([0.2, 0.5, 0.8]))
            s = seatKnights(n, g)
            assert is_valid_seating(n, g, s), (n, g, s)
            count += 1
    print(f'Stress test: {count} random inputs (n = 3..11) all produced valid seatings.\n')
    print('Worst-case scaling (no solution, whole state space explored):')
    for n in (10, 12, 14, 16):
        edges = [(a, b) for a in range(n - 1) for b in range(a + 1, n - 1)] + [(1, n - 1)]
        g = graph_from_edges(n, edges)
        t = time.perf_counter()
        s = seatKnights(n, g)
        print(f'  n={n:2d}: {time.perf_counter() - t:.3f}s  result={s}')
if __name__ == '__main__':
    main()