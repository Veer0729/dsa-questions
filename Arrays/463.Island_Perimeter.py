class Solution:
    def islandPerimeter(self, grid: list[list[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        perimeter = 0

        for i in range(rows): # starts from row 0
            for j in range(cols): # starts from col 0
                if grid[i][j] == 1: # when we find land = 1

                    # i = 0 means row 0 which means top
                    # grid[i-1][j] == 0 → the cell ABOVE is water
                    if i == 0 or grid[i-1][j] == 0:
                        perimeter += 1 # top

                    # rows -1 means the bottom of the grid
                    # grid[i+1][j] == 0 → the cell BELOW is water
                    if i == rows -1 or grid[i + 1][j] == 0:
                        perimeter += 1 # bottom

                    # j == 0 means we are in the left part
                    # [j -1] means the next left block has 0
                    if j == 0 or grid[i][j -1] == 0:
                        perimeter += 1 # left

                    # cols -1 means we are at the right
                    # [j + 1] means the next block in the right is 0
                    if j == cols - 1 or grid[i][j + 1] == 0:
                        perimeter +=1
        return perimeter
