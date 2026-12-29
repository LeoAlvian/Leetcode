"""
Docstring for PathWithMinimumEffort

1631. Path With Minimum Effort

Solved
Medium
Topics
premium lock icon
Companies
Hint

You are a hiker preparing for an upcoming hike. You are given heights, a 2D array of size rows x columns, where heights[row][col] represents the height of cell (row, col). You are situated in the top-left cell, (0, 0), and you hope to travel to the bottom-right cell, (rows-1, columns-1) (i.e., 0-indexed). You can move up, down, left, or right, and you wish to find a route that requires the minimum effort.

A route's effort is the maximum absolute difference in heights between two consecutive cells of the route.

Return the minimum effort required to travel from the top-left cell to the bottom-right cell.

 

Example 1:
Input: heights = [[1,2,2],[3,8,2],[5,3,5]]
Output: 2
Explanation: The route of [1,3,5,3,5] has a maximum absolute difference of 2 in consecutive cells.
This is better than the route of [1,2,2,2,5], where the maximum absolute difference is 3.



Example 2:
Input: heights = [[1,2,3],[3,8,4],[5,3,5]]
Output: 1
Explanation: The route of [1,2,3,4,5] has a maximum absolute difference of 1 in consecutive cells, which is better than route [1,3,5,3,5].



Example 3:
Input: heights = [[1,2,1,1,1],[1,2,1,2,1],[1,2,1,2,1],[1,2,1,2,1],[1,1,1,2,1]]
Output: 0
Explanation: This route does not require any effort.
 

Constraints:

rows == heights.length
columns == heights[i].length
1 <= rows, columns <= 100
1 <= heights[i][j] <= 106
"""


# Using BFS to calculate all the differences in heights
#
#                1   0 
# heights = [  [1, 2, 2],
#             2[       ] 0
#              [3, 8, 2],
#             2[       ] 3
#              [5, 3, 5]]
#                2   2
#
# heights = [[1,2,2],          [[[1], 2,  2],
#            [3,8,2],    ->     [[3], 8,  2],
#            [5,3,5]]           [[5],[3],[5]]]
#
#
# The route of [1,3,5,3,5] has a maximum absolute difference of 2 in consecutive 
# cells.
# The route of [1,2,2,2,5], where the maximum absolute difference is 3.
# So we gonna choose path with min overall height which is 2 and return it
#
# We solving this by creating a minHeap with [diffenceHeight, row, col] so the min 
# diff gonna be sorted and we keep choosing the minimum heights route then mark the 
# one we already visited then we just need to keep looping to right, left, top, and 
# bottom directions of the grid and return when we reach the bottom-right corner


import heapq

def pathMinEffort(h):
    rows, cols = len(h), len(h[0])
    minHeap = [[0, 0, 0]] # [diff, row, col]
    visit = set()
    directions = [[1,0],[-1,0],[0,1],[0,-1]]

    while minHeap:
        diff, r, c = heapq.heappop(minHeap)
        if (r, c) in visit:
            continue
        visit.add((r, c))
        if (r, c) == (rows - 1, cols - 1):
            return diff
        for dr, dc in directions:
            newR, newC = dr + r, dc + c
            if newR < 0 or newC < 0 or newR == rows or newC == cols or (newR, newC) in visit:
                continue
            newDiff = max(diff, abs(h[r][c] - h[newR][newC]))
            heapq.heappush(minHeap, [newDiff, newR, newC])


# Second Function using minHeap with time: O(n) and space: O(n)
def minimumEffortPath(h):
    ROWS, COLS = len(h), len(h[0])
    minHeights = [ [float('inf')] * COLS for i in range(ROWS)]
    minHeights[ROWS - 1][COLS - 1] = 0
    # h = [[1,2,2],
    #      [3,8,2],
    #      [5,3,5]]
    # minHeights = [[inf, inf, inf], 
    #               [inf, inf, inf],   
    #               [inf, inf, 0]]
    # End after the iteration
    # minHeights = [[2, inf, inf], 
    #               [2, 5, 3], 
    #               [2, 2, 0]]

    minHeap = [(0, ROWS - 1, COLS - 1)]

    while minHeap:
        diff, r, c = heapq.heappop(minHeap)
        if r == 0 and c == 0:
            print(minHeights)
            return minHeights[r][c]
        for dr, dc in [[1, 0], [-1, 0], [0, 1], [0, -1]]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < ROWS and 0 <= nc < COLS:
                newV = max(diff, abs(h[r][c] - h[nr][nc]))
                if newV < minHeights[nr][nc]:
                    minHeights[nr][nc] = newV
                    heapq.heappush(minHeap, (newV, nr, nc))
        




heights = [
    [1,2,3],
    [3,8,4],
    [5,3,5]
    ]
heights = [[1,2,2],[3,8,2],[5,3,5]]

output = 2


pme = pathMinEffort(heights)
res = minimumEffortPath(heights)


print(pme) # 0.0266261100769043 seconds
print(res) # 0.0070030689239502 seconds
print(output)