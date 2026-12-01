def removeCoins(n: int, coins: list[str]) -> tuple[bool, list[int]]:
   
    if n == 0:
        return True, []

# make a copy of the coins to avoid modifying the original list and ensure that all are captial letters for consistency
    row = [c.upper() for c in coins]

    # can't empty the row if the number of 'H's is even (there will always be at least one 'T' left)
    if row.count('H') % 2 == 0:
        return False, []

    flips = []
    left = 0

    while left < n:
        i = left
        while i < n and row[i] != 'H':
            i += 1

#flips all the first 'H' found and its immediate left neighbors until the leftmost boundary 

        for k in range(i, left - 1, -1):
            flips.append(k)

        # Flip the immediate right neighbor if it exists
        if i + 1 < n:
            row[i + 1] = 'T' if row[i + 1] == 'H' else 'H'

        # Move to the remaining independent right sub-segment
        left = i + 1

    return True, flips

# function to verify the sequence of flips on the original row of coins
def verify_sequence(coins: list[str], flips: list[int]) -> bool:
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
    # Test cases to  verfiy all the conditions and edge cases of the removeCoins function
    test_cases = [
        list("THT"),         
        list("THHTHTHHT"),   
        list("THHHTHTHHT"),  
        list("TTTT"),       
        list("H"),  
        list("T"),         
    ]

    for idx, coins in enumerate(test_cases, start=1):
        possible, flips = removeCoins(len(coins), coins)
        print(f"Test Case {idx}: coins = {''.join(coins)} (n = {len(coins)})")
        print(f"  Output   -> possible = {possible}, flips = {flips}")
        if possible:
            is_valid = verify_sequence(coins, flips)
            print(f"  Verified -> {'PASS' if is_valid else 'FAIL'}")
        print()

        