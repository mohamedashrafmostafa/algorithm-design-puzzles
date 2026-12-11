from dataclasses import dataclass


# Defines the Tromino object.
@dataclass
class Tromino:
    cells: list[tuple[int, int]]
    color: str

    def __str__(self) -> str:
        c0, c1, c2 = self.cells
        return "[" + self.color + "]: " + str(c0) + ", " + str(c1) + ", " + str(c2)


class TrominoTiler:
    @staticmethod
    def tileTromino(n: int, missingRow: int, missingCol: int) -> list[Tromino]:

        # Checks if n is greater than 1 so that the board is at least 4x4.
        if n <= 1:
            raise ValueError("n must be greater than 1")

        size = 2 ** n

        # Checks if the missing square is out of bounds for the 2^n x 2^n board.
        if not (0 <= missingRow < size and 0 <= missingCol < size):
            raise ValueError(
                "Missing cell (" + str(missingRow) + ", " + str(missingCol) + ") is out of bounds for " + str(size) + "x" + str(size) + " board."
            )


        # A list to store the colored tiles.
        tiles: list[Tromino] = []

        # Calls the Divide & Conquer algorithm method.
        TrominoTiler._tile_recursive(0, 0, size, missingRow, missingCol, tiles)
        return tiles

    @staticmethod
    def _tile_recursive(top: int, left: int, curr_size: int, hole_r: int, hole_c: int, tiles: list[Tromino]) -> None:

        # Base Case
        # First we check if the size is the minimum size of the current subboard 2x2.
        if curr_size == 2:

            # Stores the 3 cells that aren't holes or colored to be colored to either green or blue.
            cells = []
            for r in range(top, top + 2):
                for c in range(left, left + 2):
                    if (r, c) != (hole_r, hole_c):
                        cells.append((r, c))

            block_row = top // 2
            block_col = left // 2

            # Checks whether the sum of the current block coordinates is even or odd to choose the tile's color.
            # This sum will always be alternating between even and odd in both horizontal and vertical axes.
            if (block_row + block_col) % 2 == 0:
                # If the summation is even then this Tromino Tile will be colored green.
                color = "Green"
            else:
                # If the summation is odd then this Tromino Tile will be colored blue.
                color = "Blue"
            tiles.append(Tromino(cells=cells, color=color))
            return


        # Calculates the midpoint to divide the current subboard in half into 4 quadrants.
        half = curr_size // 2
        mid_r = top + half
        mid_c = left + half

        # The 4 center cells where the 4 quadrants touch.
        centers = [
            (mid_r - 1, mid_c - 1),
            (mid_r - 1, mid_c),
            (mid_r, mid_c - 1),
            (mid_r, mid_c),
        ]

        # Now we have 4 quadrants each quadrant starts at the most top-left coordinate.
        quadrants = [
            (top, left),
            (top, mid_c),
            (mid_r, left),
            (mid_r, mid_c),
        ]


        # Checks which quadrant has the missing cell or the colored cell.
        # And stores that location in q = 0,1,2,3 .
        if hole_r < mid_r and hole_c < mid_c:
            q = 0
        elif hole_r < mid_r and hole_c >= mid_c:
            q = 1
        elif hole_r >= mid_r and hole_c < mid_c:
            q = 2
        else:
            q = 3

        # Colors the three center cells that don't have the missing cell or the colored cell in their quadrant red.
        center_cells = []
        for i in range(4):
            if i != q:
                center_cells.append(centers[i])

        tiles.append(Tromino(cells=center_cells, color="Red"))

        # Recursively tiles the 4 quadrants and gives each quadrant its own hole.
        for i in range(4):
            q_top, q_left = quadrants[i]
            if i == q:
                sub_hole_r, sub_hole_c = hole_r, hole_c
            else:
                sub_hole_r, sub_hole_c = centers[i]

            # Recursively calls itself to reach the minimum 2x2 subboard
            TrominoTiler._tile_recursive(q_top, q_left, half, sub_hole_r, sub_hole_c, tiles)


# Prints the board with the colored tiles
def print_board(n: int, missingRow: int, missingCol: int, tiles: list[Tromino]) -> None:
    size = 2 ** n

    color_grid = []
    for r in range(size):
        color_row = []
        for c in range(size):
            color_row.append("?")
        color_grid.append(color_row)

    color_grid[missingRow][missingCol] = "X"

    for tile in tiles:
        letter = tile.color[0]
        for r, c in tile.cells:
            color_grid[r][c] = letter

    print("Color Grid (R=Red, G=Green, B=Blue, X=Missing):")
    for r in range(size):
        line = ""
        for c in range(size):
            line = line + color_grid[r][c] + " "
        print(line)


# Verifies that the tiling covers the board with valid L-trominoes and no two trominoes sharing an edge have the same color.
def verify_tiling(n: int, missingRow: int, missingCol: int, tiles: list[Tromino]) -> bool:
    size = 2 ** n
    if len(tiles) != (size * size - 1) // 3:
        return False

    board = {(missingRow, missingCol): (-1, "Missing")}

    for i in range(len(tiles)):
        tile = tiles[i]
        if tile.color not in ["Red", "Green", "Blue"] or len(tile.cells) != 3:
            return False

        rows = []
        cols = []
        for r, c in tile.cells:
            if not (0 <= r < size and 0 <= c < size) or (r, c) in board:
                return False
            board[(r, c)] = (i, tile.color)
            rows.append(r)
            cols.append(c)

        if max(rows) - min(rows) != 1 or max(cols) - min(cols) != 1:
            return False

    for r in range(size):
        for c in range(size):
            if (r, c) not in board:
                return False
            tile_num, color = board[(r, c)]
            for nr, nc in [(r, c + 1), (r + 1, c)]:
                if (nr, nc) in board:
                    n_num, n_color = board[(nr, nc)]
                    if tile_num != n_num and color == n_color:
                        return False

    return True


if __name__ == "__main__":

    # 3 Test Cases.
    test_cases = [
        (2, 0, 0),
        (3, 1, 5),
        (4, 10, 7),
    ]

    case_num = 1
    for n, miss_r, miss_c in test_cases:
        size = 2 ** n
        print("==============================================")
        print("Test Case " + str(case_num) + ": n=" + str(n) + " (" + str(size) + "x" + str(size) + "), missing=(" + str(miss_r) + ", " + str(miss_c)+ ")")
        print("==============================================")

        result = TrominoTiler.tileTromino(n, miss_r, miss_c)
        is_valid = verify_tiling(n, miss_r, miss_c, result)

        print("Total trominoes placed: " + str(len(result)))
        print("Valid tiling: " + str(is_valid))

        print("\nPlaced Trominoes:")
        for tile in result:
            print("  " + str(tile))
        print()
        print_board(n, miss_r, miss_c, result)
        print()
        case_num = case_num + 1