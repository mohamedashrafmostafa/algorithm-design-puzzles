def removeCoins(n: int, coins: list[str]) -> tuple[bool, list[int]]:
    """
    Task 1 - Coin Removal (Greedy Algorithm)

    Determines if a row of coins ('H' or 'T') can be completely cleared
    and returns a valid 0-based removal sequence if possible.
    """
    if n == 0:
        return True, []

    # Work on a copy to avoid mutating the original input list
    row = [c.upper() for c in coins]

    # A row can be cleared if and only if the number of 'H' coins is odd
    if row.count('H') % 2 == 0:
        return False, []

    flips = []
    left = 0

    while left < n:
        # Greedy choice: find the leftmost 'H' in the remaining segment
        i = left
        while i < n and row[i] != 'H':
            i += 1

        # Removing index i flips i-1 to 'H', which cascades down to 'left'
        for k in range(i, left - 1, -1):
            flips.append(k)

        # Flip the immediate right neighbor if it exists
        if i + 1 < n:
            row[i + 1] = 'T' if row[i + 1] == 'H' else 'H'

        # Move to the remaining independent right sub-segment
        left = i + 1

    return True, flips


def verify_sequence(coins: list[str], flips: list[int]) -> bool:
    """Simulates the removal sequence on the original row to verify validity."""
    row = [c.upper() for c in coins]
    n = len(row)

    if len(flips) != n:
        return False

    for idx in flips:
        if idx < 0 or idx >= n or row[idx] != 'H':
            return False

        # Remove the coin
        row[idx] = None

        # Flip immediate original neighbors if still present
        if idx - 1 >= 0 and row[idx - 1] is not None:
            row[idx - 1] = 'T' if row[idx - 1] == 'H' else 'H'
        if idx + 1 < n and row[idx + 1] is not None:
            row[idx + 1] = 'T' if row[idx + 1] == 'H' else 'H'

    return all(c is None for c in row)


if __name__ == "__main__":
    test_cases = [
        list("THT"),         # Case 1: Simple solvable (1 H - odd)
        list("THHTHTHHT"),   # Case 2: Larger solvable (5 Hs - odd)
        list("THHHTHTHHT"),  # Case 3: Unsolvable (6 Hs - even)
        list("TTTT"),        # Case 4: Edge case - no heads (0 Hs - even)
        list("H"),           # Case 5: Edge case - single head (1 H - odd)
    ]

    for idx, coins in enumerate(test_cases, start=1):
        possible, flips = removeCoins(len(coins), coins)
        print(f"Test Case {idx}: coins = {''.join(coins)} (n = {len(coins)})")
        print(f"  Output   -> possible = {possible}, flips = {flips}")
        if possible:
            is_valid = verify_sequence(coins, flips)
            print(f"  Verified -> {'PASS' if is_valid else 'FAIL'}")
        print()

        