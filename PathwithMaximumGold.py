"""
1219. Path with Maximum Gold
Solved
Medium
Topics
premium lock icon
Companies
Hint
In a gold mine grid of size m x n, each cell in this mine has an integer representing the amount of gold in that cell, 0 if it is empty.

Return the maximum amount of gold you can collect under the conditions:

Every time you are located in a cell you will collect all the gold in that cell.
From your position, you can walk one step to the left, right, up, or down.
You can't visit the same cell more than once.
Never visit a cell with 0 gold.
You can start and stop collecting gold from any position in the grid that has some gold.
 

Example 1:

Input: grid = [[0,6,0],[5,8,7],[0,9,0]]
Output: 24
Explanation:
[[0,6,0],
 [5,8,7],
 [0,9,0]]
Path to get the maximum gold, 9 -> 8 -> 7.



Example 2:

Input: grid = [[1,0,7],[2,0,6],[3,4,5],[0,3,0],[9,0,20]]
Output: 28
Explanation:
[[1,0,7],
 [2,0,6],
 [3,4,5],
 [0,3,0],
 [9,0,20]]
Path to get the maximum gold, 1 -> 2 -> 3 -> 4 -> 5 -> 6 -> 7.
 

Constraints:

m == grid.length
n == grid[i].length
1 <= m, n <= 15
0 <= grid[i][j] <= 100
There are at most 25 cells containing gold.
"""


def getMaximumGold(grid):
    ROWS, COLS = len(grid), len(grid[0])

    def dfs(r, c, visit):
        if r < 0 or r >= ROWS or c < 0 or c >= COLS or grid[r][c] == 0 or (r, c) in visit:
            return 0
        visit.add((r, c))
        res = 0
        directions = [[r + 1, c], [r - 1, c], [r, c + 1], [r, c - 1]]
        for nr, nc in directions:
            res = max(res, grid[r][c] + dfs(nr, nc, visit))
        
        # This code below not gonna work because it's add all value, we need all values that only we visit once
        # res = max(res, grid[r][c] + dfs(r + 1, c, visit) +
        # dfs(r - 1, c, visit) +
        # dfs(r, c + 1, visit) +
        # dfs(r, c - 1, visit))
        
        # if you want to work you need to do it this way
        # res = max(res, grid[r][c] + dfs(r + 1, c, visit))
        # res = max(res, grid[r][c] + dfs(r - 1, c, visit))
        # res = max(res, grid[r][c] + dfs(r, c + 1, visit))
        # res = max(res, grid[r][c] + dfs(r, c - 1, visit))

        visit.remove((r, c))
        return res

    res = 0
    for r in range(ROWS):
        for c in range(COLS):
            res = max(res, dfs(r, c, set()))
    return res



# Using DFS but faster because we change the grid on spot so we did not using Hash Set

def getMaximumGoldII(grid):
    ROWS, COLS = len(grid), len(grid[0])
    total = sum(map(sum, grid))

    def dfs(r, c):
        gold = grid[r][c]
        grid[r][c] = 0
        res = 0
        directions = [[r + 1, c], [r - 1, c], [r, c + 1], [r, c - 1]]
        for nr, nc in directions:
            if 0 <= nr < ROWS and 0 <= nc < COLS and grid[nr][nc]:
                res = max(res, dfs(nr, nc))

        grid[r][c] = gold
        return res + gold

    res = 0
    for r in range(ROWS):
        for c in range(COLS):
            if grid[r][c]:
                res = max(res, dfs(r, c))
                if res == total:
                    return res
    return res



grid = [[1,0,7],[2,0,6],[3,4,5],[0,3,0],[9,0,20]]
output = 28

res = getMaximumGold(grid)
res2 = getMaximumGoldII(grid)

print(res)
print(res2)
print(output)