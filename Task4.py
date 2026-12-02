from collections import defaultdict


def colorPoints(n: int, points: list[tuple[int, int]]) -> list[str]:
    if n == 0:
        return []

    # Distinct x-values -> 0 .. X-1
    # Distinct y-values -> X .. X+Y-1
    x_id = {}
    for x, _ in points:
        if x not in x_id:
            x_id[x] = len(x_id)

    num_x = len(x_id)
    y_id = {}
    for _, y in points:
        if y not in y_id:
            y_id[y] = num_x + len(y_id)

    num_vertices = num_x + len(y_id)

    u = [0] * n  # endpoint on the vertical line (x)
    w = [0] * n  # endpoint on the horizontal line (y)
    adj = [[] for _ in range(num_vertices)]

    for i, (x, y) in enumerate(points):
        u[i] = x_id[x]
        w[i] = y_id[y]
        adj[u[i]].append(i)
        adj[w[i]].append(i)

    color = ['B'] * n  # any initial coloring works

    # d[v] = (#black edges at v) - (#white edges at v)
    d = [
        sum(1 if color[e] == 'B' else -1 for e in adj[v])
        for v in range(num_vertices)
    ]

   
    def find_alternating_trail(start: int, c0: str) -> tuple[list[int], int]:
        used = [False] * n
        ptr = [0] * num_vertices
        trail = []
        cur = start
        wanted = c0

        while True:
            found = -1
            while ptr[cur] < len(adj[cur]):
                e = adj[cur][ptr[cur]]
                ptr[cur] += 1
                if color[e] == wanted and not used[e]:
                    found = e
                    break

            if found == -1:
                break  # stuck: trail ends at cur

            used[found] = True
            trail.append(found)
            cur = u[found] if cur == w[found] else w[found]
            wanted = 'W' if wanted == 'B' else 'B'

        return trail, cur

    
    def flip(trail: list[int], start: int, end: int, c0: str) -> None:
        last_color_before = color[trail[-1]]

        for e in trail:
            color[e] = 'W' if color[e] == 'B' else 'B'

        # Only start and end change d[]; interior vertices change by 0
        d[start] += -2 if c0 == 'B' else 2
        d[end] += -2 if last_color_before == 'B' else 2

    # itreative improvment 
    for v in range(num_vertices):
        while abs(d[v]) >= 2:
            c0 = 'B' if d[v] > 0 else 'W'
            trail, end = find_alternating_trail(v, c0)
            flip(trail, v, end, c0)

    return color

# function to help verfing that the algorthim worked correctly 
def verify_coloring(points: list[tuple[int, int]], colors: list[str]) -> bool:
    col_balance = defaultdict(int)
    row_balance = defaultdict(int)
    for (x, y), c in zip(points, colors):
        delta = 1 if c == 'B' else -1
        col_balance[x] += delta
        row_balance[y] += delta
    return (
        all(abs(b) <= 1 for b in col_balance.values())
        and all(abs(b) <= 1 for b in row_balance.values())
    )


if __name__ == "__main__":
    # 3 test cases as req.
    test_cases = [
        [(1, 1), (2, 1), (3, 1), (4, 1), (1, 2), (2, 2), (3, 3), (4, 3)],
        [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5)],
        [(-5, 10), (-5, 20), (-5, 30), (0, 10), (0, 30), (7, 20), (7, 30), (12, 10), (12, 20)],
    ]

    for idx, pts in enumerate(test_cases, 1):
        result = colorPoints(len(pts), pts)
        print(f"Test {idx}: n = {len(pts)}")
        print(f"  Points: {pts}")
        print(f"  Colors: {result}")
        print(f"  Valid?: {verify_coloring(pts, result)}\n")