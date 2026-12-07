"""
1254. Number of Closed Islands

Solved
Medium
Topics
premium lock icon
Companies
Hint

Given a 2D grid consists of 0s (land) and 1s (water).  An island is a maximal 4-directionally connected group of 0s and a closed island is an island totally (all left, top, right, bottom) surrounded by 1s.

Return the number of closed islands.

 

Example 1:

        [1,1,1,1,1,1,1,0]
        [1,0,0,0,0,1,1,0]
        [1,0,1,0,1,1,1,0]
        [1,0,0,0,0,1,0,1]
        [1,1,1,1,1,1,1,0]

Input: grid = [[1,1,1,1,1,1,1,0],[1,0,0,0,0,1,1,0],[1,0,1,0,1,1,1,0],[1,0,0,0,0,1,0,1],[1,1,1,1,1,1,1,0]]
Output: 2

Explanation:

The grid contains four islands of 0s.
The island spanning rows 1 to 3 and columns 1 to 4 is surrounded entirely by 1s. It also encloses the water cell at row 2, column 2. It is therefore closed.
The single 0 at row 3, column 6 has 1s on all four sides, so it is also closed.
The two remaining islands both lie in column 7, which is on the border of the grid, so neither of them is closed.
Two islands are closed, shown in gray, so the answer is 2.




Example 2:

        [0,0,1,0,0]
        [0,1,0,1,0]
        [0,1,1,1,0]

Input: grid = [[0,0,1,0,0],[0,1,0,1,0],[0,1,1,1,0]]
Output: 1

Explanation:

The grid contains three islands of 0s.
The single 0 at row 1, column 2 has 1s above it, below it, to its left and to its right, so it is closed. It is shown in gray.
The island formed by rows 0 to 2 of column 0 together with row 0, column 1 lies on the border, so it is not closed.
The island formed by rows 0 to 2 of column 4 together with row 0, column 3 also lies on the border, so it is not closed.
One island is closed, so the answer is 1.
Example 3:

Input: grid = [[1,1,1,1,1,1,1],[1,0,0,0,0,0,1],[1,0,1,1,1,0,1],[1,0,1,0,1,0,1],[1,0,1,1,1,0,1],[1,0,0,0,0,0,1],[1,1,1,1,1,1,1]]

Output: 2

Explanation:

The grid contains two islands of 0s, one nested inside the other.
The outer island is the ring of 0s occupying rows 1 to 5 and columns 1 to 5. It is enclosed by the outer border of 1s, so it is closed.
The inner island is the single 0 at row 3, column 3. It is enclosed by the inner ring of 1s, so it is also closed.
Both islands are closed, so the answer is 2.
 

Constraints:

1 <= grid.length, grid[0].length <= 100
0 <= grid[i][j] <=1
"""


# Solving it using DFS with time: O(v + e) and space: O(v + e)

def closedIslandDFS(grid):
    ROWS, COLS = len(grid), len(grid[0])
    visit = set()
    res = 0

    def dfs(r, c):
        if r < 0 or r == ROWS or c < 0 or c == COLS:
            return 0
        if grid[r][c] or (r, c) in visit:
            return 1
        
        visit.add((r, c))
        return min(dfs(r + 1, c), 
                   dfs(r - 1, c), 
                   dfs(r, c + 1),
                   dfs(r, c - 1))

    for r in range(ROWS):
        for c in range(COLS):
            if not grid[r][c] and (r, c) not in visit:
                res += dfs(r, c)
    return res




# Solving it using BFS with time: O(v + e) and space: O(v + e)
from collections import deque

def closedIslandBFS(grid):
    ROWS, COLS = len(grid), len(grid[0])
    directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
    visit = set()
    res = 0

    def bfs(r, c):
        q = deque([(r, c)])
        visit.add((r, c))
        is_closed = True

        while q:
            row, col = q.popleft()
            for dr, dc in directions:
                nr, nc = row + dr, col + dc
                if nr < 0 or nr >= ROWS or nc < 0 or nc >= COLS:
                    is_closed = False
                    continue
                if grid[nr][nc] or (nr, nc) in visit:
                    continue
                visit.add((nr, nc))
                q.append((nr, nc))
        return is_closed

    for r in range(ROWS):
        for c in range(COLS):
            if not grid[r][c] and (r, c) not in visit:
                res += bfs(r, c)
    return res




        # [1,1,1,1,1,1,1,0]
        # [1,0,0,0,0,1,1,0]
        # [1,0,1,0,1,1,1,0]
        # [1,0,0,0,0,1,0,1]
        # [1,1,1,1,1,1,1,0]

grid = [[1,1,1,1,1,1,1,0],[1,0,0,0,0,1,1,0],[1,0,1,0,1,1,1,0],[1,0,0,0,0,1,0,1],[1,1,1,1,1,1,1,0]]
output = 2

res = closedIslandDFS(grid)
res2 = closedIslandBFS(grid)

print(res)
print(res2)
print(output)