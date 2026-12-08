"""
959. Regions Cut By Slashes

Solved
Medium
Topics
premium lock icon
Companies

An n x n grid is composed of 1 x 1 squares where each 1 x 1 square consists of a '/', '\', or blank space ' '. These characters divide the square into contiguous regions.

Given the grid grid represented as a string array, return the number of regions.

Note that backslash characters are escaped, so a '\' is represented as '\\'.

 

Example 1:

    [ ][ ][ ][ ][ ][/]
    [ ][ ][ ][ ][/][ ]
    [ ][ ][ ][/][ ][ ]
    [ ][ ][/][ ][ ][ ]
    [ ][/][ ][ ][ ][ ]
    [/][ ][ ][ ][ ][ ]

Input: grid = [" /","/ "]
Output: 2



Example 2:

    [ ][ ][ ][ ][ ][/]
    [ ][ ][ ][ ][/][ ]
    [ ][ ][ ][/][ ][ ]
    [ ][ ][ ][ ][ ][ ]
    [ ][ ][ ][ ][ ][ ]
    [ ][ ][ ][ ][ ][ ]

Input: grid = [" /","  "]
Output: 1



Example 3:

    [ ][ ][/][\][ ][ ]
    [ ][/][ ][ ][\][ ]
    [/][ ][ ][ ][ ][\]
    [\][ ][ ][ ][ ][/]
    [ ][\][ ][ ][/][ ]
    [ ][ ][\][/][ ][ ]

Input: grid = ["/\\","\\/"]
Output: 5
Explanation: Recall that because \ characters are escaped, "\\/" refers to \/, and "/\\" refers to /\.


Example 4:

    [ ][ ][/][ ][ ][/]
    [ ][/][ ][ ][/][ ]
    [/][ ][ ][/][ ][ ]
    [ ][ ][/][ ][ ][/]
    [ ][/][ ][ ][/][ ]
    [/][ ][ ][/][ ][ ]
    

Input: grid = ["//","//"]
Output: 4

Explanation: The four slash segments join into three parallel diagonal boundaries across the grid. These boundaries separate the square into four regions.
 

Constraints:

n == grid.length == grid[i].length
1 <= n <= 30
grid[i][j] is either '/', '\', or ' '.
"""




# Solving it using DFS with time: O(n^2) and space: O(n^2)
# We gonna scale the grid up to 3 times to makes the counting works

def regionsBySlashesDFS(grid):
    ROWS, COLS = len(grid), len(grid[0])
    ROWS2, COLS2 = ROWS * 3, COLS * 3
    grid2 = [ [0] * COLS2 for i in range(ROWS2) ] 

    for r in range(ROWS):
        for c in range(COLS):
            r2, c2 = r * 3, c * 3
            if grid[r][c] == '/':
                grid2[r2 + 2][c2] = 1
                grid2[r2 + 1][c2 + 1] = 1
                grid2[r2][c2 + 2] = 1
            if grid[r][c] == '\\':
                grid2[r2][c2] = 1
                grid2[r2 + 1][c2 + 1] = 1
                grid2[r2 + 2][c2 + 2] = 1

    def dfs(r, c):
        if r < 0 or r >= ROWS2 or c < 0 or c >= COLS2 or grid2[r][c] or (r, c) in visit:
            return
        visit.add((r, c))
        dfs(r + 1, c)
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)

    res = 0
    visit = set()
    for r in range(ROWS2):
        for c in range(COLS2):
            if not grid2[r][c] and (r, c) not in visit:
                dfs(r, c)
                res += 1
    return res




# Solving it using DSU or Union Find with faster time on leetcode

def regionsBySlashesDSU(grid):
    n = len(grid)
    w = n + 1

    par = list(range(w * w))
    # par = [0, 1, 2, 3, 4, 5, 6, 7, 8]
    for i in range(n):
        par[i] = 0
        par[w * (i + 1)] = 0
        par[~(w * (i + 1))] = 0  # ~ meaning the opposite index of the arr
        par[~i] = 0              # if arr[~0] == arr[-1]

    # par = [0, 0, 0, 0, 4, 0, 0, 0, 0]

    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x

    regions = 1

    for r in range(n):
        for c in range(n):
            if grid[r][c] == "\\":
                u = r * w + c
                v = (r + 1) * w + c + 1
            elif grid[r][c] == "/":
                u = r * w + c + 1
                v = (r + 1) * w + c
            else:
                continue

            pu = find(u)
            pv = find(v)
            if pu == pv:
                regions += 1
            else:
                par[pu] = pv

    return regions



# Example 4:

#     [ ][ ][/][ ][ ][/]
#     [ ][/][ ][ ][/][ ]
#     [/][ ][ ][/][ ][ ]
#     [ ][ ][/][ ][ ][/]
#     [ ][/][ ][ ][/][ ]
#     [/][ ][ ][/][ ][ ]
    

grid = ["//","//"]
output = 4

res = regionsBySlashesDFS(grid)
res2 = regionsBySlashesDSU(grid)

print(res)
print(res2)
print(output)