"""
773. Sliding Puzzle

Solved
Hard
Topics
premium lock icon
Companies
Hint

On an 2 x 3 board, there are five tiles labeled from 1 to 5, and an empty square represented by 0. A move consists of choosing 0 and a 4-directionally adjacent number and swapping it.

The state of the board is solved if and only if the board is [[1,2,3],[4,5,0]].

Given the puzzle board board, return the least number of moves required so that the state of the board is solved. If it is impossible for the state of the board to be solved, return -1.

 

Example 1:


Input: board = [[1,2,3],[4,0,5]]
Output: 1
Explanation: Swap the 0 and the 5 in one move.



Example 2:


Input: board = [[1,2,3],[5,4,0]]
Output: -1
Explanation: No number of moves will make the board solved.



Example 3:

    Step
       0           1           2           3           4           5
    [4,1,2] ->  [4,1,2] ->  [0,1,2] ->  [1,0,2] ->  [1,2,0] ->  [1,2,3]
    [5,0,3]     [0,5,3]     [4,5,3]     [4,5,3]     [4,5,3]     [4,5,0]

Input: board = [[4,1,2],[5,0,3]]
Output: 5
Explanation: 5 is the smallest number of moves that solves the board.
An example path:
After move 0: [[4,1,2],[5,0,3]]
After move 1: [[4,1,2],[0,5,3]]
After move 2: [[0,1,2],[4,5,3]]
After move 3: [[1,0,2],[4,5,3]]
After move 4: [[1,2,0],[4,5,3]]
After move 5: [[1,2,3],[4,5,0]]
 

Constraints:

board.length == 2
board[i].length == 3
0 <= board[i][j] <= 5
Each value board[i][j] is unique.

Hint 1
Perform a breadth-first-search, where the nodes are the puzzle boards and edges are if two puzzle boards can be transformed into one another with one move.
"""


# Solving it using BFS with time: O((m * n)! * (m * n)) and space: O((m * n)! * (m * n))
from collections import deque

def slidingPuzzle(board):
    adj = {
        0: [1, 3],
        1: [0, 2, 4],
        2: [1, 5],
        3: [0, 4],
        4: [1, 3, 5],
        5: [2, 4]
    }

    b = [c for row in board for c in row]
    q = deque([(b.index(0), b, 0)]) # index, board, lenght
    b_str = ''.join(map(str, b))
    visit = set([b_str])

    while q:
        i, b, lenght = q.popleft()
        if b == [1, 2, 3, 4, 5, 0]:
            return lenght
        for nei in adj[i]:
            copy_b = b.copy()
            copy_b[i], copy_b[nei] = copy_b[nei], copy_b[i]
            s_copy_b = ''.join(map(str, copy_b))
            if s_copy_b not in visit:
                q.append((nei, copy_b, lenght + 1))
                visit.add(s_copy_b)

    return -1


# Using Tuple is faster

def slidingPuzzleII(board):
    adj = {
        0: [1, 3],
        1: [0, 2, 4],
        2: [1, 5],
        3: [0, 4],
        4: [1, 3, 5],
        5: [2, 4]
    }

    b = tuple(c for row in board for c in row)
    q = deque([(b.index(0), b, 0)]) # index, board, lenght
    visit = set()
    visit.add(b)

    while q:
        i, b, lenght = q.popleft()
        if b == (1, 2, 3, 4, 5, 0):
            return lenght
        for nei in adj[i]:
            list_b = list(b)
            list_b[i], list_b[nei] = list_b[nei], list_b[i]
            s = tuple(list_b)
            if s not in visit:
                q.append((nei, s, lenght + 1))
                visit.add(s)

    return -1

board = [[4,1,2],[5,0,3]]
output = 5


res = slidingPuzzle(board)
res2 = slidingPuzzleII(board)


print(res)
print(res2)
print(output)