"""Task 7 - Poisoned Wine (technique: Divide and Conquer).

designWineTests(testers) -> (possible, schedule, decoder)

Timing model
------------
Poison kills exactly 30 days after tasting. The feast is in 5 weeks = 35 days.
Tasting rounds can occur on day 0 and day 5, giving each tester three outcomes:
day 30, day 35, or alive.

schedule[j][r] contains the barrels tester j tastes in round r.
decoder(deaths) converts one outcome per tester into the poisoned barrel.
"""

POISON_DELAY = 30
FEAST_DAY = 35
TEST_DAYS = [0, 5]
BARRELS = 1000


TEST_CASES = [
    {"name": "10 testers, 1000 barrels (the king's case)", "testers": 10, "barrels": 1000, "poisoned_samples": [0, 1, 499, 999]},
    {"name": "8 testers, 1000 barrels", "testers": 8, "barrels": 1000, "poisoned_samples": [0, 333, 777, 999]},
    {"name": "7 testers, 1000 barrels (minimum: 3^7 = 2187 >= 1000)", "testers": 7, "barrels": 1000, "poisoned_samples": [0, 500, 999]},
    {"name": "6 testers, 1000 barrels (3^6 = 729 < 1000 -> impossible)", "testers": 6, "barrels": 1000, "poisoned_samples": []},
    {"name": "3 testers, 27 barrels (tight: 3^3 = 27)", "testers": 3, "barrels": 27, "poisoned_samples": [0, 13, 26]},
]


def _check_timing():
    assert all(d + POISON_DELAY <= FEAST_DAY for d in TEST_DAYS)
    assert TEST_DAYS[-1] + 5 + POISON_DELAY > FEAST_DAY


def designWineTests(testers, barrels=BARRELS):
    _check_timing()
    rounds = len(TEST_DAYS)
    base = rounds + 1
    if base ** testers < barrels:
        return False, None, None

    schedule = [[[] for _ in range(rounds)] for _ in range(testers)]

    def build(lo, hi, depth):
        if hi - lo <= 1:
            return
        cap = base ** (testers - depth - 1)
        if hi - lo <= cap:
            build(lo, hi, depth + 1)
            return
        for i in range(base):
            sub_lo = lo + i * cap
            sub_hi = min(hi, sub_lo + cap)
            if sub_lo >= hi:
                break
            if i < rounds:
                schedule[depth][i].extend(range(sub_lo, sub_hi))
            build(sub_lo, sub_hi, depth + 1)

    build(0, barrels, 0)

    def decoder(deaths):
        if len(deaths) != testers:
            raise ValueError("need one outcome per tester")
        lo, hi = 0, barrels
        for depth in range(testers):
            if hi - lo <= 1:
                break
            cap = base ** (testers - depth - 1)
            if hi - lo <= cap:
                continue
            d = deaths[depth]
            i = rounds if d is None else TEST_DAYS.index(d - POISON_DELAY)
            new_lo = lo + i * cap
            if new_lo >= hi:
                raise ValueError("outcome pattern is impossible")
            lo, hi = new_lo, min(hi, new_lo + cap)
        if hi - lo != 1:
            raise ValueError("outcome pattern does not identify a barrel")
        return lo

    return True, schedule, decoder


def simulate(schedule, poisoned):
    deaths = []
    for per_round in schedule:
        day = None
        for r, barrel_list in enumerate(per_round):
            if poisoned in set(barrel_list):
                day = TEST_DAYS[r] + POISON_DELAY
                break
        deaths.append(day)
    return deaths


def minimumTesters(barrels=BARRELS):
    testers, capacity = 0, 1
    while capacity < barrels:
        testers += 1
        capacity *= len(TEST_DAYS) + 1
    return testers


def verify_all(testers, barrels, schedule, decoder):
    for poisoned in range(barrels):
        deaths = simulate(schedule, poisoned)
        assert all(d is None or d <= FEAST_DAY for d in deaths), "result too late"
        assert decoder(deaths) == poisoned, f"decoded wrong for {poisoned}"
    for per_round in schedule:
        flat = [barrel for r in per_round for barrel in r]
        assert len(flat) == len(set(flat))


def main():
    for i, case in enumerate(TEST_CASES, 1):
        testers = case["testers"]
        barrels = case["barrels"]
        possible, schedule, decoder = designWineTests(testers, barrels)
        print(f"--- Test {i}: {case['name']}")
        print(f"Input : testers={testers}, barrels={barrels}")
        print(f"Output: possible={possible}")
        if possible:
            for j, (round1, round2) in enumerate(schedule):
                print(
                    f"  tester {j + 1:2d}: day 0 -> {len(round1):4d} barrels, "
                    f"day 5 -> {len(round2):4d} barrels"
                )
            for poisoned in case["poisoned_samples"]:
                deaths = simulate(schedule, poisoned)
                shown = ["alive" if d is None else f"day {d}" for d in deaths]
                print(f"  poisoned={poisoned:4d} -> {shown} -> decoded {decoder(deaths)}")
            verify_all(testers, barrels, schedule, decoder)
            print(f"  verified all {barrels} possible poisoned barrels")
        else:
            assert 3 ** testers < barrels
            print(f"  3^{testers} = {3 ** testers} < {barrels}: not enough outcome patterns")
        print()
    print(f"Minimum testers for 1000 barrels: {minimumTesters(1000)}")
    print("\nALL TESTS PASSED")


if __name__ == "__main__":
    main()
