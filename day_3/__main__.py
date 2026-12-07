

from pathlib import Path
from typing import List

from parser.parser import parseGrid


def findSquares(grid: List[str]):
    row_len = len(grid)
    col_len = len(grid[0])
    sum = 0

    for r in range(row_len):
        for c in range(col_len):
            if grid[r][c] == "#":

                for x in range(c + 1, col_len):

                    if grid[r][x] == "#":
                        # check if the square exist
                        diff = x - c
                        btm_left_r = r + diff # the r itself
                        btm_left_c = c
                        btm_right_r = btm_left_r
                        btm_right_c = c + diff

                        has_btm_left = btm_left_r < row_len and grid[btm_left_r][btm_left_c] == "#"
                        has_btm_right = btm_right_r < row_len and btm_right_c < col_len and grid[btm_right_r][btm_right_c] == "#"

                        if has_btm_left and has_btm_right:
                            sum += 1

    print(sum)

def findSquaresWithRotation(grid: List[str]):
    row_len = len(grid)
    col_len = len(grid[0])
    sum = 0

    for r in range(row_len):
        for c in range(col_len):
            if grid[r][c] == "#":

                for y in range(r, row_len):
                    for x in range(c + 1, col_len):
                        if grid[y][x] == "#":
                            dx = x - c
                            dy = y - r

                            top_right_y = r + dy
                            top_right_x = c + dx

                            # check if the square exist
                            btm_left_y = r + dx # the r itself
                            btm_left_x = c - dy 
                            btm_right_y = top_right_y + dx
                            btm_right_x = top_right_x - dy 

                            has_btm_left = btm_left_x >= 0 and btm_left_y < col_len and grid[btm_left_y][btm_left_x] == "#"
                            has_btm_right = btm_right_y < row_len and btm_right_x < col_len and grid[btm_right_y][btm_right_x] == "#"

                            if has_btm_left and has_btm_right:
                                sum += 1

    print(sum)

                

def main() -> None:
    input_path = Path(__file__).resolve().with_name("3.txt")
    grid = parseGrid(str(input_path))
    findSquaresWithRotation(grid)
    return

if __name__ == "__main__":
    main()

