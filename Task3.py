from typing import List, Tuple


def turnOffSwitches(n: int) -> Tuple[int, List[int]]:
    if n < 0:
        print("ValuE Error: n must be a non-negative.")

    toggles: List[int] = []

    def turn_off(k: int) -> None:
        if k <= 0:
            return
        if k == 1:
            toggles.append(n)  # Rightmost switch
            return

        turn_off(k - 2)
        toggles.append(n - k + 1)  # Leftmost switch of the current k switches
        turn_on(k - 2)
        turn_off(k - 1)

    def turn_on(k: int) -> None:
        if k <= 0:
            return
        if k == 1:
            toggles.append(n)
            return

        turn_on(k - 1)
        turn_off(k - 2)
        toggles.append(n - k + 1)
        turn_on(k - 2)

    turn_off(n)
    return len(toggles), toggles

if __name__ == "__main__":
    for test_n in [0, 1, 2, 3, 4]:
        min_moves, sequence = turnOffSwitches(test_n)
        print(f"n = {test_n} -> minMoves = {min_moves}, Sequence = {sequence}")
